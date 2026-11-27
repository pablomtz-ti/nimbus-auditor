"""Extracción frente al texto ESPERADO de data/airpdf (manifest.json trae PDF + esperado + grado de escaneado).

    python eval/extraction/vs_esperado.py out/airpdf_out [--manifest data/airpdf/manifest.json] [--json out.json]

`out/airpdf_out` es la salida de eval/extraction/extraer_airpdf.py (una carpeta por PDF: el `doc_code` NO es único).
Por documento mide, contra el markdown esperado:
  · celdas   — % de celdas de tabla (<td>/<th>) del esperado que aparecen literales en lo extraído (lo que más importa: las
               reglas leen celdas)
  · ids      — recall/precisión de los identificadores puntuables (los de shared/puntuar.py: VUL-…, SEC-REQ-…, RSK-…)
  · tokens   — F1 de bolsa de palabras (robusto al orden; detecta texto perdido o inventado por el OCR)
  · numeros  — recall de números y fechas (un 2026-01-29 leído como 2025-01-29 crea o esconde un defecto)
Agrega por grado de escaneado (digital, leve, medio, fuerte, fax) y por familia.
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from shared.puntuar import claves  # noqa: E402

DASH = re.compile(r"[‐‑‒–—−]")
TAG = re.compile(r"<[^>]+>")
CELL = re.compile(r"<t[dh][^>]*>(.*?)</t[dh]>", re.S | re.I)
NUM = re.compile(r"\d{4}-\d{2}-\d{2}|\d+(?:[.,]\d+)?")
WORD = re.compile(r"\w+", re.U)


def norm(s: str) -> str:
    s = html.unescape(TAG.sub(" ", s or "")).replace("**", "").replace("|", " ")
    s = DASH.sub("-", s.replace("…", "...").replace("×", "x").replace("·", "."))
    return re.sub(r"\s+", " ", s).strip().lower()


def ids(text: str) -> set[str]:
    esp, _ = claves(DASH.sub("-", text))  # el PDF imprime guiones U+2011/U+2013: se canonizan igual que las celdas
    return esp


def bag_f1(a: list[str], b: list[str]) -> tuple[float, float, float]:
    ca, cb = Counter(a), Counter(b)
    tp = sum((ca & cb).values())
    p = tp / sum(cb.values()) if cb else 0.0
    r = tp / sum(ca.values()) if ca else 0.0
    return p, r, (2 * p * r / (p + r) if p + r else 0.0)


def compare(esperado: str, extraido: str) -> dict:
    cells = [norm(c) for c in CELL.findall(esperado)]
    cells = [c for c in cells if c]
    ext = norm(extraido)
    ext_cells = {norm(c) for c in CELL.findall(extraido)} | {norm(c) for c in re.split(r"\|", extraido)}
    cell_ok = sum(c in ext_cells or c in ext for c in cells)
    ie, ix = ids(html.unescape(esperado)), ids(html.unescape(extraido))
    nums_e, nums_x = Counter(NUM.findall(norm(esperado))), Counter(NUM.findall(ext))
    tp_n = sum((nums_e & nums_x).values())
    p, r, f = bag_f1(WORD.findall(norm(esperado)), WORD.findall(ext))
    return {
        "celdas": round(cell_ok / len(cells), 4) if cells else None, "n_celdas": len(cells),
        "ids_recall": round(len(ie & ix) / len(ie), 4) if ie else None, "ids_precision": round(len(ie & ix) / len(ix), 4) if ix else None,
        "ids_perdidos": sorted(ie - ix)[:8], "ids_extra": sorted(ix - ie)[:8],
        "tokens_f1": round(f, 4), "tokens_p": round(p, 4), "tokens_r": round(r, 4),
        "numeros": round(tp_n / sum(nums_e.values()), 4) if nums_e else None,
    }


def json_cells(path: Path) -> str:
    try:
        rec = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return ""
    out = []
    for t in rec.get("tables", []):
        out += [f"<td>{c}</td>" for c in t.get("columns", [])]
        out += [f"<td>{v}</td>" for r in t.get("rows", []) for v in r.values() if v]
    return "\n".join(out)


def load_extracted(out_dir: Path, codigo: str, pdf_name: str) -> str | None:
    """Busca el .md extraído por código de documento (o por nombre del PDF)."""
    stem = Path(pdf_name).stem
    d = out_dir / stem  # salida de extraer_airpdf.py: una carpeta por PDF (sin colisión de doc_code)
    if d.is_dir():
        for f in sorted(d.rglob("*.md")):
            # el .md es el markdown en bruto de DI (rompe guiones: «INC- 26A- 001»); lo que consume el auditor es el JSON
            # estructurado, ya limpio: se añaden sus celdas de tabla para medir lo que realmente llega a las reglas
            return f.read_text(encoding="utf-8") + "\n" + json_cells(f.with_suffix(".json"))
    return None  # la salida estándar (<doc_code>.md) NO sirve aquí: varias versiones comparten código y se pisan


def mean(xs):
    xs = [x for x in xs if x is not None]
    return round(sum(xs) / len(xs), 4) if xs else None


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("out_dir", type=Path)
    ap.add_argument("--manifest", type=Path, default=ROOT / "data/airpdf/manifest.json")
    ap.add_argument("--json", type=Path, default=None)
    a = ap.parse_args(argv)
    man = json.loads(a.manifest.read_text(encoding="utf-8"))["documentos"]
    base = a.manifest.parent
    rows = []
    for d in man:
        ext = load_extracted(a.out_dir, d["codigo"], d["pdf"])
        if ext is None:
            continue
        esp = (base / d["esperado"]).read_text(encoding="utf-8")
        rows.append({"codigo": d["codigo"], "familia": d["familia"], "grado": d["escaneado"] or "digital",
                     "paginas": d["paginas"], **compare(esp, ext)})
    if not rows:
        sys.exit(f"No encuentro .md extraídos en {a.out_dir} que casen con el manifest")

    print(f"{'documento':<22}{'grado':<9}{'pág':>4}{'celdas':>8}{'ids R':>7}{'ids P':>7}{'tok F1':>8}{'núm.':>7}  ids perdidos")
    f = lambda v: "  —  " if v is None else f"{v:>6.1%}"  # noqa: E731
    for r in sorted(rows, key=lambda r: (r["grado"], r["codigo"])):
        print(f"{r['codigo']:<22}{r['grado']:<9}{r['paginas']:>4}{f(r['celdas']):>8}{f(r['ids_recall']):>7}{f(r['ids_precision']):>7}"
              f"{f(r['tokens_f1']):>8}{f(r['numeros']):>7}  {','.join(r['ids_perdidos'][:3])}")
    agg: dict[str, dict] = {}
    for key in ("grado", "familia"):
        grp = defaultdict(list)
        for r in rows:
            grp[r[key]].append(r)
        print(f"\n== por {key} ==")
        for k, rs in sorted(grp.items()):
            m = {c: mean([r[c] for r in rs]) for c in ("celdas", "ids_recall", "ids_precision", "tokens_f1", "numeros")}
            agg[f"{key}:{k}"] = {"n": len(rs), **m}
            print(f"{k:<28} n={len(rs):<3} celdas {f(m['celdas'])} · ids R {f(m['ids_recall'])} P {f(m['ids_precision'])}"
                  f" · tokens {f(m['tokens_f1'])} · números {f(m['numeros'])}")
    if a.json:
        a.json.write_text(json.dumps({"docs": rows, "agregado": agg}, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
