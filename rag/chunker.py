"""Chunking estructural y adaptativo alineado con puntuar.py y ARQUITECTURA.md §5.

Convierte `ParsedDocument` (o pares `.json` + `.md` de extraction/) y `NormClause`
(de EASA Part-IS) en `RAGChunk` listos para vectorizar e indexar en Azure AI Search.

Características clave:
1. Límites de tokens adaptativos (`ChunkingProfile`) según el tipo de bloque
   (`requirement`, `clause` IR vs AMC/GM, `table`, `section`, `figure`) y el modelo
   de embeddings, evitando partir requisitos atómicos salvo que superen el tope duro.
2. Ubicación canónica de filas de tabla para los 3 casos de `puntuar.py` (ARQUITECTURA.md §5):
   - ID específico `PAT` en columnas de identificador (`Tabla N (§X), VUL-2026-071`)
   - Sistema + Fecha (`Tabla N, OPC (2026-01-22 21:46)`)
   - Etiqueta de primera celda entre comillas españolas (`Tabla N (§X), «Protocolo de transporte»`)
3. Prevención de claves espurias: busca el ID de fila primero en columnas de ID
   para no arrastrar IDs citados en columnas de observaciones/referencias.
4. Deduplicación prosa vs requisitos: evita indexar secciones que solo repiten
   literalmente requisitos ya indexados individualmente.
5. Extracción multilínea de requisitos y soporte de figuras (`Figura N (§X)`).
"""
from __future__ import annotations

import hashlib
import json
import re
import unicodedata
from pathlib import Path
from typing import Any, Literal

from pydantic import BaseModel, Field

from extraction.doc_metadata import detect_doc_code, detect_family
from extraction.models import DocumentRecord
from extraction.structure import find_cutoff_date, find_known_ids
from shared.puntuar import PAT, claves
from shared.schemas import FigureCrop, NormClause, ParsedDocument, Requirement, Section, TableData

CHARS_PER_TOKEN = 3.8  # ratio conservador en español técnico + códigos

_HEADING_RE = re.compile(
    r"^(?:#{1,6}\s*)?(?:§\s*(\d+(?:\.\d+)*)|(\d+(?:\.\d+)+)\s+|Capítulo\s+(\d+))\s*(.*)$",
    re.IGNORECASE,
)
_REQ_START_RE = re.compile(
    r"^\s*(?:[-*•]\s*)?(?:\*\*)?([A-Z0-9]{2,4}-SEC-\d{3}|SEC-REQ-\d{3}|DIR-\d{2})(?:\*\*)?[\s.:|\-—]+(.+)$"
)
_FIGURE_CAPTION_RE = re.compile(r"^\s*(?:\*\*)?(Figura\s+\d+)(?:\*\*)?[.\s:—\-]*(.*)$", re.IGNORECASE)
_CLAUSE_RE = re.compile(r"IS\.I\.OR\.2\d{2}(?:\([a-z]\)(?:\(\d+\))?)?")
_SYS_CODE_RE = re.compile(r"\b(C2L|MPS|MDR|OPC|RMG|TLM|XIG|IAM|SLM|SUS)\b")
_ISO_DATE_RE = re.compile(r"\b(\d{4}-\d{2}-\d{2}(?:[ T]\d{2}:\d{2})?)\b")
_PAT_COMPILED = [re.compile(p) for p in PAT]
_SAFE_KEY_RE = re.compile(r"[^A-Za-z0-9_\-=]")

_ID_COL_HINTS = ("id", "código", "codigo", "req", "cuenta", "usuario", "hallazgo", "riesgo", "regla", "item", "ref")


class ChunkingProfile(BaseModel):
    """Perfiles de tamaño en tokens adaptativos según el contenido y el modelo de embeddings."""

    model_max_input_tokens: int = 512  # tope seguro universal (GTE=512, Qwen/Azure>=8192)
    requirement_max_tokens: int = 420  # mantener requisitos íntegros salvo que sean enormes
    clause_ir_max_tokens: int = 380  # artículos IR (IS.I.OR.xxx) completos con sus subpuntos
    clause_amc_gm_max_tokens: int = 280  # guía AMC/GM más larga: ventana media
    section_max_tokens: int = 280  # prosa general
    table_max_tokens: int = 260  # bloques de tabla con cabecera repetida
    overlap_tokens: int = 40  # solapamiento semántico (~150 caracteres)
    dedup_req_lines_in_sections: bool = True  # quita de la sección líneas ya cubiertas por requirements
    skip_full_table_when_all_rows_indexed: bool = True  # en registros largos evita duplicar tabla + 100 filas

    @classmethod
    def for_Document_or_model(
        cls,
        *,
        embedding_model: str = "text-embedding-3-large",
        family: str = "",
    ) -> ChunkingProfile:
        """Ajusta automáticamente los límites según el modelo de embeddings y la familia."""
        is_512_model = "gte-" in embedding_model.lower() or "512" in embedding_model.lower()
        hard_cap = 460 if is_512_model else 800
        # En políticas/procedimientos las secciones narrativas agradecen un poco más de contexto
        sec_tokens = 320 if family.startswith(("02_", "03_", "09_")) else 280
        return cls(
            model_max_input_tokens=512 if is_512_model else 8192,
            requirement_max_tokens=min(420, hard_cap),
            clause_ir_max_tokens=min(380, hard_cap),
            clause_amc_gm_max_tokens=min(280, hard_cap),
            section_max_tokens=min(sec_tokens, hard_cap),
            table_max_tokens=min(260, hard_cap),
        )


DEFAULT_PROFILE = ChunkingProfile()
DEFAULT_MAX_TOKENS = DEFAULT_PROFILE.section_max_tokens
DEFAULT_OVERLAP_TOKENS = DEFAULT_PROFILE.overlap_tokens
DEFAULT_CHUNK_SIZE = int(DEFAULT_MAX_TOKENS * CHARS_PER_TOKEN)
DEFAULT_CHUNK_OVERLAP = int(DEFAULT_OVERLAP_TOKENS * CHARS_PER_TOKEN)


def estimate_tokens(text: str) -> int:
    """Estimación rápida y conservadora de tokens BPE en español técnico (sin requerir tiktoken)."""
    if not text:
        return 0
    by_chars = int(len(text) / CHARS_PER_TOKEN) + 1
    words_and_punct = len(re.findall(r"\w+|[^\w\s]", text))
    by_words = int(words_and_punct * 1.15)
    return max(by_chars, by_words)


Role = Literal["normativa", "estandar", "auditado", "contexto"]
ChunkType = Literal["requirement", "section", "table", "table_row", "figure", "clause", "documento"]

# Metadatos opcionales (salida v1.4 de extraction/). Todos con valor por defecto: los JSON de chunks
# antiguos siguen validando y los campos vacíos no cambian nada en la búsqueda.
META_FIELDS = (
    "rango_jerarquia", "tipo_documento", "subsistema", "vigente", "estado_vigencia", "doc_date", "cutoff_date",
    "is_scanned", "dudoso_ocr", "avisos", "personas", "docs_referenciados", "clausulas_declaradas",
    "row_id", "fecha", "sistema",
)


class RAGChunk(BaseModel):
    """Unidad indexable para RAG (Azure AI Search / búsqueda híbrida en RAM)."""

    chunk_id: str  # clave segura para Azure AI Search ([A-Za-z0-9_-=])
    doc_code: str  # "SRS-SEC-C2L", "STD-SEC-001", "EASA-PART-IS"
    version: str | None = None
    family: str  # "01_especificaciones", "05_registros_operativos", "normativa"
    role: Role
    chunk_type: ChunkType
    ubicacion: str  # formato canónico de ARQUITECTURA.md §5
    section_ref: str | None = None
    page: int = 0
    text: str  # texto enriquecido con cabecera contextual
    raw_text: str = ""  # texto literal sin prefijo contextual
    token_count: int = 0  # tokens estimados del chunk enriquecido
    cited_clauses: list[str] = Field(default_factory=list)
    specific_keys: list[str] = Field(default_factory=list)
    generic_keys: list[str] = Field(default_factory=list)
    # --- metadatos del documento (DocumentRecord)
    rango_jerarquia: int | None = None  # 1 Part-IS · 2 STD · 3 LISTA-DOC · 4 políticas/SRS · 5 registros
    tipo_documento: str = ""
    subsistema: str = ""
    vigente: bool | None = None  # cruce con LISTA-DOC; None = no determinado
    estado_vigencia: str = ""
    doc_date: str = ""  # ISO
    cutoff_date: str = ""  # ISO
    is_scanned: bool = False
    docs_referenciados: list[str] = Field(default_factory=list)
    clausulas_declaradas: list[str] = Field(default_factory=list)
    # --- metadatos del elemento
    dudoso_ocr: bool = False  # alguna celda del elemento quedó sin consenso entre lectores (escaneados)
    avisos: list[str] = Field(default_factory=list)  # tipos de incoherencia interna que lo afectan
    personas: list[str] = Field(default_factory=list)
    row_id: str = ""
    fecha: str = ""  # primera fecha normalizada de la fila (ISO)
    sistema: str = ""  # código de sistema (C2L, OPC…) de la fila o del documento

    def to_search_doc(self, vector: list[float] | None = None) -> dict:
        """Diccionario listo para subir a Azure AI Search (None → valor vacío del tipo)."""
        doc = {
            "id": self.chunk_id,
            "doc_code": self.doc_code,
            "version": self.version or "",
            "family": self.family,
            "role": self.role,
            "chunk_type": self.chunk_type,
            "ubicacion": self.ubicacion,
            "section_ref": self.section_ref or "",
            "page": self.page,
            "text": self.text,
            "raw_text": self.raw_text,
            "token_count": self.token_count,
            "cited_clauses": self.cited_clauses,
            "specific_keys": self.specific_keys,
            "generic_keys": self.generic_keys,
        }
        for f in META_FIELDS:
            doc[f] = getattr(self, f)
        if vector is not None:
            doc["vector"] = vector
        return doc

    @classmethod
    def from_search_doc(cls, d: dict) -> RAGChunk:
        d = {k: v for k, v in d.items() if v is not None and k != "vector" and not k.startswith("@")}
        d["chunk_id"] = d.pop("id")
        d["version"] = d.get("version") or None
        d["section_ref"] = d.get("section_ref") or None
        return cls.model_validate(d)


def _make_chunk_id(doc_code: str, chunk_type: str, ubicacion: str, idx: int = 0) -> str:
    raw = f"{doc_code}|{chunk_type}|{ubicacion}|{idx}"
    digest = hashlib.sha1(raw.encode("utf-8")).hexdigest()[:10]
    prefix = _SAFE_KEY_RE.sub("_", f"{doc_code}_{chunk_type}_{ubicacion}")[:48].strip("_")
    return f"{prefix}_{digest}"


def _classify_role(doc_code: str, family: str) -> Role:
    code = doc_code.upper()
    if code.startswith("EASA") or code.startswith("PART-IS") or family == "normativa":
        return "normativa"
    if code.startswith("STD-SEC-001") or code.startswith("LISTA-DOC"):
        return "estandar"
    return "auditado"


def _build_chunk(
    *,
    doc_code: str,
    version: str | None,
    family: str,
    role: Role,
    chunk_type: ChunkType,
    ubicacion: str,
    section_ref: str | None,
    page: int,
    raw_text: str,
    cited_clauses: list[str] | None = None,
    idx: int = 0,
    meta: dict[str, Any] | None = None,
) -> RAGChunk:
    esp, gen = claves(ubicacion)
    clauses = cited_clauses if cited_clauses is not None else sorted(set(_CLAUSE_RE.findall(raw_text)))
    meta = meta or {}
    ver_str = f" v{version}" if version else ""
    sec_str = f" · {section_ref}" if section_ref and section_ref not in ubicacion else ""
    tags = "".join(f" · {t}" for t in (
        meta.get("subsistema"),
        "NO VIGENTE" if meta.get("vigente") is False else None,
        "lectura OCR dudosa" if meta.get("dudoso_ocr") else None,
    ) if t)
    header = f"[{doc_code}{ver_str} · {ubicacion}{sec_str}{tags}]"
    enriched = f"{header}\n{raw_text.strip()}"
    return RAGChunk(
        **{k: v for k, v in meta.items() if k in META_FIELDS and v is not None},
        chunk_id=_make_chunk_id(doc_code, chunk_type, ubicacion, idx),
        doc_code=doc_code,
        version=version,
        family=family,
        role=role,
        chunk_type=chunk_type,
        ubicacion=ubicacion,
        section_ref=section_ref,
        page=page,
        text=enriched,
        raw_text=raw_text.strip(),
        token_count=estimate_tokens(enriched),
        cited_clauses=clauses,
        specific_keys=sorted(esp),
        generic_keys=sorted(gen),
    )


def _split_long_block(block: str, size: int) -> list[str]:
    """Trocea un bloque > size por frases o líneas (conservando los saltos) y, si hace falta, por longitud."""
    pieces = [s.strip() for s in re.split(r"(?<=[.!?])\s+|\n", block) if s.strip()]
    out: list[str] = []
    buf = ""
    for s in pieces:
        while len(s) > size:  # línea gigante: corte duro
            if buf:
                out.append(buf)
                buf = ""
            out.append(s[:size])
            s = s[size:].lstrip()
        if not s:
            continue
        if buf and len(buf) + len(s) + 1 > size:
            out.append(buf)
            buf = s
        else:
            buf = f"{buf}\n{s}" if buf else s
    if buf:
        out.append(buf)
    return out


def split_prose_with_overlap(
    text: str,
    chunk_size: int = DEFAULT_CHUNK_SIZE,
    chunk_overlap: int = DEFAULT_CHUNK_OVERLAP,
) -> list[str]:
    """Divide texto de prosa largo sin cortar frases a la mitad ni dejar encabezados huérfanos."""
    clean = text.replace("\r\n", "\n").replace("\r", "\n").strip()
    if not clean:
        return []
    if len(clean) <= chunk_size:
        return [clean]

    paragraphs = [p.strip() for p in re.split(r"\n\s*\n", clean) if p.strip()]
    chunks: list[str] = []
    current = ""

    def _overlap_tail(block: str) -> str:
        if chunk_overlap <= 0 or not block:
            return ""
        sents = [s.strip() for s in re.split(r"(?<=[.!?])\s+|\n+", block) if s.strip()]
        tail: list[str] = []
        total = 0
        for s in reversed(sents):
            if total + len(s) + 1 <= chunk_overlap:
                tail.insert(0, s)
                total += len(s) + 1
            else:
                break
        return " ".join(tail).strip()

    for para in paragraphs:
        if len(para) > chunk_size:
            # bloque que no cabe ni solo (p. ej. tabla volcada línea a línea sin puntos ni líneas en blanco):
            # se corta por frases/líneas y, en último caso, por longitud. Nunca se emite un chunk > chunk_size.
            if current:
                chunks.append(current)
            pieces = _split_long_block(para, chunk_size)
            chunks.extend(pieces[:-1])
            current = pieces[-1] if pieces else ""
            continue
        if len(current) + len(para) + 2 <= chunk_size:
            current = f"{current}\n\n{para}".strip() if current else para
        else:
            if current:
                chunks.append(current)
                tail = _overlap_tail(current)
                current = f"{tail}\n\n{para}".strip() if tail and len(tail) + len(para) + 2 <= chunk_size else para
            else:
                sents = [s.strip() for s in re.split(r"(?<=[.!?])\s+", para) if s.strip()]
                buf = ""
                for s in sents:
                    if len(buf) + len(s) + 1 <= chunk_size:
                        buf = f"{buf} {s}".strip() if buf else s
                    else:
                        if buf:
                            chunks.append(buf)
                        buf = s
                current = buf

    if current:
        chunks.append(current)
    return chunks


def extract_requirements_multiline(markdown: str) -> list[Requirement]:
    """Extrae requisitos (incluso multilínea) con su `section_ref` desde el Markdown."""
    if not markdown:
        return []

    reqs: list[Requirement] = []
    seen: set[str] = set()
    current_sec: str | None = None
    active_id: str | None = None
    active_sec: str | None = None
    active_lines: list[str] = []

    def _flush() -> None:
        nonlocal active_id, active_sec, active_lines
        if active_id and active_id not in seen:
            seen.add(active_id)
            full_text = " ".join(active_lines).strip()
            clauses = sorted(set(_CLAUSE_RE.findall(full_text)))
            other_refs = sorted(
                {m for p in _PAT_COMPILED[:4] for m in p.findall(full_text) if m != active_id}
            )
            reqs.append(
                Requirement(
                    req_id=active_id,
                    section_ref=active_sec,
                    page=1,
                    text=full_text,
                    cited_clauses=clauses,
                    refs=other_refs,
                )
            )
        active_id = None
        active_sec = None
        active_lines = []

    for line in markdown.splitlines():
        stripped = line.strip()
        if not stripped:
            _flush()
            continue
        if m_head := _HEADING_RE.match(stripped):
            _flush()
            sec_num = m_head.group(1) or m_head.group(2) or m_head.group(3)
            current_sec = f"§{sec_num}"
            continue
        if stripped.startswith("|") or _FIGURE_CAPTION_RE.match(stripped) or stripped.lower().startswith("tabla "):
            _flush()
            continue
        if m_req := _REQ_START_RE.match(stripped):
            _flush()
            active_id = m_req.group(1)
            active_sec = current_sec
            active_lines = [m_req.group(2).strip()]
        elif active_id is not None:
            active_lines.append(stripped)

    _flush()
    return reqs


def extract_sections_from_markdown(markdown: str) -> list[Section]:
    """Fallback cuando `doc.sections` aún viene vacío del stub de extraction/structure.py."""
    if not markdown or not markdown.strip():
        return []

    sections: list[Section] = []
    current_ref = "§1"
    current_title = "Inicio"
    buf: list[str] = []

    for line in markdown.splitlines():
        stripped = line.strip()
        m = _HEADING_RE.match(stripped)
        if m:
            if buf:
                body = "\n".join(buf).strip()
                if body:
                    sections.append(Section(ref=current_ref, title=current_title, page=1, text=body))
                buf = []
            sec_num = m.group(1) or m.group(2) or m.group(3)
            current_ref = f"§{sec_num}"
            current_title = (m.group(4) or "").strip(" .:-#")
        else:
            buf.append(line)

    if buf:
        body = "\n".join(buf).strip()
        if body:
            sections.append(Section(ref=current_ref, title=current_title, page=1, text=body))
    return sections


def extract_tables_from_markdown(markdown: str) -> list[TableData]:
    """Extrae tablas en formato Markdown (| col1 | col2 |) cuando el JSON no trae `tables`."""
    if not markdown or "|" not in markdown:
        return []

    lines = markdown.splitlines()
    tables: list[TableData] = []
    current_sec: str | None = None
    last_table_title = ""
    table_counter = 0
    i = 0

    table_caption_re = re.compile(r"\b(Tabla\s+\d+)\b[.\s:—\-]*(.*)", re.IGNORECASE)
    sep_row_re = re.compile(r"^\s*\|?(?:\s*:?-{2,}:?\s*\|)+\s*:?-{2,}:?\s*\|?\s*$")

    while i < len(lines):
        stripped = lines[i].strip()
        m_head = _HEADING_RE.match(stripped)
        if m_head:
            sec_num = m_head.group(1) or m_head.group(2) or m_head.group(3)
            current_sec = f"§{sec_num}"
        if m_cap := table_caption_re.search(stripped):
            last_table_title = f"{m_cap.group(1).title()}|{m_cap.group(2).strip()}"

        if "|" in stripped and (i + 1) < len(lines) and sep_row_re.match(lines[i + 1].strip()):
            cols = [c.strip() for c in stripped.strip("|").split("|")]
            i += 2
            rows: list[dict[str, str]] = []
            while i < len(lines) and "|" in lines[i].strip() and not sep_row_re.match(lines[i].strip()):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                row_dict = {cols[idx]: (cells[idx] if idx < len(cells) else "") for idx in range(len(cols))}
                if any(row_dict.values()):
                    rows.append(row_dict)
                i += 1

            table_counter += 1
            if last_table_title:
                t_ref, t_cap = last_table_title.split("|", 1)
                last_table_title = ""
            else:
                t_ref, t_cap = f"Tabla {table_counter}", ""

            if cols and rows:
                tables.append(
                    TableData(
                        table_ref=t_ref,
                        section_ref=current_sec,
                        page=1,
                        caption=t_cap,
                        columns=cols,
                        rows=rows,
                    )
                )
            continue
        i += 1

    return tables


# ------------------------------------------------------------------ contrato con extraction/
# El extractor escribe `<out>/docs/<doc_code>.json` = DocumentRecord (superconjunto de ParsedDocument).
# Si lo recibimos, NO reconstruimos nada desde el markdown: usamos `to_parsed()` (contrato congelado)
# y las ubicaciones que ya calcula el extractor con las mismas regex que puntuar.py.
_RECORD_KEYS = {"doc_code_source", "rango_jerarquia", "extraction", "vigencia"}
_FRONT_MATTER_RE = re.compile(r"\A---\n.*?\n---\n", re.DOTALL)


def is_document_record(data: Any) -> bool:
    return isinstance(data, dict) and "doc_code" in data and bool(_RECORD_KEYS & data.keys())


def strip_front_matter(md: str) -> str:
    """Quita la cabecera YAML que extraction/writer.py antepone al `.md`."""
    return _FRONT_MATTER_RE.sub("", md, count=1)


def record_ubicaciones(rec: DocumentRecord) -> tuple[dict[str, str], dict[str, list[str]]]:
    """Ubicaciones canónicas calculadas por el extractor: req_id → ubicación, table_ref → [ubicación por fila]."""
    reqs: dict[str, str] = {}
    for r in rec.requirements:  # misma regla que to_parsed(): gana la primera aparición del ID
        if r.ubicacion:
            reqs.setdefault(r.req_id, r.ubicacion)
    rows = {t.table_ref: list(t.row_ubicaciones) for t in rec.tables
            if t.kind == "contenido" and len(t.row_ubicaciones) == len(t.rows)}
    return reqs, rows


_ROLE_BY_RANGO: dict[int, Role] = {1: "normativa", 2: "estandar", 3: "estandar", 4: "auditado", 5: "auditado"}
_DOUBTFUL = {"dudoso", "fila_faltante"}


def _record_role(rec: DocumentRecord) -> Role:
    return _ROLE_BY_RANGO.get(rec.rango_jerarquia) or _classify_role(rec.doc_code, rec.family)


def _doc_meta(rec: DocumentRecord) -> dict[str, Any]:
    """Metadatos de documento que viajan en todos sus chunks."""
    return {
        "rango_jerarquia": rec.rango_jerarquia,
        "tipo_documento": rec.tipo_documento,
        "subsistema": rec.subsistema or "",
        "vigente": rec.vigencia.vigente,
        "estado_vigencia": rec.vigencia.estado or "",
        "doc_date": rec.doc_date.isoformat() if rec.doc_date else "",
        "cutoff_date": rec.cutoff_date.isoformat() if rec.cutoff_date else "",
        "is_scanned": rec.is_scanned,
        "docs_referenciados": list(rec.docs_referenciados),
        "clausulas_declaradas": list(rec.clausulas_declaradas),
        "sistema": rec.subsistema or "",
    }


def _fmt_typed(value: Any) -> str:
    if isinstance(value, bool):
        return "sí" if value else "no"
    if isinstance(value, dict):  # plazo
        return f"{_fmt_typed(value.get('valor'))} {value.get('unidad') or ''}".strip()
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    return str(value)


def _fold(s: str) -> str:
    s = unicodedata.normalize("NFKD", s.lower())
    return re.sub(r"\s+", "", "".join(ch for ch in s if not unicodedata.combining(ch)))


def _row_text(columns: list[str], row: dict[str, str], typed: dict[str, Any]) -> str:
    """«Col: literal» por celda; si el valor normalizado aporta algo (plazo, sí/no, fecha), va entre corchetes."""
    parts = []
    for c in columns:
        lit = str(row.get(c, "")).strip()
        if not lit:
            continue
        norm = typed.get(c)
        extra = _fmt_typed(norm) if norm is not None else ""
        parts.append(f"{c}: {lit} [{extra}]" if extra and _fold(extra) not in _fold(lit) else f"{c}: {lit}")
    return " · ".join(parts)


def _issues_for(rec: DocumentRecord, table_ref: str, row_id: str | None) -> list[str]:
    """Tipos de incoherencia cuya ubicación cae en esa tabla (y esa fila, si tiene ID)."""
    out = []
    for i in rec.coherencia:
        if table_ref in i.ubicacion and (not row_id or row_id in i.ubicacion):
            out.append(i.tipo)
    return sorted(set(out))


def _ficha_text(rec: DocumentRecord) -> str:
    lines = [f"{rec.doc_code} v{rec.version or '?'} — {rec.title}" + (f" — {rec.subtitle}" if rec.subtitle else "")]
    if rec.tipo_documento:
        lines.append(f"Tipo: {rec.tipo_documento} · familia {rec.family} · rango {rec.rango_jerarquia}")
    if rec.subsistema:
        lines.append(f"Subsistema: {rec.subsistema}")
    v = rec.vigencia
    if v.en_lista:
        lines.append(f"Vigencia (LISTA-DOC): {v.estado or '?'} · versión vigente {v.version_vigente or '?'} · "
                     f"{'vigente' if v.vigente else 'NO vigente' if v.vigente is False else 'sin determinar'}")
    if rec.marco_normativo:
        lines.append(f"Marco normativo: {rec.marco_normativo}")
    if rec.clausulas_declaradas:
        lines.append("Cláusulas declaradas: " + ", ".join(rec.clausulas_declaradas))
    if rec.doc_date or rec.cutoff_date:
        lines.append(f"Fecha de aprobación: {rec.doc_date or '—'} · fecha de corte: {rec.cutoff_date or '—'}")
    for a in rec.aprobaciones:
        lines.append(f"{a.rol}: {a.nombre or '—'} ({a.fecha or 's/f'})")
    for h in rec.historial:
        lines.append(f"Historial v{h.version} {h.fecha} {h.autor}: {h.cambios}".strip())
    if rec.docs_referenciados:
        lines.append("Documentos referenciados: " + ", ".join(rec.docs_referenciados))
    for i in rec.coherencia:
        lines.append(f"Aviso de coherencia ({i.tipo}) en {i.ubicacion}: {i.detalle}")
    return "\n".join(lines)


def chunk_document_record(
    rec: DocumentRecord,
    *,
    include_table_rows: bool = True,
    profile: ChunkingProfile | None = None,
) -> list[RAGChunk]:
    """Camino preferente: `DocumentRecord` completo de extraction/ → RAGChunk con todos sus metadatos.

    Mismas unidades que `chunk_parsed_document` (requisito, fila, tabla, figura, sección) con las
    ubicaciones que calcula el extractor, más una ficha por documento (`chunk_type="documento"`).
    No se reconstruye nada desde el markdown.
    """
    doc_code, family, version = rec.doc_code, rec.family, rec.version
    role = _record_role(rec)
    prof = profile or ChunkingProfile.for_Document_or_model(family=family)
    overlap = int(prof.overlap_tokens * CHARS_PER_TOKEN)
    base = _doc_meta(rec)
    chunks: list[RAGChunk] = []

    def add(chunk_type: ChunkType, ubicacion: str, section_ref: str | None, page: int, raw: str,
            clauses: list[str] | None = None, idx: int = 0, **extra: Any) -> None:
        chunks.append(_build_chunk(doc_code=doc_code, version=version, family=family, role=role,
                                   chunk_type=chunk_type, ubicacion=ubicacion, section_ref=section_ref, page=page,
                                   raw_text=raw, cited_clauses=clauses, idx=idx, meta={**base, **extra}))

    # 0. Ficha del documento (metadatos que ningún otro chunk lleva en el texto)
    add("documento", "Ficha del documento", None, 1, _ficha_text(rec), personas=list(rec.personas),
        avisos=sorted({i.tipo for i in rec.coherencia}))

    # 1. Requisitos (la primera aparición de cada ID, como to_parsed())
    seen: set[str] = set()
    indexed_req_ids: set[str] = set()
    req_size = int(prof.requirement_max_tokens * CHARS_PER_TOKEN)
    for r in rec.requirements:
        if r.req_id in seen:
            continue
        seen.add(r.req_id)
        indexed_req_ids.add(r.req_id)
        clauses = sorted(set(r.cited_clauses) | ({r.clausula_declarada} if r.clausula_declarada else set()))
        ubic = r.ubicacion or _format_req_ubicacion(Requirement(req_id=r.req_id, section_ref=r.section_ref,
                                                                text=r.text), r.section_ref)
        for idx, part in enumerate(split_prose_with_overlap(r.text, req_size, overlap) or [r.text]):
            add("requirement", ubic, r.section_ref, r.page, f"{r.req_id}: {part}", clauses or None, idx,
                row_id=r.req_id)

    # 2. Tablas de contenido y sus filas (historial/aprobaciones/portada van en la ficha)
    doubtful: dict[str, set[int]] = {}
    for cr in rec.cell_reviews:
        if cr.status in _DOUBTFUL and cr.row is not None:
            doubtful.setdefault(cr.table_ref, set()).add(cr.row)
    for t in rec.tables:
        if t.kind != "contenido":
            continue
        page = t.pages[0] if t.pages else 0
        tdata = TableData(table_ref=t.table_ref, section_ref=t.section_ref, page=page, caption=t.caption,
                          columns=t.columns, rows=t.rows)
        t_ubic = f"{t.table_ref} ({t.section_ref})" if t.section_ref else t.table_ref
        bad_rows = doubtful.get(t.table_ref, set())
        date_cols = [c for c in t.columns if t.column_types.get(c) == "fecha"]
        person_cols = [c for c in t.columns if t.column_types.get(c) == "persona"]
        n_rows = 0
        row_chunks_start = len(chunks)
        if include_table_rows:
            for i, row in enumerate(t.rows):
                ubic = t.row_ubicaciones[i] if i < len(t.row_ubicaciones) and t.row_ubicaciones[i] else \
                    _format_table_row_ubicacion(tdata, row, allow_label_fallback=role == "estandar")
                if not ubic:
                    continue
                typed = t.typed_rows[i] if i < len(t.typed_rows) else {}
                row_id = (t.row_ids[i] if i < len(t.row_ids) else None) or ""
                row_txt = " | ".join(str(v) for v in row.values() if v)
                m_sys = _SYS_CODE_RE.search(row_txt)
                fecha = next((str(typed[c]) for c in date_cols if typed.get(c)), "")
                add("table_row", ubic, t.section_ref, page, _row_text(t.columns, row, typed), None, i,
                    row_id=row_id, fecha=fecha, sistema=m_sys.group(1) if m_sys else base["sistema"],
                    dudoso_ocr=i in bad_rows, avisos=_issues_for(rec, t.table_ref, row_id or None),
                    personas=sorted({str(typed.get(c) or row.get(c, "")).strip() for c in person_cols} - {""}))
                n_rows += 1
        row_chunks = chunks[row_chunks_start:]
        del chunks[row_chunks_start:]
        if not (prof.skip_full_table_when_all_rows_indexed and len(t.rows) > 10 and n_rows == len(t.rows)):
            for idx, part in enumerate(split_table_by_rows(tdata, max_tokens=prof.table_max_tokens)):
                add("table", t_ubic, t.section_ref, page, part, None, idx, dudoso_ocr=bool(bad_rows),
                    avisos=_issues_for(rec, t.table_ref, None))
        chunks.extend(row_chunks)

    # 3. Figuras: pie + etiquetas leídas en la imagen + grafo (si se extrajo con --vision) + texto cercano
    for idx, f in enumerate(rec.figures):
        parts = [f"{f.figure_ref}: {f.caption}".strip(": ")]
        if f.ocr_labels:
            parts.append("Etiquetas: " + ", ".join(f.ocr_labels))
        if g := f.graph:
            if g.descripcion:
                parts.append(g.descripcion)
            for e in g.aristas:
                attrs = ", ".join(x for x in (e.protocolo, f"cifrado {e.cifrado}" if e.cifrado else None) if x)
                parts.append(f"{e.origen} {'↔' if e.bidireccional else '→'} {e.destino}"
                             + (f" ({attrs})" if attrs else "") + (f" vía {', '.join(e.via)}" if e.via else ""))
        if f.nearby_text:
            parts.append(f.nearby_text)
        text = "\n".join(p for p in parts if p).strip()
        if text:
            add("figure", f.ubicacion or f.figure_ref, f.section_ref, f.page, text, None, idx)

    # 4. Prosa por sección (sin las líneas que ya son chunks `requirement`)
    sec_size = int(prof.section_max_tokens * CHARS_PER_TOKEN)
    for s in rec.sections:
        body = _strip_indexed_req_lines(s.text, indexed_req_ids) if prof.dedup_req_lines_in_sections else s.text
        if not body or not body.strip():
            continue
        head = f"{s.ref} {s.title}".strip()
        clauses = sorted(set(s.clausulas) | set(_CLAUSE_RE.findall(body))) or None
        for idx, part in enumerate(split_prose_with_overlap(body, sec_size, overlap)):
            add("section", s.ref, s.ref, s.page, f"{head}\n{part}" if s.title else part, clauses, idx)
    return chunks


def chunk_context_md(path: str | Path, doc_code: str | None = None) -> list[RAGChunk]:
    """Documentos de contexto en markdown (enunciado, baseline de normativa): role «contexto»."""
    p = Path(path)
    md = strip_front_matter(p.read_text(encoding="utf-8"))
    code = doc_code or p.stem.upper().replace("_", "-")
    size = int(DEFAULT_PROFILE.section_max_tokens * CHARS_PER_TOKEN)
    overlap = int(DEFAULT_PROFILE.overlap_tokens * CHARS_PER_TOKEN)
    # secciones por encabezado markdown («## 2. Contra qué se audita»); el título va en cada trozo
    sections: list[tuple[str, list[str]]] = [("", [])]
    for line in md.splitlines():
        if m := re.match(r"^#{1,4}\s+(.*)$", line.strip()):
            sections.append((m.group(1).strip(), []))
        else:
            sections[-1][1].append(line)
    out: list[RAGChunk] = []
    for n, (title, lines) in enumerate(sections):
        body = "\n".join(lines).strip()
        if not body:
            continue
        num = re.match(r"^(\d+(?:\.\d+)*)", title)
        ref = f"§{num.group(1)}" if num else f"§s{n}"
        for idx, part in enumerate(split_prose_with_overlap(body, size, overlap)):
            out.append(_build_chunk(doc_code=code, version=None, family="contexto", role="contexto",
                                    chunk_type="section", ubicacion=ref, section_ref=ref, page=0,
                                    raw_text=f"{title}\n{part}".strip(), idx=idx))
    return out


def _read_json_input(json_input: str | Path | dict[str, Any] | None) -> tuple[Any, str]:
    if isinstance(json_input, dict):
        return dict(json_input), ""
    if json_input is None:
        return {}, ""
    p_json = Path(json_input)
    if p_json.exists() and p_json.is_file():
        return json.loads(p_json.read_text(encoding="utf-8")), str(p_json)
    if isinstance(json_input, str) and json_input.strip().startswith("{"):
        return json.loads(json_input), ""
    return {}, ""


def load_doc_from_json_and_md(
    json_input: str | Path | dict[str, Any] | None = None,
    md_input: str | Path | None = None,
) -> ParsedDocument:
    """Adaptador flexible: construye un `ParsedDocument` a partir del `.json` y/o `.md` del extractor."""
    loaded, source_path = _read_json_input(json_input)
    if is_document_record(loaded):
        return DocumentRecord.model_validate(loaded).to_parsed()
    data: dict[str, Any] = loaded if isinstance(loaded, dict) else {"tables": loaded}

    md_text = ""
    if md_input is not None:
        p_md = Path(md_input) if not isinstance(md_input, str) or ("\n" not in md_input and len(md_input) < 260) else None
        if p_md is not None and p_md.exists() and p_md.is_file():
            if not source_path:
                source_path = str(p_md)
            md_text = p_md.read_text(encoding="utf-8")
        elif isinstance(md_input, str):
            md_text = md_input
        md_text = strip_front_matter(md_text)

    if not md_text:
        md_text = (
            data.get("markdown")
            or data.get("content")
            or data.get("text")
            or data.get("analyzeResult", {}).get("content", "")
            or ""
        )

    file_path = data.get("file_path") or source_path or "unknown.md"
    doc_code = data.get("doc_code") or data.get("doc_id") or detect_doc_code(file_path, md_text)
    family = data.get("family") or data.get("familia") or detect_family(file_path, doc_code)

    raw_tables = data.get("tables") or []
    tables: list[TableData] = []
    for idx, t in enumerate(raw_tables, start=1):
        if isinstance(t, TableData):
            tables.append(t)
        elif isinstance(t, dict) and "columns" in t and "rows" in t:
            t_copy = dict(t)
            t_copy.setdefault("table_ref", f"Tabla {idx}")
            tables.append(TableData.model_validate(t_copy))

    if not tables and md_text:
        tables = extract_tables_from_markdown(md_text)

    raw_sections = data.get("sections") or []
    sections = [
        s if isinstance(s, Section) else Section.model_validate(s)
        for s in raw_sections
        if isinstance(s, (Section, dict))
    ]
    if not sections and md_text:
        sections = extract_sections_from_markdown(md_text)

    raw_reqs = data.get("requirements") or []
    requirements = [
        r if isinstance(r, Requirement) else Requirement.model_validate(r)
        for r in raw_reqs
        if isinstance(r, (Requirement, dict))
    ]
    if not requirements and md_text:
        requirements = extract_requirements_multiline(md_text)

    raw_figures = data.get("figures") or []
    figures = [
        f if isinstance(f, FigureCrop) else FigureCrop.model_validate(f)
        for f in raw_figures
        if isinstance(f, (FigureCrop, dict))
    ]

    known_ids = data.get("known_ids") or find_known_ids(md_text)
    cutoff_date = data.get("cutoff_date") or find_cutoff_date(md_text)

    return ParsedDocument(
        doc_code=doc_code,
        version=data.get("version"),
        title=data.get("title", ""),
        family=family,
        file_path=str(file_path),
        sha256=data.get("sha256", ""),
        is_scanned=bool(data.get("is_scanned", False)),
        n_pages=int(data.get("n_pages", 0)),
        doc_date=data.get("doc_date"),
        cutoff_date=cutoff_date,
        markdown=md_text,
        sections=sections,
        requirements=requirements,
        tables=tables,
        figures=figures,
        known_ids=known_ids,
        warnings=data.get("warnings") or [],
    )


def chunk_from_json_and_md(
    json_input: str | Path | dict[str, Any] | None = None,
    md_input: str | Path | None = None,
    *,
    include_table_rows: bool = True,
    profile: ChunkingProfile | None = None,
) -> list[RAGChunk]:
    """Atajo directo: recibe el `.json` y el `.md` de un documento y devuelve sus `RAGChunk`."""
    loaded, _ = _read_json_input(json_input)
    if is_document_record(loaded):
        return chunk_document_record(DocumentRecord.model_validate(loaded),
                                     include_table_rows=include_table_rows, profile=profile)
    doc = load_doc_from_json_and_md(json_input=loaded or json_input, md_input=md_input)
    return chunk_parsed_document(doc, include_table_rows=include_table_rows, profile=profile)


def chunk_extracted_dir(
    dir_path: str | Path,
    *,
    include_table_rows: bool = True,
    profile: ChunkingProfile | None = None,
) -> list[RAGChunk]:
    """Empareja automáticamente todos los `<nombre>.json` y `<nombre>.md` de una carpeta y los trocea.

    Acepta la carpeta de salida de `python -m extraction --out X` (usa `X/docs/`) o una carpeta plana.
    Ignora `index.json` y cualquier JSON que no describa un documento.
    """
    root = Path(dir_path)
    if (root / "docs").is_dir():
        root = root / "docs"
    json_by_stem: dict[str, Path] = {}
    for p in sorted(root.rglob("*.json")):
        try:
            data = json.loads(p.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if isinstance(data, dict) and data.get("doc_code"):
            json_by_stem[p.stem] = p
    md_by_stem = {p.stem: p for p in sorted(root.rglob("*.md"))}
    all_stems = sorted(set(json_by_stem) | set(md_by_stem))

    chunks: list[RAGChunk] = []
    for stem in all_stems:
        chunks.extend(
            chunk_from_json_and_md(
                json_input=json_by_stem.get(stem),
                md_input=md_by_stem.get(stem),
                include_table_rows=include_table_rows,
                profile=profile,
            )
        )
    return chunks


def _infer_req_section_map(markdown: str) -> dict[str, str]:
    """Mapea req_id -> '§X' leyendo el markdown línea a línea cuando req.section_ref es None."""
    mapping: dict[str, str] = {}
    current_ref: str | None = None
    for line in markdown.splitlines():
        stripped = line.strip()
        m = _HEADING_RE.match(stripped)
        if m:
            sec_num = m.group(1) or m.group(2) or m.group(3)
            current_ref = f"§{sec_num}"
            continue
        if current_ref:
            for pat in _PAT_COMPILED[:3]:
                for req_id in pat.findall(stripped):
                    mapping.setdefault(req_id, current_ref)
    return mapping


def _format_req_ubicacion(req: Requirement, inferred_sec: str | None = None) -> str:
    sec = req.section_ref or inferred_sec
    return f"{req.req_id} ({sec})" if sec else req.req_id


def _format_table_row_ubicacion(
    table: TableData,
    row: dict[str, str],
    *,
    allow_label_fallback: bool = False,
) -> str | None:
    """Construye la ubicación canónica de una fila según las 3 reglas de ARQUITECTURA.md §5:
    1. Si una columna de ID (o primera columna) tiene clave específica PAT: `Tabla N (§X), ID`
       (evitando claves espurias que aparezcan en columnas de observaciones o referencias).
    2. Si no tiene ID pero tiene código de sistema + fecha ISO: `Tabla N, SIS (YYYY-MM-DD...)`.
    3. En tablas de parámetros/estándares (`allow_label_fallback=True`), usa la etiqueta de la
       primera celda entre comillas españolas: `Tabla N (§X), «Etiqueta»`.
    """
    base = f"{table.table_ref} ({table.section_ref})" if table.section_ref else table.table_ref
    if not table.columns or not row:
        return None

    # 1. Buscar clave específica PAT priorizando columnas de identificador (anti-claves espurias)
    id_cols = [c for c in table.columns if any(h in c.lower() for h in _ID_COL_HINTS)]
    if table.columns[0] not in id_cols:
        id_cols.insert(0, table.columns[0])

    for col in id_cols:
        val = str(row.get(col, "")).strip()
        if not val:
            continue
        esp, _ = claves(val)
        if esp:
            chosen = sorted(esp)[0]
            if re.match(r"^(?:u|adm)\d+", chosen):
                return f"{base}, cuenta {chosen}"
            return f"{base}, {chosen}"

    # Fallback a cualquier columna solo para patrones inequívocos (VUL-, RFC-, INC-, EXC-, KEY-, RSK-, IF-)
    row_text = " | ".join(str(v) for v in row.values() if v)
    for pat in _PAT_COMPILED[:14]:
        if m := pat.search(row_text):
            return f"{base}, {m.group(0)}"

    # 2. Fila sin ID con Sistema + Fecha: `Tabla N, OPC (2026-01-22 21:46)`
    m_sys = _SYS_CODE_RE.search(row_text)
    m_date = _ISO_DATE_RE.search(row_text)
    if m_sys and m_date:
        return f"{base}, {m_sys.group(1)} ({m_date.group(1)})"

    # 3. Fila por texto de primera celda (para STD-SEC-001, matrices o resúmenes)
    if allow_label_fallback:
        first_val = str(row.get(table.columns[0], "")).strip().strip("«»\"'")
        if 2 < len(first_val) <= 80:
            return f"{base}, «{first_val}»"

    return None


def split_table_by_rows(
    table: TableData,
    max_tokens: int = DEFAULT_PROFILE.table_max_tokens,
) -> list[str]:
    """Trocea tablas largas por filas repitiendo SIEMPRE la cabecera de columnas en cada chunk."""
    title = f"{table.table_ref}: {table.caption}".strip(": ")
    header_line = " | ".join(table.columns)
    prefix = f"{title}\n{header_line}"
    prefix_tokens = estimate_tokens(prefix) + 15

    if not table.rows:
        return [prefix]

    chunks: list[str] = []
    current_rows: list[str] = []
    current_tokens = prefix_tokens

    for row in table.rows:
        row_line = " | ".join(str(row.get(c, "")) for c in table.columns)
        row_tokens = estimate_tokens(row_line) + 1
        if current_rows and (current_tokens + row_tokens > max_tokens):
            chunks.append("\n".join([prefix, *current_rows]))
            current_rows = [row_line]
            current_tokens = prefix_tokens + row_tokens
        else:
            current_rows.append(row_line)
            current_tokens += row_tokens

    if current_rows:
        chunks.append("\n".join([prefix, *current_rows]))
    return chunks


def _strip_indexed_req_lines(section_text: str, indexed_req_ids: set[str]) -> str:
    """Elimina de una sección las líneas que son solo requisitos ya indexados como `requirement`."""
    if not indexed_req_ids or not section_text:
        return section_text
    kept: list[str] = []
    skipping_req = False
    for line in section_text.splitlines():
        stripped = line.strip()
        if not stripped:
            skipping_req = False
            continue
        if m := _REQ_START_RE.match(stripped):
            skipping_req = m.group(1) in indexed_req_ids
            if not skipping_req:
                kept.append(line)
        elif not skipping_req:
            kept.append(line)
    return "\n".join(kept).strip()


def chunk_parsed_document(
    doc: ParsedDocument,
    *,
    include_table_rows: bool = True,
    profile: ChunkingProfile | None = None,
    max_tokens: int | None = None,
    overlap_tokens: int | None = None,
    req_ubicaciones: dict[str, str] | None = None,
    row_ubicaciones: dict[str, list[str]] | None = None,
    derive_from_markdown: bool = True,
) -> list[RAGChunk]:
    """Convierte un `ParsedDocument` en `RAGChunk` usando límites adaptativos por tipo y familia.

    `req_ubicaciones` / `row_ubicaciones`: ubicaciones ya calculadas por el extractor (tienen prioridad).
    `derive_from_markdown=False`: no inventar secciones desde el markdown si el extractor no las dio.
    """
    req_ubicaciones = req_ubicaciones or {}
    row_ubicaciones = row_ubicaciones or {}
    doc_code = doc.doc_code or "DOC-UNKNOWN"
    family = doc.family or "00_desconocida"
    role = _classify_role(doc_code, family)
    prof = profile or ChunkingProfile.for_Document_or_model(family=family)

    sec_max_tok = max_tokens or prof.section_max_tokens
    req_max_tok = max_tokens or prof.requirement_max_tokens
    tbl_max_tok = max_tokens or prof.table_max_tokens
    ovl_tok = overlap_tokens if overlap_tokens is not None else prof.overlap_tokens

    sec_chunk_size = int(sec_max_tok * CHARS_PER_TOKEN)
    req_chunk_size = int(req_max_tok * CHARS_PER_TOKEN)
    chunk_overlap = int(ovl_tok * CHARS_PER_TOKEN)

    chunks: list[RAGChunk] = []
    inferred_sec_map = _infer_req_section_map(doc.markdown) if derive_from_markdown else {}
    indexed_req_ids: set[str] = set()

    # 1. Requisitos individuales (límite alto para no romper un requisito atómico)
    for req in doc.requirements:
        indexed_req_ids.add(req.req_id)
        sec_ref = req.section_ref or inferred_sec_map.get(req.req_id)
        ubicacion = req_ubicaciones.get(req.req_id) or _format_req_ubicacion(req, sec_ref)
        req_parts = split_prose_with_overlap(req.text, req_chunk_size, chunk_overlap) or [req.text]
        for idx, part in enumerate(req_parts):
            chunks.append(
                _build_chunk(
                    doc_code=doc_code,
                    version=doc.version,
                    family=family,
                    role=role,
                    chunk_type="requirement",
                    ubicacion=ubicacion,
                    section_ref=sec_ref,
                    page=req.page,
                    raw_text=f"{req.req_id}: {part}",
                    cited_clauses=req.cited_clauses or None,
                    idx=idx,
                )
            )

    # 2. Tablas y filas
    allow_label = role == "estandar" or family.startswith(("02_", "04_", "07_", "10_"))
    for table in doc.tables:
        table_ubic = f"{table.table_ref} ({table.section_ref})" if table.section_ref else table.table_ref
        row_chunks: list[RAGChunk] = []
        ext_rows = row_ubicaciones.get(table.table_ref, [])
        if include_table_rows:
            for r_idx, row in enumerate(table.rows):
                ext = ext_rows[r_idx] if r_idx < len(ext_rows) else ""
                row_ubic = ext or _format_table_row_ubicacion(table, row, allow_label_fallback=allow_label)
                if not row_ubic:
                    continue
                row_kv = " · ".join(f"{c}: {row.get(c, '')}" for c in table.columns if row.get(c, ""))
                row_chunks.append(
                    _build_chunk(
                        doc_code=doc_code,
                        version=doc.version,
                        family=family,
                        role=role,
                        chunk_type="table_row",
                        ubicacion=row_ubic,
                        section_ref=table.section_ref,
                        page=table.page,
                        raw_text=row_kv,
                        idx=r_idx,
                    )
                )

        # Si es un registro largo (>10 filas) y todas sus filas ya están indexadas como table_row,
        # no duplicamos la tabla entera salvo que sea pequeña o resumen.
        emit_full_table = not (
            prof.skip_full_table_when_all_rows_indexed
            and len(table.rows) > 10
            and len(row_chunks) == len(table.rows)
        )
        if emit_full_table:
            for idx, part in enumerate(split_table_by_rows(table, max_tokens=tbl_max_tok)):
                chunks.append(
                    _build_chunk(
                        doc_code=doc_code,
                        version=doc.version,
                        family=family,
                        role=role,
                        chunk_type="table",
                        ubicacion=table_ubic,
                        section_ref=table.section_ref,
                        page=table.page,
                        raw_text=part,
                        idx=idx,
                    )
                )
        chunks.extend(row_chunks)

    # 3. Figuras (caption + texto cercano para contraste multimodal/textual)
    for idx, fig in enumerate(doc.figures):
        fig_ubic = f"{fig.figure_ref} ({fig.section_ref})" if fig.section_ref else fig.figure_ref
        fig_text = "\n".join(p for p in [f"{fig.figure_ref}: {fig.caption}".strip(": "), fig.nearby_text] if p).strip()
        if fig_text:
            chunks.append(
                _build_chunk(
                    doc_code=doc_code,
                    version=doc.version,
                    family=family,
                    role=role,
                    chunk_type="figure",
                    ubicacion=fig_ubic,
                    section_ref=fig.section_ref,
                    page=fig.page,
                    raw_text=fig_text,
                    idx=idx,
                )
            )

    # 4. Secciones de prosa (deduplicando líneas que ya son chunks `requirement`)
    sections = [s for s in doc.sections if s.text and s.text.strip()]
    if not sections and doc.markdown and derive_from_markdown:
        sections = extract_sections_from_markdown(doc.markdown)

    for sec in sections:
        sec_body = (
            _strip_indexed_req_lines(sec.text, indexed_req_ids)
            if prof.dedup_req_lines_in_sections
            else sec.text
        )
        if not sec_body:
            continue
        sec_header = f"{sec.ref} {sec.title}".strip()
        for idx, part in enumerate(split_prose_with_overlap(sec_body, sec_chunk_size, chunk_overlap)):
            chunks.append(
                _build_chunk(
                    doc_code=doc_code,
                    version=doc.version,
                    family=family,
                    role=role,
                    chunk_type="section",
                    ubicacion=sec.ref,
                    section_ref=sec.ref,
                    page=sec.page,
                    raw_text=f"{sec_header}\n{part}" if sec.title else part,
                    idx=idx,
                )
            )

    return chunks


def chunk_norm_clauses(
    clauses: list[NormClause],
    *,
    profile: ChunkingProfile | None = None,
    max_tokens: int | None = None,
    overlap_tokens: int | None = None,
) -> list[RAGChunk]:
    """Convierte las cláusulas de EASA Part-IS (`NormClause`) con límite adaptativo IR vs AMC/GM."""
    prof = profile or DEFAULT_PROFILE
    ovl_tok = overlap_tokens if overlap_tokens is not None else prof.overlap_tokens
    chunk_overlap = int(ovl_tok * CHARS_PER_TOKEN)

    chunks: list[RAGChunk] = []
    for c in clauses:
        clause_max_tok = max_tokens or (
            prof.clause_ir_max_tokens if c.rule_type == "IR" else prof.clause_amc_gm_max_tokens
        )
        chunk_size = int(clause_max_tok * CHARS_PER_TOKEN)
        title_str = f" — {c.title}" if c.title else ""
        header = f"{c.point_id} [{c.rule_type}]{title_str}"
        parts = split_prose_with_overlap(c.text, chunk_size, chunk_overlap) or [c.text]
        for idx, part in enumerate(parts):
            chunks.append(
                _build_chunk(
                    doc_code="EASA-PART-IS",
                    version="2025-12",
                    family="normativa",
                    role="normativa",
                    chunk_type="clause",
                    ubicacion=c.point_id,
                    section_ref=c.clause_id,
                    page=0,
                    raw_text=f"{header}\n{part}",
                    cited_clauses=[c.clause_id],
                    idx=idx,
                )
            )
    return chunks


def chunk_corpus(
    docs: list[ParsedDocument],
    clauses: list[NormClause] | None = None,
    *,
    include_table_rows: bool = True,
    profile: ChunkingProfile | None = None,
) -> list[RAGChunk]:
    """Trocea todo el corpus de `ParsedDocument` (+ opcionalmente las cláusulas EASA Part-IS)."""
    out: list[RAGChunk] = []
    if clauses:
        out.extend(chunk_norm_clauses(clauses, profile=profile))
    for doc in docs:
        out.extend(chunk_parsed_document(doc, include_table_rows=include_table_rows, profile=profile))
    return out
