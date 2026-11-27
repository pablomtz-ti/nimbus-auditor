"""Contexto de los agentes construido SOLO con el RAG (experimento `AGENT_CONTEXT=rag`).

Con `AGENT_CONTEXT=full` (por defecto) los agentes reciben el markdown completo del documento, como siempre.
Con `AGENT_CONTEXT=rag` reciben únicamente fragmentos recuperados de Azure AI Search:

  auditor     · una consulta por artículo IR de Part-IS (tema en español de NORMATIVA_baseline.md + título en
                inglés), filtrada por el documento; perfil `hibrido` con rerank. Más la ficha del documento.
  verificador · por cada candidato: su ubicación + cita + motivo como consulta, en el propio documento (perfil
                `elemento`) y en los documentos relacionados (`related_docs`).

Los fragmentos se unen sin repetidos, se ordenan por página/ubicación y se avisa al modelo de que NO es el
documento completo (para que no afirme ausencias que no puede ver).
"""
from __future__ import annotations

import logging
import os
import re
from functools import lru_cache

from shared.config import load_config
from shared.schemas import Finding, ParsedDocument

log = logging.getLogger(__name__)

TOP_PER_CLAUSE = 8        # fragmentos por artículo IR (auditor)
TOP_PER_CANDIDATE = 4     # fragmentos del propio documento por candidato (verificador)
TOP_RELATED = 2           # fragmentos de cada documento relacionado por candidato
MAX_CHARS = 60_000        # tope del contexto (el completo admite 150 000)
HEADER = ("(FRAGMENTOS del documento recuperados por búsqueda semántica: NO es el documento completo. "
          "No afirmes que algo falta en el documento solo porque no aparezca en estos fragmentos.)")


def mode() -> str:
    load_config()
    return (os.environ.get("AGENT_CONTEXT") or "full").strip().lower()


@lru_cache(maxsize=1)
def clause_topics() -> dict[str, str]:
    """IS.I.OR.2xx → tema en español, de la tabla de data/corpus/NORMATIVA_baseline.md."""
    cfg = load_config()
    p = cfg.path("data/corpus/NORMATIVA_baseline.md")
    if not p.exists():
        return {}
    return {m.group(1): m.group(2).strip() for m in re.finditer(r"^\|\s*(IS\.I\.OR\.\d{3})\s*\|\s*([^|]+)\|",
                                                                 p.read_text(encoding="utf-8"), re.M)}


def _render(chunks) -> str:
    seen, uniq = set(), []
    for c in chunks:
        if c.chunk_id not in seen:
            seen.add(c.chunk_id)
            uniq.append(c)
    uniq.sort(key=lambda c: (c.doc_code, c.page, c.ubicacion))
    out, total = [HEADER], len(HEADER)
    for c in uniq:
        piece = f"\n[{c.doc_code} · {c.ubicacion}]\n{c.raw_text.strip()}"
        if total + len(piece) > MAX_CHARS:
            out.append("\n(…contexto recortado por tamaño…)")
            break
        out.append(piece)
        total += len(piece)
    return "\n".join(out)


def _search(query: str, top_k: int, **filters):
    from rag.retriever import search

    try:
        return [h.chunk for h in search(query, top_k=top_k, **filters)]
    except Exception as e:  # noqa: BLE001 — sin RAG, ese bloque queda vacío
        log.warning("rag_context: búsqueda fallida (%r)", e)
        return []


def auditor_context(doc: ParsedDocument, ctx) -> str:
    topics = clause_topics()
    chunks = _search(doc.doc_code, 1, doc_code=doc.doc_code, chunk_type="documento", rerank=False)
    for cid in sorted(ctx.norm):
        nc = ctx.norm[cid]
        q = f"{topics.get(cid, '')} — {nc.title} ({cid})".strip(" —")
        chunks += _search(q, TOP_PER_CLAUSE, doc_code=doc.doc_code, profile="hibrido")
    text = _render(chunks)
    log.info("rag_context auditor %s: %d fragmentos · %d caracteres (completo: %d)", doc.doc_code,
             len({c.chunk_id for c in chunks}), len(text), len(doc.markdown))
    return text


def verifier_context(doc: ParsedDocument, batch: list[Finding]) -> str:
    chunks = []
    for f in batch:
        q = f"{f.ubicacion} · {f.evidence_quote[:300]} · {f.justificacion[:300]}"
        chunks += _search(q, TOP_PER_CANDIDATE, doc_code=doc.doc_code, profile="elemento")
        for rel in f.related_docs:
            if rel and rel != doc.doc_code:
                chunks += _search(q, TOP_RELATED, doc_code=rel, profile="cruce")
    return _render(chunks)


# =============================================================================== hermanos de familia (verificador)
TOP_SIBLINGS_SEARCH = 10   # candidatos de la búsqueda (se quitan los del propio documento)
SIBLINGS_PER_CANDIDATE = 2  # fragmentos de documentos hermanos por candidato
SIBLINGS_MAX = 8            # tope por lote
SIBLING_CHARS = 600
SIBLING_HEADER = (
    "Fragmentos de OTROS documentos de la misma familia ({family}), recuperados por búsqueda. Son contexto "
    "comparativo: cómo tratan el mismo asunto documentos equivalentes del corpus (no son el documento auditado). "
    "Úsalos para entender el asunto y detectar lecturas erróneas del candidato; NO refutes un candidato solo porque "
    "otro documento contenga lo mismo ni lo confirmes solo porque otro documento lo haga distinto.")


def siblings_enabled() -> bool:
    load_config()
    return (os.environ.get("RAG_SIBLINGS") or "0").strip().lower() in ("1", "true", "si", "sí", "on")


def sibling_context(doc: ParsedDocument, batch: list[Finding]) -> str:
    """Fragmentos de documentos de la misma familia relevantes para cada candidato ("" si no hay)."""
    picked: dict[str, object] = {}
    for f in batch:
        q = f"{f.ubicacion} · {f.evidence_quote[:300]} · {f.justificacion[:300]}"
        n = 0
        for c in _search(q, TOP_SIBLINGS_SEARCH, family=doc.family, profile="cruce"):
            if c.doc_code == doc.doc_code or c.chunk_id in picked:
                continue
            picked[c.chunk_id] = c
            n += 1
            if n >= SIBLINGS_PER_CANDIDATE:
                break
        if len(picked) >= SIBLINGS_MAX:
            break
    if not picked:
        return ""
    lines = [SIBLING_HEADER.format(family=doc.family)]
    for c in list(picked.values())[:SIBLINGS_MAX]:
        tag = " · NO VIGENTE" if c.vigente is False else ""
        lines.append(f"[{c.doc_code} v{c.version or '?'} · {c.ubicacion}{tag}]\n{c.raw_text.strip()[:SIBLING_CHARS]}")
    return "\n\n".join(lines)


def with_siblings(prompt: str, doc: ParsedDocument, batch: list[Finding]) -> str:
    """Inserta el bloque de hermanos antes de «Documento:» solo si RAG_SIBLINGS=1 (si no, el prompt no cambia)."""
    if not siblings_enabled():
        return prompt
    block = sibling_context(doc, batch)
    if not block or "\nDocumento:\n<<<" not in prompt:
        return prompt
    return prompt.replace("\nDocumento:\n<<<", f"\n{block}\n\nDocumento:\n<<<", 1)
