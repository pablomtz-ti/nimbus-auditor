"""Copias de seguridad y pruebas de restauración (REG-BKP y análogos). IS.I.OR.220 (recuperación) / .210.

Umbrales del STD: prueba_restauracion (periodicidad), frecuencia_copias (plazo de corrección de una
incidencia de copia = la propia frecuencia: con copia diaria, una incidencia > 24 h deja un día sin copia).
"""
from __future__ import annotations

import pandas as pd

from shared.schemas import Tipo

from .base import add_period, cutoff_ts, fmt_dt, fmt_period, is_empty, is_no, loc, make_rule_finding, rule, std
from .column_roles import normalize, parse_dates, parse_numbers


def _f(doc, table, label, rid, tipo, just, quote, clausula="IS.I.OR.220"):
    return make_rule_finding(doc, rule_id=rid, ubicacion=loc(doc, table, label), tipo=tipo, clausula=clausula,
                             justificacion=just, evidence_quote=quote, page=table.page)


@rule("copias.pruebas_restauracion", requires={"sistema", "fecha_prueba", "resultado"})
def pruebas_restauracion(doc, table, df, ctx):
    out = []
    dates = parse_dates(df["fecha_prueba"])
    rto = parse_numbers(df["rto"]) if "rto" in df else None
    real = parse_numbers(df["tiempo_real"]) if "tiempo_real" in df else None
    for i, row in df.iterrows():
        sis, res = row["sistema"], normalize(str(row["resultado"]))
        label = f"{sis} ({fmt_dt(dates[i])})"
        if res.startswith(("fallid", "no satisf", "fallo")) and "accion_correctiva" in row and is_empty(row["accion_correctiva"]):
            out.append(_f(doc, table, label, "copias.fallida_sin_accion", Tipo.NO_CUMPLE,
                          "Prueba de restauración fallida sin acción correctiva registrada.",
                          f"{sis} | {fmt_dt(dates[i])} | {row['resultado']} | acción: {row['accion_correctiva']}"))
        elif res.startswith("satisf") and rto is not None and real is not None and rto[i] == rto[i] \
                and real[i] == real[i] and real[i] > rto[i]:
            out.append(_f(doc, table, label, "copias.satisfactoria_fuera_rto", Tipo.INCONSISTENCIA,
                          f"Prueba marcada como satisfactoria con un tiempo real de {real[i]:.1f} h frente a un RTO de {rto[i]:g} h.",
                          f"{sis} | RTO {rto[i]:g} h | real {real[i]:g} h | {row['resultado']}"))

    period = std(ctx, "prueba_restauracion")
    cutoff = cutoff_ts(doc)
    if period is None:
        return out
    tmp = pd.DataFrame({"sistema": df["sistema"], "fecha": dates}).dropna()
    for sis, g in tmp.groupby("sistema", sort=False):
        ds = sorted(g["fecha"])
        for a, b in zip(ds, ds[1:]):
            if b > add_period(a, period):
                out.append(_f(doc, table, f"{sis} ({fmt_dt(b)})", "copias.intervalo_pruebas", Tipo.NO_CUMPLE,
                              f"Transcurrieron {(b - a).days} días entre dos pruebas consecutivas; el máximo es de "
                              f"{fmt_period(period)} ({period.source_ref}).", f"{sis} | {fmt_dt(a)} → {fmt_dt(b)}"))
        if cutoff is not None and add_period(ds[-1], period) < cutoff:
            out.append(_f(doc, table, str(sis), "copias.ultima_prueba_antigua", Tipo.NO_CUMPLE,
                          f"Última prueba de restauración el {fmt_dt(ds[-1])}: han transcurrido {(cutoff - ds[-1]).days} "
                          f"días hasta la fecha de corte; el máximo es de {fmt_period(period)} ({period.source_ref}).",
                          f"{sis} | última prueba {fmt_dt(ds[-1])}"))
    return out


@rule("copias.incidencias", requires={"fecha", "sistema", "fecha_correccion"})
def incidencias(doc, table, df, ctx):
    out = []
    t0, t1 = parse_dates(df["fecha"]), parse_dates(df["fecha_correccion"])
    freq = std(ctx, "frecuencia_copias")
    for i, row in df.iterrows():
        label = f"{row['sistema']} ({fmt_dt(t0[i])})"
        if "copia_repetida" in row and is_no(row["copia_repetida"]):
            out.append(_f(doc, table, label, "copias.no_repetida", Tipo.NO_CUMPLE, "La copia fallida no se repitió.",
                          f"{row['sistema']} | {fmt_dt(t0[i])} | {row.get('incidencia', '')} | repetida: No"))
            continue
        if freq is not None and str(t0[i]) != "NaT" and str(t1[i]) != "NaT" and t1[i] > add_period(t0[i], freq):
            days = (t1[i] - t0[i]).days
            out.append(_f(doc, table, label, "copias.incidencia_tardia", Tipo.NO_CUMPLE,
                          f"Incidencia corregida {days} días después; el máximo es de {fmt_period(freq).replace('1 día', '24 horas')} "
                          f"(copias con frecuencia {normalize(freq.label)} según {freq.source_ref}).",
                          f"{row['sistema']} | {fmt_dt(t0[i])} → {fmt_dt(t1[i])}"))
    return out


@rule("copias.fuera_de_linea", requires={"sistema", "ultima_copia"})
def fuera_de_linea(doc, table, df, ctx):
    """Sin copia fuera de línea/inmutable (STD: «al menos una copia fuera de línea o inmutable»), o muy antigua.

    «Muy antigua» se mide contra el propio registro: > 30 veces la frecuencia de copia del STD y > 4× la
    mediana de los demás sistemas (evita disparar con un umbral inventado cuando todos son antiguos).
    """
    out = []
    dates = parse_dates(df["ultima_copia"])
    cutoff = cutoff_ts(doc)
    freq = std(ctx, "frecuencia_copias")
    ages = [(cutoff - d).days for d in dates if cutoff is not None and str(d) != "NaT"]
    median = sorted(ages)[len(ages) // 2] if ages else None
    for i, row in df.iterrows():
        sop = row.get("soporte", "")
        if str(dates[i]) == "NaT" and (is_empty(row["ultima_copia"]) or "no se realiza" in normalize(str(sop))):
            out.append(_f(doc, table, str(row["sistema"]), "copias.sin_copia_offline", Tipo.NO_CUMPLE,
                          "Sistema sin copia fuera de línea ni inmutable.", f"{row['sistema']} | {row['ultima_copia']} | {sop}",
                          clausula="IS.I.OR.210"))
        elif cutoff is not None and freq is not None and median is not None and str(dates[i]) != "NaT":
            age = (cutoff - dates[i]).days
            if age > 30 * freq.value and age > 4 * max(median, 1):
                out.append(_f(doc, table, str(row["sistema"]), "copias.offline_antigua", Tipo.NO_CUMPLE,
                              f"Última copia fuera de línea el {fmt_dt(dates[i])}: {age} días de antigüedad en la fecha de corte.",
                              f"{row['sistema']} | {fmt_dt(dates[i])}", clausula="IS.I.OR.210"))
    return out
