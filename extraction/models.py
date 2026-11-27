"""Modelo rico de extracción (salida de extraction/ en disco: <doc_code>.json + <doc_code>.md).

`shared/schemas.py::ParsedDocument` está CONGELADO y es lo que consumen agents/ y verify/.
Aquí vive el superconjunto con todos los metadatos; `DocumentRecord.to_parsed()` lo reduce al
contrato sin perder nada de lo que el contrato pide.
"""
from __future__ import annotations

from datetime import date
from typing import Any, Literal

from pydantic import BaseModel, Field

from shared.schemas import FigureCrop, ParsedDocument, Requirement, Section, TableData

EXTRACTION_VERSION = "1.4"  # 1.4: tipos de columna, coherencia interna, directorio de personas

ElementType = Literal["requisito", "fila", "tabla", "figura", "seccion"]


class BBox(BaseModel):
    """Caja en pulgadas (unidad de DI para PDF). x0,y0 = esquina superior izquierda."""

    page: int
    x0: float
    y0: float
    x1: float
    y1: float


class NumericValue(BaseModel):
    value: float
    unit: str
    raw: str  # literal tal cual aparece («24 horas»)


# ------------------------------------------------------------------ nivel documento
class HistoryEntry(BaseModel):
    version: str
    fecha: str = ""
    autor: str = ""
    cambios: str = ""


class Approval(BaseModel):
    rol: str
    nombre: str = ""
    fecha: str = ""


class Vigencia(BaseModel):
    """Cruce con LISTA-DOC (si está en el corpus)."""

    en_lista: bool = False
    version_vigente: str | None = None
    estado: str | None = None  # literal de LISTA-DOC
    vigente: bool | None = None  # None = no se pudo determinar


class ExtractionInfo(BaseModel):
    engine: str  # "azure-di prebuilt-layout 2024-11-30" | "pymupdf-fallback"
    extraction_version: str = EXTRACTION_VERSION
    extracted_at: str = ""
    seconds: float = 0.0
    ocr_confidence: float | None = None  # media de confianza de palabras (útil en escaneados)
    vision_model: str | None = None
    # digitales: texto de celdas/párrafos tomado de la capa PDF (PyMuPDF) dentro de las cajas de DI
    text_layer: dict[str, int] = {}  # {"reemplazados": n, "cambiados": n, "sin_palabras": n, "discrepantes": n}
    # escaneados: lectores independientes usados en el consenso de tablas
    scan_readers: dict[str, str] = {}  # {"di": "...", "claude": "az-opus", "gpt": "az-gpt-sol"}
    consensus: dict[str, int] = {}  # {"unanime": n, "mayoria": n, "dudoso": n, "sin_contraste": n}


class CoherenceIssue(BaseModel):
    """Incoherencia interna del documento. Es un AVISO para los agentes, no una corrección:
    puede ser un defecto real del documento o un error de lectura (ver `posible_ocr`)."""

    tipo: Literal["version", "orden_fechas", "historial", "independencia"]
    detalle: str
    ubicacion: str  # «Portada / Historial / pie», «Aprobaciones», «Tabla 3 (§4), H-01-02»…
    valores: dict[str, str] = {}
    posible_ocr: bool = False  # el documento es escaneado y alguna celda implicada fue dudosa en el consenso


class CellReview(BaseModel):
    """Celda de un escaneado en la que los lectores no coincidieron (o no hubo contraste).

    No se corrige nada en silencio: se guardan todas las lecturas y por qué se eligió una.
    """

    table_ref: str
    page: int = 0
    row: int | None = None  # índice de fila de datos (None = cabecera)
    row_id: str | None = None
    column: str
    lecturas: dict[str, str | None]  # {"di": "2025-01-29", "claude": "2026-01-29", "gpt": "2026-01-29"}
    valor: str  # el que queda en la tabla
    elegido: str  # "mayoria(claude,gpt)" | "formato(claude)" | "preferencia(claude)" | "di"
    # mayoria: ≥2 lectores iguales · menor: solo difieren en tildes/puntuación (manda el más fiable)
    # dudoso: sin mayoría (o la mayoría no cumple el formato) · sin_contraste: un único lector
    status: Literal["mayoria", "menor", "dudoso", "sin_contraste", "fila_solo_di", "fila_faltante"]
    motivo: str = ""


# ------------------------------------------------------------------ nivel elemento
class SectionRecord(BaseModel):
    ref: str  # "§5.6"
    title: str = ""
    level: int = 1
    page: int = 0
    text: str = ""
    clausulas: list[str] = []  # IS.I.OR.2xx citadas en título o texto


class RequirementRecord(BaseModel):
    req_id: str
    ubicacion: str  # formato canónico listo para el CSV: "C2L-SEC-025 (§6.4)"
    section_ref: str | None = None
    page: int = 0
    bbox: BBox | None = None
    text: str  # literal completo (incluye «Tipo: … · Verif.: …»)
    enunciado: str = ""  # solo la obligación, sin la coletilla Tipo/Verif
    tipo_req: str | None = None  # «Gobernanza», «Tratamiento»…
    clausula_declarada: str | None = None  # la que cita el propio requisito (IS.I.OR.2xx)
    cited_clauses: list[str] = []
    verificacion: str | None = None
    refs: list[str] = []  # otros IDs mencionados (expandidos: «016, 040» → SEC-REQ-016, SEC-REQ-040)
    valores_numericos: list[NumericValue] = []
    lenguaje_vago: list[str] = []  # marcadores de no-verificable / no-obligatorio
    fuente: Literal["prosa", "tabla"] = "prosa"
    duplicado: bool = False  # el mismo ID aparece más de una vez en el documento


class TableRecord(BaseModel):
    table_ref: str  # "Tabla 3" (numeración del documento) o "Tabla s/n-1"
    numbered: bool = True
    kind: Literal["contenido", "portada", "historial", "aprobaciones"] = "contenido"
    section_ref: str | None = None
    caption: str = ""
    pages: list[int] = []
    bbox: BBox | None = None
    regions: list[BBox] = []  # una caja por página (tablas partidas)
    columns: list[str]
    rows: list[dict[str, str]]
    row_ids: list[str | None] = []  # ID específico de cada fila (VUL-2026-027, R-17, u1005…) o None
    row_ubicaciones: list[str] = []  # "Tabla 1 (§2), VUL-2026-027" listo para el CSV
    id_column: str | None = None
    merged_from: int = 1  # nº de tablas DI unidas (tablas partidas entre páginas)
    row_check: str | None = None  # resultado del control de filas («ok 200/200», «faltan 3»…)
    # tipo de cada columna: fecha | plazo | booleano | estado | enumerado | persona | id | clausula | numero | texto
    column_types: dict[str, str] = {}
    # valores normalizados por fila, solo de las columnas tipadas (las celdas literales siguen en `rows`):
    # fecha → "2026-04-26" · plazo → {"valor": 30, "unidad": "d", "raw": "30 días"} · booleano → true/false ·
    # numero → 11.0 · clausula → "IS.I.OR.240" · estado → "abierto" · persona/id → texto limpio · vacío → null
    typed_rows: list[dict[str, Any]] = []


class FigureEdge(BaseModel):
    origen: str
    destino: str
    etiqueta: str = ""
    protocolo: str | None = None
    cifrado: str | None = None  # «TLS 1.3», «AES-256», «ninguno», None = no indicado
    via: list[str] = []  # nodos intermedios (firewall, DMZ…)
    bidireccional: bool = False


class FigureNode(BaseModel):
    id: str
    etiqueta: str
    zona: str | None = None
    tipo: str | None = None  # sistema, red, usuario, control de seguridad…


class FigureGraph(BaseModel):
    """Descripción estructurada de un diagrama (salida de GPT visión, validada con esquema)."""

    tipo_diagrama: str = ""  # arquitectura, flujo de datos, topología, proceso…
    nodos: list[FigureNode] = []
    aristas: list[FigureEdge] = []
    zonas: list[str] = []
    pasos: list[str] = []  # si es un diagrama de proceso, pasos en orden
    descripcion: str = ""  # 1-3 frases
    texto_visible: list[str] = []  # etiquetas literales leídas en la imagen


class FigureRecord(BaseModel):
    figure_ref: str  # "Figura 2"
    ubicacion: str  # "Figura 2 (§2.3)"
    section_ref: str | None = None
    caption: str = ""
    page: int = 0
    bbox: BBox | None = None
    png_path: str = ""
    ocr_labels: list[str] = []  # textos que DI lee dentro de la figura
    nearby_text: str = ""  # texto de su § (para contrastar figura ↔ prosa)
    graph: FigureGraph | None = None


class Reference(BaseModel):
    origen: str  # req_id, "Tabla 3", "§5.2"…
    destino: str  # código de documento, ID de requisito o §
    tipo: Literal["documento", "requisito", "seccion", "clausula"]


# ------------------------------------------------------------------ documento completo
class DocumentRecord(BaseModel):
    # identificación
    doc_code: str
    doc_code_source: str = ""  # portada | metadato_pdf | nombre_fichero | nucleo
    title: str = ""
    subtitle: str = ""
    version: str | None = None
    tipo_documento: str = ""
    clasificacion: str = ""
    marco_normativo: str = ""
    clausulas_declaradas: list[str] = []
    family: str
    rango_jerarquia: int = 4  # 1 Part-IS · 2 STD · 3 LISTA-DOC · 4 políticas/SRS/procedimientos · 5 registros/informes
    es_referencia: bool = False
    subsistema: str | None = None
    # fechas
    doc_date: date | None = None  # fecha de aprobación
    cutoff_date: date | None = None  # «fecha de corte» de los registros
    historial: list[HistoryEntry] = []
    aprobaciones: list[Approval] = []
    vigencia: Vigencia = Field(default_factory=Vigencia)
    # fichero
    file_path: str
    file_name: str = ""
    sha256: str = ""
    url_visor: str | None = None
    n_pages: int = 0
    is_scanned: bool = False
    scanned_pages: list[int] = []
    extraction: ExtractionInfo | None = None
    # contenido
    markdown: str = ""  # markdown de DI tal cual (offsets y citas literales)
    sections: list[SectionRecord] = []
    requirements: list[RequirementRecord] = []
    tables: list[TableRecord] = []
    figures: list[FigureRecord] = []
    references: list[Reference] = []
    docs_referenciados: list[str] = []
    known_ids: list[str] = []
    coherencia: list[CoherenceIssue] = []  # versiones, orden de fechas, independencia responsable/verificador
    personas: list[str] = []  # nombres que aparecen en el documento (directorio del corpus: personas.json)
    cell_reviews: list[CellReview] = []  # escaneados: celdas sin unanimidad entre DI / Claude / GPT
    warnings: list[str] = []

    # -------------------------------------------------------------- contrato
    def to_parsed(self) -> ParsedDocument:
        seen: set[str] = set()
        reqs: list[Requirement] = []
        for r in self.requirements:
            if r.req_id in seen:
                continue
            seen.add(r.req_id)
            reqs.append(Requirement(req_id=r.req_id, section_ref=r.section_ref, page=r.page, text=r.text,
                                    cited_clauses=r.cited_clauses, refs=r.refs))
        return ParsedDocument(
            doc_code=self.doc_code,
            version=self.version,
            title=self.title if not self.subtitle else f"{self.title} — {self.subtitle}",
            family=self.family,
            file_path=self.file_path,
            sha256=self.sha256,
            is_scanned=self.is_scanned,
            n_pages=self.n_pages,
            doc_date=self.doc_date,
            cutoff_date=self.cutoff_date,
            markdown=self.markdown,
            sections=[Section(ref=s.ref, title=s.title, page=s.page, text=s.text) for s in self.sections],
            requirements=reqs,
            tables=[TableData(table_ref=t.table_ref, section_ref=t.section_ref, page=t.pages[0] if t.pages else 0,
                              caption=t.caption, columns=t.columns, rows=t.rows)
                    for t in self.tables if t.kind == "contenido"],
            figures=[FigureCrop(figure_ref=f.figure_ref, section_ref=f.section_ref, page=f.page, caption=f.caption,
                                png_path=f.png_path, nearby_text=f.nearby_text) for f in self.figures],
            known_ids=self.known_ids,
            warnings=self.warnings,
        )
