"""Reordenación (rerank) con Cohere en Azure AI Foundry, sobre los candidatos de la búsqueda híbrida.

El buscador trae ~20-30 candidatos rápidos; el reranker los relee junto a la pregunta y los
reordena con más precisión (multilingüe: pregunta en español ↔ normativa en inglés).

Variables (.env):
    RAG_RERANK_MODEL   Cohere-rerank-v4.0-fast (por defecto) | Cohere-rerank-v4.0-pro | off
    AZURE_RERANK_ENDPOINT  opcional; por defecto se deriva del host de AZURE_OPENAI_ENDPOINT
Si falla, devuelve los candidatos en su orden original (nunca rompe la búsqueda).
"""
from __future__ import annotations

import logging
from urllib.parse import urlparse

from shared.config import env, load_config

log = logging.getLogger(__name__)

DEFAULT_MODEL = "Cohere-rerank-v4.0-fast"
TIMEOUT_S = 15
MAX_DOC_CHARS = 4000

_down = False


def rerank_model() -> str | None:
    load_config()
    m = (env("RAG_RERANK_MODEL") or DEFAULT_MODEL).strip()
    return None if m.lower() in ("", "off", "none", "0") else m


def _url() -> str:
    explicit = env("AZURE_RERANK_ENDPOINT")
    if explicit:
        return explicit
    u = urlparse(env("AZURE_OPENAI_ENDPOINT") or "")
    if not u.netloc:
        raise RuntimeError("Falta AZURE_OPENAI_ENDPOINT")
    resource = u.netloc.split(".")[0]
    return f"https://{resource}.services.ai.azure.com/providers/cohere/v2/rerank"


def rerank(query: str, documents: list[str], top_n: int | None = None) -> list[tuple[int, float]] | None:
    """→ [(índice_original, relevancia 0-1)] ordenado, o None si el reranker no está disponible."""
    global _down
    model = rerank_model()
    if not model or _down or not documents:
        return None
    try:
        try:
            import httpx
        except ModuleNotFoundError:  # openai>=3 trae httpx2 en lugar de httpx
            import httpx2 as httpx

        key = (env("AZURE_AI_API_KEY") or "").strip().strip('"')
        body = {"model": model, "query": query, "documents": [d[:MAX_DOC_CHARS] for d in documents]}
        if top_n:
            body["top_n"] = top_n
        r = httpx.post(_url(), json=body, headers={"api-key": key}, timeout=TIMEOUT_S)
        r.raise_for_status()
        return [(x["index"], float(x["relevance_score"])) for x in r.json()["results"]]
    except Exception as exc:
        log.warning("rerank no disponible (%s: %s); se usa el orden híbrido", type(exc).__name__, str(exc)[:120])
        status = getattr(getattr(exc, "response", None), "status_code", None)
        if status in (401, 403, 404):  # configuración mala: no reintentar en toda la ejecución
            _down = True
        return None
