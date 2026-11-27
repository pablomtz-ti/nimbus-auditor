"""Helpers sobre el dict de DI: spans, páginas, bbox y orden de lectura de bloques.

Un «bloque» es un párrafo, una tabla o una figura, en orden de aparición en `content`.
Los párrafos que pertenecen a una tabla o a una figura se excluyen (su texto ya está en ellas).
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field

from .models import BBox

WS = re.compile(r"\s+")
IGNORED_ROLES = {"pageHeader", "pageFooter", "pageNumber"}


def clean(text: str | None) -> str:
    """Normaliza espacios y quita marcas de casillas de DI (:selected:/:unselected:)."""
    if not text:
        return ""
    text = text.replace(":selected:", "").replace(":unselected:", "")
    return WS.sub(" ", text).strip()


def span_range(obj: dict) -> tuple[int, int]:
    spans = obj.get("spans") or []
    if not spans:
        return (-1, -1)
    start = min(s["offset"] for s in spans)
    end = max(s["offset"] + s["length"] for s in spans)
    return start, end


def first_page(obj: dict) -> int:
    regs = obj.get("boundingRegions") or []
    return regs[0]["pageNumber"] if regs else 0


def pages_of(obj: dict) -> list[int]:
    return sorted({r["pageNumber"] for r in obj.get("boundingRegions") or []})


def bbox_of(obj: dict) -> BBox | None:
    regs = obj.get("boundingRegions") or []
    if not regs or not regs[0].get("polygon"):
        return None
    poly = regs[0]["polygon"]
    xs, ys = poly[0::2], poly[1::2]
    return BBox(page=regs[0]["pageNumber"], x0=min(xs), y0=min(ys), x1=max(xs), y1=max(ys))


@dataclass
class Block:
    kind: str  # "para" | "table" | "figure"
    index: int  # índice en layout[kind]
    start: int
    end: int
    page: int
    obj: dict = field(repr=False)

    @property
    def text(self) -> str:
        return clean(self.obj.get("content", ""))

    @property
    def role(self) -> str | None:
        return self.obj.get("role")


def reading_order(layout: dict) -> list[Block]:
    tables = layout.get("tables") or []
    figures = layout.get("figures") or []
    containers = [span_range(t) for t in tables] + [span_range(f) for f in figures]

    def inside(rng: tuple[int, int]) -> bool:
        s, e = rng
        return any(cs <= s and e <= ce for cs, ce in containers if cs >= 0)

    blocks: list[Block] = []
    for i, p in enumerate(layout.get("paragraphs") or []):
        if p.get("role") in IGNORED_ROLES:
            continue
        rng = span_range(p)
        if rng[0] < 0 or inside(rng):
            continue
        blocks.append(Block("para", i, rng[0], rng[1], first_page(p), p))
    for i, t in enumerate(tables):
        s, e = span_range(t)
        blocks.append(Block("table", i, s, e, first_page(t), t))
    for i, f in enumerate(figures):
        s, e = span_range(f)
        blocks.append(Block("figure", i, s, e, first_page(f), f))
    blocks.sort(key=lambda b: (b.start, 0 if b.kind != "para" else 1))
    return blocks


def ocr_confidence(layout: dict) -> float | None:
    confs = [w["confidence"] for pg in layout.get("pages") or [] for w in pg.get("words") or [] if "confidence" in w]
    return round(sum(confs) / len(confs), 4) if confs else None
