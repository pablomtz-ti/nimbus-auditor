"""Cabeceras de tabla → roles canónicos (por regex sobre la cabecera normalizada, sin acentos).

El ORDEN importa: gana el primer rol cuyo patrón encaja, y cada rol se asigna a una sola columna.
Las reglas piden roles (`requires={...}`), nunca nombres de columna literales: así funcionan en
documentos nuevos con las mismas columnas y orden distinto.
"""
from __future__ import annotations

import re
import unicodedata

import pandas as pd

from shared.schemas import TableData

ROLE_ALIASES: list[tuple[str, list[str]]] = [
    # --- identificadores
    ("cuenta", [r"^cuenta$", r"^usuario$"]),
    ("requisito", [r"^requisito$"]),
    ("id", [r"^id$", r"^identificador", r"^ref\.?$", r"^#$", r"^n\.?o?$"]),
    ("documento", [r"^codigo$", r"^documento$"]),
    ("titulo", [r"^titulo$"]),
    ("pregunta", [r"^pregunta"]),
    ("respuesta", [r"^respuesta"]),
    ("certificacion", [r"^certificacion"]),
    ("empresa", [r"^empresa", r"^subcontratista"]),
    # --- personas
    ("persona", [r"^empleado", r"^persona$", r"^titular"]),
    ("nombre", [r"^nombre"]),
    ("propietario", [r"^propietario", r"^responsable$"]),
    ("solicitante", [r"^solicitante"]),
    ("aprobador", [r"^aprobador"]),
    ("firmante", [r"^firmad[oa] por", r"^aprobad[oa] por", r"^aceptado por"]),
    # --- fechas (más específicas primero)
    ("revision_anterior", [r"^revision anterior"]),
    ("revision", [r"^revision$", r"^fecha de revision"]),
    ("fecha_alta_cuenta", [r"^alta de la cuenta"]),
    ("fecha_alta", [r"^alta$", r"^fecha de alta"]),
    ("fecha_baja", [r"^baja", r"cambio de funcion"]),
    ("fecha_revocacion", [r"^revocacion$", r"^fecha de revocacion"]),
    ("formacion_inicial", [r"^formacion inicial"]),
    ("ultima_formacion", [r"^ultima formacion"]),
    ("ultima_renovacion", [r"^ultima renovacion"]),
    ("fecha_prueba", [r"^fecha de la prueba"]),
    ("ultima_copia", [r"^ultima copia"]),
    ("fecha_deteccion", [r"deteccion", r"^fecha de (registro|apertura)$"]),
    ("fecha_cierre", [r"^(?!evidencia).*cierre"]),  # «Evidencia de cierre» es evidencia, no fecha
    ("fecha_limite", [r"limite", r"vencimiento", r"^plazo$", r"fecha comprometida"]),
    ("fecha_correccion", [r"correccion$", r"^correccion", r"resolucion", r"^corregida"]),
    ("vigente_hasta", [r"vigente hasta", r"^caducidad", r"^valid[oa] hasta"]),
    ("implantacion", [r"^implantacion"]),
    ("aprobacion", [r"^aprobacion$", r"^fecha de aprobacion"]),
    ("solicitud", [r"^solicitud$", r"^fecha de solicitud"]),
    ("evaluacion_impacto", [r"evaluacion de impacto"]),
    ("revision_retrospectiva", [r"revision retrospectiva"]),
    ("fecha", [r"^fecha$"]),
    # --- clasificación / estado
    ("severidad", [r"^severidad", r"^criticidad", r"^gravedad"]),
    ("privilegiada", [r"^tipo de cuenta", r"privilegi"]),
    ("tipo", [r"^tipo$"]),
    ("mfa", [r"\bmfa\b", r"multifactor"]),
    ("estado", [r"^estado"]),
    ("resultado", [r"^resultado"]),
    ("clasificacion", [r"^clasificacion"]),
    ("firmado", [r"^firmad[oa]$"]),
    ("cifrado_reposo", [r"cifrado en reposo"]),
    ("cifrado_transito", [r"cifrado en transito"]),
    ("cifrado", [r"^cifrad[oa]$"]),
    ("notificacion", [r"notificaci"]),
    ("confidencialidad", [r"confidencialidad"]),
    ("autorizacion", [r"^autorizacion"]),
    ("anexo", [r"^anexo"]),
    # --- riesgos
    ("p_res", [r"^p\.? res"]),
    ("i_res", [r"^i\.? res"]),
    ("residual", [r"^residual", r"riesgo residual"]),
    ("probabilidad", [r"^probabilidad$", r"^p$"]),
    ("impacto", [r"^impacto$", r"^i$"]),
    ("descripcion_riesgo", [r"^riesgo$", r"^amenaza$"]),
    ("nivel", [r"^nivel$", r"^nivel de riesgo"]),
    ("tratamiento", [r"^tratamiento"]),
    ("activo", [r"^activo$"]),
    # --- verificación
    ("metodo", [r"^metodo"]),
    ("criterio", [r"^criterio"]),
    ("evidencia", [r"evidencia"]),
    ("verificador", [r"verificad"]),
    # --- copias / restauración
    ("rto", [r"\brto\b"]),
    ("tiempo_real", [r"tiempo real", r"duracion"]),
    ("accion_correctiva", [r"accion correctiva"]),
    ("copia_repetida", [r"copia repetida"]),
    ("incidencia", [r"^incidencia"]),
    ("soporte", [r"^soporte"]),
    # --- revisiones de acceso
    ("revisados", [r"accesos revisados", r"^revisados"]),
    ("revocados", [r"accesos revocados", r"^revocados"]),
    ("cambio", [r"^cambio$", r"^rfc", r"^cambio asociado"]),
    ("excepcion", [r"^excepcion"]),
    # --- genéricos
    ("sistema", [r"^sistema", r"^subsistema"]),
    ("puntuacion", [r"^puntuacion", r"^nota"]),
    ("parametro", [r"^parametro", r"^tipo de informacion", r"^responsabilidad", r"^concepto"]),
    ("valor", [r"^valor$", r"^parte$", r"^numero"]),
]


def normalize(header: str) -> str:
    h = unicodedata.normalize("NFKD", header or "").encode("ascii", "ignore").decode()
    return re.sub(r"\s+", " ", h).strip().lower()


_COMPILED = [(role, [re.compile(p) for p in pats]) for role, pats in ROLE_ALIASES]


def _role_for(header: str, used: set[str]) -> str | None:
    h = normalize(header)
    for role, pats in _COMPILED:
        if role not in used and any(p.search(h) for p in pats):
            return role
    return None


_DATE_PREFIX = re.compile(r"^\s*(\d{4}-\d{2}-\d{2}(?:[ T]\d{2}:\d{2}(?::\d{2})?)?)\s+(\S.*?)\s*$")
_DATE_ONLY = re.compile(r"^\s*\d{4}-\d{2}-\d{2}(?:[ T]\d{2}:\d{2}(?::\d{2})?)?\s*$")
_MERGED_MIN_SHARE = 0.8  # proporción de valores «fecha + valor» para considerar fusionada la columna


def _role_starts(header: str) -> list[tuple[int, str]]:
    """(posición en la cabecera normalizada, rol) de cada rol cuyo patrón aparece en la cabecera."""
    h = normalize(header)
    found = []
    for role, pats in _COMPILED:
        for p in pats:
            if m := p.search(h):
                found.append((m.start(), role))
                break
    return sorted(found)


def split_merged_columns(table: TableData) -> TableData:
    """Separa columnas que la extracción fusionó: «Corregida Copia repetida» → «2026-04-04 15:54 No».

    Solo si la cabecera encaja con DOS roles en posiciones distintas y casi todos sus valores son
    «fecha + valor»: la primera parte de la cabecera se queda con la fecha y la segunda con el resto.
    """
    columns, rows, changed = list(table.columns), [dict(r) for r in table.rows], False
    for col in table.columns:
        starts = sorted({pos for pos, _ in _role_starts(col)})
        if len(starts) < 2:
            continue
        values = [str(r.get(col, "") or "").strip() for r in rows]
        filled = [v for v in values if v]
        if not filled or sum(bool(_DATE_PREFIX.match(v)) for v in filled) < _MERGED_MIN_SHARE * len(filled):
            continue
        words = col.split()
        cut = normalize(col)[:starts[1]].count(" ")  # nº de palabras antes del segundo rol
        if not 0 < cut < len(words):
            continue
        first, second = " ".join(words[:cut]), " ".join(words[cut:])
        i = columns.index(col)
        columns[i:i + 1] = [first, second]
        for r in rows:
            v = str(r.pop(col, "") or "").strip()
            m = _DATE_PREFIX.match(v)
            r[first], r[second] = (m.group(1), m.group(2)) if m else (v, "")
        changed = True
    # celdas sueltas: en una columna de FECHAS, «2024-07-24 62» con la celda siguiente vacía → la cifra
    # pertenece a la columna de al lado (la extracción la pegó a la fecha)
    for i, col in enumerate(columns[:-1]):
        nxt = columns[i + 1]
        filled = [str(r.get(col, "") or "").strip() for r in rows if str(r.get(col, "") or "").strip()]
        pure = sum(bool(_DATE_ONLY.match(v)) for v in filled)
        if not filled or pure < 0.5 * len(filled):
            continue
        for r in rows:
            v, after = str(r.get(col, "") or "").strip(), str(r.get(nxt, "") or "").strip()
            if not after and (m := _DATE_PREFIX.match(v)):
                r[col], r[nxt] = m.group(1), m.group(2)
                changed = True
    return table.model_copy(update={"columns": columns, "rows": rows}) if changed else table


def map_columns(table: TableData) -> tuple[pd.DataFrame, set[str]]:
    """(df con columnas renombradas a roles, roles presentes). Columnas sin rol se conservan con su nombre."""
    table = split_merged_columns(table)
    rename, used = {}, set()
    for col in table.columns:
        role = _role_for(col, used)
        if role:
            rename[col] = role
            used.add(role)
    df = table.to_df().rename(columns=rename)
    return df, used


def parse_dates(s: pd.Series) -> pd.Series:
    """Fechas ISO («2026-07-18» o «2026-07-18 09:48»); lo demás → NaT, nunca excepción."""
    clean = s.fillna("").astype(str).str.strip().str.replace(r"(?<=\d)-\s+(?=\d)", "-", regex=True)
    clean = clean.str.extract(r"(\d{4}-\d{2}-\d{2}(?:[ T]\d{2}:\d{2}(?::\d{2})?)?)")[0]
    return pd.to_datetime(clean, errors="coerce", format="ISO8601")


def parse_numbers(s: pd.Series) -> pd.Series:
    clean = s.fillna("").astype(str).str.replace(",", ".", regex=False).str.extract(r"(-?\d+(?:\.\d+)?)")[0]
    return pd.to_numeric(clean, errors="coerce")


def norm_text(s: pd.Series) -> pd.Series:
    return s.fillna("").map(normalize)
