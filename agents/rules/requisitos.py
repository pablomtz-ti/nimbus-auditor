"""Reglas sobre los REQUISITOS de una especificación (sin tabla; requires=None).

- Obligación redactada como recomendación («se recomienda», «debería», «en la medida de lo posible»):
  no es exigible → No cumple, cláusula del propio requisito.
- Requisito sin método de verificación («Verif.: —») → No verificable.
- Referencia cruzada rota: cita un ID con el patrón del documento que no existe en ningún documento → «—».
- ID duplicado: el mismo ID define dos requisitos en apartados distintos → «—».
"""
from __future__ import annotations

import re

from shared.schemas import NO_CLAUSE, Canal, Tipo

from .base import make_rule_finding, rule

RECOMMENDATION = re.compile(r"\bse recomienda\b|\bdeber[ií]a\b|\ben la medida de lo posible\b|\bcuando sea posible\b"
                            r"|\bes recomendable\b", re.IGNORECASE)
VERIF = re.compile(r"Verif(?:icaci[oó]n)?\.?\s*:\s*([^.·]*)", re.IGNORECASE)
NO_METHOD = {"", "—", "-", "–", "n/a", "na", "ninguno", "no aplica"}
CLAUSE = re.compile(r"IS\.I\.OR\.2\d{2}")
REQ_PATTERNS = [re.compile(r"\b[A-Z0-9]{2,4}-SEC-\d{3}\b"), re.compile(r"\bSEC-REQ-\d{3}\b")]


def _obligation(text: str) -> str:
    return re.split(r"\bTipo\s*:", text, maxsplit=1)[0]


def _ubic(req) -> str:
    return f"{req.req_id} ({req.section_ref})" if req.section_ref else req.req_id


def _clause(req, default="IS.I.OR.210") -> str:
    return next(iter(req.cited_clauses), None) or next(iter(CLAUSE.findall(req.text)), default)


@rule("requisitos.redaccion", requires=None, families={"00_nucleo", "01_especificaciones", "07_interfaces"})
def redaccion(doc, table, df, ctx):
    out = []
    for req in doc.requirements:
        body = _obligation(req.text)
        if m := RECOMMENDATION.search(body):
            out.append(make_rule_finding(
                doc, rule_id="requisitos.recomendacion", ubicacion=_ubic(req), tipo=Tipo.NO_CUMPLE, clausula=_clause(req),
                justificacion=f"Un control obligatorio se formula como recomendación («{m.group(0)}»), por lo que no es exigible.",
                evidence_quote=body.strip()[:240], canal=Canal.PROSA, page=req.page))
            continue
        v = VERIF.search(req.text)
        if v and v.group(1).strip().lower() in NO_METHOD:
            out.append(make_rule_finding(
                doc, rule_id="requisitos.sin_verificacion", ubicacion=_ubic(req), tipo=Tipo.NO_VERIFICABLE,
                clausula=_clause(req),
                justificacion="Requisito genérico, sin criterio medible ni método de verificación (Verif.: —).",
                evidence_quote=req.text.strip()[:240], canal=Canal.PROSA, page=req.page))
    return out


@rule("requisitos.trazabilidad", requires=None, families={"00_nucleo", "01_especificaciones", "07_interfaces"})
def trazabilidad(doc, table, df, ctx):
    defined = {r.req_id for r in doc.requirements}
    if not defined:
        return []
    out = []
    # referencias rotas
    for req in doc.requirements:
        for pat in REQ_PATTERNS:
            for ref in sorted(set(pat.findall(_obligation(req.text))) - {req.req_id}):
                if not pat.match(req.req_id):  # solo IDs con el MISMO patrón que los del documento
                    continue
                if ref in defined or ctx.id_index.get(ref, []) not in ([], [doc.doc_code]) or _is_doc_code(ref, ctx):
                    continue
                out.append(make_rule_finding(
                    doc, rule_id="requisitos.referencia_rota", ubicacion=_ubic(req), tipo=Tipo.TRAZABILIDAD,
                    clausula=NO_CLAUSE,
                    justificacion=f"Referencia cruzada rota: remite a {ref}, que no existe en el documento.",
                    evidence_quote=_obligation(req.text).strip()[:240], canal=Canal.PROSA, page=req.page))
    # IDs duplicados (el contrato deduplica requirements: se buscan las definiciones en las secciones)
    where: dict[str, list[str]] = {}
    for s in doc.sections:
        for rid in set(re.findall(r"(?m)^\s*((?:[A-Z0-9]{2,4}-SEC-\d{3}|SEC-REQ-\d{3}))\s*[—–-]\s", s.text)):
            where.setdefault(rid, []).append(s.ref)
    for rid, secs in sorted(where.items()):
        secs = list(dict.fromkeys(secs))
        if len(secs) > 1 and rid in defined:
            out.append(make_rule_finding(
                doc, rule_id="requisitos.id_duplicado", ubicacion=f"{rid} ({' y '.join(secs)})", tipo=Tipo.TRAZABILIDAD,
                clausula=NO_CLAUSE,
                justificacion=f"Identificador duplicado: {rid} se asigna a requisitos distintos en {' y '.join(secs)}, "
                              "lo que rompe la trazabilidad.",
                evidence_quote=f"{rid} definido en {', '.join(secs)}", canal=Canal.PROSA))
    return out


def _is_doc_code(ref: str, ctx) -> bool:
    return ref in ctx.docs or ref in ctx.rules.master_list
