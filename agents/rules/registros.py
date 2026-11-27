"""Otros registros operativos: incidentes (LOG-INC), cambios (REG-CAM), excepciones (REG-EXC).

Incidentes: el plazo de notificación externa es el de Part-IS (IS.I.OR.230, leído del texto normativo,
no del STD: el STD dice «plazo fijado por Part-IS»).
Cambios: aprobación por persona distinta del solicitante (STD), aprobación/evaluación antes de implantar.
Excepciones: vigencia máxima del STD y excepciones activas vencidas.
"""
from __future__ import annotations

import re

from shared.schemas import Tipo

from .base import add_period, cutoff_ts, fmt_dt, fmt_period, is_empty, is_no, loc, make_rule_finding, norm_id, rule, std
from .column_roles import normalize, parse_dates

INC_ID = re.compile(r"INC-\d{4}-\d{3}|INC-\d{2}[AB]-\d{3}")
HOURS_RE = re.compile(r"(\d+)\s*hours", re.IGNORECASE)
DELAY_RE = re.compile(r"\((\d+)\s*(h|horas?|d[ií]as?)\)", re.IGNORECASE)


def _part_is_hours(ctx) -> int | None:
    c = ctx.norm.get("IS.I.OR.230")
    m = HOURS_RE.search(c.text) if c else None
    return int(m.group(1)) if m else None


@rule("registros.incidentes", requires={"id", "severidad", "fecha_deteccion"})
def incidentes(doc, table, df, ctx):
    limit_h = _part_is_hours(ctx)
    det = parse_dates(df["fecha_deteccion"])
    notif = parse_dates(df["notificacion"]) if "notificacion" in df else None
    out = []
    for i, row in df.iterrows():
        iid = norm_id(row["id"])
        m = INC_ID.search(iid)
        if not m:
            continue
        sev = normalize(str(row["severidad"]))
        label = loc(doc, table, m.group(0))
        n_raw = str(row.get("notificacion", ""))
        if "notificacion" in row and sev.startswith("alta") and is_no(n_raw):
            out.append(make_rule_finding(
                doc, rule_id="registros.incidente_sin_notificar", ubicacion=label, tipo=Tipo.NO_CUMPLE,
                clausula="IS.I.OR.230", justificacion="Incidente de severidad alta con notificación externa «No».",
                evidence_quote=f"{m.group(0)} | {row['severidad']} | notificación: {n_raw}", page=table.page))
            continue
        if limit_h and notif is not None and str(det[i]) != "NaT":
            delay_h = None
            if dm := DELAY_RE.search(n_raw):
                delay_h = int(dm.group(1)) * (1 if dm.group(2).lower().startswith("h") else 24)
            elif str(notif[i]) != "NaT":
                delay_h = (notif[i] - det[i]).total_seconds() / 3600
            if delay_h is not None and delay_h > limit_h and not sev.startswith("baja"):
                out.append(make_rule_finding(
                    doc, rule_id="registros.notificacion_tardia", ubicacion=label, tipo=Tipo.NO_CUMPLE,
                    clausula="IS.I.OR.230",
                    justificacion=f"Notificación externa a las {delay_h:g} h: fuera del plazo de {limit_h} h de "
                                  f"IS.I.OR.230 para severidad {sev}.",
                    evidence_quote=f"{m.group(0)} | detección {fmt_dt(det[i])} | notificación {n_raw}",
                    norm_refs=["IS.I.OR.230"], page=table.page))
                continue
        if "fecha_cierre" in row and sev.startswith("alta") and \
                (is_empty(row["fecha_cierre"]) or "abiert" in normalize(str(row["fecha_cierre"]))):
            out.append(make_rule_finding(
                doc, rule_id="registros.incidente_abierto", ubicacion=label, tipo=Tipo.NO_CUMPLE,
                clausula="IS.I.OR.220", justificacion="Incidente de severidad alta abierto sin cierre ni recuperación.",
                evidence_quote=f"{m.group(0)} | {row['severidad']} | cierre: {row['fecha_cierre']}", page=table.page))
    return out


@rule("registros.cambios", requires={"id", "implantacion"})
def cambios(doc, table, df, ctx):
    impl = parse_dates(df["implantacion"])
    apr = parse_dates(df["aprobacion"]) if "aprobacion" in df else None
    eva = parse_dates(df["evaluacion_impacto"]) if "evaluacion_impacto" in df else None
    out = []
    for i, row in df.iterrows():
        rid = norm_id(row["id"])
        if not re.match(r"^RFC-\d{4}-\d{3}$", rid):
            continue
        label = loc(doc, table, rid)
        if "solicitante" in row and "aprobador" in row and not is_empty(row["solicitante"]) and \
                normalize(str(row["solicitante"])) == normalize(str(row["aprobador"])):
            out.append(make_rule_finding(
                doc, rule_id="registros.cambio_autoaprobado", ubicacion=label, tipo=Tipo.NO_CUMPLE, clausula="IS.I.OR.255",
                justificacion=f"Cambio aprobado por su propio solicitante ({row['aprobador']}); el STD exige aprobación "
                              "por persona distinta del solicitante.",
                evidence_quote=f"{rid} | solicitante {row['solicitante']} | aprobador {row['aprobador']}", page=table.page))
            continue
        if str(impl[i]) == "NaT":
            continue
        if apr is not None and (str(apr[i]) == "NaT" and is_empty(row.get("aprobacion")) or
                                (str(apr[i]) != "NaT" and apr[i] > impl[i])):
            out.append(make_rule_finding(
                doc, rule_id="registros.cambio_sin_aprobacion_previa", ubicacion=label, tipo=Tipo.NO_CUMPLE,
                clausula="IS.I.OR.255",
                justificacion=f"Cambio implantado el {fmt_dt(impl[i])} sin aprobación previa "
                              f"(aprobación: {row.get('aprobacion', '—')}).",
                evidence_quote=f"{rid} | aprobación {row.get('aprobacion', '—')} | implantación {fmt_dt(impl[i])}",
                page=table.page))
            continue
        if eva is not None and (str(eva[i]) == "NaT" and is_empty(row.get("evaluacion_impacto")) or
                                (str(eva[i]) != "NaT" and eva[i] > impl[i])):
            out.append(make_rule_finding(
                doc, rule_id="registros.cambio_sin_evaluacion", ubicacion=label, tipo=Tipo.NO_CUMPLE,
                clausula="IS.I.OR.255",
                justificacion=f"Cambio implantado el {fmt_dt(impl[i])} sin evaluación de impacto previa "
                              f"(evaluación: {row.get('evaluacion_impacto', '—')}).",
                evidence_quote=f"{rid} | evaluación {row.get('evaluacion_impacto', '—')} | implantación {fmt_dt(impl[i])}",
                page=table.page))
    return out


@rule("registros.excepciones", requires={"id", "vigente_hasta"})
def excepciones(doc, table, df, ctx):
    hasta = parse_dates(df["vigente_hasta"])
    apr = parse_dates(df["aprobacion"]) if "aprobacion" in df else None
    maxp = std(ctx, "excepciones_vigencia")
    cutoff = cutoff_ts(doc)
    out = []
    for i, row in df.iterrows():
        eid = norm_id(row["id"])
        if not re.match(r"^EXC-\d{3}$", eid) or str(hasta[i]) == "NaT":
            continue
        label = loc(doc, table, eid)
        active = normalize(str(row.get("estado", ""))).startswith(("activ", "vigente", "abiert"))
        if active and cutoff is not None and hasta[i] < cutoff:
            out.append(make_rule_finding(
                doc, rule_id="registros.excepcion_activa_vencida", ubicacion=label, tipo=Tipo.NO_CUMPLE,
                clausula="IS.I.OR.210",
                justificacion=f"Excepción en estado «{row['estado']}» vencida el {fmt_dt(hasta[i])}, antes de la fecha de corte.",
                evidence_quote=f"{eid} | vigente hasta {fmt_dt(hasta[i])} | {row['estado']}", page=table.page))
            continue
        if maxp is not None and apr is not None and str(apr[i]) != "NaT" and hasta[i] > add_period(apr[i], maxp):
            out.append(make_rule_finding(
                doc, rule_id="registros.excepcion_vigencia_excesiva", ubicacion=label, tipo=Tipo.NO_CUMPLE,
                clausula="IS.I.OR.210",
                justificacion=f"Excepción aprobada el {fmt_dt(apr[i])} con vigencia hasta {fmt_dt(hasta[i])}: supera el "
                              f"máximo de {fmt_period(maxp)} ({maxp.source_ref}).",
                evidence_quote=f"{eid} | aprobación {fmt_dt(apr[i])} | hasta {fmt_dt(hasta[i])}", page=table.page))
    return out
