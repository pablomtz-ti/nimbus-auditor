"""Registros de hallazgos de auditoría interna (09_auditorias_y_revision): seguimiento de no conformidades.

Por firma de columnas (id + cierre/estado), sin depender del documento concreto:
  - hallazgo ABIERTO con la fecha límite anterior a la fecha de corte, o con el estado «…plazo vencido» →
    No cumple (IS.I.OR.260: las acciones correctivas deben completarse en plazo).
  - hallazgo CERRADO (estado «Cerrado» o fecha de cierre) sin evidencia de cierre → No cumple (IS.I.OR.260;
    STD: «Cierre de acciones correctivas: con evidencia verificada»).
Las observaciones (sin fecha límite ni cierre) no se evalúan.
"""
from __future__ import annotations

import pandas as pd

from shared.schemas import Tipo

from .base import fmt_dt, is_empty, loc, make_rule_finding, reference_date, rule
from .column_roles import normalize, parse_dates

FAMILY = {"09_auditorias_y_revision"}
CLAUSE = "IS.I.OR.260"


def _status(row) -> str:
    """«abierto» / «cerrado» / "" a partir del estado o de la columna de cierre.

    Sin columna de estado, una fecha de cierre vacía («—») significa que el hallazgo sigue abierto. Las
    observaciones sin fecha límite no se ven afectadas: `hallazgo_abierto_vencido` exige un plazo vencido.
    """
    for col in ("estado", "fecha_cierre"):
        v = normalize(str(row.get(col, "") or ""))
        if v.startswith("abiert"):
            return "abierto"
        if v.startswith("cerrad"):
            return "cerrado"
    if "estado" not in row.index and "fecha_cierre" in row.index and is_empty(row["fecha_cierre"]):
        return "abierto"
    return ""


@rule("auditorias.hallazgo_abierto_vencido", requires={"id"}, families=FAMILY)
def hallazgo_abierto_vencido(doc, table, df, ctx):
    if not ({"estado", "fecha_cierre"} & set(df.columns)):
        return []
    ref = reference_date(doc)
    limits = parse_dates(df["fecha_limite"]) if "fecha_limite" in df.columns else pd.Series([pd.NaT] * len(df))
    out = []
    for (_, row), limit in zip(df.iterrows(), limits, strict=True):
        hid = str(row["id"]).strip()
        if not hid or _status(row) != "abierto":
            continue
        state = str(row.get("estado", "") or row.get("fecha_cierre", "")).strip()
        overdue_by_date = ref is not None and not pd.isna(limit) and limit.date() < ref
        if not (overdue_by_date or "vencid" in normalize(state)):
            continue
        why = (f"fecha límite {fmt_dt(limit)} anterior a la fecha de corte {ref.isoformat()}" if overdue_by_date
               else f"estado «{state}»")
        out.append(make_rule_finding(
            doc, rule_id="auditorias.hallazgo_abierto_vencido", ubicacion=loc(doc, table, hid), tipo=Tipo.NO_CUMPLE,
            clausula=CLAUSE, evidence_quote=f"{hid} | {state}" + (f" | límite {fmt_dt(limit)}" if not pd.isna(limit) else ""),
            justificacion=f"El hallazgo {hid} sigue abierto con el plazo de corrección vencido ({why}).",
            page=table.page))
    return out


@rule("auditorias.cerrado_sin_evidencia", requires={"id", "evidencia"}, families=FAMILY)
def cerrado_sin_evidencia(doc, table, df, ctx):
    closed_dates = parse_dates(df["fecha_cierre"]) if "fecha_cierre" in df.columns else pd.Series([pd.NaT] * len(df))
    out = []
    for (_, row), closed in zip(df.iterrows(), closed_dates, strict=True):
        hid = str(row["id"]).strip()
        is_closed = _status(row) == "cerrado" or not pd.isna(closed)
        if not hid or not is_closed or not is_empty(row["evidencia"]):
            continue
        when = f" el {fmt_dt(closed)}" if not pd.isna(closed) else ""
        out.append(make_rule_finding(
            doc, rule_id="auditorias.cerrado_sin_evidencia", ubicacion=loc(doc, table, hid), tipo=Tipo.NO_CUMPLE,
            clausula=CLAUSE, evidence_quote=f"{hid} | cerrado{when} | evidencia: {str(row['evidencia']).strip()}",
            justificacion=(f"El hallazgo {hid} figura cerrado{when} sin evidencia de cierre; el STD exige cerrar las "
                           f"acciones correctivas con evidencia verificada."),
            page=table.page))
    return out
