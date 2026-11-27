"""Declaraciones de seguridad de proveedores (04_proveedores): cuestionario, certificaciones, personal y subcontratas.

Reglas por FIRMA DE COLUMNAS (roles de column_roles.py), no por documento:
  - cuestionario (id, pregunta, respuesta): una respuesta conforme empieza por «Sí». «No», los matices
    («Habitualmente sí; en urgencias…», «En los servidores sí; los portátiles no…») y los relatos que no
    afirman el control («Se comunican en el informe trimestral») incumplen el requisito → No cumple.
    Una respuesta vacía no se marca (no se puede afirmar nada).
  - certificación (certificacion, vigente_hasta) caducada antes de la fecha del documento → Inconsistencia.
  - personal (persona, ultima_formacion) con la última formación más antigua que la renovación del STD
    («Formación en seguridad: renovación cada 12 meses») → Inconsistencia.
  - subcontrata (empresa, autorizacion) sin autorización de NIMBUS mientras el cuestionario responde «Sí» a la
    pregunta de autorización previa para subcontratar → Inconsistencia «Tabla N, «Empresa» ↔ P-xx».
Cláusula por tema: personal / formación / confidencialidad → IS.I.OR.240; resto → IS.I.OR.235 (proveedores).
"""
from __future__ import annotations

import re

import pandas as pd

from shared.schemas import Tipo

from .base import add_period, fmt_dt, fmt_period, is_empty, loc, make_rule_finding, reference_date, rule, std
from .column_roles import map_columns, normalize, parse_dates

FAMILY = {"04_proveedores"}
_PERSONNEL = re.compile(r"\b(personal|formaci|forma a|confidencialidad|concienciaci)")


def _clause(question: str) -> str:
    return "IS.I.OR.240" if _PERSONNEL.search(normalize(question)) else "IS.I.OR.235"


def _affirms(answer: str) -> bool:
    return normalize(answer).startswith(("si", "sí"))


@rule("proveedores.respuesta_no_conforme", requires={"id", "pregunta", "respuesta"}, families=FAMILY)
def respuesta_no_conforme(doc, table, df, ctx):
    out = []
    for _, row in df.iterrows():
        pid, question, answer = str(row["id"]).strip(), str(row["pregunta"]), str(row["respuesta"]).strip()
        if not pid or is_empty(answer) or _affirms(answer):
            continue
        evidence = str(row.get("evidencia", "") or "")
        sin_ev = " Sin evidencia aportada." if is_empty(evidence) else ""
        out.append(make_rule_finding(
            doc, rule_id="proveedores.respuesta_no_conforme", ubicacion=loc(doc, table, pid), tipo=Tipo.NO_CUMPLE,
            clausula=_clause(question), evidence_quote=answer,
            justificacion=(f"{pid} «{question.strip()[:110]}»: el proveedor responde «{answer[:110]}».{sin_ev} "
                           f"No acredita el control exigido a los proveedores (STD-SEC-001 §8; Part-IS)."),
            page=table.page))
    return out


@rule("proveedores.certificacion_caducada", requires={"certificacion", "vigente_hasta"}, families=FAMILY)
def certificacion_caducada(doc, table, df, ctx):
    ref = reference_date(doc)
    if ref is None:
        return []
    until = parse_dates(df["vigente_hasta"])
    out = []
    for (_, row), end in zip(df.iterrows(), until, strict=True):
        cert = str(row["certificacion"]).strip()
        if not cert or pd.isna(end) or end.date() >= ref:
            continue
        out.append(make_rule_finding(
            doc, rule_id="proveedores.certificacion_caducada", ubicacion=loc(doc, table, f"«{cert}»"),
            tipo=Tipo.INCONSISTENCIA, clausula="IS.I.OR.235", evidence_quote=f"{cert} | válida hasta {fmt_dt(end)}",
            justificacion=(f"La certificación {cert} caducó el {fmt_dt(end)}, antes de la fecha del documento "
                           f"({ref.isoformat()}): la declaración se apoya en una certificación no vigente."),
            page=table.page))
    return out


@rule("proveedores.formacion_vencida", requires={"persona", "ultima_formacion"}, families=FAMILY)
def formacion_vencida(doc, table, df, ctx):
    ref, renewal = reference_date(doc), std(ctx, "formacion_renovacion")
    if ref is None or renewal is None:
        return []
    last = parse_dates(df["ultima_formacion"])
    out = []
    for (_, row), when in zip(df.iterrows(), last, strict=True):
        person = str(row["persona"]).strip()
        due = add_period(when, renewal)
        if not person or due is None or pd.isna(due) or due.date() >= ref:
            continue
        out.append(make_rule_finding(
            doc, rule_id="proveedores.formacion_vencida", ubicacion=loc(doc, table, person), tipo=Tipo.INCONSISTENCIA,
            clausula="IS.I.OR.240", evidence_quote=f"{person} | última formación {fmt_dt(when)}",
            justificacion=(f"{person} tiene acceso y su última formación ({fmt_dt(when)}) supera la renovación de "
                           f"{fmt_period(renewal)} que exige {renewal.source_ref} a la fecha del documento "
                           f"({ref.isoformat()})."),
            page=table.page))
    return out


def _subcontract_question(doc) -> tuple[str, str] | None:
    """(P-xx, respuesta) de la pregunta del cuestionario sobre autorización previa para subcontratar."""
    for t in doc.tables:
        df, roles = map_columns(t)
        if not {"id", "pregunta", "respuesta"} <= roles:
            continue
        for _, row in df.iterrows():
            q = normalize(str(row["pregunta"]))
            if "subcontrat" in q and "autoriz" in q:
                return str(row["id"]).strip(), str(row["respuesta"]).strip()
    return None


def _authorized(value: str) -> bool:
    v = normalize(value)
    return bool(v) and not (is_empty(value) or v.startswith(("sin", "no ", "no;", "no,")) or v == "no")


@rule("proveedores.subcontrata_sin_autorizacion", requires={"empresa", "autorizacion"}, families=FAMILY)
def subcontrata_sin_autorizacion(doc, table, df, ctx):
    q = _subcontract_question(doc)
    if q is None or not _affirms(q[1]):  # si el cuestionario ya dice «No», lo marca respuesta_no_conforme
        return []
    pid, answer = q
    out = []
    for _, row in df.iterrows():
        company, auth = str(row["empresa"]).strip(), str(row["autorizacion"])
        if not company or _authorized(auth):
            continue
        annex = f"; anexo trasladado: {row['anexo']}" if "anexo" in df.columns else ""
        out.append(make_rule_finding(
            doc, rule_id="proveedores.subcontrata_sin_autorizacion",
            ubicacion=f"{loc(doc, table, f'«{company}»')} ↔ {pid}", tipo=Tipo.INCONSISTENCIA, clausula="IS.I.OR.235",
            evidence_quote=f"{company} | {auth.strip()}",
            justificacion=(f"La subcontrata {company} figura con «{auth.strip()}»{annex}, pero en {pid} el proveedor "
                           f"declara «{answer[:90]}» (STD-SEC-001: la subcontratación requiere autorización previa)."),
            page=table.page))
    return out
