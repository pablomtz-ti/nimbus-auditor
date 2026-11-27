"""Auditor de visión sin red: filtros deterministas y verificación con imagen (gateway simulado)."""
from types import SimpleNamespace

import pytest

from agents import verifier, vision_auditor
from shared.llm_gateway import LLMResult
from shared.schemas import Canal, FigureCrop, NormClause, ParsedDocument, Section, Status

TEXT = ("La arquitectura se muestra en la figura siguiente. Los intercambios con sistemas externos terminan en "
        "la DMZ.")


@pytest.fixture
def doc(tmp_path):
    png = tmp_path / "Figura_1.png"
    png.write_bytes(b"\x89PNG fake")
    return ParsedDocument(
        doc_code="SRS-SEC-XYZ", family="01_especificaciones", file_path="x.pdf", markdown=TEXT,
        sections=[Section(ref="§2.3", title="Arquitectura", text=TEXT)],
        figures=[FigureCrop(figure_ref="Figura 1", section_ref="§2.3", page=3, caption="Figura 1. Zonas",
                            png_path=str(png), nearby_text=TEXT)])


@pytest.fixture
def ctx():
    norm = {c: NormClause(clause_id=c, point_id=c, rule_type="IR", title="t", text="x")
            for c in ("IS.I.OR.210", "IS.I.OR.220")}
    return SimpleNamespace(norm=norm, rag=False)


class FakeGateway:
    def __init__(self, parsed_by_pool):
        self.parsed_by_pool, self.calls = parsed_by_pool, []

    def chat(self, pool, messages, schema=None, images=(), **kw):
        self.calls.append((pool, list(images)))
        return LLMResult(text="", model=f"fake-{pool}", latency_ms=1, parsed=self.parsed_by_pool[pool])


def _contr(quote, clause="IS.I.OR.210", conf=0.9):
    return vision_auditor.Contradiction(descripcion="La figura dibuja una conexión directa", texto_contradicho=quote,
                                        clausula=clause, confidence=conf)


def test_filtra_cita_inventada_y_clausula_invalida(monkeypatch, doc, ctx):
    parsed = vision_auditor.FigureAudit(contradicciones=[
        _contr("Los intercambios con sistemas externos terminan en la DMZ"),        # literal → pasa
        _contr("El tráfico externo se inspecciona siempre en el cortafuegos"),      # inventada → fuera
        _contr("Los intercambios con sistemas externos terminan en la DMZ", "IS.I.OR.999"),  # cláusula → fuera
    ])
    gw = FakeGateway({"VISION": parsed})
    monkeypatch.setattr(vision_auditor, "get_gateway", lambda: gw)
    out = vision_auditor.audit(doc, ctx)
    assert [(f.ubicacion, f.clausula, f.canal, f.source) for f in out] == [
        ("Figura 1 (§2.3)", "IS.I.OR.210", Canal.FIGURA, "vision")]
    assert out[0].status == Status.REVISAR and out[0].figure_png
    assert gw.calls == [("VISION", [doc.figures[0].png_path])]  # la imagen va en la llamada


def test_sin_png_no_llama(monkeypatch, doc, ctx):
    doc.figures[0].png_path = ""
    gw = FakeGateway({})
    monkeypatch.setattr(vision_auditor, "get_gateway", lambda: gw)
    assert vision_auditor.audit(doc, ctx) == [] and gw.calls == []


def test_verificador_de_figuras_usa_imagen_y_nunca_verificacion_ligera(monkeypatch, doc, ctx):
    gw = FakeGateway({"VISION": vision_auditor.FigureAudit(contradicciones=[
        _contr("Los intercambios con sistemas externos terminan en la DMZ", conf=0.99)])})
    monkeypatch.setattr(vision_auditor, "get_gateway", lambda: gw)
    cands = vision_auditor.audit(doc, ctx)
    gw.parsed_by_pool[verifier.FIGURE_POOL] = verifier.FigureVerdict(verdict="refutado", motivo="sí pasa por la DMZ")
    monkeypatch.setattr(verifier, "get_gateway", lambda: gw)
    verifier.verify(cands, doc, ctx, only_below=0.8)  # con confianza 0,99 la ligera la daría por buena
    assert cands[0].verifier_verdict == "refutado"
    assert gw.calls[-1] == (verifier.FIGURE_POOL, [doc.figures[0].png_path])
