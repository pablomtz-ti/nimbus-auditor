"""Registro de formación (REG-FOR y análogos) × registro de cuentas. Cláusula IS.I.OR.240 (personal).

- Acceso concedido antes de la formación inicial («previa a la concesión de acceso»).
- Puntuación por debajo del mínimo del STD con cuenta activa.
- Renovación vencida (STD: periodicidad) en la fecha de corte con cuenta activa.
- Persona con cuenta activa que no figura en el registro de formación (cobertura faltante).
"""
from __future__ import annotations

from shared.schemas import Canal, Tipo

from .base import PERSON_ID, add_period, cutoff_ts, find_tables, fmt_dt, loc, make_rule_finding, rule, std
from .column_roles import normalize, parse_dates, parse_numbers


def _accounts(ctx, doc):
    """persona → {'alta': primera alta de cuenta, 'activa': bool}; y el doc_code del registro de cuentas."""
    for adoc, _t, adf in find_tables(ctx, {"cuenta", "persona", "fecha_alta_cuenta"}, exclude=doc):
        altas = parse_dates(adf["fecha_alta_cuenta"])
        people: dict[str, dict] = {}
        for i, row in adf.iterrows():
            m = PERSON_ID.search(str(row["persona"]))
            if not m:
                continue
            p = people.setdefault(m.group(0), {"alta": None, "activa": False})
            if str(altas[i]) != "NaT" and (p["alta"] is None or altas[i] < p["alta"]):
                p["alta"] = altas[i]
            p["activa"] |= normalize(str(row.get("estado", ""))).startswith("activ")
        if people:
            return adoc.doc_code, people
    return None, {}


def _f(doc, table, label, rid, tipo, just, quote, related):
    return make_rule_finding(doc, rule_id=rid, ubicacion=loc(doc, table, label), tipo=tipo, clausula="IS.I.OR.240",
                             justificacion=just, evidence_quote=quote, canal=Canal.CRUZADO, related_docs=related,
                             page=table.page)


@rule("formacion.cruce_cuentas", requires={"persona", "formacion_inicial"})
def cruce_cuentas(doc, table, df, ctx):
    acc_code, accounts = _accounts(ctx, doc)
    if not accounts:
        return []
    rel = [acc_code]
    cutoff = cutoff_ts(doc)
    ini = parse_dates(df["formacion_inicial"])
    ren = parse_dates(df["ultima_renovacion"]) if "ultima_renovacion" in df else None
    score = parse_numbers(df["puntuacion"]) if "puntuacion" in df else None
    min_score, renewal = std(ctx, "formacion_puntuacion_minima"), std(ctx, "formacion_renovacion")
    out, seen = [], set()
    for i, row in df.iterrows():
        m = PERSON_ID.search(str(row["persona"]))
        if not m:
            continue
        pid = m.group(0)
        seen.add(pid)
        acc = accounts.get(pid)
        if not acc:
            continue
        if acc["alta"] is not None and str(ini[i]) != "NaT" and acc["alta"] < ini[i]:
            out.append(_f(doc, table, pid, "formacion.acceso_antes_de_formacion", Tipo.NO_CUMPLE,
                          f"Formación inicial el {fmt_dt(ini[i])}; {acc_code} registra el alta de su cuenta el "
                          f"{fmt_dt(acc['alta'])}: acceso anterior a la formación.",
                          f"{pid} | formación {fmt_dt(ini[i])} | alta cuenta {fmt_dt(acc['alta'])}", rel))
            continue
        if not acc["activa"]:
            continue
        if min_score is not None and score is not None and score[i] == score[i] and score[i] < min_score.value:
            out.append(_f(doc, table, pid, "formacion.puntuacion_minima", Tipo.NO_CUMPLE,
                          f"Puntuación {score[i]:g} inferior al {min_score.value:g} % ({min_score.source_ref}) "
                          f"y cuenta activa según {acc_code}.",
                          f"{pid} | puntuación {row['puntuacion']}", rel))
            continue
        if renewal is not None and ren is not None and cutoff is not None and str(ren[i]) != "NaT" \
                and add_period(ren[i], renewal) < cutoff:
            out.append(_f(doc, table, pid, "formacion.renovacion_vencida", Tipo.NO_CUMPLE,
                          f"Última renovación el {fmt_dt(ren[i])}, más de {renewal.value:g} meses antes de la fecha de "
                          f"corte, con la cuenta activa según {acc_code}.",
                          f"{pid} | última renovación {fmt_dt(ren[i])}", rel))
    from .accesos import _personnel

    _per_code, people = _personnel(ctx, doc)
    for pid, acc in sorted(accounts.items()):
        # quien no existe en el registro de personal ya es un defecto de trazabilidad del registro de cuentas
        if acc["activa"] and pid not in seen and (not people or pid in people):
            out.append(make_rule_finding(
                doc, rule_id="formacion.sin_registro", ubicacion=f"{table.table_ref} (falta {pid})",
                tipo=Tipo.COBERTURA, clausula="IS.I.OR.240",
                justificacion=f"{pid} tiene una cuenta activa en {acc_code} pero no figura en el registro de formación.",
                evidence_quote=f"{pid} ausente de {table.table_ref}", canal=Canal.CRUZADO, related_docs=rel,
                page=table.page))
    return out
