"""Embeddings multilingües con caché en disco.

Modelo (variable RAG_EMBED_MODEL, por defecto text-embedding-3-large, Azure OpenAI de la plataforma):
    text-embedding-3-large  → 3072 dim · mejor separación ES↔EN en nuestras pruebas (elegido)
    text-embedding-3-small  → 1536 dim
    embed-v-4-0 / Cohere-Embed-V5-* → Cohere v2 en Foundry (distingue documento/consulta con input_type)
Cada modelo tiene su propio índice (rag.indexer --models): se pueden mantener varios y compararlos.
Solo recursos de Azure: Databricks no se usa en ejecución. Sin AZURE_OPENAI_ENDPOINT no hay embeddings
(EmbedConfigError, sin reintentos) y el buscador sigue solo con BM25.

- Documentos: se embebe `RAGChunk.text` tal cual (lleva cabecera de contexto).
- ¡El índice y las consultas deben usar el MISMO modelo! Cambiarlo obliga a reindexar.
- Caché por sha256(modelo + texto): reindexar o repetir consultas no vuelve a llamar al modelo.
- Vectores normalizados (norma 1) → producto escalar = coseno.
"""
from __future__ import annotations

import logging
import time
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
from urllib.parse import urlparse

import numpy as np

from shared.cache import DiskCache, sha256_text
from shared.config import env, load_config

log = logging.getLogger(__name__)

DEFAULT_MODEL = "text-embedding-3-large"
AZURE_API_VERSION = "2024-10-21"
BATCH_SIZE = 32
WORKERS = 4
MAX_RETRIES = 5

DEFAULT_TASK = (
    "Dado un hallazgo o una pregunta de auditoría de seguridad de la información, "
    "recupera los fragmentos de normativa, estándar o documentación que aplican"
)


def embed_model() -> str:
    load_config()  # carga .env
    if explicit := (env("RAG_EMBED_MODEL") or "").strip():
        return explicit
    return DEFAULT_MODEL


class EmbedConfigError(RuntimeError):
    """Falta configuración: reintentar no sirve."""


@lru_cache(maxsize=1)
def _cache() -> DiskCache:
    return DiskCache("embeddings")


@lru_cache(maxsize=1)
def _azure_client():
    from openai import AzureOpenAI

    load_config()
    raw = env("AZURE_OPENAI_ENDPOINT") or ""
    u = urlparse(raw)
    if not u.scheme or not u.netloc:
        raise EmbedConfigError("Falta AZURE_OPENAI_ENDPOINT en .env")
    key = (env("AZURE_AI_API_KEY") or env("AZURE_OPENAI_API_KEY") or "").strip().strip('"')
    if not key:
        raise EmbedConfigError("Falta AZURE_AI_API_KEY en .env")
    return AzureOpenAI(api_key=key, azure_endpoint=f"{u.scheme}://{u.netloc}", api_version=AZURE_API_VERSION,
                       max_retries=0, timeout=60)


def provider(model: str) -> str:
    """azure_openai (text-embedding-3-*) | cohere (embed-v-4-0, Cohere-Embed-*: API v2 de Cohere en Foundry)."""
    m = model.lower()
    if m.startswith(("cohere-", "embed-v")):
        return "cohere"
    return "azure_openai"


def batch_size(model: str) -> int:
    return 96 if provider(model) == "cohere" else BATCH_SIZE


def _cohere_url() -> str:
    """Misma ruta que el reranker: https://<recurso>.services.ai.azure.com/providers/cohere/v2/embed."""
    load_config()
    if explicit := env("AZURE_EMBED_COHERE_ENDPOINT"):
        return explicit
    u = urlparse(env("AZURE_OPENAI_ENDPOINT") or "")
    if not u.netloc:
        raise EmbedConfigError("Falta AZURE_OPENAI_ENDPOINT en .env")
    return f"https://{u.netloc.split('.')[0]}.services.ai.azure.com/providers/cohere/v2/embed"


def _call_cohere(texts: list[str], model: str, input_type: str) -> list[list[float]]:
    try:
        import httpx
    except ModuleNotFoundError:  # openai>=3 trae httpx2 en lugar de httpx
        import httpx2 as httpx

    key = (env("AZURE_AI_API_KEY") or env("AZURE_OPENAI_API_KEY") or "").strip().strip('"')
    if not key:
        raise EmbedConfigError("Falta AZURE_AI_API_KEY en .env")
    body = {"model": model, "texts": texts, "embedding_types": ["float"],
            "input_type": "search_query" if input_type == "query" else "search_document"}
    r = httpx.post(_cohere_url(), json=body, headers={"api-key": key}, timeout=60)
    if r.status_code in (401, 403, 404):  # sin deployment o sin permiso: reintentar no sirve
        raise EmbedConfigError(f"{model}: HTTP {r.status_code} {r.text[:160]}")
    r.raise_for_status()
    return r.json()["embeddings"]["float"]


def _call_model(texts: list[str], model: str, input_type: str = "document") -> list[list[float]]:
    if model.startswith("databricks-"):
        raise EmbedConfigError(f"{model}: Databricks no se usa en ejecución (solo Azure)")
    if provider(model) == "cohere":
        return _call_cohere(texts, model, input_type)
    res = _azure_client().embeddings.create(model=model, input=texts)
    return [d.embedding for d in sorted(res.data, key=lambda d: d.index)]


def _embed_batch(texts: list[str], model: str, input_type: str = "document") -> list[list[float]]:
    for attempt in range(MAX_RETRIES):
        try:
            return _call_model(texts, model, input_type)
        except EmbedConfigError:
            raise
        except Exception as exc:  # 429 / 5xx / red: espera exponencial y reintento acotado
            if attempt == MAX_RETRIES - 1:
                raise
            wait = 2**attempt
            log.warning("embed: fallo (%s), reintento en %ss", type(exc).__name__, wait)
            time.sleep(wait)
    raise RuntimeError("unreachable")


def _normalize(m: np.ndarray) -> np.ndarray:
    norms = np.linalg.norm(m, axis=1, keepdims=True)
    norms[norms == 0] = 1.0
    return (m / norms).astype(np.float32)


def embed_texts(texts: list[str], *, show_progress: bool = False, model: str | None = None,
                input_type: str = "document") -> np.ndarray:
    """Embebe textos → matriz (n, dim) normalizada. Usa caché.

    `input_type` (document | query) solo cambia algo en Cohere, que embebe distinto documentos y consultas;
    en OpenAI la clave de caché es la de siempre (los vectores ya cacheados se reutilizan).
    """
    model = model or embed_model()
    cache = _cache()
    tag = f"{model}|{input_type}" if provider(model) == "cohere" else model
    keys = [sha256_text(f"{tag}\n{t}") for t in texts]
    out: list[list[float] | None] = [cache.get(k) for k in keys]
    missing = [i for i, v in enumerate(out) if v is None]

    bs = batch_size(model)
    batches = [missing[i : i + bs] for i in range(0, len(missing), bs)]
    if batches:
        log.info("embeddings [%s]: %d en caché, %d nuevos (%d lotes)", model, len(texts) - len(missing),
                 len(missing), len(batches))

    def work(idx: list[int]) -> None:
        vecs = _embed_batch([texts[i] for i in idx], model, input_type)
        for i, v in zip(idx, vecs):
            out[i] = v
            cache.put(keys[i], v)

    done = 0
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        for _ in pool.map(work, batches):
            done += 1
            if show_progress and (done % 20 == 0 or done == len(batches)):
                print(f"  lotes {done}/{len(batches)}", flush=True)

    if not texts:
        return np.zeros((0, 0), dtype=np.float32)
    return _normalize(np.asarray(out, dtype=np.float32))


def _query_text(query: str, task: str, model: str) -> str:
    return query  # text-embedding-3 no usa instrucción en la consulta (la firma se mantiene por compatibilidad)


def embed_query(query: str, task: str = DEFAULT_TASK, model: str | None = None) -> np.ndarray:
    """Embebe una consulta → vector normalizado."""
    model = model or embed_model()
    return embed_texts([_query_text(query, task, model)], model=model, input_type="query")[0]


def prefetch_queries(queries: list[str], task: str = DEFAULT_TASK, model: str | None = None) -> None:
    """Embebe varias consultas en una sola llamada y las deja en caché (luego embed_query no llama al modelo)."""
    model = model or embed_model()
    embed_texts([_query_text(q, task, model) for q in queries], model=model, input_type="query")
