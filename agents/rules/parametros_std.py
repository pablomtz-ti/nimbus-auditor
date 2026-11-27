"""Tablas resumen de parámetros de las especificaciones («Parámetro | Valor | Requisito») frente al STD vigente.

Canal «cruzado» determinista: el valor declarado se compara con el StdParam equivalente y, si es MENOS
exigente, el defecto se ubica en el requisito citado («C2L-SEC-026 (§6.4)»), que es donde vive la obligación.
Valores múltiples «30 / 90 / 180 días» con etiqueta «(crítica / alta / media)» se emparejan por ámbito.
Más exigente que el STD NO es defecto.
"""
from __future__ import annotations

import re

from rag.corpus_rules import canonical_key, parse_value
from shared.schemas import Canal, Tipo

from ..std_comparator import is_violation
from .base import make_rule_finding, norm_id, rule
from .column_roles import normalize

CLAUSE_RE = re.compile(r"IS\.I\.OR\.2\d{2}")
SCOPES = re.compile(r"\(([^)]*/[^)]*)\)")
STOP = {"de", "del", "la", "las", "los", "el", "en", "por", "y", "a", "tras", "o"}


def _words(s: str) -> set[str]:
    return {w for w in re.findall(r"[a-z]+", normalize(s)) if w not in STOP and len(w) > 3}


def match_param(ctx, label: str, scope: str | None = None):
    """StdParam equivalente a una etiqueta: clave canónica; si no, solapamiento de palabras (+ ámbito)."""
    params = ctx.rules.std_params
    if scope is None and (p := params.get(canonical_key(label))):
        return p
    want = _words(label)
    best, best_score = None, 0
    for p in params.values():
        lw = _words(p.label)
        if scope and not any(normalize(scope)[:5] in w for w in lw | _words(p.scope or "")):
            continue
        score = len(want & lw)
        if score > best_score and score >= max(2, len(want) // 2):
            best, best_score = p, score
    return best


def expand(label: str, value: str) -> list[tuple[str, str | None, str]]:
    """[(etiqueta base, ámbito, valor)] — separa «(crítica / alta / media)» ↔ «30 / 90 / 180 días»."""
    m = SCOPES.search(label)
    if not m:
        return [(label, None, value)]
    scopes = [s.strip() for s in m.group(1).split("/")]
    vals = [v.strip() for v in value.split("/")]
    if len(scopes) != len(vals):
        return []
    unit = re.sub(r"^[\d.,\s]+", "", vals[-1])  # «180 días» → «días» para «30» y «90»
    base = SCOPES.sub("", label).strip()
    return [(base, s, v if re.search(r"[a-zA-Z]", v) else f"{v} {unit}") for s, v in zip(scopes, vals)]


@rule("parametros_std.tabla_resumen", requires={"parametro", "valor", "requisito"})
def tabla_resumen(doc, table, df, ctx):
    if not ctx.rules.std_params:
        return []
    reqs = {r.req_id: r for r in doc.requirements}
    out = []
    for _, row in df.iterrows():
        rid = norm_id(row["requisito"])
        req = reqs.get(rid)
        breaches = []
        for base, scope, val in expand(str(row["parametro"]), str(row["valor"])):
            p = match_param(ctx, base, scope)
            parsed = parse_value(val)
            if p is None or parsed is None:
                continue
            v, unit = parsed
            if is_violation(v, unit, p.value, p.unit, p.direction):
                breaches.append((val, p))
        if not breaches:
            continue
        sec = req.section_ref if req else None
        ubic = f"{rid} ({sec})" if sec else rid
        clause = next(iter(CLAUSE_RE.findall(req.text)), None) if req else None
        clause = clause or ("IS.I.OR.245" if "conservacion" in normalize(str(row["parametro"])) else "IS.I.OR.210")
        doc_vals = " / ".join(v for v, _ in breaches)
        std_vals = " / ".join(f"{p.value:g} {p.unit}" for _, p in breaches)
        out.append(make_rule_finding(
            doc, rule_id="parametros_std.tabla_resumen", ubicacion=ubic, tipo=Tipo.INCONSISTENCIA, clausula=clause,
            justificacion=f"{row['parametro']}: {doc_vals} frente a {std_vals} de {breaches[0][1].source_ref} "
                          "(menos exigente que el estándar vigente).",
            evidence_quote=f"{table.table_ref}: {row['parametro']} | {row['valor']} | {rid}", canal=Canal.CRUZADO,
            norm_refs=[breaches[0][1].source_ref], page=req.page if req else table.page))
    return out
