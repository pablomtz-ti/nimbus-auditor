"""JOSE · agents/. API pública:

    build_context(docs, rules, norm) -> CorpusContext
    audit_document(doc, ctx, opts) -> list[Finding]
"""
from .context import CorpusContext, build_context
from .pipeline import AuditOptions, audit_document

__all__ = ["AuditOptions", "CorpusContext", "audit_document", "build_context"]
