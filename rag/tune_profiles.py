"""Ajusta los pesos de los perfiles de búsqueda (rag.retriever.PROFILES) contra la clave de desarrollo.

    python -m rag.tune_profiles                # índice local, sin núcleo, sin rerank (segundos, sin coste)

Validación por documentos para no sobreajustar: los documentos de la clave se reparten en dos mitades
(alternas por código). Se elige la combinación con mejor puntuación en la mitad de AJUSTE y se informa su
resultado en la mitad de PRUEBA, que no ha visto.

Perfil «elemento»: consulta = motivo del defecto, filtro doc_code → ¿sale el elemento?  métrica: recall@5
                    (y recall@25 = el elemento entra en el conjunto que relee el reranker).
Perfil «norma»:    consulta = texto del elemento, role=normativa → ¿1.ª cláusula correcta? métrica: @1
                    (y @25 en el conjunto del reranker).
"""
from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path

from shared.config import load_config
from shared.puntuar import claves

from .embedder import embed_query
from .evaluate import _matches, load_key
from .glossary import expand_en
from .indexer import load_chunks
from .retriever import NORM_TASK, Profile, _local_index

NUCLEO = {"SRS-SEC-NIMBUS-GCS", "ISMS-POL-NIMBUS", "PR-SEC-012", "SUP-SEC-ACME", "LOG-INC-2026"}
W_VEC = [0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0]
RRF_KS = [10, 30, 60]


def load_cases(chunks, key, sin_nucleo: bool) -> list[dict]:
    by_doc: dict = {}
    for c in chunks:
        by_doc.setdefault(c.doc_code, []).append(c)
    out = []
    for d in key:
        if sin_nucleo and (d["familia"] == "00_nucleo" or d["doc"] in NUCLEO):
            continue
        esp, gen = claves(d["ubicacion"])
        t = next((c for c in by_doc.get(d["doc"], []) if _matches(c, esp, gen)), None)
        if t is not None:
            out.append({**d, "esp": esp, "gen": gen, "target": t})
    return out


def split_docs(cases: list[dict]) -> tuple[set[str], set[str]]:
    docs = sorted({c["doc"] for c in cases})
    return set(docs[0::2]), set(docs[1::2])


def _clause(chunk) -> str:
    return chunk.section_ref or (chunk.cited_clauses[0] if chunk.cited_clauses else chunk.ubicacion)


def prepare(cases: list[dict], idx) -> None:
    """Rankings de cada rama una sola vez por caso (la fusión se recalcula barata para cada peso)."""
    for c in cases:
        qv = embed_query(c["motivo"])
        c["elem_lex"], c["elem_vec"] = idx.branches(c["motivo"], qv, {"doc_code": c["doc"]}, 50)
        if c["clausula"] not in ("—", ""):
            q = c["target"].raw_text[:1500]
            qv = embed_query(q, NORM_TASK)
            c["norm_lex"], c["norm_vec"] = idx.branches(q, qv, {"role": "normativa"}, 50)
            c["norm_lex_br"], _ = idx.branches(q, None, {"role": "normativa"}, 50, expand_en(q))


def fuse(lex: list[int], vec: list[int], p: Profile) -> list[int]:
    s: dict[int, float] = {}
    for w, r in ((p.w_bm25, lex), (p.w_vec, vec)):
        if w > 0:
            for rank, i in enumerate(r):
                s[i] = s.get(i, 0) + w / (p.rrf_k + rank + 1)
    return [i for i, _ in sorted(s.items(), key=lambda x: -x[1])]


def _pool(lex: list[int], vec: list[int], order: list[int], p: Profile, n: int = 25) -> set[int]:
    """Lo que relee el reranker: unión de los n primeros de cada rama, o los n primeros de la fusión."""
    if p.union:
        return set(lex[:n] if p.w_bm25 else []) | set(vec[:n] if p.w_vec else [])
    return set(order[:n])


def score(cases: list[dict], idx, p: Profile, kind: str) -> dict:
    hit1 = hitk = hitpool = n = 0
    for c in cases:
        if kind == "elemento":
            order = fuse(c["elem_lex"], c["elem_vec"], p)
            ok = [_matches(idx.chunks[i], c["esp"], c["gen"]) for i in order]
            pool = _pool(c["elem_lex"], c["elem_vec"], order, p)
            okpool = any(_matches(idx.chunks[i], c["esp"], c["gen"]) for i in pool)
            k = 5
        else:
            if "norm_lex" not in c:
                continue
            lex = c["norm_lex_br"] if p.bridge else c["norm_lex"]
            order = fuse(lex, c["norm_vec"], p)
            ok = [_clause(idx.chunks[i]) == c["clausula"] for i in order]
            pool = _pool(lex, c["norm_vec"], order, p)
            okpool = any(_clause(idx.chunks[i]) == c["clausula"] for i in pool)
            k = 3
        n += 1
        hit1 += bool(ok[:1] and ok[0])
        hitk += any(ok[:k])
        hitpool += okpool
    return {"n": n, "@1": hit1, f"@{'5' if kind == 'elemento' else '3'}": hitk, "pool25": hitpool}


def grid(kind: str):
    for wv, k in itertools.product(W_VEC, RRF_KS):
        for br in ([False, True] if kind == "norma" else [False]):
            yield Profile(w_bm25=round(1 - wv, 2), w_vec=wv, rrf_k=k, union=True, bridge=br)


def main() -> None:
    ap = argparse.ArgumentParser(description="Ajusta pesos BM25/vector por perfil (local, sin rerank)")
    ap.add_argument("--chunks", default="out/chunks_full.json")
    ap.add_argument("--key", default="data/kit/clave_desarrollo.csv")
    ap.add_argument("--con-nucleo", action="store_true")
    ap.add_argument("--out", default="out/tune_profiles.json")
    a = ap.parse_args()
    cfg = load_config()
    idx = _local_index()
    cases = load_cases(load_chunks([cfg.path(a.chunks)]), load_key(cfg.path(a.key)), not a.con_nucleo)
    tune_docs, test_docs = split_docs(cases)
    prepare(cases, idx)
    tune = [c for c in cases if c["doc"] in tune_docs]
    test = [c for c in cases if c["doc"] in test_docs]
    print(f"{len(cases)} casos ({'con' if a.con_nucleo else 'sin'} núcleo) · ajuste {len(tune)} "
          f"({len(tune_docs)} docs) · prueba {len(test)} ({len(test_docs)} docs)")
    report = {}
    for kind, metric in (("elemento", "@5"), ("norma", "@1")):
        base = Profile()  # hibrido 1:1, k=60, sin puente
        ranked = sorted(grid(kind), key=lambda p: (score(tune, idx, p, kind)[metric],
                                                   score(tune, idx, p, kind)["pool25"]), reverse=True)
        best = ranked[0]
        report[kind] = {"best": best.model_dump(), "base": base.model_dump(),
                        "tune": {"base": score(tune, idx, base, kind), "best": score(tune, idx, best, kind)},
                        "test": {"base": score(test, idx, base, kind), "best": score(test, idx, best, kind)},
                        "all": {"base": score(cases, idx, base, kind), "best": score(cases, idx, best, kind)}}
        print(f"\n[{kind}] mejor en ajuste: w_bm25={best.w_bm25} w_vec={best.w_vec} k={best.rrf_k} "
              f"puente={best.bridge}")
        for part in ("tune", "test", "all"):
            b, n = report[kind][part]["base"], report[kind][part]["best"]
            print(f"  {part:5} base {b}  →  ajustado {n}")
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    Path(a.out).write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"\n→ {a.out}")


if __name__ == "__main__":
    main()
