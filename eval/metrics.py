"""Agregación de tiempos (eval/timings.jsonl) y uso/coste de LLM (eval/usage.jsonl) por ejecución.

    python eval/metrics.py [--run RUN_ID]      # sin --run: el último run registrado

Tiempos: por módulo n/total/media/p50/p95/máx/errores. Paralelismo = Σ segundos de documento ÷ pared de fase 3
(≈ nº de workers efectivos; si es ≪ audit_workers, algo serializa: caché, locks, 429).
Uso: llamadas, aciertos de caché, tokens y coste (config.yaml → pricing; sin precio, coste = None).
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from shared.config import load_config


def _read_jsonl(path: Path) -> list[dict]:
    if not path.exists():
        return []
    out = []
    for line in path.read_text(encoding="utf-8").splitlines():
        try:
            out.append(json.loads(line))
        except ValueError:
            continue
    return out


def _pct(xs: list[float], q: float) -> float:
    if not xs:
        return 0.0
    xs = sorted(xs)
    return xs[min(len(xs) - 1, max(0, math.ceil(q * len(xs)) - 1))]


def last_run_id(records: list[dict]) -> str | None:
    ids = [r["run_id"] for r in records if r.get("run_id")]
    return ids[-1] if ids else None


def summarize_timings(run_id: str | None = None, path: Path | None = None) -> dict:
    cfg = load_config()
    recs = _read_jsonl(path or cfg.path(cfg.paths.timings_file))
    run_id = run_id or last_run_id(recs)
    recs = [r for r in recs if r.get("run_id") == run_id] if run_id else recs
    by_mod: dict[str, list[float]] = defaultdict(list)
    errs: dict[str, int] = defaultdict(int)
    for r in recs:
        by_mod[r["module"]].append(r["seconds"])
        errs[r["module"]] += bool(r.get("error"))
    mods = {
        m: {"n": len(xs), "total": round(sum(xs), 2), "mean": round(sum(xs) / len(xs), 2),
            "p50": round(_pct(xs, 0.5), 2), "p95": round(_pct(xs, 0.95), 2), "max": round(max(xs), 2),
            "errors": errs[m]}
        for m, xs in sorted(by_mod.items())
    }
    wall = {m: mods[m]["total"] for m in mods if m.startswith("phase")}
    doc_cpu = sum(mods[m]["total"] for m in ("rules", "std_comparator", "doc_auditor", "vision", "verifier") if m in mods)
    p3 = wall.get("phase3_audit", 0.0)
    return {"run_id": run_id, "modules": mods, "wall_by_phase": wall, "wall_total": round(sum(wall.values()), 2),
            "audit_cpu_s": round(doc_cpu, 2), "parallelism": round(doc_cpu / p3, 2) if p3 else None}


def summarize_usage(run_id: str | None = None, path: Path | None = None) -> dict:
    cfg = load_config()
    recs = _read_jsonl(path or cfg.path(cfg.paths.usage_file))
    run_id = run_id or last_run_id(recs)
    recs = [r for r in recs if r.get("run_id") == run_id] if run_id else recs
    by: dict[tuple, dict] = {}
    for r in recs:
        d = by.setdefault((r["pool"], r["model"]), {"calls": 0, "cached": 0, "tokens_in": 0, "tokens_out": 0, "lat": []})
        d["calls"] += 1
        d["cached"] += bool(r.get("cached"))
        if not r.get("cached"):  # el caché no cuesta (ni tokens ni latencia reales)
            d["tokens_in"] += r.get("tokens_in", 0)
            d["tokens_out"] += r.get("tokens_out", 0)
            d["lat"].append(r.get("latency_ms", 0) / 1000)
    rows, total_cost, priced = [], 0.0, True
    for (pool, model), d in sorted(by.items()):
        price = cfg.pricing.get(model)
        cost = (d["tokens_in"] * price.input + d["tokens_out"] * price.output) / 1e6 if price else None
        if cost is None:
            priced = False
        else:
            total_cost += cost
        rows.append({"pool": pool, "model": model, "calls": d["calls"], "cached": d["cached"],
                     "tokens_in": d["tokens_in"], "tokens_out": d["tokens_out"],
                     "lat_p50_s": round(_pct(d["lat"], 0.5), 2), "lat_p95_s": round(_pct(d["lat"], 0.95), 2),
                     "cost_usd": None if cost is None else round(cost, 4)})
    n = sum(r["calls"] for r in rows)
    return {"run_id": run_id, "rows": rows, "calls": n, "cached_calls": sum(r["cached"] for r in rows),
            "tokens_in": sum(r["tokens_in"] for r in rows), "tokens_out": sum(r["tokens_out"] for r in rows),
            "cost_usd": round(total_cost, 4) if priced and rows else None,
            "cache_hit_rate": round(sum(r["cached"] for r in rows) / n, 3) if n else None}


def render(t: dict, u: dict) -> str:
    L = [f"== Tiempos · run {t['run_id']} =="]
    L.append(f"{'módulo':<18}{'n':>5}{'total s':>10}{'media':>8}{'p50':>8}{'p95':>8}{'máx':>8}{'err':>5}")
    for m, d in t["modules"].items():
        L.append(f"{m:<18}{d['n']:>5}{d['total']:>10.1f}{d['mean']:>8.2f}{d['p50']:>8.2f}{d['p95']:>8.2f}{d['max']:>8.2f}{d['errors']:>5}")
    L.append(f"pared total (fases) {t['wall_total']:.1f}s · CPU de auditoría {t['audit_cpu_s']:.1f}s · "
             f"paralelismo efectivo {t['parallelism']}")
    L.append(f"\n== LLM · run {u['run_id']} ==")
    L.append(f"{'pool':<14}{'modelo':<22}{'llam.':>6}{'caché':>6}{'tok in':>10}{'tok out':>9}{'p50 s':>7}{'p95 s':>7}{'USD':>9}")
    for r in u["rows"]:
        cost = "—" if r["cost_usd"] is None else f"{r['cost_usd']:.3f}"
        L.append(f"{r['pool']:<14}{r['model']:<22}{r['calls']:>6}{r['cached']:>6}{r['tokens_in']:>10}{r['tokens_out']:>9}"
                 f"{r['lat_p50_s']:>7.1f}{r['lat_p95_s']:>7.1f}{cost:>9}")
    L.append(f"total {u['calls']} llamadas · caché {u['cache_hit_rate']} · USD {u['cost_usd'] if u['cost_usd'] is not None else '— (sin pricing en config.yaml)'}")
    return "\n".join(L)


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", default=None)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    t, u = summarize_timings(a.run), summarize_usage(a.run)
    print(json.dumps({"timings": t, "usage": u}, ensure_ascii=False, indent=1) if a.json else render(t, u))


if __name__ == "__main__":
    main()
