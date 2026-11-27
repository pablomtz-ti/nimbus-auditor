"""Herramientas de benchmark: análisis de errores, barrido de τ, histórico/gate y agregación de métricas."""
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from eval import error_analysis, history, matching, metrics, sweep_tau
from shared.schemas import AuditTrace, Canal, CorpusRules, Finding, Status, Tipo

GOLD = [
    {"id": "D1", "doc": "DOC-A", "familia": "05_registros_operativos", "ubicacion": "Tabla 1, VUL-2026-071", "canal": "tabla",
     "tipo": "No cumple", "clausula": "IS.I.OR.210", "dificultad": "F", "motivo": "plazo"},
    {"id": "D2", "doc": "DOC-A", "familia": "05_registros_operativos", "ubicacion": "Tabla 1, VUL-2026-211", "canal": "tabla",
     "tipo": "No cumple", "clausula": "IS.I.OR.210", "dificultad": "F", "motivo": "plazo"},
    {"id": "D3", "doc": "DOC-B", "familia": "01_especificaciones", "ubicacion": "SEC-REQ-004", "canal": "prosa",
     "tipo": "Cobertura faltante", "clausula": "IS.I.OR.205", "dificultad": "D", "motivo": "falta"},
]


def F(doc, ubic, *, src="llm", rule=None, conf=0.9, verdict="confirmado", status=Status.REVISAR, clausula="IS.I.OR.210",
      canal=Canal.TABLA, notes=()):
    return Finding(documento=doc, ubicacion=ubic, tipo=Tipo.NO_CUMPLE, clausula=clausula, justificacion="x", canal=canal,
                   source=src, source_rule=rule, confidence=conf, verifier_verdict=verdict, status=status, notes=list(notes))


def trace(findings):
    return AuditTrace(run_id="t1", started_at="2026-01-01", input_dir="x", corpus_rules=CorpusRules(), findings=findings)


FINDINGS = [
    F("DOC-A", "Tabla 1, VUL-2026-071", src="rule", rule="vuln.plazo", conf=0.95, status=Status.DEFECTO),   # TP
    F("DOC-A", "Tabla 1, VUL-2026-999", src="llm", conf=0.95, status=Status.DEFECTO),                       # FP
    F("DOC-A", "Tabla 1, VUL-2026-211", src="llm", conf=0.5, verdict="confirmado"),                         # recuperable (conf<τ)
    F("DOC-B", "SEC-REQ-004", src="llm", conf=0.9, verdict="no_verificado", canal=Canal.PROSA,
      clausula="IS.I.OR.205"),                                                                              # recuperable (sin verificar)
]


def test_error_analysis_agrupa_fp_fn_y_recuperables():
    rep = error_analysis.analyze(trace(FINDINGS), GOLD, sin_nucleo=False)
    assert rep["resumen"]["aciertos"] == 1 and rep["resumen"]["presentados"] == 2
    src = {x["fuente"]: x for x in rep["fp_por_fuente"]}
    assert src["vuln.plazo"]["fp"] == 0 and src["llm/tabla"]["fp"] == 1
    assert {x["id"] for x in rep["fn"]} == {"D2", "D3"}
    assert {x["gold"] for x in rep["recuperables"]} == {"D2", "D3"}
    causas = rep["recuperables_por_causa"]
    assert causas["revisar: confianza < τ"] == 1 and causas["revisar: verificador no confirmó"] == 1
    assert "FP por fuente" in error_analysis.render(rep)


def test_sweep_tau_reproduce_validador_y_baja_con_tau_alto():
    th_tau, cap = 0.6, 12
    base = sweep_tau.simulate(FINDINGS, th_tau, cap)
    assert {f.ubicacion for f in base} == {"Tabla 1, VUL-2026-071", "Tabla 1, VUL-2026-999"}  # regla + llm≥τ confirmado
    bajo = sweep_tau.simulate(FINDINGS, 0.4, cap)
    assert "Tabla 1, VUL-2026-211" in {f.ubicacion for f in bajo}  # τ bajo promueve el recuperable
    rows = sweep_tau.sweep(trace(FINDINGS), GOLD, [0.0, 0.4, 0.6, 1.0], [cap], sin_nucleo=False)
    f1 = {r["tau"]: r["f1"] for r in rows}
    assert f1[0.4] > f1[0.6]  # τ=0,4 recupera un TP más con el mismo FP
    assert "Meseta" in sweep_tau.render(rows, th_tau, cap)


def test_sweep_respeta_tope_por_documento():
    many = [F("DOC-A", f"Tabla 1, VUL-2026-{i:03d}", conf=0.9) for i in range(5)]
    assert len(sweep_tau.simulate(many, 0.6, 3)) == 3
    assert len(sweep_tau.simulate(many, 0.6, 12)) == 5


def _rec(f1, *, std=0.0, secs=100.0, cost=1.0, clau=0.9, run="r", mode="real"):
    ag = lambda v: {"mean": v, "std": std, "min": v, "max": v, "n": 3}
    return {"run_id": run, "mode": mode, "git": {"commit": "abc"}, "config": {"tau": 0.6},
            "score": {"f1": ag(f1), "precision": ag(f1), "recall": ag(f1), "pct_clausulas": ag(clau), "seconds": ag(secs)},
            "f1_ci95": {"lo": f1 - 0.01, "hi": f1 + 0.01}, "usage": {"cost_usd": cost, "tokens_in": 10, "tokens_out": 5}}


def test_compare_distingue_ruido_de_mejora_real():
    ruido = history.compare(_rec(0.60, run="a"), _rec(0.605, run="b"))
    assert "ruido" in ruido["veredicto_f1"]
    mejora = history.compare(_rec(0.60, run="a"), _rec(0.70, run="b"))
    assert mejora["veredicto_f1"] == "mejora real"
    assert history.compare(_rec(0.70, run="a"), _rec(0.60, run="b"))["veredicto_f1"] == "REGRESIÓN real"
    assert "ΔF1" in history.render_compare(mejora)


def test_gate_falla_ante_regresion_de_f1_tiempo_o_coste():
    base = history.make_baseline(_rec(0.62, secs=1000, cost=2.0))
    assert history.gate(_rec(0.61, secs=1100, cost=2.2), base)[0]                   # dentro de tolerancia
    assert not history.gate(_rec(0.55), base)[0]                                     # F1
    assert not history.gate(_rec(0.62, clau=0.7), base)[0]                           # cláusulas
    assert not history.gate(_rec(0.62, secs=1400), base)[0]                          # tiempo
    assert not history.gate(_rec(0.62, secs=1000, cost=3.0), base)[0]                # coste
    assert history.gate(_rec(0.62, secs=5000, mode="mock"), history.make_baseline(_rec(0.62, secs=10, mode="mock")))[0]


def test_metrics_agrega_tiempos_y_coste(tmp_path, monkeypatch):
    t, u = tmp_path / "t.jsonl", tmp_path / "u.jsonl"
    t.write_text("\n".join(json.dumps(r) for r in [
        {"module": "phase3_audit", "seconds": 10, "error": None, "run_id": "R"},
        {"module": "doc_auditor", "seconds": 8, "error": None, "run_id": "R"},
        {"module": "doc_auditor", "seconds": 12, "error": "x", "run_id": "R"},
        {"module": "doc_auditor", "seconds": 99, "error": None, "run_id": "OTRO"}]), encoding="utf-8")
    u.write_text("\n".join(json.dumps(r) for r in [
        {"pool": "REASONING", "model": "m1", "tokens_in": 1_000_000, "tokens_out": 500_000, "latency_ms": 2000, "cached": False, "run_id": "R"},
        {"pool": "REASONING", "model": "m1", "tokens_in": 1_000_000, "tokens_out": 0, "latency_ms": 1, "cached": True, "run_id": "R"}]), encoding="utf-8")
    tm = metrics.summarize_timings("R", t)
    assert tm["modules"]["doc_auditor"]["n"] == 2 and tm["modules"]["doc_auditor"]["errors"] == 1
    assert tm["parallelism"] == 2.0  # 20 s de auditoría en 10 s de pared
    from shared.config import Pricing, load_config
    monkeypatch.setitem(load_config().pricing, "m1", Pricing(input=3.0, output=15.0))
    us = metrics.summarize_usage("R", u)
    assert us["calls"] == 2 and us["cached_calls"] == 1
    assert us["tokens_in"] == 1_000_000  # lo cacheado no cuenta
    assert us["cost_usd"] == pytest.approx(3.0 + 7.5)


def test_bootstrap_documento_cubre_f1():
    res = matching.evaluate(GOLD, [f.csv_row() for f in FINDINGS if f.status == Status.DEFECTO])
    ci = matching.bootstrap_ci(res, n=300)
    assert ci["lo"] <= ci["hi"] and ci["n"] == 2
