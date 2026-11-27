"""Resumen de riesgos por nivel frente al registro, y filtro de «referencias rotas» del auditor LLM."""
from types import SimpleNamespace

from agents.doc_auditor import Candidate, to_findings
from agents.rules import riesgos
from agents.rules.column_roles import map_columns
from shared.schemas import ParsedDocument, TableData

COLS = ["ID", "Activo", "Amenaza", "P", "I", "Nivel", "Tratamiento"]


def _t(ref, sec, cols, rows):
    return TableData(table_ref=ref, section_ref=sec, columns=cols, rows=[dict(zip(cols, r)) for r in rows])


REG = _t("Tabla 3", "§5", COLS, [
    ["R-01", "A", "x", "4", "5", "Alto", "t"],
    ["R-02", "A", "x", "4", "5", "Alto", "t"],
    ["R-03", "A", "x", "2", "3", "Medio", "t"],
    ["R-04", "A", "x", "1", "2", "Bajo", "t"],
])


def _run(summary_rows):
    summary = _t("Tabla 4", "§6", ["Nivel", "Número de riesgos"], summary_rows)
    doc = ParsedDocument(doc_code="EVR-X", family="08_evaluaciones_de_riesgos", file_path="x.pdf", tables=[REG, summary])
    df, _ = map_columns(REG)
    return riesgos.resumen_vs_registro(doc, REG, df, SimpleNamespace())


def test_resumen_distinto_del_registro():
    out = _run([["Alto", "1"], ["Medio", "1"], ["Bajo", "2"], ["Total", "4"]])
    assert [f.ubicacion for f in out] == ["Tabla 4 (§6) ↔ registro de riesgos"]
    assert "1 alto" in out[0].justificacion and "2 alto" in out[0].justificacion
    assert out[0].clausula == "IS.I.OR.205"


def test_resumen_coherente_no_genera_hallazgo():
    assert _run([["Alto", "2"], ["Medio", "1"], ["Bajo", "1"], ["Total", "4"]]) == []


def test_referencia_rota_del_llm_se_descarta():
    doc = ParsedDocument(doc_code="SRS-X", family="01_especificaciones", file_path="x.pdf",
                         markdown="X-SEC-017 El acceso se gestiona según PR-SEC-024 y la política vigente.")
    cands = [
        Candidate(ubicacion="X-SEC-017 (§6.3)", tipo="Trazabilidad incorrecta", clausula="—",
                  evidence_quote="El acceso se gestiona según PR-SEC-024",
                  razon="Referencia rota: PR-SEC-024 no figura en la Tabla 2 de documentos de referencia.", confidence=0.9),
        Candidate(ubicacion="X-SEC-017 (§6.3)", tipo="Trazabilidad incorrecta", clausula="IS.I.OR.240",
                  evidence_quote="El acceso se gestiona según PR-SEC-024",
                  razon="El requisito trata de formación y cita la cláusula de cambios.", confidence=0.9),
    ]
    out = to_findings(doc, cands, "m", set())
    assert [f.clausula for f in out] == ["IS.I.OR.240"]


def test_cita_por_celdas_de_una_fila():
    from agents.doc_auditor import _canon, quote_in_doc
    doc = _canon("<tr><td>SES-0105</td><td>AVS</td><td>2026-02-16 02:45</td><td>No</td></tr>")
    assert quote_in_doc("SES-0105 | AVS | 2026-02-16 02:45 | No", doc)
    assert not quote_in_doc("Sí | No", doc)                      # sin ninguna celda larga no vale
    assert not quote_in_doc("SES-0105 | 2026-02-17 02:45", doc)  # una celda que no está


def test_dedup_no_fusiona_filas_distintas_sin_id():
    from shared.schemas import Canal, Finding, Tipo
    from verify.validator import _collides
    mk = lambda u: Finding(documento="SUP-X", ubicacion=u, tipo=Tipo.NO_CUMPLE, clausula="IS.I.OR.240",  # noqa: E731
                           justificacion="x", canal=Canal.TABLA, source="llm", confidence=0.9)
    assert not _collides(mk("Tabla 3 (§4), L. Ortega"), mk("Tabla 3 (§4), T. Garrido"))
    assert _collides(mk("Tabla 3 (§4), L. Ortega"), mk("Tabla 3 (§4), L. Ortega"))
    assert _collides(mk("Tabla 3 (§4)"), mk("Tabla 3 (§4), L. Ortega"))
