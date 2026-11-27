"""Métricas del RAG normativo: ¿recupera search_norm la cláusula Part-IS correcta de cada requisito?

    python tools/synth_test/eval_rag.py --reqs out/synth/requisitos_test.csv [--json out.json]

Consulta = enunciado del requisito SIN la coletilla «Tipo · IS.I.OR.2xx · Verif.» (si no, la cláusula va en la
pregunta). Métricas: hit@1, hit@3, hit@5 y MRR sobre clause_id; también por veredicto (cumple / no cumple).
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))


def run(reqs: list[dict], top_k: int = 5, rerank: bool = True) -> dict:
    from rag.retriever import search_norm

    rows, t0 = [], time.perf_counter()
    for r in reqs:
        hits = search_norm(r["texto"], top_k=top_k, rerank=rerank)
        ids = []
        for h in hits:
            if h.clause_id not in ids:
                ids.append(h.clause_id)
        rank = ids.index(r["clausula_correcta"]) + 1 if r["clausula_correcta"] in ids else None
        rows.append({**{k: r[k] for k in ("req_id", "seccion", "clausula_correcta", "clausula_declarada", "veredicto")},
                     "recuperadas": ids, "rank": rank})
    n = len(rows)

    def agg(sub):
        k = len(sub) or 1
        return {"n": len(sub),
                **{f"hit@{j}": round(sum(1 for x in sub if x["rank"] and x["rank"] <= j) / k, 3) for j in (1, 3, 5)},
                "mrr": round(sum(1 / x["rank"] for x in sub if x["rank"]) / k, 3)}

    return {"total": agg(rows), "cumple": agg([x for x in rows if x["veredicto"] == "cumple"]),
            "no_cumple": agg([x for x in rows if x["veredicto"] != "cumple"]),
            "declarada_correcta": round(sum(x["clausula_declarada"] == x["clausula_correcta"] for x in rows) / n, 3),
            "segundos": round(time.perf_counter() - t0, 1), "detalle": rows}


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--reqs", type=Path, default=Path("out/synth/requisitos_test.csv"))
    ap.add_argument("--json", type=Path)
    ap.add_argument("--no-rerank", action="store_true")
    a = ap.parse_args()
    reqs = list(csv.DictReader(open(a.reqs, encoding="utf-8-sig")))
    res = run(reqs, rerank=not a.no_rerank)
    for k in ("total", "cumple", "no_cumple"):
        print(f"{k:10} {res[k]}")
    print(f"cláusula declarada por el propio documento correcta: {res['declarada_correcta']:.0%} · {res['segundos']} s")
    for x in res["detalle"]:
        if x["rank"] != 1:
            print(f"  {x['req_id']} {x['seccion']:6} esperada {x['clausula_correcta']} → rank {x['rank']} · top: {x['recuperadas'][:3]}")
    if a.json:
        a.json.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
