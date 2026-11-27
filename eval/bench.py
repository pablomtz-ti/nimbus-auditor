"""Benchmark de punta a punta: ejecuta el auditor, puntúa, mide tiempo/tokens/coste y guarda la ejecución.

    python eval/bench.py --parsed data/extraccion/docs --label "prompt v3"        # sin extracción (rápido), clave dev
    python eval/bench.py --parsed data/extraccion/docs data/sinteticos/docs --clave data/sinteticos/clave_global.csv --label "x"  # global
    python eval/bench.py --input <pdfs> --cold --repeat 3 --label "baseline"       # varianza real, caché vacía
    python eval/bench.py --mock                                                    # humo (CI): sin servicios
    python eval/bench.py --respuestas out/respuestas.csv --traces out/audit_traces.json   # solo puntuar una salida
    python eval/bench.py ... --gate                  # exit 1 si empeora frente a eval/baseline.json
    python eval/bench.py ... --set-baseline          # fija esta ejecución como línea base

--cold: cada repetición usa una caché vacía (AUDIT_CACHE_DIR temporal): mide el tiempo y el coste REALES.
Sin --cold las repeticiones reutilizan la caché de LLM → varianza 0 y tiempo optimista (se avisa).
Argumentos tras `--` se pasan tal cual a run_audit.py (p. ej. `-- --no-vision --workers 4`).
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import uuid
from datetime import UTC, datetime
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from eval import error_analysis, history, matching, metrics
from eval.run_eval import build_report
from shared.config import load_config
from shared.schemas import AuditTrace


def config_snapshot() -> dict:
    cfg = load_config()
    th = cfg.thresholds
    return {"tau": th.tau, "max_llm_findings_per_doc": th.max_llm_findings_per_doc, "light_verify_conf": th.light_verify_conf,
            "audit_workers": cfg.concurrency.audit_workers, "extraction_workers": cfg.concurrency.extraction_workers,
            "pool_mode": cfg.pool_mode, "pools": {k: v for k, v in cfg.pools.items()}}


def run_audit(args, passthrough: list[str], out_dir: Path) -> tuple[str, float, Path, Path]:
    """Ejecuta run_audit.py en un subproceso (entorno limpio de caché/ids). Devuelve run_id, segundos, csv, trazas."""
    run_id = uuid.uuid4().hex[:8]
    out_dir.mkdir(parents=True, exist_ok=True)
    csv_path, traces = out_dir / "respuestas.csv", out_dir / "audit_traces.json"
    cmd = [sys.executable, str(ROOT / "run_audit.py"), "--output", str(csv_path), "--traces", str(traces)]
    cmd += ["--mock"] if args.mock else (["--parsed", *map(str, args.parsed)] if args.parsed else ["--input", str(args.input)])
    if args.workers:
        cmd += ["--workers", str(args.workers)]
    cmd += passthrough
    env = {**os.environ, "AUDIT_RUN_ID": run_id, "PYTHONUTF8": "1"}
    tmp_cache = None
    if args.cold:
        tmp_cache = tempfile.mkdtemp(prefix="bench_cache_")
        env["AUDIT_CACHE_DIR"] = tmp_cache
    t0 = time.perf_counter()
    try:
        proc = subprocess.run(cmd, check=False, cwd=ROOT, env=env)
    finally:
        if tmp_cache and not args.keep_cache:
            shutil.rmtree(tmp_cache, ignore_errors=True)
    secs = time.perf_counter() - t0
    if proc.returncode != 0:
        sys.exit(f"run_audit.py terminó con código {proc.returncode}")
    return run_id, secs, csv_path, traces


def score_run(gold: list[dict], csv_path: Path, traces_path: Path, run_id: str, seconds: float) -> dict:
    resp = matching.read_csv(csv_path)
    rep = build_report(gold, resp)
    main = rep[rep["principal"]]
    one = {
        "run_id": run_id, "seconds": round(seconds, 1),
        "precision": main["precision"], "recall": main["recall"], "f1": main["f1"], "pct_clausulas": main["pct_clausulas"],
        "presentados": main["presentados"], "aciertos": main["aciertos"], "f1_completo": rep["completo"]["f1"],
        "f1_ci95": main.get("f1_ci95"), "por_familia": rep["por_familia"], "f1_sin_familia": rep["f1_sin_familia"],
        "timings": metrics.summarize_timings(run_id), "usage": metrics.summarize_usage(run_id),
    }
    if traces_path.exists():
        trace = AuditTrace.model_validate_json(traces_path.read_text(encoding="utf-8"))
        err = error_analysis.analyze(trace, gold, sin_nucleo=True)
        (traces_path.parent / "error_report.json").write_text(json.dumps(err, ensure_ascii=False, indent=1), encoding="utf-8")
        one["fp_por_fuente"] = err["fp_por_fuente"][:10]
        one["recuperables"] = len(err["recuperables"])
        one["total_seconds_trace"] = trace.total_seconds
    return one


def build_record(runs: list[dict], args, mode: str) -> dict:
    ag = {k: history.aggregate([r[k] for r in runs]) for k in ("f1", "precision", "recall", "pct_clausulas", "seconds")}
    last = runs[-1]
    costs = [r["usage"]["cost_usd"] for r in runs if r["usage"].get("cost_usd") is not None]
    usage = dict(last["usage"])
    if costs:
        usage["cost_usd"] = round(sum(costs) / len(costs), 4)
    return {
        "run_id": last["run_id"], "ts": datetime.now(UTC).isoformat(), "label": args.label, "mode": mode,
        "cold": bool(args.cold), "git": history.git_info(), "config": config_snapshot(),
        "score": ag, "f1_ci95": last["f1_ci95"], "por_familia": last["por_familia"], "f1_sin_familia": last["f1_sin_familia"],
        "timings": last["timings"], "usage": usage, "fp_por_fuente": last.get("fp_por_fuente", []),
        "repeats": [{k: r[k] for k in ("run_id", "f1", "precision", "recall", "pct_clausulas", "seconds", "presentados", "aciertos")}
                    for r in runs],
    }


def render(rec: dict, out_dir: Path) -> str:
    s = rec["score"]
    ci = rec.get("f1_ci95")
    L = [f"\n===== BENCH {rec['run_id']} · {rec['mode']}{' · frío' if rec['cold'] else ''} · {rec['git']['commit']}"
         f"{'*' if rec['git']['dirty'] else ''} · {rec['label']} =====",
         f"F1 {s['f1']['mean']:.3f} ± {s['f1']['std']:.3f} (n={s['f1']['n']})"
         + (f" · IC95 documentos [{ci['lo']:.3f}, {ci['hi']:.3f}]" if ci else "")
         + f" · P {s['precision']['mean']:.3f} · R {s['recall']['mean']:.3f} · cláusulas {s['pct_clausulas']['mean']:.0%}",
         f"tiempo {s['seconds']['mean']:.0f}s (máx {s['seconds']['max']:.0f}s · límite oficial 45 min, objetivo 25 min)"]
    u = rec["usage"]
    L.append(f"LLM: {u['calls']} llamadas ({u.get('cache_hit_rate')} caché) · {u['tokens_in']} tok in / {u['tokens_out']} tok out · "
             f"USD {u['cost_usd'] if u['cost_usd'] is not None else '— (añade pricing a config.yaml)'}")
    L.append(metrics.render(rec["timings"], u))
    if rec["fp_por_fuente"]:
        L.append("\nFP por fuente (top): " + " · ".join(f"{x['fuente']} {x['fp']}/{x['presentados']}" for x in rec["fp_por_fuente"][:5]))
    L.append(f"\nSalidas y análisis de errores: {out_dir}")
    if rec["mode"] == "mock":
        L.append("(modo mock: solo 2 documentos de prueba; el F1 no es representativo, sirve de humo)")
    if rec["cold"] is False and s["f1"]["n"] > 1:
        L.append("AVISO: sin --cold las repeticiones reutilizan la caché de LLM → varianza 0 y tiempos optimistas")
    return "\n".join(L)


def main(argv=None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    passthrough: list[str] = []
    if "--" in argv:
        i = argv.index("--")
        argv, passthrough = argv[:i], argv[i + 1:]
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0], formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--mock", action="store_true")
    g.add_argument("--input", type=Path)
    g.add_argument("--parsed", type=Path, nargs="+", help="Una o varias carpetas de JSON ya parseados")
    g.add_argument("--respuestas", type=Path, help="Solo puntúa un CSV ya generado (con --traces para el análisis)")
    ap.add_argument("--traces", type=Path, default=None)
    ap.add_argument("--clave", type=Path, default=ROOT / "data/kit/clave_desarrollo.csv")
    ap.add_argument("--repeat", type=int, default=1)
    ap.add_argument("--cold", action="store_true")
    ap.add_argument("--keep-cache", action="store_true")
    ap.add_argument("--workers", type=int, default=None)
    ap.add_argument("--label", default="")
    ap.add_argument("--gate", action="store_true")
    ap.add_argument("--set-baseline", action="store_true")
    ap.add_argument("--no-save", action="store_true")
    a = ap.parse_args(argv)
    if not a.clave.exists():
        sys.exit(f"No existe la clave {a.clave}")
    gold = matching.read_csv(a.clave)

    runs, out_dir = [], ROOT / "eval/runs/out"
    if a.respuestas:
        tr = a.traces or a.respuestas.with_name("audit_traces.json")
        rid = "ext-" + uuid.uuid4().hex[:4]
        if tr.exists():
            rid = AuditTrace.model_validate_json(tr.read_text(encoding="utf-8")).run_id
        runs.append(score_run(gold, a.respuestas, tr, rid, 0.0))
        out_dir, mode = a.respuestas.parent, "externo"
    else:
        mode = "mock" if a.mock else ("parsed" if a.parsed else "real")
        for i in range(max(1, a.repeat)):
            print(f"\n--- repetición {i + 1}/{a.repeat} ---", flush=True)
            rid, secs, csv_path, tr = run_audit(a, passthrough, ROOT / "eval/runs/out" / f"{datetime.now(UTC):%Y%m%d-%H%M%S}-{i}")
            runs.append(score_run(gold, csv_path, tr, rid, secs))
            out_dir = csv_path.parent

    rec = build_record(runs, a, mode)
    print(render(rec, out_dir))
    code = 0
    if not a.no_save:
        print("Guardado:", history.save_run(rec))
    if a.gate:
        if not history.BASELINE.exists():
            print("GATE: no hay eval/baseline.json (usa --set-baseline); se omite")
        else:
            ok, msgs = history.gate(rec, json.loads(history.BASELINE.read_text(encoding="utf-8")))
            print(("GATE OK" if ok else "GATE FALLA") + ("\n  " + "\n  ".join(msgs) if msgs else ""))
            code = 0 if ok else 1
    if a.set_baseline:
        history.BASELINE.write_text(json.dumps(history.make_baseline(rec), ensure_ascii=False, indent=1), encoding="utf-8")
        print("Línea base fijada →", history.BASELINE)
    return code


if __name__ == "__main__":
    sys.exit(main())
