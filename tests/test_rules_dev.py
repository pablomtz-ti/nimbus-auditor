"""Regresión de las reglas deterministas sobre la extracción versionada (sin LLM) contra la clave de desarrollo."""
import io
import sys
from contextlib import redirect_stdout
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

FIXTURES = ROOT / "data" / "extraccion" / "docs"  # extracción versionada del corpus
CLAVE = ROOT / "data" / "kit" / "clave_desarrollo.csv"


@pytest.mark.skipif(not FIXTURES.exists() or not CLAVE.exists(), reason="sin fixtures o sin clave")
def test_rules_precision_on_fixtures(tmp_path):
    import run_audit
    from shared import puntuar

    out = tmp_path / "respuestas.csv"
    assert run_audit.main(["--parsed", str(FIXTURES), "--no-llm", "--output", str(out)]) == 0
    buf = io.StringIO()
    with redirect_stdout(buf):
        puntuar.main(str(CLAVE), str(out))
    txt = buf.getvalue()
    presentados = int(txt.split("Hallazgos presentados: ")[1].split(" ")[0])
    aciertos = int(txt.split("aciertos: ")[1].split(" ")[0])
    assert aciertos >= 130, txt  # 138 con la extracción actual (75 con la antigua de data/fixtures)
    assert aciertos == presentados, f"las reglas no deben dar falsos positivos en la clave:\n{txt}"


def test_corpus_rules_picks_std_from_lista_doc():
    from rag import load_corpus_rules
    from run_audit import load_parsed_dir

    if not FIXTURES.exists():
        pytest.skip("sin fixtures")
    rules = load_corpus_rules(load_parsed_dir(FIXTURES))
    assert rules.std_version == "3.0"  # no la v2.0 sustituida (más laxa)
    p = rules.std_params
    assert (p["revocacion_acceso_baja"].value, p["revocacion_acceso_baja"].unit) == (24, "h")
    assert (p["vuln_correccion_critica"].value, p["vuln_correccion_critica"].direction) == (7, "max")
    assert p["conservacion_registros_auditoria"].direction == "min"
    assert p["frecuencia_copias"].direction == "max"


def test_quote_filter():
    from agents.doc_auditor import _canon, quote_in_doc

    doc = _canon("C2L-SEC- 026 — Las sesiones deberán bloquearse «tras 2 horas» de inactividad.")
    assert quote_in_doc("C2L-SEC-026 — Las sesiones deberán bloquearse", doc)
    assert quote_in_doc('bloquearse "tras 2 horas" de inactividad', doc)
    assert not quote_in_doc("Las sesiones deberán bloquearse tras 15 minutos", doc)
