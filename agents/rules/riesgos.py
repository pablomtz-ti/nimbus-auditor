"""Registros de riesgos (EVR-*, tablas de riesgos de los SRS). IS.I.OR.205 (evaluación) / .210 (tratamiento).

- Nivel mal calculado: P×I frente a los umbrales del STD (riesgo_umbral_alto / riesgo_umbral_medio).
- Riesgo residual superior al inherente.
- Riesgo de nivel Alto sin tratamiento («No aceptables sin tratamiento», STD plan_riesgos_altos).
- Activo del riesgo que no figura en el inventario de activos del propio documento.
"""
from __future__ import annotations

import re

from shared.schemas import Tipo

from .base import is_empty, loc, make_rule_finding, norm_id, rule, std, typed_tables
from .column_roles import normalize, parse_numbers

LEVELS = {"bajo": 0, "medio": 1, "alto": 2, "critico": 3, "muy alto": 3}
NO_TREATMENT = re.compile(r"ningun|asumid|aceptad|sin tratamiento|no se trata", re.IGNORECASE)


def _level(v) -> int | None:
    n = normalize(str(v))
    for name, rank in sorted(LEVELS.items(), key=lambda x: -len(x[0])):
        if n.startswith(name):
            return rank
    return None


def _name(rank: int) -> str:
    return {0: "Bajo", 1: "Medio", 2: "Alto", 3: "Crítico"}[rank]


def _f(doc, table, rid_value, rule_id, tipo, clausula, just, quote):
    return make_rule_finding(doc, rule_id=rule_id, ubicacion=loc(doc, table, norm_id(rid_value)), tipo=tipo,
                             clausula=clausula, justificacion=just, evidence_quote=quote, page=table.page)


@rule("riesgos.registro", requires={"id", "probabilidad", "impacto"})
def registro(doc, table, df, ctx):
    hi, mid = std(ctx, "riesgo_umbral_alto"), std(ctx, "riesgo_umbral_medio")
    p, i_ = parse_numbers(df["probabilidad"]), parse_numbers(df["impacto"])
    inventory = _inventory(doc, table)
    out = []
    for k, row in df.iterrows():
        rid = str(row["id"])
        lvl = _level(row.get("nivel", ""))
        if hi is not None and mid is not None and p[k] == p[k] and i_[k] == i_[k] and lvl is not None:
            score = p[k] * i_[k]
            expected = 2 if score >= hi.value else 1 if score >= mid.value else 0
            if expected != lvl:
                out.append(_f(doc, table, rid, "riesgos.nivel_mal_calculado", Tipo.INCONSISTENCIA, "IS.I.OR.205",
                              f"Nivel de riesgo mal calculado: P={p[k]:g} × I={i_[k]:g} = {score:g} corresponde a "
                              f"{_name(expected)} según el criterio de {hi.source_ref}, pero figura como {_name(lvl)}.",
                              f"{norm_id(rid)} | P {p[k]:g} | I {i_[k]:g} | {row['nivel']}"))
                continue
        res = _level(row.get("residual", ""))
        if lvl is not None and res is not None and res > lvl:
            out.append(_f(doc, table, rid, "riesgos.residual_supera_inherente", Tipo.INCONSISTENCIA, "IS.I.OR.210",
                          f"El riesgo residual ({_name(res)}) supera al riesgo inherente ({_name(lvl)}).",
                          f"{norm_id(rid)} | nivel {row['nivel']} | residual {row['residual']}"))
            continue
        if lvl is not None and lvl >= 2 and "tratamiento" in row and \
                (is_empty(row["tratamiento"]) or NO_TREATMENT.search(str(row["tratamiento"]))):
            out.append(_f(doc, table, rid, "riesgos.alto_sin_tratamiento", Tipo.NO_CUMPLE, "IS.I.OR.210",
                          "Riesgo de nivel Alto sin tratamiento, asumido sin plan"
                          + (f" ({std(ctx, 'plan_riesgos_altos').source_ref}: no aceptables sin tratamiento)."
                             if std(ctx, "plan_riesgos_altos") else "."),
                          f"{norm_id(rid)} | {row['nivel']} | {row['tratamiento']}"))
            continue
        asset = normalize(str(row.get("activo", "")))
        # no inventariado Y sin ninguna otra mención en el documento (los activos «reales» se citan en el texto)
        if inventory and asset and asset not in inventory and normalize(doc.markdown).count(asset) <= 1:
            out.append(_f(doc, table, rid, "riesgos.activo_no_inventariado", Tipo.TRAZABILIDAD, "IS.I.OR.205",
                          f"El riesgo se refiere al activo «{row['activo']}», que no figura en el inventario de activos evaluados.",
                          f"{norm_id(rid)} | {row['activo']}"))
    return out


_COUNT_COL = re.compile(r"n[uú]mero|^n\.?\s*[ºo°]|cantidad|^total|recuento|riesgos$", re.IGNORECASE)


def _summary_counts(doc, risk_table) -> tuple[object, dict[int, int], dict[int, str]] | None:
    """Tabla resumen «riesgos por nivel» del mismo documento → (tabla, {nivel: nº declarado}, {nivel: literal})."""
    for t in doc.tables:
        if t is risk_table or len(t.rows) > 8 or len(t.columns) < 2:
            continue
        lvl_col = next((c for c in t.columns if normalize(c).startswith("nivel")), None)
        cnt_col = next((c for c in t.columns if c != lvl_col and _COUNT_COL.search(c.strip())), None)
        if not (lvl_col and cnt_col):
            continue
        counts, raw = {}, {}
        for r in t.rows:
            rank, m = _level(r.get(lvl_col, "")), re.search(r"\d+", str(r.get(cnt_col, "")))
            n = float(m.group()) if m else float("nan")
            if rank is not None and n == n:  # n == n: no es NaN
                counts[rank], raw[rank] = int(n), str(r.get(lvl_col, "")).strip()
        if len(counts) >= 2:
            return t, counts, raw
    return None


@rule("riesgos.resumen_vs_registro", requires={"id", "probabilidad", "impacto", "nivel"})
def resumen_vs_registro(doc, table, df, ctx):
    """El resumen por nivel declara un nº de riesgos distinto del que contiene el registro (columna Nivel)."""
    found = _summary_counts(doc, table)
    if not found:
        return []
    summary, declared, raw = found
    actual: dict[int, int] = {}
    for v in df["nivel"]:
        if (rank := _level(v)) is not None:
            actual[rank] = actual.get(rank, 0) + 1
    diff = [k for k in sorted(declared, reverse=True) if declared[k] != actual.get(k, 0)]
    if not diff:
        return []
    names = [raw.get(k, _name(k)).lower() for k in diff]
    decl = ", ".join(f"{declared[k]} {n}" for k, n in zip(diff, names))
    real = ", ".join(f"{actual.get(k, 0)} {n}" for k, n in zip(diff, names))
    head = f"{summary.table_ref} ({summary.section_ref})" if summary.section_ref else summary.table_ref
    return [make_rule_finding(
        doc, rule_id="riesgos.resumen_vs_registro", ubicacion=f"{head} ↔ registro de riesgos",
        tipo=Tipo.INCONSISTENCIA, clausula="IS.I.OR.205",
        justificacion=f"El resumen ({summary.table_ref}) declara {decl}; el registro ({table.table_ref}) contiene "
                      f"{real} según la columna Nivel.",
        evidence_quote=" | ".join(f"{raw[k]}: {declared[k]}" for k in sorted(declared, reverse=True)),
        page=summary.page)]


def _inventory(doc, risk_table) -> set[str]:
    """Activos del inventario del mismo documento (tabla con id + activo y sin probabilidad)."""
    for t, df, roles in typed_tables(doc):
        if t is risk_table or "probabilidad" in roles:
            continue
        if {"id", "activo"} <= roles:
            return {normalize(str(v)) for v in df["activo"] if not is_empty(v)}
    return set()
