"""Tipo de cada columna de las tablas de contenido y valor normalizado de cada celda (determinista).

Las celdas literales no se tocan (`TableRecord.rows`); los valores tipados van aparte
(`TableRecord.typed_rows`) para que las reglas de los agentes comparen fechas y plazos sin
volver a interpretar texto: «2026-04-26» → fecha, «30 días» → {valor: 30, unidad: d}, «Sí» → true.

Tipo de columna = el que cumplen ≥ 70 % de sus celdas no vacías (sin contar «—»). Si ninguno
llega, la columna es «texto» y no se normaliza.
"""
from __future__ import annotations

import re
import unicodedata
from typing import Any

from .layout import clean
from .models import DocumentRecord, TableRecord
from .structure import clauses_in, numeric_values

MIN_SHARE = 0.7
EMPTY = {"", "—", "-", "–", "n/a", "na", "s/d", "sin dato"}
ISO = re.compile(r"^\d{4}-\d{2}-\d{2}$")
NUMBER = re.compile(r"^-?\d+(?:[.,]\d+)?\s*%?$")
PERSON = re.compile(r"^[A-ZÁÉÍÓÚÑ1lI]\.\s?[A-ZÁÉÍÓÚÑ][a-záéíóúñü]+(?:[ -][A-ZÁÉÍÓÚÑ][a-záéíóúñü]+)*(?:\s*\([^)]{1,30}\))?$")
YES = {"si", "sí", "yes"}
NO = {"no"}
STATES = ["abierto", "abierta", "cerrado", "cerrada", "en plazo", "vencido", "vencida", "pendiente", "completado",
          "completada", "en curso", "planificado", "planificada", "aprobado", "aprobada", "vigente", "sustituido",
          "obsoleto", "conforme", "no conforme", "presentada", "no presentada", "presente", "presentes", "ausente",
          "activa", "activo", "inactiva", "inactivo", "revocada", "revocado", "caducada", "caducado", "expirado",
          "realizada", "realizado", "no realizada", "aceptado", "rechazado", "superada", "fallida", "correcta",
          "en revisión", "notificado", "no notificado", "implantado", "parcial", "no implantado"]
_STATE_RX = re.compile(r"^(" + "|".join(sorted(map(re.escape, STATES), key=len, reverse=True)) + r")\b")


def _fold(s: str) -> str:
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower().strip()


def _is_empty(s: str) -> bool:
    return clean(s).lower() in EMPTY


# ------------------------------------------------------------------ valor de una celda por tipo
def as_fecha(s: str) -> str | None:
    s = clean(s)
    return s if ISO.match(s) else None


def as_plazo(s: str) -> dict | None:
    s = clean(s)
    if len(s) > 60:
        return None
    vals = numeric_values(s)
    if len(vals) != 1:
        return None
    v = vals[0]
    return {"valor": v.value, "unidad": v.unit, "raw": s}


def as_booleano(s: str) -> bool | None:
    f = _fold(clean(s)).rstrip(".")
    return True if f in YES else False if f in NO else None


def as_numero(s: str) -> float | None:
    s = clean(s)
    if not NUMBER.match(s):
        return None
    return float(s.rstrip("%").strip().replace(",", "."))


def as_clausula(s: str) -> str | None:
    s = clean(s)
    if len(s) > 30:
        return None
    cl = clauses_in(s)
    return cl[0] if len(cl) == 1 else None


def as_estado(s: str) -> str | None:
    m = _STATE_RX.match(clean(s).lower())
    return m.group(1) if m else None


def as_persona(s: str) -> str | None:
    s = clean(s)
    return s if PERSON.match(s) else None


PARSERS = {"fecha": as_fecha, "plazo": as_plazo, "booleano": as_booleano, "numero": as_numero,
           "clausula": as_clausula, "estado": as_estado, "persona": as_persona}
ORDER = ["fecha", "clausula", "booleano", "numero", "plazo", "estado", "persona"]  # de más a menos estricto


def column_type(values: list[str], is_id: bool) -> str:
    if is_id:
        return "id"
    vals = [v for v in values if not _is_empty(v)]
    if not vals:
        return "texto"
    for t in ORDER:
        ok = sum(1 for v in vals if PARSERS[t](v) is not None)
        if ok / len(vals) >= MIN_SHARE:
            return t
    # enumerado: pocos valores cortos que se repiten (Severidad, Criticidad, «NC menor / NC mayor»)
    distinct = {clean(v).lower() for v in vals}
    if len(vals) >= 4 and len(distinct) <= max(2, min(8, len(vals) // 2)) and all(len(clean(v)) <= 25 for v in vals):
        return "enumerado"
    return "texto"


def type_table(t: TableRecord) -> None:
    if t.kind != "contenido" or not t.rows:
        return
    types = {}
    for c in t.columns:
        types[c] = column_type([r.get(c, "") for r in t.rows], is_id=(c == t.id_column))
    t.column_types = types
    typed = [c for c, ty in types.items() if ty != "texto"]
    out: list[dict[str, Any]] = []
    for i, r in enumerate(t.rows):
        row: dict[str, Any] = {}
        for c in typed:
            raw = r.get(c, "")
            if _is_empty(raw):
                row[c] = None
            elif types[c] == "id":
                row[c] = t.row_ids[i] if i < len(t.row_ids) and t.row_ids[i] else clean(raw)
            elif types[c] == "enumerado":
                row[c] = clean(raw).lower()
            else:
                v = PARSERS[types[c]](raw)
                if v is None and types[c] == "fecha":  # «Abierto» / «Sin fecha» en una columna de fechas
                    v = as_estado(raw) or clean(raw).lower()
                row[c] = v  # None si la celda no encaja en el tipo de la columna (el literal sigue en `rows`)
        out.append(row)
    t.typed_rows = out


def type_tables(rec: DocumentRecord) -> None:
    for t in rec.tables:
        type_table(t)
