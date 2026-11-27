"""Tablas de especificaciones, interfaces y políticas (SRS, ICD, POL…).

- Clasificación × cifrado: información o mensajes Confidencial/Restringido sin cifrar, contra el esquema
  de clasificación del STD vigente (tabla «Nivel | … | Cifrado en reposo | Cifrado en tránsito»).
- Responsabilidades sin asignar («No definido») en tablas de responsabilidades (riesgo de interfaz, .205).
- Parámetros con versión de TLS inferior a la mínima del STD (cruzado).
- Referencias a versiones sustituidas según LISTA-DOC (trazabilidad, .200).
- Tabla resumen de parámetros que contradice al requisito que cita (inconsistencia; cláusula del requisito).
"""
from __future__ import annotations

import re

from shared.schemas import Canal, Tipo

from .base import is_no, loc, make_rule_finding, norm_id, rule, std, std_doc, typed_tables
from .column_roles import normalize

SENSITIVE_DEFAULT = {"confidencial", "restringido", "secreto"}
UNDEFINED = re.compile(r"\bno definid|sin definir|por definir|sin asignar|no asignad", re.IGNORECASE)
TLS_RE = re.compile(r"TLS\s*(\d(?:\.\d)?)", re.IGNORECASE)
NUM_RE = re.compile(r"\d+(?:[.,]\d+)?")
REQ_ID = re.compile(r"[A-Z0-9]{2,4}-SEC-\d{3}|SEC-REQ-\d{3}")
CLAUSE_RE = re.compile(r"IS\.I\.OR\.2\d{2}")


def _scheme(ctx) -> dict[str, dict[str, bool]]:
    """Nivel de clasificación → {'reposo': exige cifrado, 'transito': exige cifrado} desde el STD vigente."""
    sd = std_doc(ctx)
    if sd is not None:
        for _t, df, roles in typed_tables(sd):
            if {"cifrado_reposo", "cifrado_transito"} <= roles:
                first = df.columns[0]
                return {normalize(str(r[first])): {"reposo": normalize(str(r["cifrado_reposo"])).startswith("si"),
                                                   "transito": normalize(str(r["cifrado_transito"])).startswith("si")}
                        for _, r in df.iterrows()}
    return {k: {"reposo": True, "transito": True} for k in SENSITIVE_DEFAULT}


def _requires(scheme, level: str, kind: str) -> bool:
    lv = normalize(level)
    return any(lv.startswith(k) and v.get(kind) for k, v in scheme.items())


@rule("especificaciones.clasificacion_cifrado", requires={"parametro", "clasificacion", "cifrado_reposo"})
def clasificacion_cifrado(doc, table, df, ctx):
    scheme, out = _scheme(ctx), []
    sd = std_doc(ctx)
    for _, row in df.iterrows():
        for kind, col in (("reposo", "cifrado_reposo"), ("transito", "cifrado_transito")):
            if col in row and is_no(row[col]) and _requires(scheme, str(row["clasificacion"]), kind):
                out.append(make_rule_finding(
                    doc, rule_id="especificaciones.clasificacion_cifrado",
                    ubicacion=loc(doc, table, f"«{row['parametro']}»"), tipo=Tipo.NO_CUMPLE, clausula="IS.I.OR.210",
                    justificacion=f"Información clasificada como {row['clasificacion']} con cifrado en {kind} «No»; "
                                  f"el esquema de clasificación de {sd.doc_code if sd else 'STD-SEC-001'} lo exige.",
                    evidence_quote=f"{row['parametro']} | {row['clasificacion']} | cifrado en {kind}: {row[col]}",
                    page=table.page))
                break
    return out


@rule("especificaciones.mensaje_sin_proteccion", requires={"id", "clasificacion", "cifrado"})
def mensaje_sin_proteccion(doc, table, df, ctx):
    scheme, out = _scheme(ctx), []
    for _, row in df.iterrows():
        if is_no(row["cifrado"]) and _requires(scheme, str(row["clasificacion"]), "transito"):
            sin_firma = "firmado" in row and is_no(row["firmado"])
            rid = norm_id(row["id"])
            out.append(make_rule_finding(
                doc, rule_id="especificaciones.mensaje_sin_proteccion", ubicacion=loc(doc, table, rid),
                tipo=Tipo.NO_CUMPLE, clausula="IS.I.OR.210",
                justificacion=f"Mensaje de clasificación {row['clasificacion']} sin cifrado"
                              f"{' y sin firma' if sin_firma else ''}, en contra del esquema de clasificación del STD.",
                evidence_quote=f"{rid} | {row['clasificacion']} | firmado {row.get('firmado', '—')} | cifrado {row['cifrado']}",
                page=table.page))
    return out


@rule("especificaciones.responsabilidad_sin_asignar", requires={"parametro", "valor"})
def responsabilidad_sin_asignar(doc, table, df, ctx):
    out = []
    for _, row in df.iterrows():
        if UNDEFINED.search(str(row["valor"])):
            out.append(make_rule_finding(
                doc, rule_id="especificaciones.responsabilidad_sin_asignar",
                ubicacion=loc(doc, table, f"«{row['parametro']}»"), tipo=Tipo.COBERTURA, clausula="IS.I.OR.205",
                justificacion=f"«{row['parametro']}»: {row['valor']}. No se define quién lo asume ni en qué plazo: "
                              "riesgo de interfaz sin gestionar.",
                evidence_quote=f"{row['parametro']} | {row['valor']}", page=table.page))
    return out


@rule("especificaciones.tls_minimo", requires={"parametro", "valor"})
def tls_minimo(doc, table, df, ctx):
    p = std(ctx, "tls_version_minima")
    if p is None or "requisito" in df:  # tablas resumen con requisito: lo cubre el comparador sobre el requisito
        return []
    out = []
    for _, row in df.iterrows():
        m = TLS_RE.search(str(row["valor"]))
        if m and float(m.group(1)) < p.value:
            out.append(make_rule_finding(
                doc, rule_id="especificaciones.tls_minimo", ubicacion=loc(doc, table, f"«{row['parametro']}»"),
                tipo=Tipo.INCONSISTENCIA, clausula="IS.I.OR.210",
                justificacion=f"Se admite TLS {m.group(1)}; {p.source_ref} exige TLS {p.value:g} como mínimo.",
                evidence_quote=f"{row['parametro']} | {row['valor']}", canal=Canal.CRUZADO, norm_refs=[p.source_ref],
                page=table.page))
    return out


@rule("especificaciones.referencia_version", requires={"id", "documento"})
def referencia_version(doc, table, df, ctx):
    ml = ctx.rules.master_list
    if not ml:
        return []
    out = []
    for _, row in df.iterrows():
        code = re.sub(r"\s+", "", str(row["documento"]))
        entry = ml.get(code)
        text = " ".join(str(v) for v in row.values)
        m = re.search(r"versi[oó]n\s*(\d+\.\d+)|\bv(\d+\.\d+)\b", text, re.IGNORECASE)
        if entry is None or not m:
            continue
        cited = m.group(1) or m.group(2)
        if entry.in_force and cited != entry.version:
            out.append(make_rule_finding(
                doc, rule_id="especificaciones.referencia_version", ubicacion=loc(doc, table, str(row["id"]).strip()),
                tipo=Tipo.TRAZABILIDAD, clausula="IS.I.OR.200",
                justificacion=f"Se referencia la versión {cited} de {code}, sustituida; según LISTA-DOC la versión "
                              f"vigente es la {entry.version}.",
                evidence_quote=text[:200], canal=Canal.CRUZADO, page=table.page))
    return out


def _quantities(text: str) -> set[tuple[float, str]]:
    """Cifras CON unidad («72 horas» → (72, 'h')); TLS → (1.3, 'version'). Las cifras sueltas no cuentan."""
    from rag.corpus_rules import _NUM_UNIT, _TLS, _UNITS

    out = {(float(m.group(1)), "version") for m in _TLS.finditer(text or "")}
    for m in _NUM_UNIT.finditer(text or ""):
        unit = next((u for pat, u in _UNITS if re.fullmatch(pat, m.group(2), re.IGNORECASE)), None)
        if unit:
            out.add((float(m.group(1).replace(",", ".")), unit))
    # «30 / 90 / 180 días»: las cifras previas heredan la unidad de la última
    for m in re.finditer(r"((?:\d+\s*/\s*)+)(\d+)\s*(d[ií]as|horas|h|meses|años)", text or "", re.IGNORECASE):
        unit = next((u for pat, u in _UNITS if re.fullmatch(pat, m.group(3), re.IGNORECASE)), None)
        out |= {(float(n), unit) for n in re.findall(r"\d+", m.group(1))} if unit else set()
    return out


@rule("especificaciones.tabla_vs_requisito", requires={"parametro", "valor", "requisito"})
def tabla_vs_requisito(doc, table, df, ctx):
    reqs = {r.req_id: r for r in doc.requirements}
    out = []
    for _, row in df.iterrows():
        rid = norm_id(row["requisito"])
        req = reqs.get(rid)
        if req is None:
            continue
        body = VERIF_TAIL.sub("", req.text)
        tab_q, req_q = _quantities(str(row["valor"])), _quantities(body)
        # solo se afirma si el requisito da una cifra con la MISMA clase de unidad y no coincide
        if not tab_q or not {u for _, u in tab_q} & {u for _, u in req_q} or tab_q <= req_q:
            continue
        cl = next(iter(CLAUSE_RE.findall(req.text)), "IS.I.OR.210")
        out.append(make_rule_finding(
            doc, rule_id="especificaciones.tabla_vs_requisito", ubicacion=f"{loc(doc, table)} ↔ {rid}",
            tipo=Tipo.INCONSISTENCIA, clausula=cl,
            justificacion=f"La tabla indica '{row['valor']}' para «{row['parametro']}», mientras el requisito {rid} "
                          f"establece otro valor.",
            evidence_quote=f"{row['parametro']} | {row['valor']} || {rid}: {body[:160]}", page=table.page))
    return out


VERIF_TAIL = re.compile(r"Tipo:.*$", re.DOTALL)
