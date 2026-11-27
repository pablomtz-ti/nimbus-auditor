"""Auditor LLM de prosa: UNA llamada por documento (ARQUITECTURA.md §7.3, adaptado).

El documento completo cabe en contexto (≤ ~12k tokens) junto al texto IR de Part-IS (~7k): así el modelo ve
contradicciones entre apartados distantes y coberturas que faltan en todo el capítulo, cosa imposible por sección.

Salida → Finding(source="llm", status=REVISAR). El estado final lo deciden verifier + validator.
Filtros deterministas aquí: cita literal obligatoria (si no aparece en el documento → fuera), tipo y cláusula
normalizados, y nada que ya haya detectado una regla.
"""
from __future__ import annotations

import logging
import re
import unicodedata
from pathlib import Path

from pydantic import BaseModel

from shared.config import load_config
from shared.llm_gateway import get_gateway
from shared.schemas import NO_CLAUSE, Canal, Finding, ParsedDocument, Status, Tipo

log = logging.getLogger(__name__)
PROMPTS = Path(__file__).with_name("prompts")
MAX_DOC_CHARS = 150_000  # ~40k tokens: el documento entero cabe; si se recorta, se avisa (se pierde el final)
CLAUSE_RE = re.compile(r"IS\.I\.OR\.2\d{2}")
TIPOS = {t.value.lower(): t for t in Tipo}
REGISTER_FAMILIES = {"05_registros_operativos"}  # registros: prompt de tablas (fila a fila, fecha de corte)
BROKEN_REF = re.compile(r"referencia\s+rota|no\s+(?:figura|aparece|est[aá]|se\s+incluye)\s+(?:\w+\s+){0,4}"
                        r"(?:documentos?\s+de\s+referencia|lista\s+de\s+referencias|tabla\s+de\s+referencias)",
                        re.IGNORECASE)


class Candidate(BaseModel):
    ubicacion: str
    tipo: str
    clausula: str
    evidence_quote: str
    razon: str
    confidence: float = 0.5


class Candidates(BaseModel):
    items: list[Candidate] = []


def load_prompt(name: str) -> str:
    return (PROMPTS / f"{name}.txt").read_text(encoding="utf-8")


def _canon(s: str) -> str:
    """Normalización para comparar citas: sin acentos raros, comillas/guiones unificados, espacios colapsados."""
    s = unicodedata.normalize("NFKC", s or "")
    s = s.replace("«", '"').replace("»", '"').replace("“", '"').replace("”", '"').replace("’", "'")
    s = re.sub(r"[‐-―−]", "-", s)
    s = re.sub(r"(?<=[A-Z0-9])-\s+(?=[A-Z0-9])", "-", s)
    return re.sub(r"\s+", " ", s).strip().lower()


def quote_in_doc(quote: str, doc_canon: str) -> bool:
    q = _canon(quote).strip(' ".…')
    if len(q) < 8:
        return False
    if q in doc_canon:
        return True
    # citas con «…» intermedio: cada trozo debe aparecer
    parts = [p.strip(' ".') for p in re.split(r"\.\.\.|…", q) if len(p.strip()) >= 8]
    if parts and all(p in doc_canon for p in parts):
        return True
    # fila de tabla citada celda a celda («VUL-2026-071 | Crítica | 2026-03-02»): cada celda debe estar en el
    # documento y al menos una ser larga (un ID o una fecha), para que «Sí | No» no valga como cita
    cells = [c.strip(' ".') for c in q.split("|") if c.strip(' ".')]
    return len(cells) >= 2 and any(len(c) >= 8 for c in cells) and all(c in doc_canon for c in cells)


def std_params_text(ctx) -> str:
    """Parámetros del STD vigente con su TEXTO LITERAL (los matices y los no numéricos los pierde la
    normalización). Si no hay STD en el contexto, el formato numérico de CorpusRules."""
    cached = getattr(ctx, "_std_text", None)
    if cached is not None:
        return cached
    text = ""
    docs = getattr(ctx, "docs", None)
    if docs:
        from rag.corpus_rules import std_literal_rows, vigente_std

        if std := vigente_std(list(docs.values()), ctx.rules):
            text = "\n".join(std_literal_rows(std))
    if not text:
        text = "\n".join(
            f"- {p.label}: {p.value:g} {p.unit} ({'máximo' if p.direction == 'max' else 'mínimo'}) [{p.source_ref}]"
            for p in ctx.rules.std_params.values()) or "(no disponibles)"
    try:
        ctx._std_text = text  # se calcula una vez por ejecución
    except AttributeError:
        pass
    return text


def norm_text(ctx, clause_ids: list[str] | None = None) -> str:
    ids = clause_ids or sorted(ctx.norm)
    return "\n\n".join(f"{cid} {ctx.norm[cid].title}\n{ctx.norm[cid].text}" for cid in ids if cid in ctx.norm) \
        or "(texto normativo no disponible)"


def doc_text(doc: ParsedDocument) -> str:
    """Markdown del documento para el LLM, con aviso si supera MAX_DOC_CHARS (lo que sobra no lo ve nadie)."""
    if len(doc.markdown) > MAX_DOC_CHARS:
        log.warning("%s: %d caracteres > MAX_DOC_CHARS=%d; el LLM no verá el final del documento",
                    doc.doc_code, len(doc.markdown), MAX_DOC_CHARS)
    return doc.markdown[:MAX_DOC_CHARS]


def _context(doc: ParsedDocument, ctx) -> str:
    """Documento completo (por defecto) o solo fragmentos del RAG (AGENT_CONTEXT=rag, experimento)."""
    from . import rag_context

    return rag_context.auditor_context(doc, ctx) if rag_context.mode() == "rag" else doc_text(doc)


def req_index(doc: ParsedDocument) -> str:
    return ", ".join(f"{r.req_id} ({r.section_ref})" if r.section_ref else r.req_id for r in doc.requirements) or "(sin requisitos con ID)"


def _tipo(raw: str) -> Tipo | None:
    k = raw.strip().strip('"').lower()
    return TIPOS.get(k) or next((t for name, t in TIPOS.items() if k.startswith(name[:8])), None)


def _clause(raw: str, tipo: Tipo) -> str | None:
    if m := CLAUSE_RE.search(raw or ""):
        return m.group(0)
    if tipo == Tipo.TRAZABILIDAD and raw.strip() in ("—", "-", "–", ""):
        return NO_CLAUSE
    return None


def to_findings(doc: ParsedDocument, cands: list[Candidate], model: str, known_keys: set[str]) -> list[Finding]:
    from shared.puntuar import claves

    doc_canon = _canon(doc.markdown + "\n" + "\n".join(r.text for r in doc.requirements))
    out: list[Finding] = []
    for c in cands:
        tipo = _tipo(c.tipo)
        clause = _clause(c.clausula, tipo) if tipo else None
        if tipo is None or clause is None:
            log.debug("%s: candidato descartado (tipo/cláusula): %s", doc.doc_code, c)
            continue
        if tipo == Tipo.TRAZABILIDAD and BROKEN_REF.search(f"{c.razon} {c.ubicacion}"):
            # «X no figura en los documentos de referencia»: se comprueba con código (requisitos.referencia_rota);
            # el LLM suele no ver la tabla de referencias completa o confunde citas → no se acepta su versión
            log.debug("%s: referencia rota del LLM descartada (la decide la regla): %s", doc.doc_code, c.razon[:80])
            continue
        if not quote_in_doc(c.evidence_quote, doc_canon):
            log.debug("%s: cita no literal: %r", doc.doc_code, c.evidence_quote[:80])
            continue
        esp, _ = claves(c.ubicacion)
        if esp and esp <= known_keys:  # ya lo encontró una regla
            continue
        out.append(Finding(
            documento=doc.doc_code, ubicacion=re.sub(r"\s+", " ", c.ubicacion).strip(), tipo=tipo, clausula=clause,
            justificacion=c.razon.strip()[:300] or c.evidence_quote[:300], canal=Canal.PROSA, source="llm",
            evidence_quote=c.evidence_quote.strip(), norm_refs=[clause] if clause != NO_CLAUSE else [],
            confidence=max(0.0, min(1.0, float(c.confidence))), auditor_model=model, status=Status.REVISAR))
    return out


def audit(doc: ParsedDocument, ctx, pool: str = "REASONING", known: list[Finding] | None = None) -> list[Finding]:
    from shared.puntuar import claves

    known = known or []
    max_n = load_config().thresholds.max_llm_findings_per_doc
    known_txt = "\n".join(f"- {f.ubicacion} · {f.tipo.value} · {f.clausula}" for f in known if f.status != Status.DESCARTADO) or "(ninguno)"
    prompt = load_prompt("doc_audit_registro" if doc.family in REGISTER_FAMILIES else "doc_audit_documento")
    ref = doc.cutoff_date or doc.doc_date
    for k, v in {
        "doc_code": doc.doc_code, "version": doc.version or "—", "family": doc.family,
        "ref_date": ref.isoformat() if ref else "(no indicada: no afirmes vencimientos)",
        "std_version": ctx.rules.std_version or "—", "max_findings": str(max_n),
        "std_params": std_params_text(ctx), "norm_text": norm_text(ctx), "req_index": req_index(doc),
        "known": known_txt, "doc_text": _context(doc, ctx),
    }.items():
        prompt = prompt.replace("{" + k + "}", v)
    res = get_gateway().chat(pool, [{"role": "user", "content": prompt}], schema=Candidates, max_tokens=6000, timeout=180)
    known_keys = set().union(*(claves(f.ubicacion)[0] for f in known)) if known else set()
    found = to_findings(doc, res.parsed.items if res.parsed else [], res.model, known_keys)
    log.info("doc_auditor %s: %d candidatos → %d tras filtros (%s, %d ms%s)", doc.doc_code,
             len(res.parsed.items) if res.parsed else 0, len(found), res.model, res.latency_ms, ", caché" if res.cached else "")
    return found
