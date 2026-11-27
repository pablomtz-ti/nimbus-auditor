"""Puntuador (normal y --sin-nucleo) → eval/report.json, sobre el emparejamiento estructurado de eval/matching.py.

    python eval/run_eval.py out/respuestas.csv [--clave data/kit/clave_desarrollo.csv] [--familias 01_especificaciones ...]

La nota final del reto se calcula con --sin-nucleo: es la métrica que manda (`principal` en report.json).
Además del F1 oficial da:
  · intervalo de confianza del F1 (bootstrap por documento): un salto menor que el IC es ruido
  · F1 por familia y F1 «dejando una familia fuera» (detecta sobreajuste a la clave)
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from eval import matching

OBJETIVO_F1, OBJETIVO_CLAUSULAS = 0.60, 0.80


def score(gold: list[dict], resp: list[dict], sin_nucleo: bool, familias: set[str] | None = None,
          ci: bool = True) -> dict:
    res = matching.evaluate(gold, resp, sin_nucleo=sin_nucleo, familias=familias)
    out = {"raw": matching.render(res), **res.summary()}
    if ci:
        out["f1_ci95"] = matching.bootstrap_ci(res)
    return out


def build_report(gold: list[dict], resp: list[dict], familias: set[str] | None = None, ci: bool = True) -> dict:
    rep = {
        "completo": score(gold, resp, False, familias, ci),
        "sin_nucleo": score(gold, resp, True, familias, ci),
    }
    rep["principal"] = "sin_nucleo"
    rep["por_familia"] = matching.per_family(gold, resp, sin_nucleo=True)
    rep["f1_sin_familia"] = matching.leave_one_family_out(gold, resp, sin_nucleo=True)
    return rep


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("respuestas", type=Path)
    p.add_argument("--clave", type=Path, default=ROOT / "data/kit/clave_desarrollo.csv")
    p.add_argument("--out", type=Path, default=ROOT / "eval/report.json")
    p.add_argument("--familias", nargs="*", default=None, help="Evalúa solo estas familias (split por familia)")
    p.add_argument("--sin-ci", action="store_true", help="Omite el bootstrap")
    a = p.parse_args(argv)
    if not a.clave.exists():
        sys.exit(f"No existe la clave {a.clave}: descárgala del kit (ver README)")

    report = build_report(matching.read_csv(a.clave), matching.read_csv(a.respuestas),
                          set(a.familias) if a.familias else None, ci=not a.sin_ci)
    a.out.parent.mkdir(parents=True, exist_ok=True)
    a.out.write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")

    for name in ("completo", "sin_nucleo"):
        r = report[name]
        print(f"\n== {name} ==\n{r['raw']}")
        ci = r.get("f1_ci95")
        extra = f" · IC95 [{ci['lo']:.3f}, {ci['hi']:.3f}]" if ci else ""
        print(f"   → F1 {r['f1']:.3f}{extra} · cláusulas {r['pct_clausulas']:.0%}"
              f"  (objetivo F1 ≥ {OBJETIVO_F1} · ≥ {OBJETIVO_CLAUSULAS:.0%})")
    print("\n== por familia (sin núcleo) ==")
    for fam, d in report["por_familia"].items():
        print(f"  {fam:<28} F1 {d['f1']:.3f}  P {d['precision']:.2f} R {d['recall']:.2f}  "
              f"({d['aciertos']}/{d['defectos_clave']} · {d['presentados']} pres.)  · F1 sin ella {report['f1_sin_familia'][fam]:.3f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
