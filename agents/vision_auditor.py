"""Nivel 4 · figura PNG + texto de su § → contradicciones figura ↔ texto (ARQUITECTURA.md §7.4).

Por figura, 1 llamada al pool VISION (imagen + pie + texto completo de su apartado), salida JSON validada con
esquema. Filtros deterministas antes de proponer nada:
  - la frase contradicha tiene que aparecer LITERAL en el documento (si no, el modelo se la ha inventado);
  - cláusula en formato IS.I.OR.2xx y existente en el mapa de Part-IS;
  - como mucho MAX_PER_FIGURE contradicciones por figura (las de más confianza).
Salida → Finding(canal=figura, source="vision", status=REVISAR, figure_png): el verificador las revisa CON la
imagen (verifier._verify_figure, pool VERIFY_VISION: otro modelo distinto del auditor). Las figuras van en
paralelo dentro de cada documento.
"""
from __future__ import annotations

import logging
import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any

from pydantic import AliasChoices, BaseModel, Field

from shared.llm_gateway import get_gateway
from shared.schemas import Canal, FigureCrop, Finding, ParsedDocument, Status, Tipo

from .doc_auditor import CLAUSE_RE, _canon, load_prompt, quote_in_doc

log = logging.getLogger(__name__)
POOL = "VISION"
MAX_PER_FIGURE = 2
SECTION_CHARS = 6000  # texto del apartado que acompaña a la imagen
WORKERS = 4  # figuras de un documento en paralelo


class Contradiction(BaseModel):
    descripcion: str = Field(validation_alias=AliasChoices("descripcion", "descripción", "description"))
    texto_contradicho: str = Field(default="", validation_alias=AliasChoices(
        "texto_contradicho", "texto", "quote", "cita"))
    clausula: str = Field(default="", validation_alias=AliasChoices("clausula", "cláusula", "clause"))
    confidence: float = 0.5


class FigureAudit(BaseModel):
    elementos: list[Any] = []
    flujos: list[Any] = []
    contradicciones: list[Contradiction] = []


def section_text(doc: ParsedDocument, fig: FigureCrop) -> str:
    """Texto del apartado de la figura (y sus subapartados); si no se encuentra, el texto cercano."""
    ref = fig.section_ref or ""
    if ref:
        parts = [s.text for s in doc.sections if s.ref == ref or s.ref.startswith(ref + ".")]
        if text := "\n\n".join(p for p in parts if p).strip():
            return text[:SECTION_CHARS]
    return (fig.nearby_text or "")[:SECTION_CHARS]


def clause_menu(ctx) -> str:
    return "\n".join(f"  {cid} {c.title}" for cid, c in sorted(ctx.norm.items())) or "  (IS.I.OR.200–260)"


def ubicacion(fig: FigureCrop) -> str:
    """Formato de la clave: «Figura 1 (§2.3)»; sin apartado, solo «Figura 1»."""
    return f"{fig.figure_ref} ({fig.section_ref})" if fig.section_ref else fig.figure_ref


def _audit_figure(doc: ParsedDocument, fig: FigureCrop, ctx, doc_canon: str) -> list[Finding]:
    if not fig.png_path or not Path(fig.png_path).exists():
        return []
    text = section_text(doc, fig)
    prompt = load_prompt("figure_audit")
    for k, v in {"figure_ref": fig.figure_ref, "doc_code": doc.doc_code, "caption": fig.caption or "—",
                 "section_ref": fig.section_ref or "—", "section_text": text or "(sin texto)",
                 "clauses": clause_menu(ctx)}.items():
        prompt = prompt.replace("{" + k + "}", v)
    res = get_gateway().chat(POOL, [{"role": "user", "content": prompt}], schema=FigureAudit,
                             images=[fig.png_path], max_tokens=4000, timeout=180)
    items = res.parsed.contradicciones if res.parsed else []
    out: list[Finding] = []
    for c in sorted(items, key=lambda c: -c.confidence)[:MAX_PER_FIGURE]:
        m = CLAUSE_RE.search(c.clausula or "")
        if not m or m.group(0) not in ctx.norm:
            log.debug("%s %s: cláusula no válida %r", doc.doc_code, fig.figure_ref, c.clausula)
            continue
        quote = c.texto_contradicho.strip().strip('"«»')
        if not quote_in_doc(quote, doc_canon):
            log.debug("%s %s: texto contradicho no literal: %r", doc.doc_code, fig.figure_ref, quote[:80])
            continue
        out.append(Finding(
            documento=doc.doc_code, ubicacion=ubicacion(fig), tipo=Tipo.INCONSISTENCIA, clausula=m.group(0),
            justificacion=re.sub(r"\s+", " ", c.descripcion).strip()[:300], canal=Canal.FIGURA, source="vision",
            evidence_quote=quote, evidence_page=fig.page or None, norm_refs=[m.group(0)], figure_png=fig.png_path,
            confidence=max(0.0, min(1.0, float(c.confidence))), auditor_model=res.model, status=Status.REVISAR))
    log.info("vision %s %s: %d contradicciones → %d tras filtros (%s%s)", doc.doc_code, fig.figure_ref,
             len(items), len(out), res.model, ", caché" if res.cached else "")
    return out


def audit(doc: ParsedDocument, ctx) -> list[Finding]:
    figs = [f for f in doc.figures if f.png_path]
    if not figs:
        return []
    doc_canon = _canon(doc.markdown + "\n" + "\n".join(r.text for r in doc.requirements))

    def one(fig: FigureCrop) -> list[Finding]:
        try:
            return _audit_figure(doc, fig, ctx, doc_canon)
        except Exception as e:  # noqa: BLE001 — una figura que falla no tumba el documento
            log.warning("vision %s %s falló: %r", doc.doc_code, fig.figure_ref, e)
            return []

    with ThreadPoolExecutor(max_workers=min(WORKERS, len(figs))) as pool:
        return [f for found in pool.map(one, figs) for f in found]
