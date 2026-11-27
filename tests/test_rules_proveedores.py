"""Reglas de proveedores y reparación de columnas fusionadas por la extracción (sin red)."""
from datetime import date
from types import SimpleNamespace

from agents.rules import proveedores
from agents.rules.column_roles import map_columns, split_merged_columns
from shared.schemas import ParsedDocument, StdParam, TableData, Tipo


def _table(ref, sec, cols, rows):
    return TableData(table_ref=ref, section_ref=sec, columns=cols, rows=[dict(zip(cols, r)) for r in rows])


CUEST = _table("Tabla 5", "§6", ["Ref.", "Pregunta", "Respuesta del proveedor", "Evidencia"], [
    ["P-01", "¿Dispone de un responsable de seguridad?", "No; las funciones se reparten de manera informal.", "—"],
    ["P-02", "¿Dispone de una política aprobada?", "Sí; aprobada por la dirección.", "Acta"],
    ["P-07", "¿Accede solo por la pasarela?", "Habitualmente sí; en urgencias se usa una conexión directa.", "—"],
    ["P-16", "¿Solicita autorización previa antes de subcontratar?", "Sí; no se subcontrata sin autorización.", "Doc"],
    ["P-19", "¿Ha firmado todo el personal un acuerdo de confidencialidad?", "No se firman acuerdos.", "—"],
    ["P-25", "¿Mantiene un inventario?", "", ""],
])


def _doc(*tables):
    return ParsedDocument(doc_code="SUP-SEC-XYZ", family="04_proveedores", file_path="x.pdf",
                          doc_date=date(2026, 2, 28), tables=list(tables))


CTX = SimpleNamespace(rules=SimpleNamespace(std_params={"formacion_renovacion": StdParam(
    key="formacion_renovacion", label="Formación en seguridad", value=12, unit="mes", direction="max",
    source_ref="STD-SEC-001 v3.0 §8, Tabla 7")}))


def _run(fn, doc, table):
    df, _ = map_columns(table)
    return fn(doc, table, df, CTX)


def test_cuestionario_marca_no_y_matices_pero_no_si_ni_vacias():
    out = _run(proveedores.respuesta_no_conforme, _doc(CUEST), CUEST)
    assert [f.ubicacion for f in out] == ["Tabla 5 (§6), P-01", "Tabla 5 (§6), P-07", "Tabla 5 (§6), P-19"]
    assert {f.tipo for f in out} == {Tipo.NO_CUMPLE}
    assert [f.clausula for f in out] == ["IS.I.OR.235", "IS.I.OR.235", "IS.I.OR.240"]  # personal → .240


def test_certificacion_caducada_y_formacion_vencida():
    certs = _table("Tabla 2", "§3", ["Certificación", "Alcance", "Válida hasta"],
                   [["ISO/IEC 27001", "NIMBUS", "2025-12-04"], ["ISO 9001", "Todo", "2026-06-23"]])
    pers = _table("Tabla 3", "§4", ["Persona", "Función", "Última formación"],
                  [["S. Meléndez", "Técnico", "2024-08-20"], ["R. Noguera", "Técnico", "2025-06-13"]])
    doc = _doc(certs, pers)
    assert [f.ubicacion for f in _run(proveedores.certificacion_caducada, doc, certs)] == [
        "Tabla 2 (§3), «ISO/IEC 27001»"]
    assert [f.ubicacion for f in _run(proveedores.formacion_vencida, doc, pers)] == ["Tabla 3 (§4), S. Meléndez"]


def test_subcontrata_sin_autorizacion_contra_la_respuesta_si():
    subs = _table("Tabla 4", "§5", ["Empresa", "Actividad", "Autorización de NIMBUS", "Anexo trasladado"],
                  [["Nodo Sur", "Hosting", "AUT-422", "Sí"], ["Soporte Exprés", "Soporte", "Sin autorización", "No"]])
    out = _run(proveedores.subcontrata_sin_autorizacion, _doc(subs, CUEST), subs)
    assert [f.ubicacion for f in out] == ["Tabla 4 (§5), «Soporte Exprés» ↔ P-16"]


def test_columna_fusionada_se_separa_solo_si_los_valores_son_fecha_mas_valor():
    t = _table("Tabla 2", None, ["Fecha", "Sistema", "Corregida Copia repetida"],
               [["2026-04-04 02:54", "IAM", "2026-04-04 15:54 No"], ["2026-04-05 01:00", "MPS", "2026-04-05 03:00 Sí"]])
    df, roles = map_columns(t)
    assert {"fecha_correccion", "copia_repetida"} <= roles
    assert df["copia_repetida"].tolist() == ["No", "Sí"]
    plain = _table("Tabla 1", None, ["Fecha de revisión", "Sistema"], [["2026-01-01", "IAM"]])
    assert split_merged_columns(plain) is plain  # fechas puras: no se toca


def test_cifra_pegada_a_una_fecha_vuelve_a_su_columna():
    t = _table("Tabla 1", None, ["Empleado", "Formación inicial", "Puntuación"],
               [["E-1001", "2024-07-24 62", ""], ["E-1002", "2024-07-25", "90"]])
    fixed = split_merged_columns(t)
    assert [r["Puntuación"] for r in fixed.rows] == ["62", "90"]
    assert fixed.rows[0]["Formación inicial"] == "2024-07-24"
