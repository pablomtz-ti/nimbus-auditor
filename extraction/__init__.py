"""extraction/ · PDF → DocumentRecord (rico, en disco) → ParsedDocument (contrato, ARQUITECTURA.md §3).

API pública:
    extract_pdf(path, vision=False) -> DocumentRecord          # un PDF, todos los metadatos
    extract_corpus(input_dir, out_dir=None, workers=12, vision=False) -> list[DocumentRecord]
    parse_pdf(path) -> ParsedDocument                          # contrato congelado
    parse_corpus(input_dir, workers=12) -> list[ParsedDocument]
    load_mock_documents() -> list[ParsedDocument]

Pipeline por documento:
    1. PyMuPDF: texto digital por página → detección de escaneado y control de filas de tablas.
    2. Azure Document Intelligence prebuilt-layout (markdown + tablas + figuras + párrafos con rol),
       con caché por SHA-256; si falla, fallback PyMuPDF con la misma forma (warning).
       2b. Páginas DIGITALES (text_layer): DI da la estructura; el texto de cada celda/párrafo se toma de
           la capa PDF (PyMuPDF) dentro de la caja de DI → caracteres exactos (sin OCR).
    3. structure.build_record: secciones §, requisitos, tablas (unidas entre páginas), figuras, refs.
       3b. Páginas ESCANEADAS (scan_readers + consensus): Claude y GPT leen las tablas de la imagen en
           paralelo e independientes; se vota celda a celda con DI (mayoría / formato / fiabilidad) y
           toda celda sin unanimidad queda en `cell_reviews` con todas las lecturas.
    4. doc_metadata.apply_cover: código, versión, tipo, marco normativo, fechas, jerarquía…
    5. figures: recorte PNG; con vision=True, grafo estructurado con GPT visión.
    Corpus: vigencia cruzando con LISTA-DOC y escritura de <doc_code>.json / .md + índice.
"""
from __future__ import annotations

import json
import logging
import re
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import UTC, datetime
from pathlib import Path
from urllib.parse import quote

from shared.cache import DiskCache, sha256_file
from shared.config import env
from shared.schemas import ParsedDocument
from shared.timing import timed

from .doc_intelligence import analyze_layout, fallback_pymupdf
from .doc_metadata import apply_cover, apply_master_list, detect_family
from .figures import crop_figures, describe_figures
from .layout import ocr_confidence
from .models import EXTRACTION_VERSION, DocumentRecord, ExtractionInfo
from .structure import build_record, known_ids
from .text_layer import reconcile_digital, split_merged_columns
from .column_types import type_tables
from .coherence import check_coherence
from .people import build_directory
from .writer import write_index, write_record

__all__ = ["extract_pdf", "extract_corpus", "parse_pdf", "parse_corpus", "load_mock_documents", "DocumentRecord"]

log = logging.getLogger(__name__)
MOCK_FILE = Path(__file__).with_name("mock_data.json")
SCANNED_CHARS_PER_PAGE = 50


def _page_texts(path: Path) -> dict[int, str]:
    import pymupdf

    with pymupdf.open(path) as pdf:
        return {i: page.get_text() for i, page in enumerate(pdf, start=1)}


def extract_pdf(path: str | Path, vision: bool = False, use_cache: bool = True, hybrid: bool = True) -> DocumentRecord:
    """PDF → DocumentRecord con caché por SHA-256 (+ versión del extractor + modos).

    hybrid=True: digitales con texto de la capa PDF; escaneados con consenso DI + Claude + GPT.
    """
    path = Path(path)
    digest = sha256_file(path)
    cache = DiskCache("extraction")
    key = f"{digest}-{EXTRACTION_VERSION}{'-vision' if vision else ''}{'-hybrid' if hybrid else ''}"
    if use_cache and (hit := cache.get(key)) is not None:
        rec = DocumentRecord.model_validate(hit)
        rec.file_path, rec.file_name = str(path), path.name  # la misma copia puede estar en otra ruta
        return rec

    t0 = time.perf_counter()
    di_ok = True
    with timed("extraction", file=path.name):
        page_texts = _page_texts(path)
        scanned = [p for p, t in page_texts.items() if len(t.strip()) < SCANNED_CHARS_PER_PAGE]
        warnings: list[str] = []
        try:
            layout = analyze_layout(path, use_cache=use_cache)
        except Exception as e:  # noqa: BLE001
            log.error("DI no disponible para %s → fallback PyMuPDF: %r", path.name, e)
            layout = fallback_pymupdf(path)
            di_ok = False
            warnings.append(f"DI falló ({type(e).__name__}); extracción con PyMuPDF (sin tablas ni OCR)")

        # 1) digitales: DI da la estructura, la capa PDF el texto exacto
        digital = set(page_texts) - set(scanned)
        text_stats = {}
        if hybrid and not layout.get("_fallback"):
            split = split_merged_columns(layout, path, digital)  # «Nombre Fecha» → «Nombre» | «Fecha»
            text_stats = reconcile_digital(layout, path, digital)
            if split:
                text_stats["columnas_separadas"] = split

        rec = build_record(path, layout, detect_family(path, ""), page_texts)
        rec.sha256 = digest
        rec.n_pages = rec.n_pages or len(page_texts)
        rec.scanned_pages = scanned
        rec.is_scanned = len(scanned) > len(page_texts) / 2
        rec.warnings = warnings + rec.warnings

        # 2) escaneados: Claude y GPT leen las tablas en paralelo y se vota celda a celda con DI
        readers_used, consensus, rw = {}, {}, []
        scan_pages = sorted({p for t in rec.tables for p in t.pages if p in set(scanned)})
        if hybrid and scan_pages and not layout.get("_fallback"):
            from .consensus import apply_consensus
            from .scan_readers import read_scanned

            reads, readers_used, rw = read_scanned(path, digest, scan_pages, rec.n_pages)
            rec.warnings += rw
            if len(reads) < 2:
                rec.warnings.append(f"consenso con {len(reads) + 1} lector(es): {['di', *reads]}")
            consensus = apply_consensus(rec, reads, set(scanned), page_texts)
        rec.known_ids = _known_ids(rec, page_texts, digital)
        apply_cover(rec, path, rec.is_scanned)
        type_tables(rec)  # tipo de cada columna + valores normalizados (fechas, plazos, sí/no…)
        check_coherence(rec, page_texts)  # versiones, orden de fechas, independencia (avisos)
        if base := env("EXTRACTION_PDF_BASE_URL"):
            rec.url_visor = f"{base.rstrip('/')}/{quote(rec.family)}/{quote(path.name)}"
        rec.extraction = ExtractionInfo(
            engine=layout.get("_engine", "azure-di"),
            extracted_at=datetime.now(UTC).isoformat(timespec="seconds"),
            ocr_confidence=ocr_confidence(layout) if rec.is_scanned else None,
            text_layer=text_stats,
            scan_readers={"di": layout.get("_engine", "azure-di"), **readers_used} if scan_pages and hybrid else {},
            consensus=consensus,
        )
        for t in rec.tables:
            if t.row_check and t.row_check.startswith("faltan"):
                rec.warnings.append(f"{t.table_ref}: {t.row_check}")
        crop_figures(path, rec)
        if vision:
            describe_figures(rec)
        rec.extraction.seconds = round(time.perf_counter() - t0, 2)
    # sin caché si DI cayó al fallback o algún lector de escaneados falló: la próxima ejecución lo reintenta
    if di_ok and not rw:
        cache.put(key, rec.model_dump(mode="json"))
    return rec


def _known_ids(rec: DocumentRecord, page_texts: dict[int, str], digital: set[int]) -> list[str]:
    """Claves PAT del documento: markdown DI (escaneadas) + capa PDF (digitales) + celdas ya votadas."""
    text = rec.markdown if not digital else "\n".join(page_texts[p] for p in sorted(digital))
    if not digital or len(digital) < len(page_texts):
        text += "\n" + rec.markdown
    text = re.sub(r"-[ \t]*\n[ \t]*(?=[A-Z0-9])", "-", text)  # «IF-\nC2L-\n01»
    cells = "\n".join(v for t in rec.tables for r in t.rows for v in r.values())
    return sorted(set(known_ids(text)) | set(known_ids(cells)))


def extract_corpus(input_dir: str | Path, out_dir: str | Path | None = None, workers: int = 12,
                   vision: bool = False, use_cache: bool = True, hybrid: bool = True) -> list[DocumentRecord]:
    """Todos los PDFs en paralelo. Un PDF que falla se registra y no aborta el resto."""
    pdfs = sorted(Path(input_dir).rglob("*.pdf"))
    # El corpus nombra sus documentos «Doc_NNN_…»; lo demás (ENUNCIADO_por_niveles.pdf) no se audita
    if any(p.name.startswith("Doc_") for p in pdfs):
        skip = [p for p in pdfs if not p.name.startswith("Doc_")]
        for p in skip:
            log.info("Se omite %s (no es un documento del corpus)", p.name)
        pdfs = [p for p in pdfs if p.name.startswith("Doc_")]
    records: list[DocumentRecord] = []
    with ThreadPoolExecutor(max_workers=max(1, workers)) as pool:
        futs = {pool.submit(extract_pdf, p, vision, use_cache, hybrid): p for p in pdfs}
        for fut in as_completed(futs):
            p = futs[fut]
            try:
                records.append(fut.result())
            except Exception as e:  # noqa: BLE001
                log.error("Extracción fallida %s: %r", p.name, e)

    # mismo PDF en dos carpetas (p. ej. paquete de inicio + corpus): se queda uno por SHA
    by_sha: dict[str, DocumentRecord] = {}
    for r in sorted(records, key=lambda r: r.file_path):
        by_sha.setdefault(r.sha256, r)
    records = list(by_sha.values())
    for code, n in Counter(r.doc_code for r in records).items():
        if n > 1:
            log.warning("doc_code repetido en %d PDFs distintos: %s", n, code)
            for r in records:
                if r.doc_code == code:
                    r.warnings.append(f"doc_code {code} repetido en {n} PDFs distintos")

    apply_master_list(records)
    directory = build_directory(records)  # personas del corpus (y rec.personas de cada documento)
    if out_dir:
        for r in records:
            write_record(r, out_dir)
        write_index(records, out_dir)
        Path(out_dir, "personas.json").write_text(json.dumps(directory, ensure_ascii=False, indent=2),
                                                 encoding="utf-8")
    return sorted(records, key=lambda r: (r.family, r.doc_code))


# ------------------------------------------------------------------ contrato (ParsedDocument)
def parse_pdf(path: str | Path) -> ParsedDocument:
    return extract_pdf(path).to_parsed()


def parse_corpus(input_dir: str | Path, workers: int = 12) -> list[ParsedDocument]:
    out_dir = env("EXTRACTION_OUT_DIR")  # opcional: volcar también .json/.md durante run_audit
    return [r.to_parsed() for r in extract_corpus(input_dir, out_dir=out_dir, workers=workers)]


def load_mock_documents() -> list[ParsedDocument]:
    data = json.loads(MOCK_FILE.read_text(encoding="utf-8"))
    return [ParsedDocument.model_validate(d) for d in data]
