"""Metadatos de documento por postproceso determinista (sin LLM).

Código del documento (prioridad): portada («Documento | X») > metadato /Title del PDF > nombre de
fichero > tabla de núcleo. En escaneados, si la portada (OCR) discrepa del nombre de fichero, gana
el nombre de fichero y se deja un warning (un carácter mal leído = 0 aciertos en el CSV).
"""
from __future__ import annotations

import re
from datetime import date
from pathlib import Path

from .layout import clean
from .models import Approval, DocumentRecord, HistoryEntry, TableRecord, Vigencia

CODE_RX = re.compile(r"^[A-Z][A-Z0-9]{1,6}(?:-[A-Z0-9]+)+$")
FILENAME_CODE = re.compile(r"^Doc_\d+_([A-Z0-9]+(?:-[A-Z0-9]+)+)_")
CLAUSE = re.compile(r"IS[.:]\s?[I1l][.:]\s?OR[.:\s]\s?(2\d{2})")  # tolera OCR («Part-IS:1.OR.200»)
CLAUSE_SHORT = re.compile(r"(?:IS\.I\.OR)?\.(2\d{2})\b")  # «.205 / .210»
DATE = re.compile(r"\b(\d{4}-\d{2}-\d{2})\b")
CUTOFF = re.compile(r"fecha\s+de\s+corte\D{0,40}(\d{4}-\d{2}-\d{2})", re.IGNORECASE)
DOC_REF = re.compile(r"(?<![\w-])((?:SRS|STD|POL|MAN|PR|SUP|ANX|REG|LOG|IVS|ICD|EVR|AUD|ACT|MCM|ISMS|LISTA)-[A-Z0-9]+(?:-[A-Z0-9]+)*)\b")
SUBSYSTEMS = ("C2L", "MPS", "MDR", "OPC", "RMG", "TLM", "XIG", "IAM", "SLM", "SUS", "GCS")

# Ficheros de 00_nucleo sin código en el nombre (verificado con la portada real).
NUCLEO_BY_FILENAME = {
    "Doc_1_": "SRS-SEC-NIMBUS-GCS",
    "Doc_2_": "ISMS-POL-NIMBUS",
    "Doc_3_": "PR-SEC-012",
    "Doc_4_": "SUP-SEC-ACME",
    "Doc_5_": "LOG-INC-2026",
}
NUCLEO_CODES = set(NUCLEO_BY_FILENAME.values())

PREFIX_FAMILY = [
    ("SRS-", "01_especificaciones"), ("STD-", "02_politicas_y_estandares"), ("POL-", "02_politicas_y_estandares"),
    ("MAN-", "02_politicas_y_estandares"), ("LISTA-", "02_politicas_y_estandares"), ("PR-", "03_procedimientos"),
    ("SUP-", "04_proveedores"), ("ANX-", "04_proveedores"), ("REG-", "05_registros_operativos"),
    ("LOG-", "05_registros_operativos"), ("IVS-", "06_verificacion"), ("ICD-", "07_interfaces"),
    ("EVR-", "08_evaluaciones_de_riesgos"), ("AUD-", "09_auditorias_y_revision"), ("ACT-", "09_auditorias_y_revision"),
    ("MCM-", "10_cumplimiento_normativo"),
]
FAMILY_DIR = re.compile(r"^\d{2}_[a-z_]+$")

# Jerarquía normativa de la guía (Tabla 2): 1 Part-IS · 2 STD · 3 LISTA-DOC · 4 normas internas · 5 evidencias
RANK_BY_PREFIX = [("STD-", 2), ("LISTA-", 3), ("POL-", 4), ("ISMS-POL", 4), ("MAN-", 4), ("PR-", 4), ("SRS-", 4),
                  ("ANX-", 4), ("ICD-", 4), ("MCM-", 4), ("REG-", 5), ("LOG-", 5), ("IVS-", 5), ("EVR-", 5),
                  ("AUD-", 5), ("ACT-", 5), ("SUP-", 5)]
REFERENCE_PREFIXES = ("STD-", "LISTA-")


# ------------------------------------------------------------------ código y familia
def code_from_filename(path: str | Path) -> str | None:
    name = Path(path).name
    if m := FILENAME_CODE.match(name):
        return m.group(1)
    for prefix, code in NUCLEO_BY_FILENAME.items():
        if name.startswith(prefix):
            return code
    return None


def pdf_title(path: str | Path) -> str | None:
    try:
        import pymupdf

        with pymupdf.open(path) as pdf:
            t = (pdf.metadata or {}).get("title") or ""
        return t.strip() if CODE_RX.match(t.strip()) else None
    except Exception:  # noqa: BLE001
        return None


def resolve_doc_code(path: str | Path, cover_code: str | None, is_scanned: bool) -> tuple[str, str, list[str]]:
    """→ (doc_code, fuente, warnings)."""
    warns: list[str] = []
    cover = cover_code if cover_code and CODE_RX.match(cover_code) else None
    meta = pdf_title(path)
    fname = code_from_filename(path)
    if cover:
        if is_scanned and fname and cover != fname:
            warns.append(f"doc_code OCR «{cover}» ≠ nombre de fichero «{fname}»: se usa el del fichero")
            return fname, "nombre_fichero", warns
        if meta and meta != cover and not meta.startswith(cover):
            warns.append(f"doc_code portada «{cover}» ≠ metadato /Title «{meta}»")
        return cover, "portada", warns
    if meta:
        return meta, "metadato_pdf", warns
    if fname:
        return fname, "nombre_fichero", warns
    warns.append("doc_code no encontrado: se usa el nombre del fichero")
    return Path(path).stem, "nombre_fichero", warns


HEADER_CODE = re.compile(r"(?:C[óo]digo|Documento|Ref\.?)\s*[:：|]?\s*([A-Z][A-Z0-9]+(?:-[A-Z0-9]+)+)")


def detect_doc_code(path: str | Path, header_text: str = "") -> str:
    """API antigua (la usa rag/chunker.py): cabecera del texto > nombre de fichero > stem."""
    if header_text and (m := HEADER_CODE.search(header_text[:3000])):
        return m.group(1)
    return code_from_filename(path) or Path(path).stem


def detect_family(path: str | Path, doc_code: str) -> str:
    parent = Path(path).parent.name
    if FAMILY_DIR.match(parent):
        return parent
    if doc_code in NUCLEO_CODES:
        return "00_nucleo"
    for prefix, fam in PREFIX_FAMILY:
        if doc_code.startswith(prefix):
            return fam
    return "desconocida"


def rank_of(doc_code: str) -> int:
    for prefix, rank in RANK_BY_PREFIX:
        if doc_code.startswith(prefix):
            return rank
    return 4


def subsystem_of(doc_code: str, subtitle: str) -> str | None:
    parts = doc_code.split("-")
    for s in SUBSYSTEMS:
        if s in parts:
            return s
    m = re.search(r"\b(" + "|".join(SUBSYSTEMS) + r")\b", subtitle or "")
    return m.group(1) if m else None


# ------------------------------------------------------------------ portada / historial
def cover_fields(table: TableRecord) -> dict[str, str]:
    """Tabla de portada (2 columnas clave | valor) → dict con claves en minúscula."""
    out: dict[str, str] = {}
    pairs = [(table.columns[0], table.columns[1] if len(table.columns) > 1 else "")]
    pairs += [(list(r.values())[0], list(r.values())[1] if len(r) > 1 else "") for r in table.rows]
    for k, v in pairs:
        k = clean(k).split(" / ")[-1].lower().rstrip(":")
        if k and v and k not in out:
            out[k] = clean(v)
    return out


def parse_history(table: TableRecord) -> list[HistoryEntry]:
    """Columnas por contenido de la cabecera (tolera «Control del Versión», «Responsable» en vez de «Autor»)."""
    def col(*keys: str) -> str | None:
        return next((c for c in table.columns if any(k in c.lower() for k in keys)), None)

    cv, cf = col("versión", "version"), col("fecha")
    ca, cc = col("autor", "responsable"), col("cambios", "estado")
    out = []
    for r in table.rows:
        ver = clean(r.get(cv, "")) if cv else ""
        if not re.fullmatch(r"\d+[.,:]\d+(?:\.\d+)?", ver):  # «Aprobaciones», sellos… no son versiones
            continue
        out.append(HistoryEntry(version=ver, fecha=clean(r.get(cf, "")) if cf else "",
                                autor=clean(r.get(ca, "")) if ca else "", cambios=clean(r.get(cc, "")) if cc else ""))
    return out


def parse_approvals(table: TableRecord) -> list[Approval]:
    return [Approval(rol=r.get(table.columns[0], ""), nombre=r.get(table.columns[1], ""),
                     fecha=r.get(table.columns[2], "")) for r in table.rows if r.get(table.columns[0])]


def _to_date(s: str | None) -> date | None:
    if s and (m := DATE.search(s)):
        try:
            return date.fromisoformat(m.group(1))
        except ValueError:
            return None
    return None


def declared_clauses(marco: str) -> list[str]:
    """«Reglamento (UE) 2023/203, Part-IS.I.OR.220 / .230 / .245» → [IS.I.OR.220, .230, .245]."""
    nums = CLAUSE.findall(marco) + CLAUSE_SHORT.findall(marco)
    return sorted({f"IS.I.OR.{n}" for n in nums})


def apply_cover(rec: DocumentRecord, path: Path, is_scanned: bool) -> None:
    """Rellena identificación, fechas y vigencia básica a partir de las tablas de portada/historial."""
    cover = next((t for t in rec.tables if t.kind == "portada"), None)
    fields = cover_fields(cover) if cover else {}
    cover_code = fields.get("documento") or fields.get("código") or fields.get("codigo")
    if not cover_code:  # portada sin tabla (fallback PyMuPDF): «Documento SRS-SEC-C2L» en el texto
        if m := re.search(r"Documento\s*:?\s*([A-Z][A-Z0-9]+(?:-[A-Z0-9]+)+)", rec.markdown[:4000]):
            cover_code = m.group(1)
    if cover_code:  # tolera «SRS-SEC- NIMBUS-GCS» (salto de línea en la celda)
        cover_code = cover_code.replace(" ", "")
    code, source, warns = resolve_doc_code(path, cover_code, is_scanned)
    rec.doc_code, rec.doc_code_source = code, source
    rec.warnings.extend(warns)
    rec.version = fields.get("versión") or fields.get("version") or rec.version
    rec.tipo_documento = fields.get("tipo de documento", "")
    rec.clasificacion = fields.get("clasificación", fields.get("clasificacion", ""))
    rec.marco_normativo = fields.get("marco normativo", "")
    rec.clausulas_declaradas = declared_clauses(rec.marco_normativo)
    if rec.version is None and (m := re.search(r"Versi[óo]n\s*:?\s*(\d+\.\d+)", rec.markdown[:4000])):
        rec.version = m.group(1)

    hist = next((t for t in rec.tables if t.kind == "historial"), None)
    appr = next((t for t in rec.tables if t.kind == "aprobaciones"), None)
    rec.historial = parse_history(hist) if hist else []
    rec.aprobaciones = parse_approvals(appr) if appr else []
    aprobado = next((a for a in rec.aprobaciones if a.rol.lower().startswith("aprobado")), None)
    rec.doc_date = _to_date(aprobado.fecha if aprobado else None) or (
        _to_date(rec.historial[-1].fecha) if rec.historial else None)
    if m := CUTOFF.search(rec.markdown):
        rec.cutoff_date = _to_date(m.group(1))

    rec.family = detect_family(path, rec.doc_code)
    rec.rango_jerarquia = rank_of(rec.doc_code)
    rec.es_referencia = rec.doc_code.startswith(REFERENCE_PREFIXES)
    rec.subsistema = subsystem_of(rec.doc_code, rec.subtitle)
    if "sustituida" in rec.tipo_documento.lower() or "sin validez" in rec.tipo_documento.lower():
        rec.vigencia = Vigencia(vigente=False, estado=rec.tipo_documento)
        rec.es_referencia = False
    # sin comentarios de DI (cabeceras/pies de página con el propio código mal leído: «AUD-2026-07 v10»)
    # y con el texto ya votado/reconciliado de las tablas
    body = re.sub(r"<!--.*?-->", "", rec.markdown, flags=re.DOTALL)
    body += "\n" + "\n".join(v for t in rec.tables for r in t.rows for v in r.values())
    refs = {m.group(1) for m in DOC_REF.finditer(body)}
    rec.docs_referenciados = sorted(r for r in refs if r != rec.doc_code and not r.startswith(rec.doc_code + "-"))


# ------------------------------------------------------------------ vigencia (LISTA-DOC)
def master_list(lista: DocumentRecord) -> list[dict[str, str]]:
    """Filas de la Tabla 1 de LISTA-DOC: [{codigo, version, estado, ...}]."""
    out = []
    for t in lista.tables:
        if t.kind != "contenido":
            continue
        low = [c.lower() for c in t.columns]
        if not ({"código", "versión", "estado"} <= set(low) or {"codigo", "version", "estado"} <= set(low)):
            continue
        ci = {name: low.index(name) for name in low}
        for r in t.rows:
            vals = list(r.values())
            get = lambda *names: next((vals[ci[n]] for n in names if n in ci), "")  # noqa: E731
            out.append({"codigo": get("código", "codigo").replace(" ", ""), "version": get("versión", "version"),
                        "estado": get("estado"), "titulo": get("título", "titulo")})
    return out


def apply_master_list(records: list[DocumentRecord]) -> None:
    """Marca `vigencia` en cada documento cruzando (código, versión) con LISTA-DOC."""
    lista = next((r for r in records if r.doc_code.startswith("LISTA-DOC")), None)
    if lista is None:
        for r in records:
            r.warnings.append("LISTA-DOC no está en el corpus: vigencia no determinada")
        return
    rows = master_list(lista)
    for rec in records:
        if rec is lista:
            rec.vigencia = Vigencia(en_lista=True, version_vigente=rec.version, estado="Referencia", vigente=True)
            continue
        base = re.sub(r"-V\d+$", "", rec.doc_code)  # STD-SEC-001-V2 → STD-SEC-001
        cands = [x for x in rows if x["codigo"] in (rec.doc_code, base)]
        if not cands:
            rec.vigencia = Vigencia(en_lista=False, vigente=None)
            rec.warnings.append("No figura en LISTA-DOC")
            continue
        vig = next((x for x in cands if x["estado"].lower().startswith("vigente")), None)
        mine = next((x for x in cands if x["version"] == (rec.version or "")), None)
        estado = (mine or vig or cands[0])["estado"]
        vigente = bool(mine and mine["estado"].lower().startswith("vigente"))
        rec.vigencia = Vigencia(en_lista=True, version_vigente=vig["version"] if vig else None, estado=estado,
                                vigente=vigente)
        if not vigente:
            rec.es_referencia = False
            rec.warnings.append(f"Versión {rec.version} no vigente según LISTA-DOC ({estado})")
