"""Barrido de τ (y del tope de hallazgos LLM por documento) sin volver a llamar a ningún LLM.

    python eval/sweep_tau.py out/audit_traces.json [--clave ...] [--caps 8 12 16] [--paso 0.05]

Re-aplica sobre los hallazgos ya verificados de audit_traces.json la regla de promoción del validador
(verify/validator.py: defecto ⇔ verificador «confirmado» y conf ≥ τ; reglas siempre), el dedup por colisión y el
tope por documento, y puntúa cada variante con el emparejamiento oficial. Da la curva precisión/recall y el τ de
mejor F1, para calibrar con datos en vez de a mano.

Límites (se imprimen): no reevalúa los descartes por formato/ID inexistente ni los «refutado»; los refutados por el
verificador no vuelven aunque baje τ. Mide el efecto de τ y del tope, no de cambiar el verificador.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from eval import matching
from shared.config import load_config
from shared.schemas import AuditTrace, Finding, Status


def _recoverable(f: Finding) -> bool:
    """Entra en el barrido todo lo que no fue descartado por una razón independiente de τ."""
    if f.status != Status.DESCARTADO:
        return True
    return bool(f.notes) and all(n.startswith("duplicado de") for n in f.notes)


def simulate(findings: list[Finding], tau: float, cap: int) -> list[Finding]:
    from verify.validator import _collides, _rank, sort_for_writing

    pool = [f.model_copy(deep=True) for f in findings if _recoverable(f)]
    for f in pool:
        f.notes = [n for n in f.notes if not n.startswith(("duplicado de", "tope de"))]
        if f.source == "rule" or f.verifier_verdict == "confirmado" and f.confidence >= tau:
            f.status = Status.DEFECTO
        else:
            f.status = Status.REVISAR
    kept: list[Finding] = []
    for f in sorted((x for x in pool if x.status == Status.DEFECTO), key=_rank, reverse=True):
        if not any(_collides(k, f) for k in kept):
            kept.append(f)
    per_doc: dict[str, int] = {}
    for f in kept:
        if f.source == "rule":
            continue
        per_doc[f.documento] = per_doc.get(f.documento, 0) + 1
        if per_doc[f.documento] > cap:
            f.status = Status.REVISAR
    return sort_for_writing([f for f in kept if f.status == Status.DEFECTO])


def sweep(trace: AuditTrace, gold: list[dict], taus: list[float], caps: list[int], sin_nucleo: bool = True) -> list[dict]:
    rows = []
    for cap in caps:
        for tau in taus:
            res = matching.evaluate(gold, [f.csv_row() for f in simulate(trace.findings, tau, cap)], sin_nucleo=sin_nucleo)
            rows.append({"tau": round(tau, 3), "cap": cap, "presentados": len(res.resp), "aciertos": res.tp,
                         "precision": round(res.precision, 4), "recall": round(res.recall, 4), "f1": round(res.f1, 4),
                         "pct_clausulas": round(res.pct_clausulas, 4)})
    return rows


def render(rows: list[dict], cur_tau: float, cur_cap: int) -> str:
    best = max(rows, key=lambda r: (r["f1"], -abs(r["tau"] - cur_tau)))
    plateau = [r for r in rows if r["cap"] == best["cap"] and r["f1"] >= best["f1"] - 0.005]
    L = [f"{'τ':>5}{'tope':>6}{'pres.':>7}{'TP':>5}{'P':>8}{'R':>8}{'F1':>8}{'cláus.':>8}"]
    for r in rows:
        mark = " ◀ mejor" if r is best else (" ◀ actual" if (r["tau"], r["cap"]) == (round(cur_tau, 3), cur_cap) else "")
        L.append(f"{r['tau']:>5.2f}{r['cap']:>6}{r['presentados']:>7}{r['aciertos']:>5}{r['precision']:>8.3f}{r['recall']:>8.3f}"
                 f"{r['f1']:>8.3f}{r['pct_clausulas']:>8.0%}{mark}")
    lo, hi = min(r["tau"] for r in plateau), max(r["tau"] for r in plateau)
    L.append(f"\nMejor F1 {best['f1']:.3f} con τ={best['tau']} y tope={best['cap']}. "
             f"Meseta (F1 a ≤0,005 del máximo, tope {best['cap']}): τ ∈ [{lo}, {hi}] → elige el centro, no el borde.")
    L.append("Nota: ajustar τ sobre la clave de desarrollo sobreajusta; si la meseta es ancha, el valor actual ya es válido.")
    return "\n".join(L)


def main(argv=None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    th = load_config().thresholds
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("traces", type=Path)
    ap.add_argument("--clave", type=Path, default=ROOT / "data/kit/clave_desarrollo.csv")
    ap.add_argument("--caps", type=int, nargs="*", default=[th.max_llm_findings_per_doc])
    ap.add_argument("--paso", type=float, default=0.05)
    ap.add_argument("--con-nucleo", action="store_true")
    ap.add_argument("--json", type=Path, default=None)
    a = ap.parse_args(argv)
    trace = AuditTrace.model_validate_json(a.traces.read_text(encoding="utf-8"))
    n = round(1 / a.paso)
    rows = sweep(trace, matching.read_csv(a.clave), [i * a.paso for i in range(n + 1)], a.caps, not a.con_nucleo)
    print(render(rows, th.tau, th.max_llm_findings_per_doc))
    if a.json:
        a.json.write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
