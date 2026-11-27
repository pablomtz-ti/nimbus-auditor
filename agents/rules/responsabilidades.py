"""Responsabilidades sin asignar en cualquier tabla con columna Responsable/Propietario (todas las familias).

Una fila con el responsable vacío («—», «pendiente»…) deja una tarea, un rol o una acción sin dueño:
  - tabla de seguimiento (tiene fecha límite o estado: acciones acordadas, planes) → IS.I.OR.260: las acciones
    de mejora y corrección deben tener responsable para poder completarse;
  - resto (roles de un procedimiento, medidas, controles) → IS.I.OR.210: las medidas de tratamiento deben
    asignarse a un responsable.
Se decide por la forma de la tabla, nunca por el documento. Las tablas de parámetros (parametro/valor) las
cubre `especificaciones.responsabilidad_sin_asignar`.
"""
from __future__ import annotations

from shared.schemas import Tipo

from .base import is_empty, loc, make_rule_finding, rule

TRACKING = {"fecha_limite", "estado"}


@rule("responsabilidades.sin_responsable", requires={"propietario"})
def sin_responsable(doc, table, df, ctx):
    if {"parametro", "valor"} <= set(df.columns):
        return []
    tracking = bool(TRACKING & set(df.columns))
    clause = "IS.I.OR.260" if tracking else "IS.I.OR.210"
    out = []
    for _, row in df.iterrows():
        if not is_empty(row["propietario"]):
            continue
        rid = str(row.get("id", "") or "").strip()
        first = str(row.iloc[0]).strip()
        if not (rid or first) or is_empty(first):
            continue
        label = rid or f"«{first}»"
        what = f"la acción {rid}" if tracking and rid else f"«{first}»"
        out.append(make_rule_finding(
            doc, rule_id="responsabilidades.sin_responsable", ubicacion=loc(doc, table, label),
            tipo=Tipo.COBERTURA, clausula=clause,
            justificacion=f"Nadie tiene asignada {what}: la columna Responsable está vacía, así que no hay quien "
                          "responda de su ejecución.",
            evidence_quote=" | ".join(str(v) for v in row.values)[:240], page=table.page))
    return out
