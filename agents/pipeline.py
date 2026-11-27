"""audit_document(): reglas → comparador STD → auditor LLM → visión → verificador (ARQUITECTURA.md §2, fase 3)."""
from __future__ import annotations

import logging
from dataclasses import dataclass

from shared.schemas import Finding, ParsedDocument
from shared.timing import timed

from . import doc_auditor, rule_guard, std_comparator, verifier, vision_auditor
from .context import CorpusContext
from .rules import run_rules

log = logging.getLogger(__name__)

# Familias sin auditor LLM (solo reglas deterministas). Vacío: los registros también pasan por el LLM con su propio
# prompt (doc_audit_registro), porque un registro sin regla o con cabeceras nuevas quedaba sin auditar (prueba
# sintética del 26-nov: REG-VUL con cabeceras sinónimas y REG-SES nuevo → 0/11). Lo ya detectado por reglas se pasa
# como «known» y el verificador + τ filtran.
RULES_ONLY_FAMILIES: set[str] = set()


@dataclass
class AuditOptions:
    llm: bool = True
    vision: bool = True
    verify: bool = True
    verify_only_below: float | None = None  # verificación ligera: solo conf < X
    auditor_pool: str = "REASONING"


def _safe(step: str, fn, *args) -> list[Finding]:
    """Un paso que falla no tumba el documento: se registra y seguimos."""
    try:
        return fn(*args) or []
    except NotImplementedError:
        return []
    except Exception as e:  # noqa: BLE001
        log.warning("%s falló: %r", step, e)
        return []


def audit_document(doc: ParsedDocument, ctx: CorpusContext, opts: AuditOptions) -> list[Finding]:
    findings: list[Finding] = []
    with timed("rules", doc=doc.doc_code):
        findings += _safe("rules", run_rules, doc, ctx)
    with timed("rule_guard", doc=doc.doc_code):  # reglas que saltan en masa: premisa verificada antes de publicar
        findings = _safe("rule_guard", rule_guard.guard, findings, doc, ctx, opts.llm) or findings

    if opts.llm:
        with timed("std_comparator", doc=doc.doc_code):
            findings += _safe("std_comparator", std_comparator.compare, doc, ctx)

        candidates: list[Finding] = []
        if doc.family not in RULES_ONLY_FAMILIES:
            with timed("doc_auditor", doc=doc.doc_code):
                candidates += _safe("doc_auditor", doc_auditor.audit, doc, ctx, opts.auditor_pool, findings)
        if opts.vision and doc.figures:
            with timed("vision", doc=doc.doc_code):
                candidates += _safe("vision", vision_auditor.audit, doc, ctx)

        if opts.verify and candidates:
            with timed("verifier", doc=doc.doc_code, n=len(candidates)):
                candidates = verifier.verify(candidates, doc, ctx, only_below=opts.verify_only_below)
        findings += candidates
    return findings
