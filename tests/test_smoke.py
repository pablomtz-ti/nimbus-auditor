"""Smoke test: --mock punta a punta + validador alineado con puntuar.py."""
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from agents import build_context
from extraction import load_mock_documents
from rag import load_mock
from shared.schemas import Canal, Finding, Status, Tipo
from verify import validate


def test_mock_end_to_end(tmp_path):
    import run_audit

    out = tmp_path / "respuestas.csv"
    assert run_audit.main(["--mock", "--output", str(out)]) == 0
    rows = list(csv.DictReader(open(out, encoding="utf-8")))
    ubic = {r["ubicacion"] for r in rows}
    assert ubic == {"Tabla 1, VUL-2026-071", "Tabla 1, VUL-2026-211"}
    assert all(r["clausula"] == "IS.I.OR.210" for r in rows)
    assert (tmp_path / "audit_traces.json").exists()


def _ctx():
    rules, norm = load_mock()
    return build_context(load_mock_documents(), rules, norm)


def _f(ubicacion, **kw):
    base = dict(documento="REG-VUL-2026", ubicacion=ubicacion, tipo=Tipo.NO_CUMPLE, clausula="IS.I.OR.210",
                justificacion="x", canal=Canal.TABLA, source="rule", confidence=0.95, status=Status.DEFECTO)
    return Finding(**{**base, **kw})


def test_validator_rules():
    ctx = _ctx()
    fs = validate([
        _f("Documento"),                                   # sin claves → descartado
        _f("Tabla 1, VUL-2026-999"),                       # ID inexistente → descartado
        _f("Tabla 1, VUL-2026-071"),
        _f("Tabla 1 (§2), VUL-2026-071", confidence=0.5),  # duplicado → descartado
        _f("Tabla 1, VUL-2026-010", clausula="—"),         # «—» fuera de trazabilidad → descartado
        _f("Tabla 1"),                                     # genérica válida, va al final
    ], ctx)
    ok = [f.ubicacion for f in fs if f.status == Status.DEFECTO]
    assert ok == ["Tabla 1, VUL-2026-071", "Tabla 1"]


def test_escritura_atomica_sobrevive_a_un_fichero_bloqueado(tmp_path, monkeypatch):
    """Windows: OneDrive/antivirus bloquean el destino un instante → os.replace da PermissionError."""
    import os

    import verify.writers as w

    real_replace, calls = os.replace, []

    def flaky(src, dst):
        calls.append(1)
        if len(calls) < 3:
            raise PermissionError("[WinError 5] Acceso denegado")
        return real_replace(src, dst)

    monkeypatch.setattr(w.os, "replace", flaky)
    monkeypatch.setattr(w.time, "sleep", lambda s: None)
    target = tmp_path / "audit_traces.json"
    w._atomic_write(target, lambda fh: fh.write("ok"))
    assert target.read_text(encoding="utf-8") == "ok" and len(calls) == 3
    assert not list(tmp_path.glob("*.tmp"))

    monkeypatch.setattr(w.os, "replace", lambda s, d: (_ for _ in ()).throw(PermissionError("bloqueado")))
    w._atomic_write(target, lambda fh: fh.write("directo"))  # sin reemplazo posible: escritura directa
    assert target.read_text(encoding="utf-8") == "directo" and not list(tmp_path.glob("*.tmp"))
