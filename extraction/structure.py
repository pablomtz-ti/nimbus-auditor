"""Resultado DI → DocumentRecord: secciones §, requisitos, tablas, figuras y referencias.

Todo determinista. Se recorre el documento en orden de lectura (layout.reading_order) llevando la
sección actual, de modo que cada requisito, tabla, fila y figura sabe en qué § está.
"""
from __future__ import annotations

import re
from datetime import date
from pathlib import Path

from shared.puntuar import PAT

from .layout import Block, bbox_of, clean, reading_order
from .models import (DocumentRecord, FigureRecord, NumericValue, Reference, RequirementRecord, SectionRecord,
                     TableRecord)
from .table_parser import TableAssembler

REQ_ID = r"(?:[A-Z0-9]{2,4}-SEC-\d{3}|SEC-REQ-\d{3}|DIR-\d{2})"
REQ_START = re.compile(rf"^\s*\**({REQ_ID})\**\s*[—–\-:.|]\s*(.+)$", re.DOTALL)
REQ_ANY = re.compile(REQ_ID)
# «SEC-REQ-016, 040» · «MPS-SEC-019 / 020» · «SEC-REQ-001 .. 003» → IDs completos
SHORT_LIST = re.compile(r"\b((?:[A-Z0-9]{2,4}-SEC|SEC-REQ)-)(\d{3})((?:\s*(?:,|y|e|/|↔|\.\.|-|–)\s*\d{3}\b)+)")
HEADING = re.compile(r"^(\d{1,2}(?:\.\d{1,2})*)\.?\s+([A-ZÁÉÍÓÚÑ¿«(\"].{1,140})$")
CLAUSE = re.compile(r"IS[.:]\s?[I1l][.:]\s?OR[.:\s]\s?(2\d{2})")  # tolera OCR: «IS.I.OR:240», «IS.I.OR 210»
CLAUSE_SHORT = re.compile(r"(?<=[/,y]\s)\.(2\d{2})\b|(?<=/)\.(2\d{2})\b")
SECTION_MENTION = re.compile(r"§\s?(\d+(?:\.\d+)*)")
DOC_REF = re.compile(r"(?<![\w-])((?:SRS|STD|POL|MAN|PR|SUP|ANX|REG|LOG|IVS|ICD|EVR|AUD|ACT|MCM|ISMS|LISTA)-[A-Z0-9]+(?:-[A-Z0-9]+)*)\b")
FIG_CAPTION = re.compile(r"^\s*(Figura\s+(\d+))\s*[.:,]?\s*(.*)$", re.IGNORECASE)
TIPO = re.compile(r"\bTipo\s*:\s*([^·\n]+?)\s*(?:·|$)")
VERIF = re.compile(r"\bVerif(?:icación)?\s*\.?\s*:\s*(.+?)\s*\.?\s*$", re.DOTALL)
NUM_UNIT = re.compile(
    r"(?<![\w.-])(\d+(?:[.,]\d+)?)\s*(minutos?|min|horas?|h|días?|d|semanas?|meses|mes|años?|caracteres|bits?|%)(?![\w])",
    re.IGNORECASE)
UNIT_NORM = {"minuto": "min", "minutos": "min", "min": "min", "hora": "h", "horas": "h", "h": "h", "día": "d",
             "días": "d", "dia": "d", "dias": "d", "d": "d", "semana": "semana", "semanas": "semana", "mes": "mes",
             "meses": "mes", "año": "año", "años": "año", "caracteres": "caracteres", "bit": "bits", "bits": "bits",
             "%": "%"}
VAGUE = ["se recomienda", "recomendable", "preferiblemente", "en la medida de lo posible", "cuando sea posible",
         "si es posible", "cuando proceda", "según proceda", "debida diligencia", "adecuad", "apropiad", "razonable",
         "suficiente", "oportun", "resiliente", "robust", "periódicamente", "regularmente", "lo antes posible",
         "mejores prácticas", "buenas prácticas", "podrá", "podría", "se intentará", "se procurará", "cuando se estime"]
VAGUE_RX = [(v, re.compile(r"\b" + re.escape(v), re.IGNORECASE)) for v in VAGUE]
TEXT_COLS = ("requisito", "descripción", "descripcion", "texto", "enunciado")
CITING_FAMILIES = {"05_registros_operativos", "06_verificacion", "08_evaluaciones_de_riesgos",
                   "09_auditorias_y_revision"}


# ------------------------------------------------------------------ helpers de texto
def clauses_in(text: str) -> list[str]:
    nums = set(CLAUSE.findall(text))
    if nums:  # «IS.I.OR.205 / .210» → también .210
        nums |= {a or b for a, b in CLAUSE_SHORT.findall(text)}
    return sorted(f"IS.I.OR.{n}" for n in nums)


def expand_ids(text: str) -> list[str]:
    """IDs de requisito en el texto, expandiendo listas abreviadas («SEC-REQ-016, 040»)."""
    ids = set(REQ_ANY.findall(text))
    for m in SHORT_LIST.finditer(text):
        prefix = m.group(1)
        ids |= {prefix + n for n in re.findall(r"\d{3}", m.group(3))}
        if ".." in m.group(3):  # rango «001 .. 003»
            nums = [int(m.group(2))] + [int(n) for n in re.findall(r"\d{3}", m.group(3))]
            ids |= {f"{prefix}{n:03d}" for n in range(min(nums), max(nums) + 1)}
    return sorted(ids)


def numeric_values(text: str) -> list[NumericValue]:
    out = []
    for m in NUM_UNIT.finditer(text):
        unit = UNIT_NORM.get(m.group(2).lower(), m.group(2).lower())
        try:
            out.append(NumericValue(value=float(m.group(1).replace(",", ".")), unit=unit, raw=m.group(0)))
        except ValueError:
            continue
    return out


def vague_markers(text: str) -> list[str]:
    return [v for v, rx in VAGUE_RX if rx.search(text)]


def known_ids(text: str) -> list[str]:
    """Todas las claves PAT del puntuador presentes en el texto (las usa el validador)."""
    return sorted({m for p in PAT for m in re.findall(p, text)})


find_known_ids = known_ids  # alias de la API antigua (rag/chunker.py)
CUTOFF = re.compile(r"fecha\s+de\s+corte\D{0,40}(\d{4}-\d{2}-\d{2})", re.IGNORECASE)


def find_cutoff_date(text: str) -> date | None:
    """«fecha de corte … 2026-05-26» → date (API antigua, la usa rag/chunker.py)."""
    if m := CUTOFF.search(text or ""):
        try:
            return date.fromisoformat(m.group(1))
        except ValueError:
            return None
    return None


def make_requirement(rid: str, text: str, section: str | None, page: int, bbox, fuente: str,
                     ubicacion: str | None = None, extra: dict | None = None) -> RequirementRecord:
    text = clean(text)
    head, _, tail = text.partition("Tipo:") if "Tipo:" in text else (text, "", "")
    tail_full = "Tipo:" + tail if tail else ""
    tipo = TIPO.search(tail_full)
    verif = VERIF.search(tail_full) if tail_full else None
    tail_clauses = clauses_in(tail_full)
    extra = extra or {}
    return RequirementRecord(
        req_id=rid,
        ubicacion=ubicacion or (f"{rid} ({section})" if section else rid),
        section_ref=section,
        page=page,
        bbox=bbox,
        text=text,
        enunciado=re.sub(rf"^\**{re.escape(rid)}\**\s*[—–\-:.|]\s*", "", clean(head)).rstrip(" ."),
        tipo_req=clean(tipo.group(1)) if tipo else extra.get("tipo"),
        clausula_declarada=(tail_clauses[0] if tail_clauses else None) or extra.get("clausula"),
        cited_clauses=clauses_in(text),
        verificacion=clean(verif.group(1)) if verif else extra.get("verificacion"),
        refs=[i for i in expand_ids(text) if i != rid],
        valores_numericos=numeric_values(head),
        lenguaje_vago=vague_markers(head),
        fuente=fuente,
    )


# ------------------------------------------------------------------ recorrido principal
class _State:
    def __init__(self):
        self.section: SectionRecord | None = None
        self.top = 0  # número de primer nivel de la sección actual


def _is_heading(b: Block, st: _State) -> tuple[str, str, int] | None:
    text = b.text
    m = HEADING.match(text)
    if not m or text.endswith(".") and b.role != "sectionHeading":
        return None
    num, title = m.group(1), m.group(2).strip()
    if REQ_ANY.match(title) or len(text) > 150:
        return None
    parts = [int(x) for x in num.split(".")]
    if b.role != "sectionHeading":
        # anti-listas numeradas: el número debe continuar la numeración (mismo capítulo o el siguiente)
        if not (parts[0] == st.top or parts[0] == st.top + 1) or (len(parts) == 1 and parts[0] == st.top):
            return None
    return f"§{num}", title, len(parts)


def build_record(path: Path, layout: dict, family_hint: str, page_texts: dict[int, str]) -> DocumentRecord:
    rec = DocumentRecord(doc_code="", family=family_hint, file_path=str(path), file_name=path.name,
                         markdown=layout.get("content", ""), n_pages=len(layout.get("pages") or []))
    st = _State()
    from .text_layer import table_below_caption

    def orphan(page: int, bottom: float):  # solo en páginas digitales (hay capa de texto)
        if len((page_texts.get(page) or "").strip()) < 50:
            return None
        return table_below_caption(path, page, bottom)

    tables = TableAssembler(family_hint, page_texts, orphan_builder=orphan)
    paragraphs = layout.get("paragraphs") or []
    current_req: RequirementRecord | None = None
    req_buffer: list[str] = []
    req_meta: tuple[str, str | None, int, object] | None = None
    title_parts: list[str] = []
    seen_first_table = False
    fig_unnumbered = 0
    pending_fig_caption: tuple[str, int] | None = None  # pie «Figura N.» suelto antes de su figura
    figures: list[FigureRecord] = []

    def flush_req():
        nonlocal current_req, req_buffer, req_meta
        if req_meta:
            rid, sec, page, bbox = req_meta
            rec.requirements.append(make_requirement(rid, " ".join(req_buffer), sec, page, bbox, "prosa"))
        current_req, req_buffer, req_meta = None, [], None

    for b in reading_order(layout):
        sec_ref = st.section.ref if st.section else None
        if b.kind == "table":
            flush_req()
            seen_first_table = True
            tables.on_table(b.obj, sec_ref)
            continue
        if b.kind == "figure":
            flush_req()
            f = b.obj
            caption = clean((f.get("caption") or {}).get("content"))
            m = FIG_CAPTION.match(caption) if caption else None
            if not m and pending_fig_caption and abs(pending_fig_caption[1] - b.page) <= 1:
                caption = pending_fig_caption[0]
                m = FIG_CAPTION.match(caption)
            pending_fig_caption = None
            labels = []
            for el in f.get("elements") or []:
                if el.startswith("/paragraphs/"):
                    t = clean(paragraphs[int(el.rsplit("/", 1)[1])].get("content"))
                    if t and t != caption:
                        labels.append(t)
            if not m:  # DI a veces mete el pie «Figura N. …» dentro de los elementos de la figura
                if cap_in := next((t for t in labels if FIG_CAPTION.match(t) and len(t) < 200), None):
                    caption, m = cap_in, FIG_CAPTION.match(cap_in)
                    labels.remove(cap_in)
            bbox = bbox_of(f)
            area = (bbox.x1 - bbox.x0) * (bbox.y1 - bbox.y0) if bbox else 0
            if not m and area < 2.0:  # logos, sellos de registro de entrada…
                continue
            if m:
                ref = f"Figura {int(m.group(2))}"
            else:
                fig_unnumbered += 1
                ref = f"Figura s/n-{fig_unnumbered}"
            figures.append(FigureRecord(figure_ref=ref, ubicacion=f"{ref} ({sec_ref})" if sec_ref else ref,
                                        section_ref=sec_ref, caption=caption, page=b.page, bbox=bbox,
                                        ocr_labels=labels))
            continue

        # ---- párrafo
        text = b.text
        if not text:
            continue
        pbox = bbox_of(b.obj)
        if tables.on_paragraph(text, b.role, b.page, pbox.y1 if pbox else None, sec_ref):
            flush_req()
            continue
        if (fm := FIG_CAPTION.match(text)) and len(text) < 200:  # caption de figura suelto (DI no lo asoció)
            ref = f"Figura {int(fm.group(2))}"
            last = figures[-1] if figures else None
            if (last and last.figure_ref.startswith("Figura s/n") and abs(last.page - b.page) <= 1
                    and all(x.figure_ref != ref for x in figures)):
                last.figure_ref, last.caption = ref, text
                last.ubicacion = f"{ref} ({last.section_ref})" if last.section_ref else ref
            else:
                pending_fig_caption = (text, b.page)
            continue
        if h := _is_heading(b, st):
            flush_req()
            ref, title, level = h
            st.top = int(ref[1:].split(".")[0])
            st.section = SectionRecord(ref=ref, title=title, level=level, page=b.page, clausulas=clauses_in(title))
            rec.sections.append(st.section)
            tables.on_heading()
            continue
        if b.role in ("title", "sectionHeading") and not rec.sections:
            if not seen_first_table and text.lower() not in ("historial de revisiones", "aprobaciones"):
                title_parts.append(text)
            tables.on_heading()
            continue
        if m := REQ_START.match(text):
            flush_req()
            req_meta = (m.group(1), sec_ref, b.page, bbox_of(b.obj))
            req_buffer = [text]
        elif req_meta and ("Verif" not in " ".join(req_buffer)) and (text[:1].islower() or "Verif" in text):
            req_buffer.append(text)  # requisito partido por salto de página
        else:
            flush_req()
        if st.section is not None:
            st.section.text = (st.section.text + "\n" + text).strip()
            st.section.clausulas = sorted(set(st.section.clausulas) | set(clauses_in(text)))
    flush_req()

    rec.tables = tables.finalize()
    rec.warnings += tables.warnings
    rec.figures = figures
    if title_parts:
        rec.title = title_parts[0]
        rec.subtitle = title_parts[1] if len(title_parts) > 1 else ""

    _requirements_from_tables(rec)
    _mark_duplicates(rec)
    sec_text = {s.ref: s.text for s in rec.sections}
    for f in rec.figures:
        f.nearby_text = sec_text.get(f.section_ref or "", "")[:4000]
    rec.references = _references(rec)
    rec.known_ids = known_ids(rec.markdown)
    return rec


def _requirements_from_tables(rec: DocumentRecord) -> None:
    """Filas de tablas de requisitos («ID | Requisito | Tipo | Cláusula | Verificación») → requisitos.

    En informes de verificación, evaluaciones, auditorías y registros las filas CITAN requisitos de
    otros documentos (IVS-SEC-C2L verifica C2L-SEC-057): ahí no son requisitos propios, solo refs.
    """
    if rec.family in CITING_FAMILIES:
        return
    for t in rec.tables:
        if t.kind != "contenido" or not t.id_column:
            continue
        low = {c.lower(): c for c in t.columns}
        text_col = next((low[c] for c in low if c.startswith(TEXT_COLS) and low[c] != t.id_column), None)
        if not text_col:
            continue
        for row, rid, ubic in zip(t.rows, t.row_ids, t.row_ubicaciones):
            if not rid or not REQ_ANY.fullmatch(rid) or len(row.get(text_col, "")) < 25:
                continue
            extra = {
                "tipo": next((row[c] for c in t.columns if c.lower() == "tipo"), None),
                "clausula": next((clauses_in(row[c])[0] for c in t.columns
                                  if c.lower().startswith("cláusula") and clauses_in(row[c])), None),
                "verificacion": next((row[c] for c in t.columns if c.lower().startswith("verifica")), None),
            }
            body = row[text_col]
            rec.requirements.append(make_requirement(rid, body, t.section_ref, t.pages[0] if t.pages else 0, None,
                                                     "tabla", ubicacion=ubic, extra=extra))


def _mark_duplicates(rec: DocumentRecord) -> None:
    from collections import Counter

    counts = Counter(r.req_id for r in rec.requirements if r.fuente == "prosa")
    for r in rec.requirements:
        if counts.get(r.req_id, 0) > 1:
            r.duplicado = True
    if dups := sorted(k for k, n in counts.items() if n > 1):
        rec.warnings.append(f"IDs de requisito duplicados: {', '.join(dups)}")


def _references(rec: DocumentRecord) -> list[Reference]:
    out: list[Reference] = []
    seen: set[tuple[str, str]] = set()

    def add(origen: str, destino: str, tipo: str):
        if (origen, destino) not in seen and destino != origen:
            seen.add((origen, destino))
            out.append(Reference(origen=origen, destino=destino, tipo=tipo))  # type: ignore[arg-type]

    for r in rec.requirements:
        for d in r.refs:
            add(r.req_id, d, "requisito")
        for d in DOC_REF.findall(r.text):
            if d != rec.doc_code:
                add(r.req_id, d, "documento")
        for s in SECTION_MENTION.findall(r.text):
            add(r.req_id, f"§{s}", "seccion")
    for s in rec.sections:
        for d in DOC_REF.findall(s.text):
            if d != rec.doc_code:
                add(s.ref, d, "documento")
    return out


def tables_by_ref(rec: DocumentRecord) -> dict[str, TableRecord]:
    return {t.table_ref: t for t in rec.tables}
