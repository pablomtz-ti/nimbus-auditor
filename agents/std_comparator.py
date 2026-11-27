"""Comparador de parámetros STD (ARQUITECTURA.md §7.2) — canal «cruzado» de las especificaciones.

1. Solo requisitos con cifras con unidad («2 horas», «cada 24 meses», «TLS 1.0»): filtro determinista barato.
2. LLM FAST (JSON, una llamada por documento): requisito → ParamMention (param_key del catálogo del STD).
3. Python normaliza unidades y compara con StdParam.direction: defecto SOLO si es menos exigente.
   La cita debe aparecer literal en el requisito y contener el valor: sin eso no se afirma nada.
La extracción es LLM pero la decisión es determinista → se emite como regla (no pasa por el verificador).
"""
from __future__ import annotations

import logging
import re
from typing import Literal

from pydantic import AliasChoices, BaseModel, Field, field_validator

from shared.schemas import Canal, Finding, ParsedDocument, Status, Tipo

log = logging.getLogger(__name__)
UNIT_TO_MIN = {"min": 1, "h": 60, "d": 1440, "mes": 43800, "año": 525600}
FAMILIES = ("00_", "01_", "02_", "03_", "04_", "07_")


Unit = Literal["min", "h", "d", "mes", "año", "%", "caracteres", "version", "otro"]
_UNIT_ALIASES = {"minutos": "min", "minuto": "min", "horas": "h", "hora": "h", "dias": "d", "días": "d", "día": "d",
                 "dia": "d", "meses": "mes", "años": "año", "anos": "año", "año(s)": "año", "versión": "version"}


class ParamMention(BaseModel):
    """Tolerante con modelos que traducen las claves («location», «key»…) o las unidades («horas»)."""

    ubicacion: str = Field(validation_alias=AliasChoices("ubicacion", "ubicación", "location", "id", "req_id"))
    param_key: str = Field(validation_alias=AliasChoices("param_key", "key", "parameter", "param"))
    value: float
    unit: Unit
    quote: str = Field(default="", validation_alias=AliasChoices("quote", "cita", "text"))

    @field_validator("unit", mode="before")
    @classmethod
    def _unit(cls, v):
        v = str(v or "").strip().lower()
        return _UNIT_ALIASES.get(v, v if v in Unit.__args__ else "otro")


class ParamMentions(BaseModel):
    items: list[ParamMention] = []


def to_common(value: float, unit: str) -> float | None:
    f = UNIT_TO_MIN.get(unit)
    return value * f if f else None


def is_violation(doc_value: float, doc_unit: str, std_value: float, std_unit: str, direction: str) -> bool:
    if doc_unit in UNIT_TO_MIN and std_unit in UNIT_TO_MIN:
        a, b = to_common(doc_value, doc_unit), to_common(std_value, std_unit)
    elif doc_unit == std_unit:
        a, b = doc_value, std_value
    else:
        return False  # unidades incomparables → no se afirma nada
    return {"max": a > b, "min": a < b, "eq": a != b}[direction]


def _candidates(doc: ParsedDocument) -> list:
    from .rules.especificaciones import _quantities

    out = []
    for r in doc.requirements:
        body = re.split(r"\bTipo\s*:", r.text, maxsplit=1)[0]
        if _quantities(body):
            out.append((r, body))
    return out


def compare(doc: ParsedDocument, ctx) -> list[Finding]:
    from shared.config import load_config
    from shared.llm_gateway import get_gateway

    from .doc_auditor import _canon, load_prompt

    params = ctx.rules.std_params
    if not params or not doc.family.startswith(FAMILIES):
        return []
    cands = _candidates(doc)
    if not cands:
        return []
    catalog = "\n".join(f"- {k}: {p.label} (STD: {p.value:g} {p.unit}, {'máximo' if p.direction == 'max' else 'mínimo'})"
                        for k, p in params.items())
    text = "\n".join(f"{r.req_id} ({r.section_ref}): {body.strip()}" for r, body in cands)
    prompt = load_prompt("std_extract").replace("{param_catalog}", catalog).replace("{text}", text)
    res = get_gateway().chat("FAST", [{"role": "user", "content": prompt}], schema=ParamMentions, max_tokens=4000,
                             timeout=120)
    by_id = {r.req_id: (r, body) for r, body in cands}
    out: list[Finding] = []
    for m in res.parsed.items if res.parsed else []:
        rid = next(iter(re.findall(r"[A-Z0-9]{2,4}-SEC-\d{3}|SEC-REQ-\d{3}", m.ubicacion)), None)
        p = params.get(m.param_key)
        if rid not in by_id or p is None:
            continue
        req, body = by_id[rid]
        q = _canon(m.quote)
        num = f"{m.value:g}".replace(".", r"[.,]")
        if len(q) < 4 or q not in _canon(body) or not re.search(rf"(?<![\d.,]){num}(?![\d])", m.quote):
            continue  # cita inventada o sin el valor: no se afirma
        if not is_violation(m.value, m.unit, p.value, p.unit, p.direction):
            continue
        clause = next(iter(req.cited_clauses), None) or next(iter(re.findall(r"IS\.I\.OR\.2\d{2}", req.text)), "IS.I.OR.210")
        ubic = f"{rid} ({req.section_ref})" if req.section_ref else rid
        out.append(Finding(
            documento=doc.doc_code, ubicacion=ubic, tipo=Tipo.INCONSISTENCIA, clausula=clause,
            justificacion=f"{p.label}: {m.value:g} {m.unit} frente a {p.value:g} {p.unit} de {p.source_ref} "
                          "(menos exigente que el estándar vigente)."[:300],
            canal=Canal.CRUZADO, source="rule", source_rule="std_comparator", evidence_quote=m.quote.strip(),
            evidence_page=req.page, norm_refs=[p.source_ref], confidence=load_config().thresholds.rule_confidence - 0.05,
            auditor_model=res.model, status=Status.DEFECTO))
    log.info("std_comparator %s: %d requisitos con cifras → %d menciones → %d defectos (%s)", doc.doc_code,
             len(cands), len(res.parsed.items) if res.parsed else 0, len(out), res.model)
    return out
