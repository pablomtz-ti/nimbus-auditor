"""Verificador multi-modelo (ARQUITECTURA.md §7.5).

Pool VERIFY (otra familia de modelo que el auditor), todos los candidatos de un documento en lotes de ≤10.
refutado ⇒ DESCARTADO · sin respuesta ⇒ REVISAR (nunca se escribe). Las reglas deterministas no pasan por aquí.
`only_below`: verificación ligera (bajo presión de tiempo solo se verifican los de confianza < X; el resto
se da por confirmado si su confianza ya es alta).
"""
from __future__ import annotations

import logging
from concurrent.futures import ThreadPoolExecutor
from typing import Literal

from pydantic import BaseModel

from shared.llm_gateway import get_gateway
from shared.schemas import Finding, ParsedDocument, Status

from .doc_auditor import doc_text, load_prompt, norm_text, std_params_text

log = logging.getLogger(__name__)
BATCH = 10
FIGURE_POOL = "VERIFY_VISION"  # candidatos de figuras: modelo con visión de otra familia que el auditor
AMC_PER_FINDING = 2  # AMC/GM recuperados por candidato (RAG sobre Part-IS)
AMC_MAX = 6          # tope por lote
AMC_CHARS = 700      # recorte por fragmento


class Verdict(BaseModel):
    index: int
    verdict: Literal["confirmado", "refutado"]
    motivo: str = ""


class Verdicts(BaseModel):
    items: list[Verdict] = []


def _cand_text(fs: list[Finding]) -> str:
    return "\n".join(
        f"[{i}] ubicación: {f.ubicacion} · tipo: {f.tipo.value} · cláusula: {f.clausula}\n"
        f"    cita: «{f.evidence_quote}»\n    motivo del auditor: {f.justificacion}"
        for i, f in enumerate(fs))


def amc_text(batch: list[Finding], ctx) -> str:
    """AMC/GM de Part-IS relevantes para los candidatos (búsqueda semántica). Si el RAG falla, no bloquea."""
    if not getattr(ctx, "rag", False):
        return "(no disponible)"
    from rag import amc_guidance
    from rag.embedder import prefetch_queries
    from rag.retriever import NORM_TASK

    todo = [(f, f"{f.justificacion} {f.evidence_quote}") for f in batch if f.clausula in ctx.norm]
    try:  # una sola llamada de embeddings para todo el lote
        prefetch_queries([q for _, q in todo], NORM_TASK)
    except Exception as e:  # noqa: BLE001 — amc_guidance caerá a BM25
        log.debug("verifier: prefetch de embeddings falló (%r)", e)
    picked: dict[str, str] = {}
    for f, q in todo:
        for c in amc_guidance(q, [f.clausula], top_k=AMC_PER_FINDING):
            picked.setdefault(c.ubicacion, (c.raw_text or c.text)[:AMC_CHARS])
        if len(picked) >= AMC_MAX:
            break
    return "\n\n".join(list(picked.values())[:AMC_MAX]) or "(no disponible)"


def _context(doc: ParsedDocument, batch: list[Finding]) -> str:
    """Documento completo (por defecto) o fragmentos del RAG por candidato (AGENT_CONTEXT=rag, experimento)."""
    from . import rag_context

    return rag_context.verifier_context(doc, batch) if rag_context.mode() == "rag" else doc_text(doc)


def _verify_batch(batch: list[Finding], doc: ParsedDocument, ctx) -> None:
    clauses = sorted({f.clausula for f in batch if f.clausula in ctx.norm})
    prompt = load_prompt("verify_documento")
    for k, v in {"doc_code": doc.doc_code, "std_params": std_params_text(ctx), "norm_text": norm_text(ctx, clauses),
                 "amc_text": amc_text(batch, ctx),
                 "doc_text": _context(doc, batch), "candidates": _cand_text(batch)}.items():
        prompt = prompt.replace("{" + k + "}", v)
    from . import rag_context

    prompt = rag_context.with_siblings(prompt, doc, batch)  # RAG_SIBLINGS=1: documentos de la misma familia
    try:
        res = get_gateway().chat("VERIFY", [{"role": "user", "content": prompt}], schema=Verdicts, max_tokens=3000,
                                 timeout=180)
    except Exception as e:  # noqa: BLE001 — sin verificador, los candidatos quedan en REVISAR
        log.warning("verifier %s: sin respuesta (%r)", doc.doc_code, e)
        return
    for v in res.parsed.items if res.parsed else []:
        if 0 <= v.index < len(batch):
            f = batch[v.index]
            f.verifier_verdict = v.verdict
            f.verifier_model = res.model
            f.notes.append(f"verificador: {v.motivo[:200]}")


class FigureVerdict(BaseModel):
    verdict: Literal["confirmado", "refutado"]
    motivo: str = ""


def _figure_of(f: Finding, doc: ParsedDocument):
    return next((g for g in doc.figures if g.png_path and g.png_path == f.figure_png), None)


def _verify_figure(f: Finding, doc: ParsedDocument, ctx) -> None:
    """Candidato de visión → otro modelo de visión lo comprueba CON la imagen (el de texto no la ve)."""
    from .vision_auditor import section_text

    fig = _figure_of(f, doc)
    if fig is None:
        return
    prompt = load_prompt("verify_figura")
    for k, v in {"figure_ref": fig.figure_ref, "doc_code": doc.doc_code, "claim": f.justificacion,
                 "quote": f.evidence_quote or "", "section_ref": fig.section_ref or "—",
                 "section_text": section_text(doc, fig) or "(sin texto)"}.items():
        prompt = prompt.replace("{" + k + "}", v)
    try:
        res = get_gateway().chat(FIGURE_POOL, [{"role": "user", "content": prompt}], schema=FigureVerdict,
                                 images=[fig.png_path], max_tokens=1500, timeout=180)
    except Exception as e:  # noqa: BLE001 — sin verificador queda en REVISAR (no se escribe)
        log.warning("verifier %s %s: sin respuesta (%r)", doc.doc_code, fig.figure_ref, e)
        return
    if res.parsed:
        f.verifier_verdict = res.parsed.verdict
        f.verifier_model = res.model
        f.notes.append(f"verificador (imagen): {res.parsed.motivo[:200]}")


def verify(candidates: list[Finding], doc: ParsedDocument, ctx, only_below: float | None = None) -> list[Finding]:
    todo, figs = [], []
    for f in candidates:
        f.status = Status.REVISAR
        if f.source == "vision" and f.figure_png:  # siempre con imagen, nunca verificación ligera
            figs.append(f)
        elif only_below is not None and f.confidence >= only_below:
            f.verifier_verdict = "confirmado"
            f.notes.append("verificación ligera: confianza alta, no verificado por segundo modelo")
        else:
            todo.append(f)
    batches = [todo[i:i + BATCH] for i in range(0, len(todo), BATCH)]
    jobs = [lambda b=b: _verify_batch(b, doc, ctx) for b in batches] + [lambda f=f: _verify_figure(f, doc, ctx) for f in figs]
    if jobs:
        with ThreadPoolExecutor(max_workers=min(4, len(jobs))) as pool:
            list(pool.map(lambda job: job(), jobs))
    n_ok = sum(f.verifier_verdict == "confirmado" for f in candidates)
    log.info("verifier %s: %d/%d confirmados", doc.doc_code, n_ok, len(candidates))
    return candidates
