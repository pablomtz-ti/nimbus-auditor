"""Informes de verificación (IVS-*) × especificación (SRS) y matrices de verificación de los SRS. IS.I.OR.210/.245.

- «Conforme» sin evidencia (no verificable).
- Requisito verificado que no existe en la especificación (trazabilidad).
- Método de verificación distinto del que fija la especificación («Verif.: Prueba técnica»).
- Resumen de resultados que no cuadra con la tabla de detalle.
- Matriz de verificación del SRS con método «N/A» y sin criterio de aceptación.
"""
from __future__ import annotations

import re
from collections import Counter

from shared.schemas import Canal, Tipo

from .base import is_empty, loc, make_rule_finding, norm_id, rule, typed_tables
from .column_roles import normalize, parse_numbers

VERIF_RE = re.compile(r"Verif(?:icaci[oó]n)?\.?\s*:\s*([^.·]+)", re.IGNORECASE)


def _spec_for(ctx, doc, req_id: str):
    """Documento que DEFINE el requisito (tiene un Requirement con ese ID), distinto del informe."""
    for d in ctx.docs.values():
        if d.doc_code != doc.doc_code and any(r.req_id == req_id for r in d.requirements):
            return d
    return None


def _spec_by_prefix(ctx, doc, prefix: str):
    for d in ctx.docs.values():
        if d.doc_code != doc.doc_code and any(r.req_id.startswith(prefix) for r in d.requirements):
            return d
    return None


@rule("verificacion.resultados", requires={"requisito", "resultado"})
def resultados(doc, table, df, ctx):
    if doc.family.startswith("01_"):  # la propia especificación no se verifica contra sí misma
        return []
    out = []
    for _, row in df.iterrows():
        rid = norm_id(row["requisito"])
        if not re.match(r"^[A-Z0-9]{2,4}-SEC-\d{3}$|^SEC-REQ-\d{3}$", rid):
            continue
        label = loc(doc, table, rid)
        res = normalize(str(row["resultado"]))
        spec = _spec_for(ctx, doc, rid)
        if spec is None:
            pref = _spec_by_prefix(ctx, doc, rid.rsplit("-", 1)[0])
            if pref is not None:
                out.append(make_rule_finding(
                    doc, rule_id="verificacion.requisito_inexistente", ubicacion=label, tipo=Tipo.TRAZABILIDAD,
                    clausula="IS.I.OR.210", justificacion=f"Se verifica un requisito que no existe en {pref.doc_code}.",
                    evidence_quote=f"{rid} | {row['resultado']}", canal=Canal.TABLA, related_docs=[pref.doc_code],
                    page=table.page))
            continue
        if res.startswith("conforme") and "evidencia" in row and is_empty(row["evidencia"]):
            out.append(make_rule_finding(
                doc, rule_id="verificacion.conforme_sin_evidencia", ubicacion=label, tipo=Tipo.NO_VERIFICABLE,
                clausula="IS.I.OR.210", justificacion="Resultado «Conforme» sin evidencia asociada.",
                evidence_quote=f"{rid} | {row['resultado']} | evidencia: {row['evidencia']}", page=table.page))
            continue
        if "metodo" in row:
            req = next(r for r in spec.requirements if r.req_id == rid)
            if (m := VERIF_RE.search(req.text)) and normalize(m.group(1)) != normalize(str(row["metodo"])) \
                    and not is_empty(row["metodo"]):
                out.append(make_rule_finding(
                    doc, rule_id="verificacion.metodo_distinto", ubicacion=label, tipo=Tipo.INCONSISTENCIA,
                    clausula="IS.I.OR.210",
                    justificacion=f"El requisito se verifica por {normalize(str(row['metodo']))}; {spec.doc_code} exige "
                                  f"{normalize(m.group(1).strip())}.",
                    evidence_quote=f"{rid} | método {row['metodo']} | {spec.doc_code}: Verif.: {m.group(1).strip()}",
                    canal=Canal.TABLA, related_docs=[spec.doc_code], page=table.page))
    return out


@rule("verificacion.requisito_sin_verificar", requires={"requisito", "resultado"})
def requisito_sin_verificar(doc, table, df, ctx):
    """Requisitos que la especificación manda verificar por PRUEBA TÉCNICA y que el informe no recoge.

    Solo «Prueba técnica»: los de revisión documental o sin método pueden verificarse por otra vía, y suelen ser
    requisitos ya defectuosos por sí mismos. Un hallazgo por informe, con todos los que faltan.
    """
    if doc.family.startswith("01_"):
        return []
    listed = {norm_id(v) for v in df["requisito"]}
    spec = next((s for rid in sorted(listed) if (s := _spec_for(ctx, doc, rid)) is not None), None)
    if spec is None:
        return []
    missing = []
    for r in spec.requirements:
        m = VERIF_RE.search(r.text)
        if r.req_id not in listed and m and normalize(m.group(1)).startswith("prueba tecnica"):
            missing.append(r.req_id)
    if not missing:
        return []
    return [make_rule_finding(
        doc, rule_id="verificacion.requisito_sin_verificar", ubicacion=f"{loc(doc, table)}, documento completo",
        tipo=Tipo.COBERTURA, clausula="IS.I.OR.210",
        justificacion=(f"{', '.join(missing)} de {spec.doc_code} exige verificación por prueba técnica y no figura "
                       f"en el informe: no se ha verificado."),
        evidence_quote=f"ausentes de {table.table_ref}: {', '.join(missing)}", canal=Canal.CRUZADO,
        related_docs=[spec.doc_code], page=table.page)]


@rule("verificacion.resumen_vs_detalle", requires={"resultado", "valor"})
def resumen_vs_detalle(doc, table, df, ctx):
    """Tabla resumen («Resultado | Número») frente al recuento de la tabla de detalle del mismo documento."""
    detail = next(((t, d) for t, d, r in typed_tables(doc) if t is not table and "resultado" in r and len(d) > len(df)), None)
    if detail is None:
        return []
    dt, ddf = detail
    counts = Counter(normalize(str(v)) for v in ddf["resultado"])
    declared = {normalize(str(r["resultado"])): n for r, n in zip(df.to_dict("records"), parse_numbers(df["valor"]))
                if n == n and not normalize(str(r["resultado"])).startswith("total")}
    if not declared or not any(k in counts for k in declared):
        return []
    diff = {k: (v, counts.get(k, 0)) for k, v in declared.items() if v != counts.get(k, 0)}
    if not diff:
        return []
    parts_decl = " y ".join(f"{v:g} {k}s" for k, (v, _) in diff.items())
    parts_real = " y ".join(f"{c}" for _, (_, c) in diff.items())
    return [make_rule_finding(
        doc, rule_id="verificacion.resumen_vs_detalle", ubicacion=f"{loc(doc, table)} ↔ tabla de resultados",
        tipo=Tipo.INCONSISTENCIA, clausula="IS.I.OR.245",
        justificacion=f"El resumen declara {parts_decl}; la tabla de detalle ({dt.table_ref}) contiene {parts_real}.",
        evidence_quote="; ".join(f"{k}: {v:g} declarados / {c} en detalle" for k, (v, c) in diff.items()), page=table.page)]


@rule("verificacion.matriz_sin_metodo", requires={"requisito", "metodo", "criterio"})
def matriz_sin_metodo(doc, table, df, ctx):
    out = []
    for _, row in df.iterrows():
        if is_empty(row["metodo"]) and is_empty(row["criterio"]):
            rid = norm_id(row["requisito"])
            out.append(make_rule_finding(
                doc, rule_id="verificacion.matriz_sin_metodo", ubicacion=loc(doc, table, rid), tipo=Tipo.NO_CUMPLE,
                clausula="IS.I.OR.210",
                justificacion=f"Requisito con método de verificación «{row['metodo']}» y sin criterio de aceptación.",
                evidence_quote=f"{rid} | {row['metodo']} | {row['criterio']}", page=table.page))
    return out
