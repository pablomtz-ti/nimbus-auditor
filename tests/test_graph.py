"""Capa LangGraph: equivalencia con run_audit, comité por mayoría y revisión humana (interrupt/resume)."""
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

pytest.importorskip("langgraph")

FIXTURES = ROOT / "data" / "extraccion" / "docs"  # extracción versionada del corpus


@pytest.mark.skipif(not FIXTURES.exists(), reason="sin fixtures")
def test_graph_equals_run_audit_without_llm(tmp_path):
    """Modo lotes + sin LLM: el grafo produce EXACTAMENTE el mismo CSV que run_audit."""
    import run_audit
    from agents import graph

    a, b = tmp_path / "run.csv", tmp_path / "graph.csv"
    assert run_audit.main(["--parsed", str(FIXTURES), "--no-llm", "--output", str(a)]) == 0
    assert graph.main(["--parsed", str(FIXTURES), "--no-llm", "--output", str(b)]) == 0
    assert a.read_bytes() == b.read_bytes()


def test_committee_majority():
    from agents.committee import decide

    assert decide(["confirmado", "confirmado", "refutado"]) == "confirmado"
    assert decide(["confirmado", "refutado", "refutado"]) == "refutado"
    assert decide(["confirmado", "refutado"]) == "refutado"  # empate → no se publica
    assert decide(["confirmado"]) == "no_verificado"  # sin quórum → queda en revisar
    assert decide([]) == "no_verificado"


def _ctx_with_candidate(monkeypatch):
    """Contexto mínimo (mock) + un auditor falso que propone un candidato dudoso."""
    from agents import build_context, graph
    from extraction import load_mock_documents
    from rag import load_mock
    from shared.schemas import Canal, Finding, Status, Tipo

    rules, norm = load_mock()
    ctx = build_context(load_mock_documents(), rules, norm)
    doc = ctx.doc("SRS-SEC-C2L")
    rid = next(r.req_id for r in doc.requirements)
    cand = Finding(documento=doc.doc_code, ubicacion=rid, tipo=Tipo.NO_CUMPLE, clausula="IS.I.OR.210",
                   justificacion="candidato de prueba", canal=Canal.PROSA, source="llm", confidence=0.9,
                   status=Status.REVISAR)
    monkeypatch.setattr(graph.std_comparator, "compare", lambda d, c: [])
    monkeypatch.setattr(graph.doc_auditor, "audit", lambda d, c, pool, known: [cand.model_copy(deep=True)])
    return ctx, doc


def _invoke(ctx, doc, decision):
    from langgraph.checkpoint.memory import InMemorySaver
    from langgraph.types import Command

    from agents import AuditOptions, graph
    from shared.schemas import Status

    g = graph.build_graph(checkpointer=InMemorySaver())
    conf = {"configurable": {"ctx": ctx, "opts": AuditOptions(vision=False, verify=False), "revision": True,
                             "thread_id": f"t-{decision}"}}
    out = g.invoke({"doc_code": doc.doc_code}, config=conf)
    assert out.get("__interrupt__"), "el grafo debe detenerse para la revisión humana"
    pend = out["__interrupt__"][0].value["pendientes"]
    assert [p["justificacion"] for p in pend] == ["candidato de prueba"]
    out = g.invoke(Command(resume={pend[0]["finding_id"]: decision}), config=conf)
    f = next(x for x in out["resultado"] if x.source == "llm")
    return f.status, out["traza"], Status


def test_human_review_accept_and_reject(monkeypatch):
    ctx, doc = _ctx_with_candidate(monkeypatch)
    status, traza, Status = _invoke(ctx, doc, "aceptar")
    assert status == Status.DEFECTO and any("1 aceptados" in t for t in traza)
    status, _, Status = _invoke(ctx, doc, "rechazar")
    assert status == Status.DESCARTADO


def test_router_skips_llm_agents_for_registers():
    from agents import AuditOptions, build_context, graph
    from extraction import load_mock_documents
    from rag import load_mock

    rules, norm = load_mock()
    ctx = build_context(load_mock_documents(), rules, norm)
    out = graph.enrutador({"doc_code": "REG-VUL-2026"}, {"configurable": {"ctx": ctx, "opts": AuditOptions()}})
    r = out["ruta"]
    assert r["reglas"] and r["comparador_std"] and not r["auditor_prosa"] and not r["comite_verificador"]
