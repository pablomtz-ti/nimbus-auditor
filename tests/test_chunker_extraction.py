"""Integración extraction/ (DocumentRecord en disco) → rag/chunker (RAGChunk)."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from extraction.models import DocumentRecord, RequirementRecord, SectionRecord, TableRecord
from extraction.writer import write_index, write_record
from rag import chunk_document_record, chunk_extracted_dir, chunk_from_json_and_md, load_doc_from_json_and_md
from shared.puntuar import claves


def _record(**kw) -> DocumentRecord:
    base = {
        "doc_code": "REG-VUL-2026", "version": "1.0", "family": "05_registros_operativos", "file_path": "x.pdf",
        "doc_code_source": "portada", "rango_jerarquia": 5,
        # caso real de LISTA-DOC: un código de documento que el chunker viejo convertía en requisito
        "markdown": "2.1 Documentos\nPOL-SEC-002: Política de Control de Accesos 1.0 Vigente\n",
        "sections": [SectionRecord(ref="§2", title="Registro", text="Registro de vulnerabilidades del periodo.")],
        "tables": [
            TableRecord(table_ref="Tabla 1", section_ref="§2", pages=[3], columns=["ID", "Severidad", "Observaciones"],
                        rows=[{"ID": "VUL-2026-071", "Severidad": "Crítica", "Observaciones": "ver RFC-2026-001"},
                              {"ID": "VUL-2026-072", "Severidad": "Alta", "Observaciones": ""}],
                        row_ids=["VUL-2026-071", "VUL-2026-072"],
                        row_ubicaciones=["Tabla 1, VUL-2026-071", "Tabla 1, VUL-2026-072"]),
            TableRecord(table_ref="Tabla s/n-1", kind="historial", columns=["Versión", "Cambios"],
                        rows=[{"Versión": "1.0", "Cambios": "SRS-SEC-C2L inicial"}]),
        ],
    }
    return DocumentRecord(**{**base, **kw})


def test_record_uses_extractor_ubicaciones_and_contract():
    ch = chunk_document_record(_record())
    rows = [c for c in ch if c.chunk_type == "table_row"]
    # ubicaciones del extractor (registros sin «§»), no las recalculadas por el chunker
    assert [c.ubicacion for c in rows] == ["Tabla 1, VUL-2026-071", "Tabla 1, VUL-2026-072"]
    # la RFC citada en observaciones no se convierte en clave de la fila
    assert all("RFC-2026-001" not in c.specific_keys for c in rows)
    # to_parsed(): fuera tablas de historial; página de la tabla conservada
    assert not any("s/n" in c.ubicacion for c in ch)
    assert rows[0].page == 3
    # sin requisitos en el record ⇒ no se inventan desde el markdown
    assert not any(c.chunk_type == "requirement" for c in ch)


def test_requirement_ubicacion_and_dedup():
    rec = _record(family="01_especificaciones", doc_code="SRS-SEC-C2L", tables=[], requirements=[
        RequirementRecord(req_id="C2L-SEC-025", ubicacion="C2L-SEC-025 (§6.4)", section_ref="§6.4", text="Revocar en 72 h."),
        RequirementRecord(req_id="C2L-SEC-025", ubicacion="C2L-SEC-025 (§9.1)", section_ref="§9.1", text="duplicado",
                          duplicado=True),
    ])
    reqs = [c for c in chunk_document_record(rec) if c.chunk_type == "requirement"]
    assert [c.ubicacion for c in reqs] == ["C2L-SEC-025 (§6.4)"]
    assert claves(reqs[0].ubicacion)[0] == {"C2L-SEC-025"}


def test_extracted_dir_roundtrip(tmp_path):
    rec = _record()
    write_record(rec, tmp_path)
    write_index([rec], tmp_path)  # index.json no debe tratarse como documento
    ch = chunk_extracted_dir(tmp_path)
    assert {c.doc_code for c in ch} == {"REG-VUL-2026"}
    assert ch == chunk_document_record(rec)
    # el .md con front matter YAML no contamina; el json se reconoce como DocumentRecord
    j, m = tmp_path / "docs" / "REG-VUL-2026.json", tmp_path / "docs" / "REG-VUL-2026.md"
    assert chunk_from_json_and_md(j, m) == ch
    assert load_doc_from_json_and_md(j, m).tables[0].page == 3


def test_parsed_document_json_still_supported(tmp_path):
    """Compatibilidad: un JSON con forma de ParsedDocument (no DocumentRecord) sigue funcionando."""
    src = ROOT / "data" / "extraccion" / "docs" / "REG-VUL-2026.json"
    if not src.exists():
        return
    rec = DocumentRecord.model_validate(json.loads(src.read_text(encoding="utf-8")))
    data = json.loads(rec.to_parsed().model_dump_json())
    ch = chunk_from_json_and_md(data)
    assert ch and all(c.doc_code == data["doc_code"] for c in ch)
    assert any(c.chunk_type == "table_row" for c in ch)


def test_no_chunk_exceeds_size_on_flat_text():
    """Texto de tabla volcado sin líneas en blanco ni puntos (fallback PyMuPDF) también se trocea."""
    from rag.chunker import split_prose_with_overlap

    flat = "\n".join(f"VUL-2026-{i:03d} C2L Servidor Crítica 2026-01-01 2026-03-01" for i in range(400))
    parts = split_prose_with_overlap(flat, chunk_size=1000, chunk_overlap=150)
    assert len(parts) > 10 and max(len(p) for p in parts) <= 1000
    assert "VUL-2026-000" in parts[0] and "VUL-2026-399" in parts[-1]
    giant = "x" * 5000  # una sola línea sin cortes posibles
    assert max(len(p) for p in split_prose_with_overlap(giant, 1000, 150)) <= 1000


def test_record_metadata_v14_reach_chunks():
    """Vigencia, rango → role, typed_rows, cell_reviews y coherencia viajan en los chunks (sin to_parsed)."""
    from extraction.models import Approval, CellReview, CoherenceIssue, Vigencia

    t = TableRecord(table_ref="Tabla 2", section_ref="§3", pages=[4], columns=["ID", "Plazo", "Fecha", "Responsable"],
                    rows=[{"ID": "VUL-2026-001", "Plazo": "treinta días", "Fecha": "26/04/2026", "Responsable": "L. Zabala"},
                          {"ID": "VUL-2026-002", "Plazo": "7 días", "Fecha": "2026-04-27", "Responsable": "M. Arroyo"}],
                    row_ids=["VUL-2026-001", "VUL-2026-002"],
                    row_ubicaciones=["Tabla 2 (§3), VUL-2026-001", "Tabla 2 (§3), VUL-2026-002"],
                    column_types={"Plazo": "plazo", "Fecha": "fecha", "Responsable": "persona"},
                    typed_rows=[{"Plazo": {"valor": 30.0, "unidad": "d"}, "Fecha": "2026-04-26", "Responsable": "L. Zabala"},
                                {"Plazo": {"valor": 7.0, "unidad": "d"}, "Fecha": "2026-04-27", "Responsable": "M. Arroyo"}])
    rec = _record(rango_jerarquia=2, subsistema="OPC", tables=[t], is_scanned=True,
                  vigencia=Vigencia(en_lista=True, estado="Obsoleto", vigente=False, version_vigente="2.0"),
                  aprobaciones=[Approval(rol="Aprobado", nombre="E. Pascual", fecha="2026-05-24")],
                  personas=["E. Pascual", "L. Zabala", "M. Arroyo"],
                  cell_reviews=[CellReview(table_ref="Tabla 2", row=1, column="Fecha", lecturas={"di": "x"},
                                           valor="2026-04-27", elegido="di", status="dudoso")],
                  coherencia=[CoherenceIssue(tipo="independencia", detalle="mismo responsable",
                                             ubicacion="Tabla 2 (§3), VUL-2026-002")])
    ch = chunk_document_record(rec)
    assert {c.role for c in ch} == {"estandar"}  # rango 2 ⇒ estándar, aunque el código no empiece por STD
    assert all(c.vigente is False and c.subsistema == "OPC" and c.is_scanned for c in ch)
    ficha = [c for c in ch if c.chunk_type == "documento"]
    assert len(ficha) == 1 and "E. Pascual" in ficha[0].raw_text and "NO vigente" in ficha[0].raw_text
    assert "NO VIGENTE" in ficha[0].text  # la cabecera embebida lo marca
    rows = {c.row_id: c for c in ch if c.chunk_type == "table_row"}
    assert "treinta días [30 d]" in rows["VUL-2026-001"].raw_text  # valor normalizado cuando aporta
    assert "7 días [" not in rows["VUL-2026-002"].raw_text  # y no cuando repite el literal
    assert rows["VUL-2026-001"].fecha == "2026-04-26" and rows["VUL-2026-001"].personas == ["L. Zabala"]
    assert rows["VUL-2026-002"].dudoso_ocr and not rows["VUL-2026-001"].dudoso_ocr
    assert rows["VUL-2026-002"].avisos == ["independencia"] and not rows["VUL-2026-001"].avisos
    assert rows["VUL-2026-001"].sistema == "OPC"


def test_old_chunk_json_still_validates():
    from rag.chunker import RAGChunk

    old = {"chunk_id": "x", "doc_code": "STD-SEC-001", "family": "02_x", "role": "estandar", "chunk_type": "section",
           "ubicacion": "§1", "text": "t"}
    c = RAGChunk.model_validate(old)
    assert c.vigente is None and c.avisos == []
    d = c.to_search_doc()
    assert RAGChunk.from_search_doc({**d, "@search.score": 1.0}) == c


def test_context_md_chunks(tmp_path):
    from rag.chunker import chunk_context_md

    p = tmp_path / "ENUNCIADO.md"
    p.write_text("# Reto\nIntro.\n## 1. El reto\nAuditar documentos.\n## 2. Contra qué\nPart-IS.\n", encoding="utf-8")
    ch = chunk_context_md(p)
    assert {c.role for c in ch} == {"contexto"}
    assert [c.ubicacion for c in ch][-2:] == ["§1", "§2"] and "El reto" in ch[-2].raw_text
