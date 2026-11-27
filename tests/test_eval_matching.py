"""eval/matching.py debe dar EXACTAMENTE los mismos números que shared/puntuar.py (el oficial)."""
import csv
import io
import random
import sys
from contextlib import redirect_stdout
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from eval import matching
from shared import puntuar

CLAVE = ROOT / "data/kit/clave_desarrollo.csv"
pytestmark = pytest.mark.skipif(not CLAVE.exists(), reason="sin clave de desarrollo")


def _responses(seed: int, p_keep: float, n_noise: int) -> list[dict]:
    """Respuestas sintéticas: parte de la clave (con cláusula a veces mal) + ruido sobre los mismos docs."""
    rng = random.Random(seed)
    gold = matching.read_csv(CLAVE)
    rows = []
    for g in gold:
        if rng.random() < p_keep:
            rows.append({"documento": g["doc"], "ubicacion": g["ubicacion"],
                         "clausula": g["clausula"] if rng.random() < 0.8 else "IS.I.OR.200", "tipo": g["tipo"]})
    for i in range(n_noise):
        g = rng.choice(gold)
        rows.append({"documento": g["doc"], "ubicacion": f"Tabla 99, VUL-9999-{i:03d}", "clausula": g["clausula"], "tipo": "No cumple"})
    rows.append({"documento": "DOC-FUERA-DE-CLAVE", "ubicacion": "SEC-REQ-001", "clausula": "IS.I.OR.210", "tipo": "No cumple"})
    rng.shuffle(rows)
    return rows


def _oficial(tmp_path, rows, sin_nucleo):
    f = tmp_path / "r.csv"
    with open(f, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["documento", "ubicacion", "tipo", "clausula", "justificacion"])
        w.writeheader()
        w.writerows({"justificacion": "", **r} for r in rows)
    buf = io.StringIO()
    with redirect_stdout(buf):
        puntuar.main(str(CLAVE), str(f), sin_nucleo=sin_nucleo)
    return buf.getvalue()


@pytest.mark.parametrize("seed,keep,noise", [(1, 1.0, 0), (2, 0.6, 15), (3, 0.3, 40), (4, 0.0, 5)])
@pytest.mark.parametrize("sin_nucleo", [False, True])
def test_igual_que_puntuar(tmp_path, seed, keep, noise, sin_nucleo):
    rows = _responses(seed, keep, noise)
    oficial = _oficial(tmp_path, rows, sin_nucleo)
    res = matching.evaluate(matching.read_csv(CLAVE), rows, sin_nucleo=sin_nucleo)
    assert matching.render(res).strip() == oficial.strip()


def test_estructura_tp_fp_fn():
    gold = matching.read_csv(CLAVE)
    rows = _responses(5, 0.5, 10)
    res = matching.evaluate(gold, rows, sin_nucleo=True)
    assert res.tp + len(res.fn) == len(res.gold)
    assert res.tp + len(res.fp) == len(res.resp)
    assert len({m.gold["id"] for m in res.matches}) == res.tp  # cada defecto se empareja una vez
    assert 0 <= res.f1 <= 1


def test_bootstrap_y_familias():
    gold = matching.read_csv(CLAVE)
    res = matching.evaluate(gold, _responses(6, 0.5, 10), sin_nucleo=True)
    ci = matching.bootstrap_ci(res, n=200)
    assert ci["lo"] <= ci["f1"] <= ci["hi"] or ci["lo"] <= ci["hi"]
    fams = matching.per_family(gold, _responses(6, 0.5, 10), sin_nucleo=True)
    assert "00_nucleo" not in fams and fams
    assert set(matching.leave_one_family_out(gold, _responses(6, 0.5, 10), sin_nucleo=True)) == set(fams)
