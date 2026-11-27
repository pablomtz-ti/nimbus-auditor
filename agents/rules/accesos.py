"""Registros de cuentas y revisiones de acceso (REG-ACC y análogos). Cláusula IS.I.OR.210 (controles de acceso).

Cruces: registro de personal (tabla con roles persona + fecha_baja en OTRO documento) → bajas no revocadas,
revocaciones fuera de plazo y cuentas de personas que no existen.
Umbrales: revocacion_acceso_baja, revision_accesos (STD vigente). Sin parámetro → la regla no se dispara.
"""
from __future__ import annotations

import re

from shared.schemas import Canal, Tipo

from .base import (
    PERSON_ID,
    add_period,
    cutoff_ts,
    find_tables,
    fmt_dt,
    fmt_period,
    is_empty,
    is_no,
    loc,
    make_rule_finding,
    rule,
    std,
)
from .column_roles import normalize, parse_dates

SHARED_HINT = re.compile(r"turno|compartid|generic|comun|servicio", re.IGNORECASE)


def _privileged(row) -> bool:
    return any("privileg" in normalize(str(row.get(c, ""))) for c in ("tipo", "privilegiada"))


def _active(row) -> bool:
    return normalize(str(row.get("estado", ""))).startswith("activ")


def _acc(doc, table, row) -> str:
    return loc(doc, table, f"cuenta {row['cuenta']}")


@rule("accesos.privilegiada_sin_mfa", requires={"cuenta", "mfa"})
def privilegiada_sin_mfa(doc, table, df, ctx):
    out = []
    for _, row in df.iterrows():
        if _privileged(row) and is_no(row["mfa"]) and (_active(row) or "estado" not in row):
            out.append(make_rule_finding(
                doc, rule_id="accesos.privilegiada_sin_mfa", ubicacion=_acc(doc, table, row), tipo=Tipo.NO_CUMPLE,
                clausula="IS.I.OR.210", justificacion="Cuenta privilegiada sin autenticación multifactor.",
                evidence_quote=f"{row['cuenta']} | {row.get('tipo', '')} | MFA: {row['mfa']}", page=table.page))
    return out


@rule("accesos.cuenta_compartida", requires={"cuenta", "persona"})
def cuenta_compartida(doc, table, df, ctx):
    out = []
    for _, row in df.iterrows():
        person = str(row["persona"])
        if not (_privileged(row) and _active(row)):
            continue
        if PERSON_ID.search(person) or not (is_empty(person) or SHARED_HINT.search(person + str(row["cuenta"]))):
            continue
        out.append(make_rule_finding(
            doc, rule_id="accesos.cuenta_compartida", ubicacion=_acc(doc, table, row), tipo=Tipo.NO_CUMPLE,
            clausula="IS.I.OR.210", justificacion="Cuenta privilegiada compartida, sin titular individual.",
            evidence_quote=f"{row['cuenta']} | {person}", page=table.page))
    return out


def _personnel(ctx, doc):
    """persona → (baja, doc_code) desde el registro de personal de otro documento."""
    for pdoc, _t, pdf in find_tables(ctx, {"persona", "fecha_baja"}, exclude=doc):
        bajas = parse_dates(pdf["fecha_baja"])
        people = {}
        for i, row in pdf.iterrows():
            if m := PERSON_ID.search(str(row["persona"])):
                people[m.group(0)] = bajas[i]
        if people:
            return pdoc.doc_code, people
    return None, {}


@rule("accesos.bajas", requires={"cuenta", "persona"})
def bajas(doc, table, df, ctx):
    """Cuenta activa de persona dada de baja · revocación fuera de plazo · titular inexistente."""
    per_code, people = _personnel(ctx, doc)
    limit = std(ctx, "revocacion_acceso_baja")
    if not people:
        return []
    cutoff = cutoff_ts(doc)
    revoc = parse_dates(df["fecha_revocacion"]) if "fecha_revocacion" in df else None
    out = []
    for i, row in df.iterrows():
        m = PERSON_ID.search(str(row["persona"]))
        if not m:
            continue
        pid = m.group(0)
        common = dict(doc=doc, ubicacion=_acc(doc, table, row), related=[per_code], page=table.page)
        if pid not in people:
            if _active(row):
                out.append(_f(**common, rid="accesos.titular_inexistente", tipo=Tipo.TRAZABILIDAD,
                              just=f"Cuenta activa asignada a {pid}, que no figura en {per_code}.",
                              quote=f"{row['cuenta']} | {pid} | {row.get('estado', '')}"))
            continue
        baja = people[pid]
        if limit is None or baja is None or str(baja) == "NaT":
            continue
        deadline = add_period(baja, limit)
        r = revoc[i] if revoc is not None else None
        if _active(row) and (cutoff is None or deadline < cutoff):
            out.append(_f(**common, rid="accesos.baja_no_revocada", tipo=Tipo.NO_CUMPLE,
                          just=f"Cuenta activa de {pid}, que según {per_code} causó baja o cambió de función el {fmt_dt(baja)}.",
                          quote=f"{row['cuenta']} | {pid} | {row.get('estado', '')}"))
        elif r is not None and str(r) != "NaT" and r > deadline:
            days = (r - baja).days
            out.append(_f(**common, rid="accesos.revocacion_tardia", tipo=Tipo.NO_CUMPLE,
                          just=f"Cuenta de {pid} revocada el {fmt_dt(r)}; {per_code} registra su baja el {fmt_dt(baja)}: "
                               f"{days} días, frente al máximo de {fmt_period(limit)} ({limit.source_ref}).",
                          quote=f"{row['cuenta']} | {pid} | revocación {fmt_dt(r)}"))
    return out


def _f(*, doc, ubicacion, related, page, rid, tipo, just, quote):
    return make_rule_finding(doc, rule_id=rid, ubicacion=ubicacion, tipo=tipo, clausula="IS.I.OR.210",
                             justificacion=just, evidence_quote=quote, canal=Canal.CRUZADO, related_docs=related,
                             page=page)


@rule("accesos.revision_periodica", requires={"sistema", "revision_anterior", "revision"})
def revision_periodica(doc, table, df, ctx):
    limit = std(ctx, "revision_accesos")
    if limit is None:
        return []
    prev, cur = parse_dates(df["revision_anterior"]), parse_dates(df["revision"])
    out = []
    for i, row in df.iterrows():
        if str(prev[i]) == "NaT" or str(cur[i]) == "NaT":
            continue
        if cur[i] > add_period(prev[i], limit):
            out.append(make_rule_finding(
                doc, rule_id="accesos.revision_periodica", ubicacion=loc(doc, table, f"{row['sistema']} (revisión del {fmt_dt(cur[i])})"),
                tipo=Tipo.NO_CUMPLE, clausula="IS.I.OR.210",
                justificacion=f"Transcurrieron {(cur[i] - prev[i]).days} días entre revisiones; el máximo es de "
                              f"{fmt_period(limit)} ({limit.source_ref}).",
                evidence_quote=f"{row['sistema']} | {fmt_dt(prev[i])} → {fmt_dt(cur[i])}", page=table.page))
    return out


@rule("accesos.revocados_supera_revisados", requires={"revisados", "revocados"})
def revocados_supera_revisados(doc, table, df, ctx):
    from .column_roles import parse_numbers

    rev, rvk = parse_numbers(df["revisados"]), parse_numbers(df["revocados"])
    out = []
    for i, row in df.iterrows():
        if rev[i] == rev[i] and rvk[i] == rvk[i] and rvk[i] > rev[i]:
            label = f"{row.get('sistema', '')} (revisión del {row['revision']})" if "revision" in row else str(row.get("sistema", ""))
            out.append(make_rule_finding(
                doc, rule_id="accesos.revocados_supera_revisados", ubicacion=loc(doc, table, label), tipo=Tipo.INCONSISTENCIA,
                clausula="IS.I.OR.245",
                justificacion=f"El número de accesos revocados ({rvk[i]:g}) supera al de accesos revisados ({rev[i]:g}): registro incoherente.",
                evidence_quote=f"revisados {rev[i]:g} | revocados {rvk[i]:g}", page=table.page))
    return out


@rule("accesos.firma_no_propietario", requires={"propietario", "firmante", "revision"})
def firma_no_propietario(doc, table, df, ctx):
    out = []
    for _, row in df.iterrows():
        owner, signer = normalize(str(row["propietario"])), normalize(str(row["firmante"]))
        if owner and signer and not is_empty(signer) and owner != signer:
            out.append(make_rule_finding(
                doc, rule_id="accesos.firma_no_propietario",
                ubicacion=loc(doc, table, f"{row.get('sistema', '')} (revisión del {row['revision']})"),
                tipo=Tipo.NO_CUMPLE, clausula="IS.I.OR.210",
                justificacion=f"La revisión no está firmada por el propietario del sistema ({row['propietario']}) sino por {row['firmante']}.",
                evidence_quote=f"{row['propietario']} | firmada por {row['firmante']}", page=table.page))
    return out
