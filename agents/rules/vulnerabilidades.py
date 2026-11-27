"""Registro de vulnerabilidades (REG-VUL y análogos). IS.I.OR.210.

Patrones (ARQUITECTURA.md §7.1): Δ detección→corrección > plazo STD por severidad · fecha límite mal
calculada · corrección anterior a la detección · cerrada sin verificación · pendiente con la fecha límite
vencida sin excepción. Cruces: excepciones (REG-EXC: inexistente, vencida, de otro sistema) y cambios
(REG-CAM: RFC inexistente o implantado en otra fecha).
Umbrales SIEMPRE desde ctx.rules.std_params; si falta el parámetro, la regla no se dispara.
"""
from __future__ import annotations

import re

from shared.schemas import Canal, Tipo

from .base import cutoff_ts, find_tables, fmt_dt, is_empty, is_no, loc, make_rule_finding, norm_id, rule
from .column_roles import norm_text, normalize, parse_dates

SEVERITY_PARAM = {"critica": "vuln_correccion_critica", "alta": "vuln_correccion_alta", "media": "vuln_correccion_media"}
VUL_ID = re.compile(r"^VUL-\d{4}-\d{3}$")
EXC_ID = re.compile(r"EXC-\d{3}")
RFC_ID = re.compile(r"RFC-\d{4}-\d{3}")


def _f(doc, table, label, rid, tipo, just, quote, canal=Canal.TABLA, related=None, refs=None):
    return make_rule_finding(doc, rule_id=rid, ubicacion=loc(doc, table, label), tipo=tipo, clausula="IS.I.OR.210",
                             justificacion=just, evidence_quote=quote, canal=canal, related_docs=related,
                             norm_refs=refs, page=table.page)


@rule("vulnerabilidades.registro", requires={"id", "severidad", "fecha_deteccion"})
def registro(doc, table, df, ctx):
    det = parse_dates(df["fecha_deteccion"])
    cor = parse_dates(df["fecha_correccion"]) if "fecha_correccion" in df else None
    lim = parse_dates(df["fecha_limite"]) if "fecha_limite" in df else None
    sev = norm_text(df["severidad"])
    cutoff = cutoff_ts(doc)
    exc_index = _exceptions(ctx, doc)
    rfc_index = _changes(ctx, doc)
    out = []
    for i, row in df.iterrows():
        vid = norm_id(row["id"])
        if not VUL_ID.match(vid):
            continue
        param = ctx.rules.std_params.get(SEVERITY_PARAM.get(sev[i], ""))
        d, c = det[i], (cor[i] if cor is not None else None)
        has_c = c is not None and str(c) != "NaT"
        # 1 · incoherencia de fechas
        if has_c and str(d) != "NaT" and c < d:
            out.append(_f(doc, table, vid, "vulnerabilidades.correccion_antes_deteccion", Tipo.INCONSISTENCIA,
                          "Fecha de corrección anterior a la fecha de detección: registro incoherente.",
                          f"{vid} | detección {fmt_dt(d)} | corrección {fmt_dt(c)}"))
            continue
        # 2 · fecha límite calculada con otro plazo
        if param is not None and param.unit == "d" and lim is not None and str(lim[i]) != "NaT" and str(d) != "NaT":
            used = (lim[i] - d).days
            if used != int(param.value) and used > param.value:
                late = has_c and (c - d).days > param.value
                out.append(_f(doc, table, vid, "vulnerabilidades.fecha_limite_mal_calculada", Tipo.INCONSISTENCIA,
                              f"Fecha límite calculada con {used} días para una vulnerabilidad {row['severidad'].lower()} "
                              f"(corresponden {param.value:g} según {param.source_ref})"
                              + (" y corrección fuera del plazo real." if late else "."),
                              f"{vid} | {row['severidad']} | detección {fmt_dt(d)} | límite {fmt_dt(lim[i])}",
                              refs=[param.source_ref]))
                continue
        # 3 · plazo de corrección
        if param is not None and param.unit == "d" and has_c and str(d) != "NaT" and (c - d).days > param.value:
            out.append(_f(doc, table, vid, "vulnerabilidades.plazo_correccion", Tipo.NO_CUMPLE,
                          f"Vulnerabilidad {row['severidad'].lower()} corregida a los {(c - d).days} días; el máximo es "
                          f"de {param.value:g} días ({param.source_ref}).",
                          f"{vid} | {row['severidad']} | {fmt_dt(d)} → {fmt_dt(c)}", refs=[param.source_ref]))
            continue
        # 4 · cerrada sin verificación
        if has_c and "verificador" in row and is_no(row["verificador"]):
            out.append(_f(doc, table, vid, "vulnerabilidades.sin_verificacion", Tipo.NO_CUMPLE,
                          "Vulnerabilidad corregida y cerrada sin verificación.",
                          f"{vid} | corrección {fmt_dt(c)} | verificada: {row['verificador']}"))
            continue
        # 5 · cruces con cambios (RFC)
        rfc = RFC_ID.search(norm_id(row.get("cambio", "")))
        if has_c and rfc and rfc_index is not None:
            code, changes = rfc_index
            impl = changes.get(rfc.group(0), "missing")
            if impl == "missing":
                out.append(_f(doc, table, vid, "vulnerabilidades.rfc_inexistente", Tipo.TRAZABILIDAD,
                              f"La corrección se atribuye al cambio {rfc.group(0)}, que no existe en {code}.",
                              f"{vid} | cambio {rfc.group(0)}", Canal.CRUZADO, [code]))
                continue
            if impl is not None and str(impl) != "NaT" and impl.normalize() != c.normalize():
                out.append(make_rule_finding(
                    doc, rule_id="vulnerabilidades.rfc_fecha", ubicacion=f"{loc(doc, table, vid)} ↔ {rfc.group(0)}",
                    tipo=Tipo.INCONSISTENCIA, clausula="IS.I.OR.210",
                    justificacion=f"El registro declara la corrección el {fmt_dt(c)} mediante {rfc.group(0)}, pero {code} "
                                  f"fecha su implantación el {fmt_dt(impl)} ({abs((impl - c).days)} días de diferencia).",
                    evidence_quote=f"{vid} | corrección {fmt_dt(c)} | {rfc.group(0)} implantado {fmt_dt(impl)}",
                    canal=Canal.CRUZADO, related_docs=[code], page=table.page))
                continue
        # 6 · pendiente: excepción o fecha límite vencida
        if not has_c and cutoff is not None:
            exc = EXC_ID.search(norm_id(row.get("excepcion", "")))
            if exc and exc_index is not None:
                code, excs = exc_index
                e = excs.get(exc.group(0))
                sis = normalize(str(row.get("sistema", "")))
                if e is None:
                    out.append(_f(doc, table, vid, "vulnerabilidades.excepcion_inexistente", Tipo.TRAZABILIDAD,
                                  f"Se cita la excepción {exc.group(0)}, que no existe en {code}.",
                                  f"{vid} | excepción {exc.group(0)}", Canal.CRUZADO, [code]))
                elif e["sistema"] and sis and e["sistema"] != sis:
                    out.append(_f(doc, table, vid, "vulnerabilidades.excepcion_otro_sistema", Tipo.NO_CUMPLE,
                                  f"La excepción citada está concedida en {code} para el sistema {e['sistema'].upper()}, "
                                  f"no para {sis.upper()}.", f"{vid} | {sis.upper()} | {exc.group(0)}", Canal.CRUZADO, [code]))
                elif e["hasta"] is not None and str(e["hasta"]) != "NaT" and e["hasta"] < cutoff:
                    out.append(_f(doc, table, vid, "vulnerabilidades.excepcion_vencida", Tipo.NO_CUMPLE,
                                  f"Vulnerabilidad pendiente al amparo de una excepción que, según {code}, venció el "
                                  f"{fmt_dt(e['hasta'])}, antes de la fecha de corte.",
                                  f"{vid} | {exc.group(0)} vigente hasta {fmt_dt(e['hasta'])}", Canal.CRUZADO, [code]))
                continue
            if lim is not None and str(lim[i]) != "NaT" and lim[i] < cutoff and is_empty(row.get("excepcion", "")):
                out.append(_f(doc, table, vid, "vulnerabilidades.pendiente_vencida", Tipo.NO_CUMPLE,
                              "Vulnerabilidad pendiente en la fecha de corte, con la fecha límite vencida y sin excepción.",
                              f"{vid} | límite {fmt_dt(lim[i])} | corte {fmt_dt(cutoff)}"))
    return out


def _exceptions(ctx, doc):
    for edoc, _t, edf in find_tables(ctx, {"id", "vigente_hasta"}, exclude=doc):
        hasta = parse_dates(edf["vigente_hasta"])
        excs = {}
        for i, row in edf.iterrows():
            if m := EXC_ID.search(norm_id(row["id"])):
                excs[m.group(0)] = {"hasta": hasta[i], "sistema": normalize(str(row.get("sistema", "")))}
        if excs:
            return edoc.doc_code, excs
    return None


def _changes(ctx, doc):
    for cdoc, _t, cdf in find_tables(ctx, {"id", "implantacion"}, exclude=doc):
        impl = parse_dates(cdf["implantacion"])
        rfcs = {}
        for i, row in cdf.iterrows():
            if m := RFC_ID.search(norm_id(row["id"])):
                rfcs[m.group(0)] = impl[i]
        if rfcs:
            return cdoc.doc_code, rfcs
    return None
