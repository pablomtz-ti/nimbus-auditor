"""Hallazgos de auditoría (abiertos vencidos, cerrados sin evidencia) y tablas sin reconocer en el validador."""
from datetime import date
from types import SimpleNamespace

from agents.rules import auditorias
from agents.rules.column_roles import map_columns
from shared.schemas import Canal, Finding, ParsedDocument, Status, TableData, Tipo
from verify.validator import _captions


def _table(ref, sec, cols, rows):
    return TableData(table_ref=ref, section_ref=sec, columns=cols, rows=[dict(zip(cols, r)) for r in rows])


HALL = _table("Tabla 3", "§4", ["ID", "Tipo", "Fecha límite", "Cierre", "Evidencia"], [
    ["H-01-07", "NC mayor", "2026-09-14", "Abierto", "—"],        # abierto pero en plazo → nada
    ["H-01-09", "NC menor", "2026-04-26", "2026-03-09", "—"],     # cerrado sin evidencia
    ["H-01-14", "NC menor", "2026-04-26", "Abierto", "—"],        # abierto y vencido
    ["H-01-03", "Observación", "—", "—", "—"],                    # observación → nada
    ["H-01-01", "NC menor", "2026-04-26", "2026-02-12", "EV-AUD-654"],
])
PREV = _table("Tabla 5", "§6", ["ID", "Tipo", "Estado", "Evidencia de cierre"], [
    ["H-25-03", "NC menor", "Cerrado", "—"],
    ["H-25-05", "NC menor", "Abierto, con el plazo vencido", "—"],
    ["H-25-06", "NC menor", "Cerrado", "EV-AUD-937"],
])
DOC = ParsedDocument(doc_code="AUD-2026-09", family="09_auditorias_y_revision", file_path="x.pdf",
                     doc_date=date(2026, 2, 1), cutoff_date=date(2026, 5, 26), tables=[HALL, PREV],
                     markdown="… Tabla 4. Riesgos por nivel. Nivel Número …")


def _ids(fn, table):
    df, _ = map_columns(table)
    return [f.ubicacion for f in fn(DOC, table, df, SimpleNamespace())]


def test_evidencia_de_cierre_no_es_fecha_de_cierre():
    _, roles = map_columns(PREV)
    assert "evidencia" in roles and "fecha_cierre" not in roles


def test_abiertos_vencidos_por_fecha_o_por_estado():
    assert _ids(auditorias.hallazgo_abierto_vencido, HALL) == ["Tabla 3 (§4), H-01-14"]
    assert _ids(auditorias.hallazgo_abierto_vencido, PREV) == ["Tabla 5 (§6), H-25-05"]


def test_cerrados_sin_evidencia():
    assert _ids(auditorias.cerrado_sin_evidencia, HALL) == ["Tabla 3 (§4), H-01-09"]
    assert _ids(auditorias.cerrado_sin_evidencia, PREV) == ["Tabla 5 (§6), H-25-03"]


def test_validador_acepta_tabla_con_pie_en_el_texto():
    assert "Tabla 4" in _captions(DOC) and "Tabla 9" not in _captions(DOC)
    from verify.validator import _check_one

    ctx = SimpleNamespace(doc=lambda code: DOC, known_ids=lambda code: set(), norm={"IS.I.OR.205": object()})
    f = Finding(documento=DOC.doc_code, ubicacion="Tabla 4 (§6)", tipo=Tipo.INCONSISTENCIA, clausula="IS.I.OR.205",
                justificacion="x", canal=Canal.TABLA, source="llm", confidence=0.9, status=Status.REVISAR)
    _check_one(f, ctx)
    assert not any("tabla inexistente" in n for n in f.notes)
    g = f.model_copy(update={"ubicacion": "Tabla 9 (§6)", "notes": []})
    _check_one(g, ctx)
    assert g.status == Status.DESCARTADO and any("tabla inexistente" in n for n in g.notes)
