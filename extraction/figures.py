"""Figuras: recorte PNG por bbox de DI (PyMuPDF) y descripción estructurada con visión (opcional).

- El recorte se guarda en .cache/figures/<sha16>/<Figura_N>.png (no depende de DI para la imagen).
- `describe_figures` usa el pool VISION del gateway con salida validada (FigureGraph). Las respuestas
  quedan en la caché del gateway, así que reejecutar no vuelve a pagar. Si falla, warning y se sigue.
- Solo se llama a visión con figuras (no con páginas de texto): es lo caro.
"""
from __future__ import annotations

import logging
import re
from pathlib import Path

from shared.cache import DiskCache

from .models import DocumentRecord, FigureGraph

log = logging.getLogger(__name__)
PROMPT_FILE = Path(__file__).with_name("prompts") / "figure_describe.txt"
DPI = 200
PAD_IN = 0.08  # margen alrededor del bbox (pulgadas)


def _safe(name: str) -> str:
    return re.sub(r"[^A-Za-z0-9_-]+", "_", name).strip("_")


def crop_figures(pdf_path: str | Path, rec: DocumentRecord) -> None:
    if not rec.figures:
        return
    import pymupdf

    out_dir = DiskCache("figures").dir / rec.sha256[:16]
    out_dir.mkdir(parents=True, exist_ok=True)
    with pymupdf.open(pdf_path) as pdf:
        for f in rec.figures:
            if not f.bbox or not (1 <= f.bbox.page <= len(pdf)):
                continue
            png = out_dir / f"{_safe(f.figure_ref)}.png"
            if not png.exists():
                page = pdf[f.bbox.page - 1]
                b = f.bbox
                clip = pymupdf.Rect((b.x0 - PAD_IN) * 72, (b.y0 - PAD_IN) * 72, (b.x1 + PAD_IN) * 72,
                                    (b.y1 + PAD_IN) * 72) & page.rect
                page.get_pixmap(clip=clip, dpi=DPI).save(png)
            f.png_path = str(png)


def describe_figures(rec: DocumentRecord, pool: str = "VISION") -> None:
    """Rellena `figure.graph` con GPT visión. Nunca lanza: los fallos van a `rec.warnings`."""
    todo = [f for f in rec.figures if f.png_path and f.graph is None]
    if not todo:
        return
    try:
        from shared.llm_gateway import get_gateway

        gw = get_gateway()
        template = PROMPT_FILE.read_text(encoding="utf-8")
    except Exception as e:  # noqa: BLE001
        rec.warnings.append(f"visión no disponible: {e!r}")
        return
    for f in todo:
        prompt = template.format(caption=f.caption or f.figure_ref, labels="; ".join(f.ocr_labels[:60]) or "—")
        try:
            res = gw.chat(pool, [{"role": "user", "content": prompt}], schema=FigureGraph, images=[f.png_path],
                          max_tokens=2500, timeout=90)
            f.graph = res.parsed
            if rec.extraction:
                rec.extraction.vision_model = res.model
        except Exception as e:  # noqa: BLE001
            log.warning("Visión falló en %s %s: %r", rec.doc_code, f.figure_ref, e)
            rec.warnings.append(f"visión falló en {f.figure_ref}: {type(e).__name__}")
