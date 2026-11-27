"""Análisis de errores: qué regla/prompt resta precisión y dónde falta recall.

    python eval/error_analysis.py out/audit_traces.json [--clave data/kit/clave_desarrollo.csv] [--con-nucleo]
                                  [--json eval/error_report.json] [--top 15]

Usa el MISMO emparejamiento que el puntuador (eval/matching.py) sobre los hallazgos con status=defecto, en el
orden en que se escriben al CSV, y agrupa:
  · FP por fuente (source_rule, o source/canal si no hay regla) → precisión de cada regla/prompt
  · FN por canal / familia / dificultad / tipo → dónde falta recall (con los defectos concretos)
  · aciertos con cláusula equivocada (matriz esperada → presentada)
  · candidatos NO defecto (revisar / descartado) que sí estaban en la clave → recall recuperable y por qué se perdió
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from eval import matching
from shared.schemas import AuditTrace, Finding, Status


def source_key(f: Finding) -> str:
    return f.source_rule or f"{f.source}/{f.canal.value}"


def _row(f: Finding) -> dict:
    return {**f.csv_row(), "_f": f}


def analyze(trace: AuditTrace, gold: list[dict], *, sin_nucleo: bool = True, top: int = 15) -> dict:
    from verify.validator import sort_for_writing  # mismo orden que respuestas.csv

    defects = sort_for_writing([f for f in trace.findings if f.status == Status.DEFECTO])
    res = matching.evaluate(gold, [_row(f) for f in defects], sin_nucleo=sin_nucleo)

    # ---- FP por fuente
    fp_idx = set(res.fp_idx)
    by_src: dict[str, dict] = defaultdict(lambda: {"n": 0, "fp": 0})
    for i, r in enumerate(res.resp):
        d = by_src[source_key(r["_f"])]
        d["n"] += 1
        d["fp"] += i in fp_idx
    fuentes = sorted(
        ({"fuente": k, "presentados": v["n"], "fp": v["fp"], "aciertos": v["n"] - v["fp"],
          "precision": round((v["n"] - v["fp"]) / v["n"], 3)} for k, v in by_src.items()),
        key=lambda x: (-x["fp"], x["precision"]))
    fp_top = [{"doc": r["documento"], "ubicacion": r["ubicacion"], "fuente": source_key(r["_f"]),
               "conf": r["_f"].confidence, "tipo": r["tipo"], "clausula": r["clausula"],
               "justificacion": r["justificacion"][:140]}
              for r in sorted((res.resp[i] for i in fp_idx), key=lambda r: -r["_f"].confidence)[:top]]

    # ---- FN por dimensión
    fn = res.fn
    dims = {}
    for campo in ("canal", "familia", "dificultad", "tipo"):
        tot = Counter(g[campo] for g in res.gold)
        miss = Counter(g[campo] for g in fn)
        dims[campo] = [{"valor": k, "total": tot[k], "perdidos": miss[k], "recall": round(1 - miss[k] / tot[k], 3)}
                       for k in sorted(tot, key=lambda k: -miss[k])]
    fn_list = [{k: g[k] for k in ("id", "doc", "ubicacion", "canal", "tipo", "clausula", "dificultad", "motivo")}
               for g in fn]

    # ---- cláusula equivocada entre los aciertos
    wrong = Counter((m.gold["clausula"], res.resp[m.resp_idx]["clausula"]) for m in res.matches if not m.clausula_ok)
    clausulas = [{"esperada": a, "presentada": b, "n": n} for (a, b), n in wrong.most_common()]

    # ---- candidatos no-defecto que sí estaban en la clave
    cand = [f for f in trace.findings if f.status != Status.DEFECTO]
    cand_rows = [_row(f) for f in cand]
    rec = matching.match(fn, cand_rows)
    recuperables = []
    for m in rec:
        f = cand_rows[m.resp_idx]["_f"]
        recuperables.append({
            "gold": m.gold["id"], "doc": f.documento, "ubicacion": f.ubicacion, "status": f.status.value,
            "fuente": source_key(f), "conf": f.confidence, "verdict": f.verifier_verdict,
            "clausula_ok": m.clausula_ok, "motivo": "; ".join(f.notes) or ("conf < τ o sin confirmar" if f.status == Status.REVISAR else "")})
    perdidos_por = Counter(
        ("descartado: " + (r["motivo"].split(":")[0] or "sin motivo")) if r["status"] == "descartado"
        else ("revisar: " + ("verificador no confirmó" if r["verdict"] != "confirmado" else "confianza < τ"))
        for r in recuperables)

    return {
        "run_id": trace.run_id,
        "sin_nucleo": sin_nucleo,
        "resumen": res.summary(),
        "fp_por_fuente": fuentes,
        "fp_mas_confiados": fp_top,
        "fn_por": dims,
        "fn": fn_list,
        "clausula_equivocada": clausulas,
        "recuperables": recuperables,
        "recuperables_por_causa": dict(perdidos_por),
        "docs_con_error": [d.model_dump() for d in trace.docs if d.error],
    }


def render(rep: dict, top: int = 15) -> str:
    s = rep["resumen"]
    L = [f"== Análisis de errores · run {rep['run_id']} · {'sin núcleo' if rep['sin_nucleo'] else 'completo'} ==",
         f"P {s['precision']:.3f} · R {s['recall']:.3f} · F1 {s['f1']:.3f} · {s['aciertos']}/{s['presentados']} presentados · "
         f"{s['aciertos']}/{s['defectos_clave']} en la clave · cláusula ok {s['pct_clausulas']:.0%}",
         "\n-- FP por fuente (regla/prompt que más resta precisión) --",
         f"{'fuente':<34}{'pres.':>6}{'FP':>5}{'prec.':>7}"]
    L += [f"{x['fuente']:<34}{x['presentados']:>6}{x['fp']:>5}{x['precision']:>7.2f}" for x in rep["fp_por_fuente"]]
    L.append(f"\n-- FP más confiados (top {top}) --")
    L += [f"[{x['conf']:.2f}] {x['doc']} · {x['ubicacion']} · {x['fuente']} · {x['tipo']} {x['clausula']}\n      {x['justificacion']}"
          for x in rep["fp_mas_confiados"][:top]]
    for campo, rows in rep["fn_por"].items():
        L.append(f"\n-- Recall por {campo} (peor primero) --")
        L += [f"{r['valor']:<28}{r['total'] - r['perdidos']:>3}/{r['total']:<3} recall {r['recall']:.2f}" for r in rows]
    L.append(f"\n-- Defectos perdidos ({len(rep['fn'])}) --")
    L += [f"{x['id']} {x['doc']} · {x['ubicacion']} · {x['canal']}/{x['dificultad']} · {x['tipo']} {x['clausula']}\n      {x['motivo'][:140]}"
          for x in rep["fn"][:top * 3]]
    if len(rep["fn"]) > top * 3:
        L.append(f"   … y {len(rep['fn']) - top * 3} más (ver --json)")
    if rep["clausula_equivocada"]:
        L.append("\n-- Acierto con cláusula equivocada (esperada → presentada) --")
        L += [f"{x['esperada']} → {x['presentada']}  ×{x['n']}" for x in rep["clausula_equivocada"]]
    L.append(f"\n-- Recuperables: {len(rep['recuperables'])} defectos perdidos estaban entre los candidatos no-defecto --")
    L += [f"{k}: {n}" for k, n in rep["recuperables_por_causa"].items()]
    L += [f"{x['gold']} {x['doc']} · {x['ubicacion']} · {x['status']} conf {x['conf']:.2f} {x['verdict']} · {x['motivo'][:90]}"
          for x in rep["recuperables"][:top]]
    if rep["docs_con_error"]:
        L.append("\n-- Documentos con error de ejecución --")
        L += [f"{d['doc_code']}: {d['error']}" for d in rep["docs_con_error"]]
    return "\n".join(L)


def main(argv=None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("traces", type=Path)
    ap.add_argument("--clave", type=Path, default=ROOT / "data/kit/clave_desarrollo.csv")
    ap.add_argument("--con-nucleo", action="store_true", help="Evalúa también el núcleo (por defecto, como la nota final: sin él)")
    ap.add_argument("--json", type=Path, default=None)
    ap.add_argument("--top", type=int, default=15)
    a = ap.parse_args(argv)
    trace = AuditTrace.model_validate_json(a.traces.read_text(encoding="utf-8"))
    rep = analyze(trace, matching.read_csv(a.clave), sin_nucleo=not a.con_nucleo, top=a.top)
    print(render(rep, a.top))
    if a.json:
        a.json.parent.mkdir(parents=True, exist_ok=True)
        a.json.write_text(json.dumps(rep, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
