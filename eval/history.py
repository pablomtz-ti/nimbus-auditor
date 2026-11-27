"""Histórico de ejecuciones del benchmark, comparación entre ellas y gate de regresión.

    python eval/history.py list                         # últimas ejecuciones (F1, tiempo, coste)
    python eval/history.py compare [A] [B]              # delta B-A (por defecto: penúltima vs última)
    python eval/history.py compare main HEAD            # A/B pueden ser run_id, nombre de fichero, «last», «baseline»
    python eval/history.py gate [RUN]                   # compara con eval/baseline.json; exit 1 si hay regresión
    python eval/history.py baseline [RUN]               # fija la ejecución como línea base (se versiona en git)

Cada ejecución es eval/runs/<fecha>_<commit>_<run_id>.json (no versionado). La base eval/baseline.json sí.
Una mejora solo cuenta si supera el ruido: el comparador marca «≈ ruido» cuando |ΔF1| cae dentro del IC95 /
desviación entre repeticiones.
"""
from __future__ import annotations

import argparse
import json
import statistics
import subprocess
import sys
from datetime import UTC, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RUNS = ROOT / "eval/runs"
BASELINE = ROOT / "eval/baseline.json"

# tolerancias por defecto del gate (se guardan en baseline.json y se pueden editar a mano)
DEFAULT_TOL = {"f1": 0.02, "pct_clausulas": 0.03, "seconds_rel": 0.25, "cost_rel": 0.30}


def git_info() -> dict:
    def run(*a):
        try:
            return subprocess.run(["git", *a], check=False, cwd=ROOT, capture_output=True, text=True, timeout=10).stdout.strip()
        except (OSError, subprocess.SubprocessError):
            return ""
    return {"commit": run("rev-parse", "--short", "HEAD") or "nogit", "branch": run("rev-parse", "--abbrev-ref", "HEAD"),
            "dirty": bool(run("status", "--porcelain", "--untracked-files=no"))}


def aggregate(values: list[float]) -> dict:
    return {"mean": round(statistics.fmean(values), 4), "std": round(statistics.pstdev(values), 4) if len(values) > 1 else 0.0,
            "min": round(min(values), 4), "max": round(max(values), 4), "n": len(values)}


def save_run(record: dict) -> Path:
    RUNS.mkdir(parents=True, exist_ok=True)
    g = record.get("git", {})
    name = f"{datetime.now(UTC):%Y%m%d-%H%M%S}_{g.get('commit', 'x')}_{record['run_id']}.json"
    path = RUNS / name
    path.write_text(json.dumps(record, ensure_ascii=False, indent=1), encoding="utf-8")
    return path


def load_runs() -> list[tuple[Path, dict]]:
    out = []
    for f in sorted(RUNS.glob("*.json")) if RUNS.exists() else []:
        try:
            out.append((f, json.loads(f.read_text(encoding="utf-8"))))
        except (OSError, ValueError):
            continue
    return out


def resolve(ref: str | None, runs=None, default_idx: int = -1) -> dict:
    if ref == "baseline":
        return json.loads(BASELINE.read_text(encoding="utf-8"))
    p = Path(ref) if ref else None
    if p and p.is_file():
        return json.loads(p.read_text(encoding="utf-8"))
    runs = runs if runs is not None else load_runs()
    if not runs:
        sys.exit("No hay ejecuciones en eval/runs/. Ejecuta primero: python eval/bench.py ...")
    if ref in (None, "last"):
        return runs[default_idx][1]
    for f, rec in reversed(runs):
        if ref in (rec.get("run_id"), f.stem, f.name) or ref in f.name or ref == rec.get("git", {}).get("commit"):
            return rec
    sys.exit(f"No encuentro la ejecución {ref!r} (usa list)")


# --------------------------------------------------------------------------- vistas
def headline(rec: dict) -> dict:
    """Métricas clave de una ejecución (media sobre repeticiones)."""
    s = rec["score"]
    return {"f1": s["f1"]["mean"], "f1_std": s["f1"]["std"], "f1_ci": rec.get("f1_ci95"),
            "precision": s["precision"]["mean"], "recall": s["recall"]["mean"],
            "pct_clausulas": s["pct_clausulas"]["mean"], "seconds": s["seconds"]["mean"],
            "cost_usd": rec.get("usage", {}).get("cost_usd"), "tokens": (rec.get("usage") or {}).get("tokens_in", 0) + (rec.get("usage") or {}).get("tokens_out", 0)}


def _fmt(v, f="{:.3f}"):
    return "—" if v is None else f.format(v)


def render_list(runs, n=15) -> str:
    L = [f"{'fichero':<44}{'modo':<7}{'frío':<5}{'F1':>7}{'±':>7}{'cláus.':>8}{'seg':>8}{'USD':>8}  etiqueta"]
    for f, r in runs[-n:]:
        h = headline(r)
        L.append(f"{f.stem[:43]:<44}{r.get('mode', '?'):<7}{'sí' if r.get('cold') else 'no':<5}{h['f1']:>7.3f}{h['f1_std']:>7.3f}"
                 f"{h['pct_clausulas']:>8.0%}{h['seconds']:>8.0f}{_fmt(h['cost_usd'], '{:.2f}'):>8}  {r.get('label', '')}")
    return "\n".join(L)


def compare(a: dict, b: dict) -> dict:
    ha, hb = headline(a), headline(b)
    d = {k: (None if ha[k] is None or hb[k] is None else round(hb[k] - ha[k], 4))
         for k in ("f1", "precision", "recall", "pct_clausulas", "seconds", "cost_usd", "tokens")}
    # ruido: ancho del IC95 bootstrap o 2·std entre repeticiones (lo que sea mayor)
    ci_w = [(h["f1_ci"]["hi"] - h["f1_ci"]["lo"]) / 2 for h in (ha, hb) if h["f1_ci"]]
    noise = max(2 * ha["f1_std"], 2 * hb["f1_std"], *ci_w)
    veredicto = ("≈ ruido (dentro del margen)" if abs(d["f1"]) <= noise else "mejora real" if d["f1"] > 0 else "REGRESIÓN real")
    # por familia
    fam = {}
    fa, fb = a.get("por_familia", {}), b.get("por_familia", {})
    for k in sorted(set(fa) | set(fb)):
        fam[k] = round(fb.get(k, {}).get("f1", 0) - fa.get(k, {}).get("f1", 0), 4)
    return {"a": a["run_id"], "b": b["run_id"], "delta": d, "ruido_f1": round(noise, 4), "veredicto_f1": veredicto, "delta_f1_familia": fam,
            "config_cambiada": {k: (a.get("config", {}).get(k), b.get("config", {}).get(k))
                                for k in set(a.get("config", {})) | set(b.get("config", {}))
                                if a.get("config", {}).get(k) != b.get("config", {}).get(k)},
            "commits": (a.get("git", {}).get("commit"), b.get("git", {}).get("commit"))}


def render_compare(c: dict) -> str:
    d = c["delta"]
    L = [f"== {c['a']} ({c['commits'][0]}) → {c['b']} ({c['commits'][1]}) ==",
         f"ΔF1 {d['f1']:+.3f}  (ruido ±{c['ruido_f1']:.3f})  → {c['veredicto_f1']}",
         f"ΔP {d['precision']:+.3f} · ΔR {d['recall']:+.3f} · Δcláusulas {d['pct_clausulas']:+.1%}",
         f"Δtiempo {d['seconds']:+.0f}s · Δcoste {_fmt(d['cost_usd'], '{:+.2f}')} USD · Δtokens {d['tokens']:+d}"]
    if c["config_cambiada"]:
        L.append("config distinta: " + "; ".join(f"{k}: {x} → {y}" for k, (x, y) in sorted(c["config_cambiada"].items())))
    if c["delta_f1_familia"]:
        L.append("ΔF1 por familia: " + " · ".join(f"{k.split('_', 1)[0]} {v:+.2f}" for k, v in c["delta_f1_familia"].items()))
    return "\n".join(L)


# --------------------------------------------------------------------------- gate
def make_baseline(rec: dict, tol: dict | None = None) -> dict:
    h = headline(rec)
    return {"run_id": rec["run_id"], "git": rec.get("git"), "mode": rec.get("mode"), "label": rec.get("label", ""),
            "score": rec["score"], "f1_ci95": rec.get("f1_ci95"), "por_familia": rec.get("por_familia", {}),
            "usage": {"cost_usd": h["cost_usd"], "tokens_in": (rec.get("usage") or {}).get("tokens_in", 0),
                      "tokens_out": (rec.get("usage") or {}).get("tokens_out", 0)},
            "config": rec.get("config", {}), "tolerancias": tol or DEFAULT_TOL}


def gate(rec: dict, base: dict) -> tuple[bool, list[str]]:
    """Falla si el F1 o las cláusulas bajan más que la tolerancia, o si tiempo/coste suben demasiado."""
    tol = {**DEFAULT_TOL, **base.get("tolerancias", {})}
    h, hb = headline(rec), headline(base)
    fails, notes = [], []
    if rec.get("mode") != base.get("mode"):
        notes.append(f"aviso: modo distinto ({rec.get('mode')} vs base {base.get('mode')}); la comparación puede no ser válida")
    if h["f1"] < hb["f1"] - tol["f1"]:
        fails.append(f"F1 {h['f1']:.3f} < base {hb['f1']:.3f} − {tol['f1']}")
    if h["pct_clausulas"] < hb["pct_clausulas"] - tol["pct_clausulas"]:
        fails.append(f"cláusulas {h['pct_clausulas']:.0%} < base {hb['pct_clausulas']:.0%} − {tol['pct_clausulas']:.0%}")
    if hb["seconds"] and h["seconds"] > hb["seconds"] * (1 + tol["seconds_rel"]) and rec.get("mode") != "mock":
        fails.append(f"tiempo {h['seconds']:.0f}s > base {hb['seconds']:.0f}s +{tol['seconds_rel']:.0%}")
    if hb["cost_usd"] and h["cost_usd"] and h["cost_usd"] > hb["cost_usd"] * (1 + tol["cost_rel"]):
        fails.append(f"coste {h['cost_usd']:.2f} USD > base {hb['cost_usd']:.2f} +{tol['cost_rel']:.0%}")
    return not fails, fails + notes


def main(argv=None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("list").add_argument("-n", type=int, default=15)
    c = sub.add_parser("compare"); c.add_argument("a", nargs="?"); c.add_argument("b", nargs="?")
    g = sub.add_parser("gate"); g.add_argument("run", nargs="?")
    b = sub.add_parser("baseline"); b.add_argument("run", nargs="?")
    a = ap.parse_args(argv)

    if a.cmd == "list":
        print(render_list(load_runs(), a.n))
    elif a.cmd == "compare":
        runs = load_runs()
        if a.a is None and a.b is None:
            if len(runs) < 2:
                sys.exit("Hace falta al menos 2 ejecuciones")
            ra, rb = runs[-2][1], runs[-1][1]
        else:
            ra, rb = resolve(a.a, runs), resolve(a.b or "last", runs)
        print(render_compare(compare(ra, rb)))
    elif a.cmd == "gate":
        if not BASELINE.exists():
            sys.exit("No hay eval/baseline.json: fija una con `history.py baseline`")
        ok, msgs = gate(resolve(a.run), json.loads(BASELINE.read_text(encoding="utf-8")))
        print(("GATE OK" if ok else "GATE FALLA") + ("\n  " + "\n  ".join(msgs) if msgs else ""))
        return 0 if ok else 1
    elif a.cmd == "baseline":
        rec = resolve(a.run)
        BASELINE.write_text(json.dumps(make_baseline(rec), ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"Línea base = {rec['run_id']} (F1 {headline(rec)['f1']:.3f}) → {BASELINE}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
