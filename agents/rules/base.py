"""Registro de reglas + helpers comunes (fechas, ubicación canónica, Finding).

Una regla por tabla:
    @rule("vulnerabilidades.plazo_correccion", requires={"id", "severidad", "fecha_deteccion", "fecha_correccion"})
    def plazo(doc, table, df, ctx) -> list[Finding]: ...

`df` ya trae las columnas renombradas a roles canónicos (column_roles.py).
Una regla de documento (sin tabla) usa requires=None y recibe table=None, df=None.
"""
from __future__ import annotations

import logging
from collections.abc import Callable
from dataclasses import dataclass
from datetime import date

from shared.config import load_config
from shared.schemas import Canal, Finding, ParsedDocument, Status, TableData, Tipo

from .column_roles import map_columns

log = logging.getLogger(__name__)


@dataclass
class Rule:
    id: str
    func: Callable
    requires: frozenset[str] | None
    families: frozenset[str] | None


REGISTRY: list[Rule] = []


def rule(rule_id: str, requires: set[str] | None, families: set[str] | None = None):
    def deco(fn):
        REGISTRY.append(Rule(rule_id, fn, frozenset(requires) if requires is not None else None,
                             frozenset(families) if families else None))
        return fn
    return deco


def run_rules(doc: ParsedDocument, ctx) -> list[Finding]:
    out: list[Finding] = []
    typed = [(t, *map_columns(t)) for t in doc.tables]  # (table, df, roles)
    for r in REGISTRY:
        if r.families and doc.family not in r.families:
            continue
        try:
            if r.requires is None:
                out += r.func(doc, None, None, ctx) or []
                continue
            for table, df, roles in typed:
                if r.requires <= roles:
                    out += r.func(doc, table, df, ctx) or []
        except Exception as e:  # noqa: BLE001 — una regla rota no tumba el pipeline
            log.warning("Regla %s falló en %s: %r", r.id, doc.doc_code, e)
    return out


# ---------------------------------------------------------------- helpers
def reference_date(doc: ParsedDocument) -> date | None:
    """Fecha de corte → fecha del documento. NUNCA date.today()."""
    return doc.cutoff_date or doc.doc_date


def table_loc(table: TableData, row_label: str) -> str:
    """Ubicación canónica de fila: 'Tabla N (§X), ID' (ARQUITECTURA.md §5)."""
    head = f"{table.table_ref} ({table.section_ref})" if table.section_ref else table.table_ref
    return f"{head}, {row_label}"


def make_rule_finding(
    doc: ParsedDocument,
    *,
    rule_id: str,
    ubicacion: str,
    tipo: Tipo,
    clausula: str,
    justificacion: str,
    evidence_quote: str,
    canal: Canal = Canal.TABLA,
    norm_refs: list[str] | None = None,
    related_docs: list[str] | None = None,
    page: int | None = None,
) -> Finding:
    return Finding(
        documento=doc.doc_code,
        ubicacion=ubicacion,
        tipo=tipo,
        clausula=clausula,
        justificacion=justificacion[:300],
        canal=canal,
        source="rule",
        source_rule=rule_id,
        evidence_quote=evidence_quote,
        evidence_page=page,
        norm_refs=norm_refs or [],
        related_docs=related_docs or [],
        confidence=load_config().thresholds.rule_confidence,
        status=Status.DEFECTO,
    )


# ------------------------------------------------------------------ helpers de datos
import re as _re

import pandas as _pd

from .column_roles import normalize as _norm

_ID_GAP = _re.compile(r"(?<=[A-Z0-9])-\s+(?=[A-Z0-9])")
_EMPTY = {"", "—", "-", "–", "n/a", "na", "no aplica", "ninguno", "ninguna", "sin evidencia", "no se realiza",
          "nan", "none", "pendiente"}
PERSON_ID = _re.compile(r"\bE-\d{4}\b")
MONTHS = {"mes": 1, "año": 12}


def norm_id(value: str) -> str:
    """«RSK- C2L- 01» / «C2L-SEC- 026» → «RSK-C2L-01» / «C2L-SEC-026» (IDs partidos por la extracción)."""
    return _ID_GAP.sub("-", str(value or "").strip())


def is_empty(value) -> bool:
    v = _norm(str(value if value is not None else ""))
    return v in _EMPTY or v.startswith("— (") or v.startswith("- (")


def is_no(value) -> bool:
    return _norm(str(value or "")) in ("no", "no.", "false")


def is_yes(value) -> bool:
    return _norm(str(value or "")).startswith(("si", "sí"))


def loc(doc: ParsedDocument, table: TableData, label: str | None = None) -> str:
    """Ubicación canónica. Registros (05_): «Tabla N, X»; resto: «Tabla N (§X), X» (como la clave y el extractor)."""
    head = table.table_ref
    if table.section_ref and not doc.family.startswith("05_"):
        head = f"{table.table_ref} ({table.section_ref})"
    return f"{head}, {label}" if label else head


def std(ctx, key: str):
    return ctx.rules.std_params.get(key)


def add_period(ts, param):
    """ts + periodo del STD (meses/años con calendario; d/h/min exactos). None si la unidad no es temporal."""
    if param is None or _pd.isna(ts):
        return None
    if param.unit in MONTHS:
        return ts + _pd.DateOffset(months=int(round(param.value * MONTHS[param.unit])))
    td = {"d": "D", "h": "h", "min": "min"}.get(param.unit)
    return ts + _pd.Timedelta(param.value, unit=td) if td else None


def fmt_period(param) -> str:
    names = {"mes": ("mes", "meses"), "año": ("año", "años"), "d": ("día", "días"), "h": ("hora", "horas"),
             "min": ("minuto", "minutos")}
    one, many = names.get(param.unit, (param.unit, param.unit))
    return f"{param.value:g} {one if param.value == 1 else many}"


def fmt_dt(ts) -> str:
    if _pd.isna(ts):
        return "—"
    return ts.strftime("%Y-%m-%d %H:%M") if (ts.hour or ts.minute) else ts.strftime("%Y-%m-%d")


def cutoff_ts(doc: ParsedDocument):
    d = reference_date(doc)
    return _pd.Timestamp(d) if d else None


_TYPED_CACHE: dict[int, tuple] = {}


def typed_tables(doc: ParsedDocument):
    """[(table, df, roles)] con caché por documento (las reglas cruzadas recorren otros documentos)."""
    key = id(doc)
    if key not in _TYPED_CACHE:
        _TYPED_CACHE[key] = (doc, [(t, *map_columns(t)) for t in doc.tables])
    return _TYPED_CACHE[key][1]


def find_tables(ctx, roles: set[str], exclude: ParsedDocument | None = None):
    """Tablas de OTROS documentos del corpus con esos roles → [(doc, table, df)]."""
    out = []
    for d in ctx.docs.values():
        if exclude is not None and d.doc_code == exclude.doc_code:
            continue
        for t, df, r in typed_tables(d):
            if roles <= r:
                out.append((d, t, df))
    return out


def std_doc(ctx) -> ParsedDocument | None:
    code, ver = ctx.rules.std_code, ctx.rules.std_version
    return next((d for d in ctx.docs.values() if d.doc_code == code and (d.version or "") == ver), None)
