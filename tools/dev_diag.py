"""Diagnóstico de desarrollo: TP/FP por regla y defectos no detectados (usa la clave de desarrollo).

    python tools/dev_diag.py out/dev/audit_traces.json [--doc REG-ACC-2026] [--fp] [--fn]
"""
import argparse, csv, json, sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from shared.puntuar import claves  # noqa: E402

a = argparse.ArgumentParser(); a.add_argument("traces"); a.add_argument("--doc"); a.add_argument("--fp", action="store_true")
a.add_argument("--fn", action="store_true"); a.add_argument("--clave", default=str(ROOT / "data/kit/clave_desarrollo.csv"))
a = a.parse_args()
gold = list(csv.DictReader(open(a.clave, encoding="utf-8-sig")))
tr = json.load(open(a.traces, encoding="utf-8"))
docs = {g["doc"] for g in gold}
resp = [f for f in tr["findings"] if f["status"] == "defecto" and f["documento"] in docs]
libres = {g["id"]: g for g in gold}
hits = {}
for f in resp:  # mismo emparejamiento voraz que puntuar.py (orden de escritura aproximado)
    e, g_ = claves(f["ubicacion"]); mejor = None
    for g in libres.values():
        if g["doc"] != f["documento"]: continue
        ge, gg = claves(g["ubicacion"])
        if e & ge: mejor = g; break
        if not (e and ge) and len(g_ & gg) > len(claves(mejor["ubicacion"])[1] & g_ if mejor else ()): mejor = g
    if mejor: hits[id(f)] = mejor; del libres[mejor["id"]]
by = defaultdict(Counter)
for f in resp: by[f.get("source_rule") or f["source"]]["TP" if id(f) in hits else "FP"] += 1
print(f"{'regla':45s} TP  FP")
for r, c in sorted(by.items(), key=lambda x: -sum(x[1].values())): print(f"{r:45s} {c['TP']:3d} {c['FP']:3d}")
if a.fp:
    print("\n== FP"); [print(" ", f["documento"], "|", f["ubicacion"], "|", f.get("source_rule"), "|", f["justificacion"][:110]) for f in resp if id(f) not in hits and (not a.doc or f["documento"] == a.doc)]
if a.fn:
    print("\n== FN (no detectados)"); [print(" ", g["doc"], "|", g["ubicacion"], "|", g["canal"], g["tipo"], "|", g["motivo"][:100]) for g in libres.values() if (not a.doc or g["doc"] == a.doc)]
