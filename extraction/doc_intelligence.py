"""Azure Document Intelligence · prebuilt-layout → dict crudo (markdown + tables + figures + paragraphs).

- Caché por SHA-256 del PDF (namespace "di"): el corpus oculto reutiliza lo ya visto (núcleo idéntico).
- Timeout 120 s por documento y 1 reintento. Si DI falla, `fallback_pymupdf` devuelve un dict con
  la MISMA forma (content/pages/paragraphs/tables vacías) para que el resto del pipeline no cambie.
- Offsets en code points Unicode (`unicodeCodePoint`) para poder cortar `content[offset:offset+len]`
  directamente en Python.
"""
from __future__ import annotations

import logging
import threading
import time
from pathlib import Path

from shared.cache import DiskCache, sha256_file
from shared.config import env

log = logging.getLogger(__name__)

MODEL_ID = "prebuilt-layout"
CACHE_NS = "di"
CACHE_SUFFIX = "-layout-md-cp-v1"  # cambia si cambian las opciones de análisis
TIMEOUT_S = 120
RETRIES = 1

_client = None
_client_lock = threading.Lock()


def _credentials() -> tuple[str, str]:
    # Nombres del contrato (.env.example) con alias a los del recurso común (AZURE_AI_*)
    endpoint = env("AZURE_DI_ENDPOINT") or env("AZURE_AI_ENDPOINT")
    key = env("AZURE_DI_KEY") or env("AZURE_AI_KEY")
    if not endpoint or not key:
        raise RuntimeError("Faltan AZURE_DI_ENDPOINT / AZURE_DI_KEY (o AZURE_AI_ENDPOINT / AZURE_AI_KEY) en .env")
    return endpoint, key


def _get_client():
    global _client
    with _client_lock:
        if _client is None:
            from azure.ai.documentintelligence import DocumentIntelligenceClient
            from azure.core.credentials import AzureKeyCredential

            endpoint, key = _credentials()
            _client = DocumentIntelligenceClient(endpoint, AzureKeyCredential(key))
        return _client


def analyze_layout(path: str | Path, use_cache: bool = True) -> dict:
    """PDF → resultado de DI como dict. Lanza excepción si DI falla tras los reintentos."""
    path = Path(path)
    cache = DiskCache(CACHE_NS)
    key = sha256_file(path) + CACHE_SUFFIX
    if use_cache and (hit := cache.get(key)) is not None:
        return hit

    from azure.ai.documentintelligence.models import DocumentContentFormat, StringIndexType

    client = _get_client()
    last: Exception | None = None
    for attempt in range(RETRIES + 1):
        try:
            with open(path, "rb") as f:
                poller = client.begin_analyze_document(
                    MODEL_ID,
                    body=f,
                    output_content_format=DocumentContentFormat.MARKDOWN,
                    string_index_type=StringIndexType.UNICODE_CODE_POINT,
                    content_type="application/octet-stream",
                )
            result = poller.result(timeout=TIMEOUT_S).as_dict()
            result["_engine"] = f"azure-di {MODEL_ID} {result.get('apiVersion', '')}".strip()
            cache.put(key, result)
            return result
        except Exception as e:  # noqa: BLE001  (red, 429, timeout…)
            last = e
            log.warning("DI falló en %s (intento %d/%d): %r", path.name, attempt + 1, RETRIES + 1, e)
            time.sleep(2 + 3 * attempt)
    raise RuntimeError(f"Document Intelligence falló para {path.name}: {last!r}")


def fallback_pymupdf(path: str | Path) -> dict:
    """Texto por bloques con PyMuPDF, con la forma de un resultado DI (sin tablas ni figuras).

    Cada bloque de texto se convierte en un `paragraph` con offset en `content`, página y polígono,
    así que secciones y requisitos se siguen detectando. Los escaneados salen vacíos (sin OCR).
    """
    import pymupdf

    content_parts: list[str] = []
    paragraphs: list[dict] = []
    pages: list[dict] = []
    offset = 0
    with pymupdf.open(path) as pdf:
        for pno, page in enumerate(pdf, start=1):
            w, h = page.rect.width / 72, page.rect.height / 72
            pages.append({"pageNumber": pno, "width": w, "height": h, "unit": "inch", "words": []})
            for b in page.get_text("blocks"):
                x0, y0, x1, y1, text = b[0] / 72, b[1] / 72, b[2] / 72, b[3] / 72, b[4]
                text = " ".join(text.split())
                if not text:
                    continue
                paragraphs.append({
                    "content": text,
                    "spans": [{"offset": offset, "length": len(text)}],
                    "boundingRegions": [{"pageNumber": pno, "polygon": [x0, y0, x1, y0, x1, y1, x0, y1]}],
                })
                content_parts.append(text)
                offset += len(text) + 2
            content_parts.append("<!-- PageBreak -->")
            offset += len("<!-- PageBreak -->") + 2
    return {
        "content": "\n\n".join(content_parts),
        "pages": pages,
        "paragraphs": paragraphs,
        "tables": [],
        "figures": [],
        "_engine": "pymupdf-fallback",
        "_fallback": True,
    }
