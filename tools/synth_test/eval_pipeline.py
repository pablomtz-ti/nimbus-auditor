"""Métricas del resultado final (agentes + verificador + validador) frente a clave_test.csv.

    python tools/synth_test/eval_pipeline.py --run out/synth/run [--json out.json]

Usa el emparejamiento oficial (eval/matching.py = puntuar.py). Además:
  · criba: candidatos → verificador (confirmado/refutado) → τ → defecto, por fuente
  · veredicto requisito a requisito (requisitos_test.csv): «no cumple» ⇔ algún defecto cuya ubicación contiene el ID
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from eval import matching  # noqa: E402
from shared.puntuar import claves  # noqa: E402
from shared.schemas import AuditTrace, Status  # noqa: E402


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", type=Path, default=Path("out/synth/run"))
    ap.add_argument("--clave", type=Path, default=Path("out/synth/clave_test.csv"))
    ap.add_argument("--reqs", type=Path, default=Path("out/synth/requisitos_test.csv"))
    ap.add_argument("--json", type=Path)
    a = ap.parse_args(argv)

    gold = matching.read_csv(a.clave)
    docs = {g["doc"] for g in gold}
    resp = [r for r in matching.read_csv(a.run / "respuestas.csv") if r["documento"] in docs]
    res = matching.evaluate(gold, resp)
    tp = len(res.matches)
    P, R = tp / max(1, len(resp)), tp / max(1, len(gold))
    F1 = 2 * P * R / max(1e-9, P + R)
    cl_ok = sum(m.clausula_ok for m in res.matches)
    out = {"global": {"presentados": len(resp), "clave": len(gold), "aciertos": tp, "precision": round(P, 3),
                      "recall": round(R, 3), "f1": round(F1, 3), "clausula_ok": f"{cl_ok}/{tp}"}}

    # por documento y canal
    per = {}
    for d in sorted(docs):
        g = [x for x in gold if x["doc"] == d]
        r = [x for x in resp if x["documento"] == d]
        e = matching.evaluate(g, r)
        t = len(e.matches)
        p_, r_ = t / max(1, len(r)), t / max(1, len(g))
        per[d] = {"clave": len(g), "presentados": len(r), "aciertos": t, "precision": round(p_, 3),
                  "recall": round(r_, 3), "f1": round(2 * p_ * r_ / max(1e-9, p_ + r_), 3)}
    out["por_documento"] = per
    fn_ids = {g["id"] for g in res.fn}
    out["recall_por_canal"] = {c: f"{sum(1 for g in gold if g['canal'] == c and g['id'] not in fn_ids)}/"
                                  f"{sum(1 for g in gold if g['canal'] == c)}" for c in sorted({g["canal"] for g in gold})}
    out["fn"] = [f"{g['doc']} · {g['ubicacion']} · {g['tipo']} — {g['motivo']}" for g in res.fn]
    out["fp"] = [f"{resp[i]['documento']} · {resp[i]['ubicacion']} · {resp[i]['tipo']} {resp[i]['clausula']} — "
                 f"{resp[i]['justificacion'][:110]}" for i in res.fp_idx]

    # criba (audit_traces.json)
    trace = AuditTrace.model_validate_json((a.run / "audit_traces.json").read_text(encoding="utf-8"))
    fs = [f for f in trace.findings if f.documento in docs]
    criba = defaultdict(Counter)
    for f in fs:
        src = "regla" if f.source == "rule" else f.source
        criba[src]["candidatos"] += 1
        criba[src][f"verif_{f.verifier_verdict}"] += 1
        criba[src][f.status.value] += 1
    out["criba"] = {k: dict(v) for k, v in criba.items()}
    gold_rows = [{**{"documento": g["doc"]}, **g} for g in gold]
    for f in fs:  # ¿cuántos descartados estaban en la clave? (recall que la criba tiró)
        pass
    descart = [f for f in fs if f.status != Status.DEFECTO]
    rec = matching.match(res.fn, [f.csv_row() for f in descart])
    out["recuperables_en_criba"] = [f"{descart[m.resp_idx].documento} · {descart[m.resp_idx].ubicacion} · "
                                    f"{descart[m.resp_idx].status.value} (conf {descart[m.resp_idx].confidence:.2f}, "
                                    f"verif {descart[m.resp_idx].verifier_verdict})" for m in rec]
    _ = gold_rows

    # veredicto por requisito
    reqs = list(csv.DictReader(open(a.reqs, encoding="utf-8-sig")))
    flagged = Counter()
    for r in resp:
        for k in claves(r["ubicacion"])[0]:
            flagged[(r["documento"], k)] += 1
    cm = Counter()
    wrong = []
    for q in reqs:
        pred = "no cumple" if flagged[(q["doc"], q["req_id"])] else "cumple"
        cm[(q["veredicto"], pred)] += 1
        if pred != q["veredicto"]:
            wrong.append(f"{q['req_id']}: esperado {q['veredicto']}, pipeline {pred} — {q['motivo'] or q['texto'][:70]}")
    tpq, fpq, fnq = cm[("no cumple", "no cumple")], cm[("cumple", "no cumple")], cm[("no cumple", "cumple")]
    out["veredicto_requisitos"] = {
        "n": len(reqs), "exactitud": round((tpq + cm[("cumple", "cumple")]) / len(reqs), 3),
        "precision_no_cumple": round(tpq / max(1, tpq + fpq), 3), "recall_no_cumple": round(tpq / max(1, tpq + fnq), 3),
        "matriz": {f"{k[0]} → {k[1]}": v for k, v in sorted(cm.items())}, "errores": wrong}

    g = out["global"]
    print(f"GLOBAL  P {g['precision']:.3f} · R {g['recall']:.3f} · F1 {g['f1']:.3f} · {g['aciertos']}/{g['presentados']} "
          f"presentados · {g['aciertos']}/{g['clave']} en la clave · cláusula ok {g['clausula_ok']}")
    print("\ndocumento        clave pres. acier.  P      R      F1")
    for d, v in per.items():
        print(f"{d:16} {v['clave']:5} {v['presentados']:5} {v['aciertos']:6}  {v['precision']:.3f}  {v['recall']:.3f}  {v['f1']:.3f}")
    print(f"\nrecall por canal: {out['recall_por_canal']}")
    print(f"criba: {json.dumps(out['criba'], ensure_ascii=False)}")
    v = out["veredicto_requisitos"]
    print(f"\nveredicto por requisito (SRS): exactitud {v['exactitud']:.0%} · P(no cumple) {v['precision_no_cumple']:.2f} · "
          f"R(no cumple) {v['recall_no_cumple']:.2f} · {v['matriz']}")
    for w in v["errores"]:
        print(f"  {w}")
    print("\nFN (defectos no encontrados):")
    for x in out["fn"]:
        print(f"  {x}")
    print("\nFP (hallazgos que no están en la clave):")
    for x in out["fp"]:
        print(f"  {x}")
    if out["recuperables_en_criba"]:
        print("\nFN que el pipeline SÍ generó pero la criba descartó:")
        for x in out["recuperables_en_criba"]:
            print(f"  {x}")
    if a.json:
        a.json.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
