"""Reglas genéricas (por forma de tabla / del corpus, no por documento) y deduplicación con «» del validador."""
from datetime import date
from types import SimpleNamespace

from agents.rules import auditorias, referencias, responsabilidades
from agents.rules.column_roles import map_columns
from shared.schemas import Canal, CorpusRules, DocVersion, Finding, ParsedDocument, Section, Status, TableData, Tipo
from verify.validator import _collides


def _table(ref, sec, cols, rows):
    return TableData(table_ref=ref, section_ref=sec, columns=cols, rows=[dict(zip(cols, r)) for r in rows])


def _run(fn, doc, table, ctx=None):
    df, _ = map_columns(table)
    return fn(doc, table, df, ctx or SimpleNamespace())


# ---------------------------------------------------------------- auditorías: cierre vacío sin columna Estado
def test_cierre_vacio_sin_estado_es_abierto_y_vencido():
    t = _table("Tabla 3", "§4", ["ID", "Tipo", "Fecha límite", "Cierre", "Evidencia"], [
        ["H-09-10", "NC menor", "2026-08-31", "—", "—"],      # abierto (cierre vacío) y vencido → defecto
        ["H-09-11", "NC menor", "2026-12-31", "—", "—"],      # abierto pero en plazo → nada
        ["H-09-12", "Observación", "—", "—", "—"],            # observación sin plazo → nada
    ])
    doc = ParsedDocument(doc_code="AUD-X", family="09_auditorias_y_revision", file_path="x.pdf",
                         cutoff_date=date(2026, 9, 30), tables=[t])
    assert [f.ubicacion for f in _run(auditorias.hallazgo_abierto_vencido, doc, t)] == ["Tabla 3 (§4), H-09-10"]
    assert _run(auditorias.cerrado_sin_evidencia, doc, t) == []  # vacío no es «cerrado»


# ---------------------------------------------------------------- responsabilidades
def test_sin_responsable_por_forma_de_tabla():
    roles = _table("Tabla 1", "§2", ["Rol", "Responsable"], [["Aprobación del plan", "Jefa de seguridad"],
                                                             ["Revisión de las grabaciones", "—"]])
    acciones = _table("Tabla 3", "§5", ["ID", "Acción", "Responsable", "Fecha límite", "Estado"], [
        ["ACC-01", "Revisar el inventario", "—", "2027-02-02", "En plazo"],
        ["ACC-02", "Formación", "L. Ortega", "2027-01-01", "En plazo"]])
    doc = ParsedDocument(doc_code="PR-X", family="03_procedimientos", file_path="x.pdf", tables=[roles, acciones])
    r1 = _run(responsabilidades.sin_responsable, doc, roles)
    r2 = _run(responsabilidades.sin_responsable, doc, acciones)
    assert [(f.ubicacion, f.clausula) for f in r1] == [("Tabla 1 (§2), «Revisión de las grabaciones»", "IS.I.OR.210")]
    assert [(f.ubicacion, f.clausula) for f in r2] == [("Tabla 3 (§5), ACC-01", "IS.I.OR.260")]
    assert all(f.tipo == Tipo.COBERTURA for f in r1 + r2)


# ---------------------------------------------------------------- referencias a documentos inexistentes
def test_documento_inexistente_usa_prefijos_del_corpus():
    doc = ParsedDocument(doc_code="PR-SEC-041", family="03_procedimientos", file_path="x.pdf", sections=[
        Section(ref="§7", text="Ver PR-SEC-012 y PR-SEC-099. Requisito C2L-SEC-014 aplicable. POL-SEC-003 vigente.")])
    ctx = SimpleNamespace(docs={"PR-SEC-012": object(), "PR-SEC-041": object(), "STD-SEC-001": object()},
                          rules=CorpusRules(master_list={"POL-SEC-003": DocVersion(doc_code="POL-SEC-003",
                                                                                     version="1.0", status="Vigente",
                                                                                     in_force=True)}))
    out = referencias.documento_inexistente(doc, None, None, ctx)
    # PR-SEC-099 no existe; PR-SEC-012 sí; POL-SEC-003 está en LISTA-DOC; C2L-SEC-014 es un ID de requisito
    assert [(f.ubicacion, f.clausula, f.tipo) for f in out] == [("§7", "—", Tipo.TRAZABILIDAD)]
    assert "PR-SEC-099" in out[0].justificacion


# ---------------------------------------------------------------- validador: misma fila con y sin «»
def _f(u, tipo=Tipo.INCONSISTENCIA):
    return Finding(documento="ICD-X", ubicacion=u, tipo=tipo, clausula="IS.I.OR.210", justificacion="x",
                   canal=Canal.TABLA, source="llm", confidence=0.9, status=Status.DEFECTO)


def test_dedup_misma_fila_con_y_sin_comillas():
    assert _collides(_f("Tabla 1 (§3), «Protocolo de transporte»"), _f("Tabla 1 (§3), Protocolo de transporte"))
    assert not _collides(_f("Tabla 1 (§3), «Protocolo»"), _f("Tabla 1 (§3), «Cifrado»"))  # filas distintas
    assert not _collides(_f("Tabla 1 (§3), «Protocolo»"), _f("Tabla 2 (§3), Protocolo"))  # tablas distintas
    assert not _collides(_f("§4.1"), _f("§4.1 ↔ §3"))  # contenidas: pueden ser defectos distintos (medido)


# ---------------------------------------------------------------- salvaguarda de reglas en masa
def _guard_case(holders, ref_ids, n_fire):
    from agents import rule_guard

    cols = ["Cuenta", "Titular", "Estado"]
    t = _table("Tabla 1", None, cols, [[f"u{1000 + i}", h, "Activa"] for i, h in enumerate(holders)])
    doc = ParsedDocument(doc_code="REG-ACC-X", family="05_registros_operativos", file_path="x.pdf", tables=[t])
    fs = [Finding(documento=doc.doc_code, ubicacion=f"Tabla 1, u{1000 + i}", tipo=Tipo.TRAZABILIDAD,
                  clausula="IS.I.OR.210", justificacion="titular inexistente", canal=Canal.CRUZADO, source="rule",
                  source_rule="accesos.titular_inexistente", related_docs=["REG-PER-X"], confidence=0.95,
                  status=Status.DEFECTO) for i in range(n_fire)]
    ctx = SimpleNamespace(known_ids=lambda code: set(ref_ids) if code == "REG-PER-X" else set(),
                          doc=lambda code: None)
    return rule_guard, fs, doc, ctx


def test_guard_retiene_regla_en_masa_sin_modelo():
    rg, fs, doc, ctx = _guard_case([f"E-{3000 + i}" for i in range(10)], [f"E-{1000 + i}" for i in range(50)], 9)
    rg.guard(fs, doc, ctx, use_llm=False)
    assert all(f.status == Status.REVISAR and f.confidence <= rg.DEMOTED_CONF for f in fs)
    assert "0 de 10" in fs[0].notes[-1]


def test_guard_no_toca_reglas_con_pocos_disparos_ni_referencia_que_cubre():
    rg, fs, doc, ctx = _guard_case([f"E-{3000 + i}" for i in range(10)], [], 4)  # 4 < MIN_FIRES
    rg.guard(fs, doc, ctx, use_llm=False)
    assert all(f.status == Status.DEFECTO for f in fs)
    holders = [f"E-{1000 + i}" for i in range(10)]
    rg, fs, doc, ctx = _guard_case(holders, holders, 9)  # cobertura 100 %: la referencia cubre la tabla
    rg.guard(fs, doc, ctx, use_llm=False)
    assert all(f.status == Status.DEFECTO for f in fs)


def test_guard_premisa_confirmada_por_el_modelo(monkeypatch):
    rg, fs, doc, ctx = _guard_case([f"E-{3000 + i}" for i in range(10)], [f"E-{1000 + i}" for i in range(50)], 9)
    monkeypatch.setattr(rg, "_ask_model", lambda *a, **k: rg.PremiseVerdict(aplica="si", motivo="mismo centro"))
    rg.guard(fs, doc, ctx, use_llm=True)
    assert all(f.status == Status.DEFECTO for f in fs) and "premisa confirmada" in fs[0].notes[-1]
    rg, fs, doc, ctx = _guard_case([f"E-{3000 + i}" for i in range(10)], [f"E-{1000 + i}" for i in range(50)], 9)
    monkeypatch.setattr(rg, "_ask_model", lambda *a, **k: rg.PremiseVerdict(aplica="no", motivo="otro CPD"))
    rg.guard(fs, doc, ctx, use_llm=True)
    assert all(f.status == Status.REVISAR for f in fs) and "rechazada" in fs[0].notes[-1]
