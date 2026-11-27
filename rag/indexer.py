"""Indexa los chunks (JSON de `RAGChunk`) en Azure AI Search + copia local de respaldo.

Uso:
    python -m rag.indexer --full                                # Part-IS + corpus extraído + contexto
    python -m rag.indexer --full --models text-embedding-3-large embed-v-4-0   # un índice por modelo
    python -m rag.indexer --easa --chunks out/chunks_real.json --roles normativa estandar
    python -m rag.indexer --chunks out/chunks.json            # todos los chunks, local + Azure
    python -m rag.indexer --chunks out/chunks.json --no-azure # solo local
    python -m rag.indexer --chunks out/chunks.json --recreate # borra y recrea el índice Azure

Los documentos auditados NO hace falta indexarlos: el agente los tiene enteros en memoria y los
cruces entre documentos se hacen por ID. Indexarlos el día final cuesta ~10 min del presupuesto.

Pasos:
 1. Lee los chunks (lista JSON de RAGChunk; admite varios ficheros).
 2. Embeddings (RAG_EMBED_MODEL, por defecto text-embedding-3-large; caché en disco: reindexar es casi gratis).
 3. Guarda el índice local (.cache/rag_index/<modelo>/: chunks.json + vectors.npy) → plan B sin red.
 4. Crea/actualiza el índice híbrido (BM25 + vector HNSW) en Azure AI Search y sube los documentos.

Variables (.env): AZURE_SEARCH_ENDPOINT, AZURE_SEARCH_API_KEY, AZURE_SEARCH_INDEX (opcional).
"""
from __future__ import annotations

import argparse
import json
import logging
import time
from pathlib import Path

import numpy as np

from shared.cache import sha256_text
from shared.config import env, load_config

from .chunker import RAGChunk
from .embedder import embed_model, embed_texts

log = logging.getLogger(__name__)

INDEX_PREFIX = "hack-ai03-ref"  # servicio compartido con otros equipos: nombre propio (ref = referencias)
UPLOAD_BATCH = 100  # con vectores de 3072 dim, 500 docs rozan el límite de 16 MB por petición


def index_name(model: str | None = None) -> str:
    """Un índice por modelo de embeddings (dimensiones distintas): hack-ai03-ref-text-embedding-3-large.

    AZURE_SEARCH_INDEX fija el nombre solo para el modelo por defecto (los demás usan el nombre derivado).
    """
    load_config()  # carga .env
    if env("AZURE_SEARCH_INDEX") and (model is None or model == embed_model()):
        return env("AZURE_SEARCH_INDEX")
    return f"{INDEX_PREFIX}-{(model or embed_model()).lower()}"


def local_index_dir(model: str | None = None) -> Path:
    """.cache/rag_index/<modelo>/ — un índice local por modelo para poder compararlos."""
    cfg = load_config()
    return cfg.path(cfg.paths.cache_dir) / "rag_index" / (model or embed_model())


# ----------------------------------------------------------------------------- carga
def load_chunks(paths: list[str | Path]) -> list[RAGChunk]:
    """Lee y deduplica: mismo id + mismo texto → se descarta; mismo id + texto distinto → id nuevo."""
    chunks: dict[str, RAGChunk] = {}
    renamed = dropped = 0
    for p in paths:
        data = json.loads(Path(p).read_text(encoding="utf-8"))
        if isinstance(data, dict):  # admite {"chunks": [...]}
            data = data.get("chunks", [])
        for item in data:
            c = RAGChunk.model_validate(item)
            prev = chunks.get(c.chunk_id)
            if prev is not None:
                if prev.text == c.text:
                    dropped += 1
                    continue
                c = c.model_copy(update={"chunk_id": f"{c.chunk_id}_{sha256_text(c.text)[:8]}"})
                renamed += 1
            chunks[c.chunk_id] = c
    if renamed or dropped:
        log.warning("chunks: %d ids repetidos con texto distinto (renombrados), %d duplicados exactos (descartados)",
                    renamed, dropped)
    return list(chunks.values())


# ----------------------------------------------------------------------------- local
def save_local(chunks: list[RAGChunk], vectors: np.ndarray, out_dir: Path | None = None,
               model: str | None = None) -> Path:
    model = model or embed_model()
    out = out_dir or local_index_dir(model)
    out.mkdir(parents=True, exist_ok=True)
    (out / "chunks.json").write_text(
        json.dumps([c.model_dump() for c in chunks], ensure_ascii=False), encoding="utf-8"
    )
    np.save(out / "vectors.npy", vectors.astype(np.float32))
    has_norm = any(c.role == "normativa" for c in chunks)
    (out / "meta.json").write_text(json.dumps({"embed_model": model, "dim": int(vectors.shape[1]),
                                               "chunks": len(chunks), "has_norm": has_norm,
                                               "norm_sha": norm_fingerprint() if has_norm else None,
                                               "by_role": _count(chunks, "role"),
                                               "by_type": _count(chunks, "chunk_type")}),
                                   encoding="utf-8")
    return out


def _count(chunks: list[RAGChunk], field: str) -> dict[str, int]:
    out: dict[str, int] = {}
    for c in chunks:
        out[getattr(c, field)] = out.get(getattr(c, field), 0) + 1
    return out


def norm_fingerprint() -> str | None:
    """Huella de data/easa_clauses.json: si cambia la normativa, el índice local se rehace."""
    cfg = load_config()
    path = cfg.path(cfg.paths.easa_clauses)
    return sha256_text(path.read_text(encoding="utf-8")) if path.exists() else None


# ----------------------------------------------------------------------------- azure
def _search_clients(model: str | None = None):
    from azure.core.credentials import AzureKeyCredential
    from azure.search.documents import SearchClient
    from azure.search.documents.indexes import SearchIndexClient

    load_config()
    endpoint, key = env("AZURE_SEARCH_ENDPOINT"), env("AZURE_SEARCH_API_KEY")
    if not endpoint or not key:
        raise RuntimeError("Faltan AZURE_SEARCH_ENDPOINT / AZURE_SEARCH_API_KEY en .env")
    cred = AzureKeyCredential(key)
    return SearchIndexClient(endpoint, cred), SearchClient(endpoint, index_name(model), cred)


def build_index_schema(dim: int, model: str | None = None):
    from azure.search.documents.indexes.models import (
        HnswAlgorithmConfiguration,
        HnswParameters,
        SearchableField,
        SearchField,
        SearchFieldDataType,
        SearchIndex,
        SimpleField,
        VectorSearch,
        VectorSearchProfile,
    )

    S = SearchFieldDataType.String
    B = SearchFieldDataType.Boolean
    coll = SearchFieldDataType.Collection(S)
    fields = [
        SimpleField(name="id", type=S, key=True, filterable=True),
        SimpleField(name="doc_code", type=S, filterable=True, facetable=True),
        SimpleField(name="version", type=S, filterable=True),
        SimpleField(name="family", type=S, filterable=True, facetable=True),
        SimpleField(name="role", type=S, filterable=True, facetable=True),
        SimpleField(name="chunk_type", type=S, filterable=True, facetable=True),
        SearchableField(name="ubicacion", type=S, filterable=True),
        SimpleField(name="section_ref", type=S, filterable=True),
        SimpleField(name="page", type=SearchFieldDataType.Int32, filterable=True),
        SearchableField(name="text", type=S, analyzer_name="es.microsoft"),
        SearchableField(name="raw_text", type=S, analyzer_name="standard.lucene"),  # normativa en inglés
        SimpleField(name="token_count", type=SearchFieldDataType.Int32),
        SimpleField(name="cited_clauses", type=coll, filterable=True),
        SimpleField(name="specific_keys", type=coll, filterable=True),
        SimpleField(name="generic_keys", type=coll, filterable=True),
        # metadatos de extraction/ v1.4 (ver RAGChunk / META_FIELDS)
        SimpleField(name="rango_jerarquia", type=SearchFieldDataType.Int32, filterable=True, facetable=True),
        SimpleField(name="tipo_documento", type=S, filterable=True, facetable=True),
        SimpleField(name="subsistema", type=S, filterable=True, facetable=True),
        SimpleField(name="vigente", type=B, filterable=True, facetable=True),
        SimpleField(name="estado_vigencia", type=S, filterable=True),
        SimpleField(name="doc_date", type=S, filterable=True, sortable=True),
        SimpleField(name="cutoff_date", type=S, filterable=True, sortable=True),
        SimpleField(name="is_scanned", type=B, filterable=True),
        SimpleField(name="dudoso_ocr", type=B, filterable=True),
        SimpleField(name="avisos", type=coll, filterable=True, facetable=True),
        SimpleField(name="personas", type=coll, filterable=True, facetable=True),
        SimpleField(name="docs_referenciados", type=coll, filterable=True),
        SimpleField(name="clausulas_declaradas", type=coll, filterable=True),
        SimpleField(name="row_id", type=S, filterable=True),
        SimpleField(name="fecha", type=S, filterable=True, sortable=True),
        SimpleField(name="sistema", type=S, filterable=True, facetable=True),
        SearchField(
            name="vector",
            type=SearchFieldDataType.Collection(SearchFieldDataType.Single),
            searchable=True,
            vector_search_dimensions=dim,
            vector_search_profile_name="vec-hnsw",
        ),
    ]
    vector_search = VectorSearch(
        algorithms=[HnswAlgorithmConfiguration(name="hnsw", parameters=HnswParameters(metric="cosine"))],
        profiles=[VectorSearchProfile(name="vec-hnsw", algorithm_configuration_name="hnsw")],
    )
    return SearchIndex(name=index_name(model), fields=fields, vector_search=vector_search)


def push_azure(chunks: list[RAGChunk], vectors: np.ndarray, *, recreate: bool = False,
               model: str | None = None) -> int:
    idx_client, search_client = _search_clients(model)
    name = index_name(model)
    if recreate and name in set(idx_client.list_index_names()):
        idx_client.delete_index(name)
        log.info("índice %s borrado", name)
    idx_client.create_or_update_index(build_index_schema(int(vectors.shape[1]), model))

    docs = [c.to_search_doc(vector=v.tolist()) for c, v in zip(chunks, vectors)]
    ok = 0
    for i in range(0, len(docs), UPLOAD_BATCH):
        res = search_client.merge_or_upload_documents(docs[i : i + UPLOAD_BATCH])
        ok += sum(r.succeeded for r in res)
        failed = [r.key for r in res if not r.succeeded]
        if failed:
            log.warning("fallaron %d documentos (p. ej. %s)", len(failed), failed[:3])
    return ok


# ----------------------------------------------------------------------------- run_audit
def ensure_norm_index() -> dict:
    """Garantiza un índice local con los chunks de Part-IS (IR + AMC/GM) para `search_norm` y el verificador.

    Si ya existe uno con el modelo actual y la misma normativa (p. ej. el de referencias de
    `python -m rag.indexer --easa ...`), se reutiliza tal cual. Si no, se crea solo con Part-IS
    (los embeddings van a caché en disco, así que la segunda ejecución no llama al modelo).
    """
    from .retriever import _local_index

    d = local_index_dir()
    model = embed_model()
    sha = norm_fingerprint()
    if sha is None:
        return {"status": "skipped", "reason": "sin data/easa_clauses.json"}
    meta_f = d / "meta.json"
    if meta_f.exists() and (d / "chunks.json").exists():
        meta = json.loads(meta_f.read_text(encoding="utf-8"))
        if meta.get("embed_model") == model and meta.get("norm_sha") == sha:
            return {"status": "reused", "chunks": meta.get("chunks"), "embed_model": model}

    chunks = easa_chunks()
    vectors = embed_texts([c.text for c in chunks])
    save_local(chunks, vectors)
    _local_index.cache_clear()
    return {"status": "built", "chunks": len(chunks), "embed_model": model}


# ----------------------------------------------------------------------------- CLI
def easa_chunks() -> list[RAGChunk]:
    """Chunks de Part-IS desde data/easa_clauses.json (python -m rag.easa_xml_parser)."""
    from shared.schemas import NormClause

    from .chunker import chunk_norm_clauses

    cfg = load_config()
    path = cfg.path(cfg.paths.easa_clauses)
    if not path.exists():
        raise SystemExit(f"No existe {path}: ejecuta antes  python -m rag.easa_xml_parser")
    clauses = [NormClause.model_validate(c) for c in json.loads(path.read_text(encoding="utf-8"))]
    return chunk_norm_clauses(clauses)


CONTEXT_MD = ("data/corpus/ENUNCIADO_por_niveles.md", "data/corpus/NORMATIVA_baseline.md")


def full_chunks(extraction_dir: str | Path = "data/extraccion") -> list[RAGChunk]:
    """Todo lo indexable: Part-IS (IR+AMC/GM) + los 75 documentos de extraction/ + contexto en markdown."""
    from .chunker import chunk_context_md, chunk_extracted_dir

    cfg = load_config()
    chunks = easa_chunks() + chunk_extracted_dir(cfg.path(str(extraction_dir)))
    for md in CONTEXT_MD:
        if (p := cfg.path(md)).exists():
            chunks += chunk_context_md(p)
    return chunks


def build(chunk_files: list[str | Path], *, azure: bool = True, recreate: bool = False, easa: bool = False,
          roles: list[str] | None = None, full: bool = False, models: list[str] | None = None,
          save_chunks: str | Path | None = None) -> dict:
    """Embebe e indexa los mismos chunks con cada modelo de `models` (por defecto RAG_EMBED_MODEL)."""
    t0 = time.time()
    chunks = full_chunks() if full else []
    if chunk_files:
        chunks += load_chunks(chunk_files)
    if easa and not full:
        chunks = easa_chunks() + chunks
    if roles:
        chunks = [c for c in chunks if c.role in set(roles)]
    if not chunks:
        raise SystemExit("No hay chunks que indexar (revisa --full / --chunks / --easa / --roles)")
    ids = [c.chunk_id for c in chunks]
    if len(ids) != len(set(ids)):
        raise SystemExit(f"{len(ids) - len(set(ids))} chunk_id repetidos: el índice perdería documentos")
    if save_chunks:
        Path(save_chunks).parent.mkdir(parents=True, exist_ok=True)
        Path(save_chunks).write_text(json.dumps([c.model_dump() for c in chunks], ensure_ascii=False),
                                     encoding="utf-8")
        print(f"chunks → {save_chunks}")
    print(f"{len(chunks)} chunks {_count(chunks, 'role')} · {_count(chunks, 'chunk_type')}")
    report: dict = {"chunks": len(chunks), "by_role": _count(chunks, "role"), "models": {}}
    for model in models or [embed_model()]:
        t1 = time.time()
        print(f"[{model}] embeddings…")
        try:
            vectors = embed_texts([c.text for c in chunks], show_progress=True, model=model)
        except Exception as exc:  # un modelo sin deployment no impide indexar los demás
            print(f"[{model}] FALLÓ ({type(exc).__name__}): {str(exc)[:200]}")
            report["models"][model] = {"error": str(exc)[:300]}
            continue
        out = save_local(chunks, vectors, model=model)
        rep = {"dim": int(vectors.shape[1]), "local": str(out), "seconds": round(time.time() - t1, 1), "azure": None}
        print(f"[{model}] {vectors.shape} · índice local → {out}")
        if azure:
            try:
                n = push_azure(chunks, vectors, recreate=recreate, model=model)
                rep["azure"] = {"index": index_name(model), "uploaded": n}
                print(f"[{model}] Azure AI Search '{index_name(model)}': {n}/{len(chunks)} subidos")
            except Exception as exc:  # Azure es opcional: el índice local ya está guardado
                rep["azure"] = {"error": str(exc)[:300]}
                print(f"[{model}] Azure AI Search FALLÓ ({type(exc).__name__}): {str(exc)[:200]}")
        report["models"][model] = rep
    from .retriever import _local_index

    _local_index.cache_clear()
    print(f"Hecho en {time.time() - t0:.0f}s")
    return report


def main() -> None:
    ap = argparse.ArgumentParser(description="Indexa chunks RAG (embeddings + Azure AI Search)")
    ap.add_argument("--full", action="store_true",
                    help="Part-IS + todo data/extraccion + ENUNCIADO/NORMATIVA_baseline (recomendado)")
    ap.add_argument("--chunks", nargs="*", default=[], help="Uno o varios JSON con listas de RAGChunk")
    ap.add_argument("--easa", action="store_true", help="Añade Part-IS desde data/easa_clauses.json")
    ap.add_argument("--roles", nargs="*", choices=["normativa", "estandar", "auditado", "contexto"],
                    help="Indexa solo estos roles")
    ap.add_argument("--models", nargs="*", help="Modelos de embeddings (un índice por modelo); "
                    "por defecto RAG_EMBED_MODEL. P. ej. text-embedding-3-large embed-v-4-0")
    ap.add_argument("--save-chunks", default=None, help="Guarda los chunks indexados (p. ej. out/chunks_full.json)")
    ap.add_argument("--no-azure", action="store_true", help="Solo índice local")
    ap.add_argument("--recreate", action="store_true", help="Borra y recrea el índice de Azure (campos nuevos)")
    args = ap.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    rep = build(args.chunks, azure=not args.no_azure, recreate=args.recreate, easa=args.easa, roles=args.roles,
                full=args.full, models=args.models,
                save_chunks=args.save_chunks or ("out/chunks_full.json" if args.full else None))
    print(json.dumps(rep, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
