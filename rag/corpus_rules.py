"""LISTA-DOC → versiones vigentes; STD-SEC-001 VIGENTE → StdParam con dirección.

Trampa conocida: el corpus trae STD-SEC-001 (v3.0) y STD-SEC-001-V2 (v2.0, sustituida, con valores
más laxos). La vigente la decide LISTA-DOC, nunca el nombre del fichero ni «la versión más alta».
Nada de valores hardcodeados: todo sale de las tablas del STD vigente.

Parseo determinista (sin LLM): cada fila «Parámetro | Valor | Origen» → StdParam con
- key: clave canónica estable si la etiqueta es conocida (la usan las reglas), si no slug de la etiqueta;
- value/unit: primer número + unidad («Máximo 7 días» → 7 d; «Diaria» → 1 d; «TLS 1.2» → 1.2 version);
- direction: max (plazo/periodicidad: más es peor) o min (retención, longitud, puntuación, versión).
Tablas por severidad («Alta | … | 4 horas | …») → una clave por severidad.
"""
from __future__ import annotations

import re
import unicodedata

from shared.schemas import CorpusRules, DocVersion, ParsedDocument, StdParam, TableData

STD_CODE = "STD-SEC-001"

# etiqueta normalizada (regex) → clave canónica. Las reglas y el comparador usan estas claves.
CANONICAL: list[tuple[str, str]] = [
    (r"revision de (los )?derechos de acceso|revision de accesos", "revision_accesos"),
    (r"revocacion", "revocacion_acceso_baja"),
    (r"bloqueo de sesion", "bloqueo_sesion_inactividad"),
    (r"longitud minima", "longitud_minima_contrasena"),
    (r"bloqueo de cuenta", "bloqueo_cuenta_intentos"),
    (r"cifrado en transito|version minima de tls|\btls\b", "tls_version_minima"),
    (r"rotacion de claves", "rotacion_claves"),
    (r"conservacion de registros tecnicos de auditoria|conservacion de registros de auditoria", "conservacion_registros_auditoria"),
    (r"revision de la evaluacion de riesgos", "revision_evaluacion_riesgos"),
    (r"riesgos de nivel alto", "plan_riesgos_altos"),
    (r"correccion de vulnerabilidades criticas", "vuln_correccion_critica"),
    (r"correccion de vulnerabilidades altas", "vuln_correccion_alta"),
    (r"correccion de vulnerabilidades medias", "vuln_correccion_media"),
    (r"analisis de vulnerabilidades", "analisis_vulnerabilidades"),
    (r"revision de cambios de emergencia", "revision_cambios_emergencia"),
    (r"^copias de seguridad|frecuencia de las copias", "frecuencia_copias"),
    (r"prueba de restauracion", "prueba_restauracion"),
    (r"formacion en seguridad", "formacion_renovacion"),
    (r"evaluacion de la competencia", "formacion_puntuacion_minima"),
    (r"notificacion de incidentes por el proveedor", "proveedor_notificacion_incidentes"),
    (r"evaluacion de seguridad del proveedor", "proveedor_evaluacion"),
    (r"revision de politicas", "revision_politicas"),
    (r"auditoria interna", "auditoria_interna"),
    (r"revision por la direccion", "revision_direccion"),
    (r"^excepciones", "excepciones_vigencia"),
]

_UNITS = [
    (r"minutos?|min\b", "min"),
    (r"horas?|\bh\b", "h"),
    (r"d[ií]as?(?: laborables)?", "d"),
    (r"semanas?", "semana"),
    (r"meses|mes\b", "mes"),
    (r"años?|anos?", "año"),
    (r"%", "%"),
    (r"caracteres", "caracteres"),
]
_NUM_UNIT = re.compile(r"(\d+(?:[.,]\d+)?)\s*(" + "|".join(p for p, _ in _UNITS) + r")", re.IGNORECASE)
_TLS = re.compile(r"TLS\s*(\d(?:\.\d)?)", re.IGNORECASE)
_FREQ = {"diaria": 1.0, "semanal": 7.0, "mensual": 30.0}
_MIN_HINTS = ("conservacion", "retencion", "longitud", "puntuacion", "competencia", "minim", "tls", "cifrado en transito")
_SEVERITIES = {"critica": "critica", "alta": "alta", "media": "media", "baja": "baja"}


def normalize(s: str) -> str:
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode()
    return re.sub(r"\s+", " ", s).strip().lower()


def slug(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", normalize(s)).strip("_")[:60]


def canonical_key(label: str) -> str:
    n = normalize(label)
    for pat, key in CANONICAL:
        if re.search(pat, n):
            return key
    return slug(label)


def parse_value(text: str) -> tuple[float, str] | None:
    """«Máximo 7 días» → (7, 'd') · «Diaria» → (1, 'd') · «TLS 1.2 o superior» → (1.2, 'version')."""
    if m := _TLS.search(text):
        return float(m.group(1)), "version"
    n = normalize(text)
    for word, days in _FREQ.items():
        if re.search(rf"\b{word}\b", n):
            return days, "d"
    if m := _NUM_UNIT.search(text):
        value = float(m.group(1).replace(",", "."))
        raw_unit = m.group(2).lower()
        for pat, unit in _UNITS:
            if re.fullmatch(pat, raw_unit, re.IGNORECASE):
                if unit == "semana":
                    return value * 7, "d"
                return value, unit
    if m := re.search(r"\b(\d+)\s+intentos", n):
        return float(m.group(1)), "otro"
    return None


def direction_for(label: str, value_text: str, unit: str) -> str:
    n, v = normalize(label), normalize(value_text)
    if unit == "version":
        return "min"
    if any(re.search(rf"\b{w}\b", v) for w in _FREQ):  # frecuencia: intervalo mayor = peor
        return "max"
    if "cada" in v or "maximo" in v or "plazo" in n or "tras" in v:
        return "max"
    if any(h in n for h in _MIN_HINTS) or "al menos" in v or "minim" in v:
        return "min"
    return "max"


def _source(std: ParsedDocument, t: TableData) -> str:
    sec = f" {t.section_ref}," if t.section_ref else ""
    return f"{std.doc_code} v{std.version}{sec} {t.table_ref}".strip()


def params_from_table(std: ParsedDocument, t: TableData) -> list[StdParam]:
    cols = [normalize(c) for c in t.columns]
    out: list[StdParam] = []
    src = _source(std, t)
    if cols and cols[0].startswith("parametro") and len(cols) >= 2:
        for row in t.rows:
            label, value = row.get(t.columns[0], ""), row.get(t.columns[1], "")
            parsed = parse_value(value)
            if not label or parsed is None:
                continue
            v, unit = parsed
            out.append(StdParam(key=canonical_key(label), label=label, value=v, unit=unit,
                                direction=direction_for(label, value, unit), scope=None, source_ref=src))
    elif cols and cols[0].startswith("severidad"):
        # «Severidad | Criterio | Inicio de la respuesta | Notificación …»: una clave por severidad y columna con plazo
        for row in t.rows:
            sev = _SEVERITIES.get(normalize(row.get(t.columns[0], "")))
            if not sev:
                continue
            for col in t.columns[1:]:
                parsed = parse_value(row.get(col, ""))
                if parsed and parsed[1] in ("min", "h", "d"):
                    out.append(StdParam(key=f"{slug(col)}_{sev}", label=f"{col} ({row[t.columns[0]]})",
                                        value=parsed[0], unit=parsed[1], direction="max", scope=sev, source_ref=src))
    return out


def std_literal_rows(std: ParsedDocument) -> list[str]:
    """Filas de las tablas de parámetros del STD TAL CUAL, para el LLM.

    La normalización numérica (StdParam) es para comparar en código, pero pierde matices que el LLM necesita:
    «Mayor: 30 días; menor: 90 días» queda en «30 d», «plan aprobado en 30 días» parece un plazo de
    tratamiento y los parámetros sin número («Aceptación del riesgo residual: Dirección») desaparecen.
    """
    out: list[str] = []
    for t in std.tables:
        cols = [normalize(c) for c in t.columns]
        if not cols:
            continue
        src = _source(std, t)
        if cols[0].startswith("parametro") and len(cols) >= 2:
            for row in t.rows:
                label, value = row.get(t.columns[0], "").strip(), row.get(t.columns[1], "").strip()
                if label and value:
                    out.append(f"- {label}: «{value}» [{src}]")
        elif cols[0].startswith("severidad"):
            for row in t.rows:
                sev = row.get(t.columns[0], "").strip()
                cells = "; ".join(f"{c}: {row[c].strip()}" for c in t.columns[1:] if row.get(c, "").strip())
                if sev and cells:
                    out.append(f"- Severidad {sev}: «{cells}» [{src}]")
    return out


def vigente_std(docs: list[ParsedDocument], rules: CorpusRules) -> ParsedDocument | None:
    """El STD en vigor según LISTA-DOC (mismo criterio que load_corpus_rules)."""
    return choose_std(find_std_candidates(docs), rules.master_list, [])


def risk_level_thresholds(std: ParsedDocument) -> list[StdParam]:
    """«Probabilidad (1–5) × Impacto (1–5): ≥15 Alto; 8–14 Medio; <8 Bajo» → umbrales de nivel."""
    out: list[StdParam] = []
    for t in std.tables:
        for row in t.rows:
            text = " ".join(row.values())
            if "×" not in text and "x impacto" not in normalize(text):
                continue
            if m := re.search(r"≥\s*(\d+)\s*Alto", text):
                out.append(StdParam(key="riesgo_umbral_alto", label="Nivel Alto si P×I ≥", value=float(m.group(1)),
                                    unit="otro", direction="min", source_ref=_source(std, t)))
            if m := re.search(r"(\d+)\s*[–-]\s*\d+\s*Medio", text):
                out.append(StdParam(key="riesgo_umbral_medio", label="Nivel Medio si P×I ≥", value=float(m.group(1)),
                                    unit="otro", direction="min", source_ref=_source(std, t)))
    return out


# ------------------------------------------------------------------ LISTA-DOC
_STATES = r"Vigente|Sustituid[oa]|Referencia|Obsolet[oa]|Borrador|En revisi[oó]n|Derogad[oa]|Retirad[oa]|Anulad[oa]"
_ROW_TEXT = re.compile(
    rf"\b([A-Z][A-Z0-9]*(?:-[A-Z0-9]+)+)\s+(.{{3,200}}?)\s+(\d+\.\d+)\s+(?:\d{{4}}-\d{{2}}-\d{{2}}|—|-)?\s*({_STATES})\b"
)


def _in_force(state: str) -> bool:
    return normalize(state) in ("vigente", "referencia")


def master_list(lista: ParsedDocument) -> dict[str, DocVersion]:
    out: dict[str, DocVersion] = {}
    for t in lista.tables:
        cols = {normalize(c): c for c in t.columns}
        code_c = next((c for n, c in cols.items() if n.startswith("codigo")), None)
        ver_c = next((c for n, c in cols.items() if n.startswith("version")), None)
        st_c = next((c for n, c in cols.items() if n.startswith("estado")), None)
        if not (code_c and ver_c and st_c):
            continue
        for row in t.rows:
            code = re.sub(r"\s+", "", row.get(code_c, ""))
            if code:
                dv = DocVersion(doc_code=code, version=row.get(ver_c, "").strip(), status=row.get(st_c, "").strip(),
                                in_force=_in_force(row.get(st_c, "")))
                if dv.in_force or code not in out:
                    out[code] = dv
    if out:
        return out
    # sin tablas (extracción de texto): códigos y fechas partidos por salto de línea («SRS-SEC-\nNIMBUS-GCS»)
    text = re.sub(r"\s+", " ", lista.markdown)
    text = re.sub(r"(?<=[A-Z0-9])- (?=[A-Z0-9])", "-", text)
    for m in _ROW_TEXT.finditer(text):
        code, version, state = m.group(1), m.group(3), m.group(4)
        dv = DocVersion(doc_code=code, version=version, status=state, in_force=_in_force(state))
        if dv.in_force or code not in out:
            out[code] = dv
    return out


def find_master_list(docs: list[ParsedDocument]) -> ParsedDocument | None:
    return next((d for d in docs if d.doc_code.startswith("LISTA-DOC")), None)


def find_std_candidates(docs: list[ParsedDocument]) -> list[ParsedDocument]:
    return [d for d in docs if d.doc_code.startswith(STD_CODE)]


def choose_std(stds: list[ParsedDocument], ml: dict[str, DocVersion], warnings: list[str]) -> ParsedDocument | None:
    if not stds:
        warnings.append(f"{STD_CODE} no encontrado en el corpus")
        return None
    entry = ml.get(STD_CODE)
    if entry and entry.in_force:
        match = [d for d in stds if (d.version or "").strip() == entry.version]
        if len(match) == 1:
            return match[0]
        warnings.append(f"LISTA-DOC fija {STD_CODE} v{entry.version} pero hay {len(match)} documentos con esa versión")
        if match:
            return match[0]
    # sin LISTA-DOC utilizable: el que se declara «vigente» en su portada; si no, aviso y el de mayor versión
    vig = [d for d in stds if "(vigente)" in normalize(d.markdown[:600])]
    if len(vig) == 1:
        warnings.append(f"{STD_CODE}: vigencia tomada de la portada (LISTA-DOC no lo resuelve)")
        return vig[0]
    best = max(stds, key=lambda d: [int(x) for x in re.findall(r"\d+", d.version or "0")] or [0])
    warnings.append(f"{STD_CODE}: vigencia no determinada; se usa v{best.version} (revisar)")
    return best


def load_corpus_rules(docs: list[ParsedDocument]) -> CorpusRules:
    rules = CorpusRules(std_code=STD_CODE)
    lista = find_master_list(docs)
    if lista is None:
        rules.warnings.append("LISTA-DOC no encontrada")
    else:
        rules.master_list = master_list(lista)
        if not rules.master_list:
            rules.warnings.append("LISTA-DOC sin filas reconocibles")
    std = choose_std(find_std_candidates(docs), rules.master_list, rules.warnings)
    if std is None:
        return rules
    rules.std_version = std.version or ""
    params: dict[str, StdParam] = {}
    for t in std.tables:
        for p in params_from_table(std, t):
            params.setdefault(p.key, p)
    for p in risk_level_thresholds(std):
        params.setdefault(p.key, p)
    if not params:
        rules.warnings.append(f"{std.doc_code} v{std.version}: sin tablas de parámetros (¿extracción sin tablas?)")
    rules.std_params = params
    return rules
