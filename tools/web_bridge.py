"""Puente entre el backend web (frontend/lib/server/python.ts) y los agentes Python que la web usa bajo demanda.

El servidor de Next lo ejecuta como proceso hijo (sin shell), con la traza completa de la ejecución en un fichero
temporal, y lee la respuesta por stdout. No abre puertos ni guarda estado.

    python tools/web_bridge.py propuesta --traces T.json --finding FID [--regenerar]
        → stdout: JSON de agents.propuesta.generate (código 3 si el hallazgo no está en la ejecución)
    python tools/web_bridge.py informe --traces T.json --reviews R.json --out O.pdf [--doc DOC] [--finding FID] [--who U]
        → escribe O.pdf; stdout: {"pdf": true, "filename": "..."} o {"pdf": false} si no hay nada que incluir
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def _load(p: str) -> dict:
    return json.loads(Path(p).read_text(encoding="utf-8"))


def _out(obj: dict) -> None:
    sys.stdout.write(json.dumps(obj, ensure_ascii=False))
    sys.stdout.flush()


def cmd_propuesta(a: argparse.Namespace) -> int:
    from agents.propuesta import generate

    try:
        p = generate(a.finding, _load(a.traces), use_cache=not a.regenerar)
    except KeyError:
        return 3
    _out(p)
    return 0


def cmd_informe(a: argparse.Namespace) -> int:
    from agents.informe_correcciones import build_pdf, load_propuestas, pdf_filename

    traces = _load(a.traces)
    reviews = _load(a.reviews) if a.reviews else {}
    pdf = build_pdf(traces, load_propuestas(traces["run_id"]), reviews, a.doc or None, a.who or "", a.finding or None)
    if pdf is None:
        _out({"pdf": False})
        return 0
    Path(a.out).write_bytes(pdf)
    _out({"pdf": True, "filename": pdf_filename(traces, a.doc or None, a.finding or None)})
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("propuesta")
    p.add_argument("--traces", required=True)
    p.add_argument("--finding", required=True)
    p.add_argument("--regenerar", action="store_true")
    i = sub.add_parser("informe")
    i.add_argument("--traces", required=True)
    i.add_argument("--reviews", default="")
    i.add_argument("--out", required=True)
    i.add_argument("--doc", default="")
    i.add_argument("--finding", default="")
    i.add_argument("--who", default="")
    a = ap.parse_args()
    return cmd_propuesta(a) if a.cmd == "propuesta" else cmd_informe(a)


if __name__ == "__main__":
    sys.exit(main())
