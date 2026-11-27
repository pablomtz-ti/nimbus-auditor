"""Evalúa extracción + chunker + buscador contra la clave de desarrollo (data/kit/clave_desarrollo.csv).

    python -m rag.evaluate --chunks out/chunks_real.json             # ubicaciones (2 s, sin modelos)
    python -m rag.evaluate --chunks out/chunks_real.json --clauses   # + cláusula vía search_norm (~2 min)
    python -m rag.evaluate --chunks out/chunks_full.json --models text-embedding-3-large embed-v-4-0
                                                                     # compara índices (sin y con rerank)

Mide, por defecto de la clave:
 1. doc       : el doc_code de la clave existe entre los chunks (si no, 0 aciertos en ese documento).
 2. ubicación : algún chunk del documento conserva la ubicación que puntúa, con la misma lógica que
                `puntuar.claves()` (clave específica común; si no hay, todas las genéricas contenidas).
 3. cláusula  : buscando en Part-IS con el TEXTO del elemento defectuoso (lo que tendrá el agente, no el
                motivo de la clave), la cláusula correcta sale 1.ª / entre las 3 primeras. Se compara con
                el baseline de poner siempre la cláusula más frecuente.
Desglosado por canal (prosa/tabla/cruzado/figura). Los fallos van a out/rag_eval_fallos.json.
"""
from __future__ import annotations

import argparse
import csv
import json
import logging
import time
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from shared.config import load_config
from shared.puntuar import claves

from .chunker import RAGChunk
from .indexer import load_chunks

KS = (1, 3)


def _matches(chunk: RAGChunk, esp: set[str], gen: set[str]) -> bool:
    if esp:
        return bool(esp & set(chunk.specific_keys))
    return bool(gen) and gen <= set(chunk.generic_keys)


def load_key(path: Path) -> list[dict]:
    with path.open(encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def evaluate(chunks: list[RAGChunk], key: list[dict], clauses: bool = False, workers: int = 4) -> dict:
    by_doc: dict[str, list[RAGChunk]] = defaultdict(list)
    for c in chunks:
        by_doc[c.doc_code].append(c)

    rows = []
    for d in key:
        esp, gen = claves(d["ubicacion"])
        doc_chunks = by_doc.get(d["doc"], [])
        rows.append({
            "id": d["id"], "doc": d["doc"], "canal": d["canal"], "ubicacion": d["ubicacion"],
            "motivo": d["motivo"], "clausula": d["clausula"], "esp": sorted(esp), "gen": sorted(gen),
            "doc_ok": bool(doc_chunks),
            "loc_ok": any(_matches(c, esp, gen) for c in doc_chunks),
        })

    if clauses:
        from .retriever import search_norm

        def run(r: dict) -> None:
            if not r["loc_ok"] or r["clausula"] in ("—", ""):
                return
            esp, gen = set(r["esp"]), set(r["gen"])
            chunk = next(c for c in by_doc[r["doc"]] if _matches(c, esp, gen))
            found: list[str] = []
            for nc in search_norm(chunk.raw_text[:1500], top_k=6):
                if nc.clause_id not in found:
                    found.append(nc.clause_id)
            r["pred"] = found[:3]
            r["rank_clause"] = found.index(r["clausula"]) + 1 if r["clausula"] in found[:3] else None

        with ThreadPoolExecutor(max_workers=workers) as pool:
            list(pool.map(run, rows))

    top_clause = max({d["clausula"] for d in key}, key=lambda c: sum(d["clausula"] == c for d in key))

    def summary(sel: list[dict]) -> dict:
        n = len(sel)
        out = {"n": n, "doc_ok": sum(r["doc_ok"] for r in sel), "loc_ok": sum(r["loc_ok"] for r in sel)}
        if clauses:
            out["evaluadas"] = sum(1 for r in sel if "pred" in r)
            for k in KS:
                out[f"clausula@{k}"] = sum(1 for r in sel if (r.get("rank_clause") or 99) <= k)
            out["baseline"] = sum(1 for r in sel if "pred" in r and r["clausula"] == top_clause)
        return out

    top_clause = max({d["clausula"] for d in key}, key=lambda c: sum(d["clausula"] == c for d in key))
    canales = sorted({r["canal"] for r in rows})
    docs = sorted({r["doc"] for r in rows})
    return {
        "total": summary(rows),
        "por_canal": {c: summary([r for r in rows if r["canal"] == c]) for c in canales},
        "por_doc": {d: summary([r for r in rows if r["doc"] == d]) for d in docs},
        "rows": rows,
    }


def _pct(a: int, n: int) -> str:
    return f"{a:>3}/{n:<3} {100 * a / n:5.1f}%" if n else "  -"


def print_report(rep: dict, clauses: bool) -> None:
    cols = ["doc_ok", "loc_ok"]
    print(f"{'':28}" + "".join(f"{c:>17}" for c in cols))
    groups = [("TOTAL", rep["total"])] + [(f"canal:{c}", s) for c, s in rep["por_canal"].items()]
    for name, s in groups + [(d, s) for d, s in rep["por_doc"].items()]:
        print(f"{name[:28]:28}" + "".join(f"{_pct(s[c], s['n']):>17}" for c in cols))
    if clauses:
        cc = [f"clausula@{k}" for k in KS] + ["baseline"]
        print(f"\nCLÁUSULA (sobre defectos con ubicación y cláusula ≠ —; baseline = siempre la más frecuente)")
        print(f"{'':28}" + "".join(f"{c:>17}" for c in cc))
        for name, s in groups:
            print(f"{name[:28]:28}" + "".join(f"{_pct(s[c], s['evaluadas']):>17}" for c in cc))


# =============================================================================== comparación de modelos
ELEM_KS = (1, 5, 10)


PROFILE_SETS = {  # nombre → (perfil de la búsqueda de elemento, perfil de la búsqueda de cláusula)
    "actual": ("hibrido", "hibrido"),
    "perfiles": ("elemento", "norma"),
}


def compare_models(chunks: list[RAGChunk], key: list[dict], models: list[str], *, backend: str = "local",
                   rerank_modes: tuple[bool, ...] = (False, True), workers: int = 4,
                   profile_sets: tuple[str, ...] = ("perfiles",), sin_nucleo: bool = False) -> dict:
    """Mismas consultas contra el índice de cada modelo (sin y con rerank).

    clausula@k : texto del elemento defectuoso → search_norm → ¿cláusula de la clave entre las k primeras?
    elemento@k : `motivo` de la clave, filtrado por su documento → ¿sale el chunk con la ubicación que puntúa?
                 (mide si el buscador encuentra el elemento a partir de la descripción del defecto)
    """
    from .retriever import search, search_norm

    by_doc: dict[str, list[RAGChunk]] = defaultdict(list)
    for c in chunks:
        by_doc[c.doc_code].append(c)
    from .tune_profiles import NUCLEO

    cases = []
    for d in key:
        if sin_nucleo and (d["familia"] == "00_nucleo" or d["doc"] in NUCLEO):
            continue
        esp, gen = claves(d["ubicacion"])
        target = next((c for c in by_doc.get(d["doc"], []) if _matches(c, esp, gen)), None)
        if target is not None:
            cases.append({**d, "esp": esp, "gen": gen, "target": target})

    def run_case(case: dict, model: str, rr: bool, pe: str, pn: str) -> dict:
        out = {"canal": case["canal"]}
        if case["clausula"] not in ("—", ""):
            found: list[str] = []
            for nc in search_norm(case["target"].raw_text[:1500], top_k=6, model=model, rerank=rr, backend=backend,
                                  profile=pn):
                if nc.clause_id not in found:
                    found.append(nc.clause_id)
            out["clause_rank"] = found.index(case["clausula"]) + 1 if case["clausula"] in found else None
        hits = search(case["motivo"], top_k=max(ELEM_KS), doc_code=case["doc"], model=model, rerank=rr,
                      backend=backend, profile=pe)
        out["elem_rank"] = next((i + 1 for i, h in enumerate(hits) if _matches(h.chunk, case["esp"], case["gen"])),
                                None)
        return out

    def summarize(res: list[dict]) -> dict:
        cl = [r for r in res if "clause_rank" in r]
        s = {"n_elem": len(res), "n_clause": len(cl)}
        for k in KS:
            s[f"clausula@{k}"] = sum(1 for r in cl if (r["clause_rank"] or 99) <= k)
        for k in ELEM_KS:
            s[f"elemento@{k}"] = sum(1 for r in res if (r["elem_rank"] or 99) <= k)
        s["elemento_mrr"] = round(sum(1 / r["elem_rank"] for r in res if r["elem_rank"]) / max(1, len(res)), 4)
        return s

    report: dict = {"cases": len(cases), "key_rows": len(key), "backend": backend, "sin_nucleo": sin_nucleo,
                    "results": {}}
    for model, ps, rr in [(m, ps, rr) for m in models for ps in profile_sets for rr in rerank_modes]:
        pe, pn = PROFILE_SETS[ps]
        t0 = time.time()
        with ThreadPoolExecutor(max_workers=workers) as pool:
            res = list(pool.map(lambda c: run_case(c, model, rr, pe, pn), cases))
        short = model.replace("text-embedding-", "")
        name = f"{short} {ps}{' +rr' if rr else ''}"
        report["results"][name] = {
            "total": summarize(res),
            "por_canal": {ch: summarize([r for r in res if r["canal"] == ch]) for ch in sorted({r["canal"] for r in res})},
            "seconds": round(time.time() - t0, 1),
        }
        print(f"  {name}: {report['results'][name]['seconds']}s", flush=True)
    return report


def print_comparison(rep: dict) -> None:
    names = list(rep["results"])
    metrics = [f"clausula@{k}" for k in KS] + [f"elemento@{k}" for k in ELEM_KS] + ["elemento_mrr"]
    print(f"\n{rep['cases']} defectos con el elemento indexado ({'sin' if rep.get('sin_nucleo') else 'con'} núcleo) "
          f"· backend {rep['backend']}")
    w = max(18, *(len(n) + 2 for n in names))
    for group in ["total", *sorted({c for r in rep["results"].values() for c in r["por_canal"]})]:
        print(f"\n{group.upper():14}" + "".join(f"{n:>{w}}" for n in names))
        for m in metrics:
            cells = []
            for n in names:
                s = rep["results"][n]["total"] if group == "total" else rep["results"][n]["por_canal"].get(group, {})
                if not s:
                    cells.append("-")
                elif m == "elemento_mrr":
                    cells.append(f"{s[m]:.3f}")
                else:
                    cells.append(_pct(s[m], s["n_clause" if m.startswith("clausula") else "n_elem"]))
            print(f"  {m:12}" + "".join(f"{c:>{w}}" for c in cells))


def main() -> None:
    ap = argparse.ArgumentParser(description="Evalúa chunks + buscador contra la clave de desarrollo")
    ap.add_argument("--chunks", nargs="+", required=True)
    ap.add_argument("--key", default="data/kit/clave_desarrollo.csv")
    ap.add_argument("--clauses", action="store_true", help="Mide si search_norm da la cláusula (llama a modelos)")
    ap.add_argument("--models", nargs="+", help="Compara estos modelos de embeddings (un índice cada uno; "
                    "ver python -m rag.indexer --full --models ...)")
    ap.add_argument("--backend", default="local", choices=["local", "azure"], help="Índice a comparar")
    ap.add_argument("--no-rerank-variant", action="store_true", help="Solo con rerank (la mitad de llamadas)")
    ap.add_argument("--profiles", nargs="+", default=["perfiles"], choices=sorted(PROFILE_SETS),
                    help="actual = híbrido 1:1 de antes · perfiles = elemento/norma ajustados")
    ap.add_argument("--sin-nucleo", action="store_true", help="Excluye los 5 documentos del núcleo (métrica oficial)")
    ap.add_argument("--out", default="out/rag_eval_fallos.json")
    a = ap.parse_args()
    logging.basicConfig(level=logging.WARNING)
    logging.getLogger("httpx").setLevel(logging.WARNING)
    if a.models:
        rep = compare_models(load_chunks(a.chunks), load_key(load_config().path(a.key)), a.models,
                             backend=a.backend, rerank_modes=(True,) if a.no_rerank_variant else (False, True),
                             profile_sets=tuple(a.profiles), sin_nucleo=a.sin_nucleo)
        print_comparison(rep)
        out = Path("out/rag_compare.json")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(rep, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"\n→ {out}")
        return
    rep = evaluate(load_chunks(a.chunks), load_key(load_config().path(a.key)), clauses=a.clauses)
    print_report(rep, a.clauses)
    fails = [r for r in rep["rows"] if not r["loc_ok"] or ("pred" in r and r.get("rank_clause") != 1)]
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    Path(a.out).write_text(json.dumps(fails, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"\n{len(fails)} casos con fallo → {a.out}")


if __name__ == "__main__":
    main()
