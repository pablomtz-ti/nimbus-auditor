"""Prueba de las propuestas de corrección (agents/propuesta.py) sobre hallazgos reales, para revisar a mano.

    .venv/bin/python tools/prueba_propuesta.py                 # muestra variada de la última ejecución
    .venv/bin/python tools/prueba_propuesta.py 99bde658ddc3 …  # hallazgos concretos

Comprueba sobre todo que: no inventa datos (huecos [A DEFINIR]), en registros y proveedores propone acciones y no
reescrituras, el cambio es mínimo y la norma citada es la correcta. Escribe out/prueba_propuestas.json.
"""
from __future__ import annotations

import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from agents.propuesta import generate, load_traces  # noqa: E402

# Uno por caso: especificación (recomendación, tabla vs requisito), núcleo (referencia rota), interfaces (TLS vs STD,
# cobertura, mensaje sin cifrar), registro, auditoría, proveedor y verificación sin evidencia.
MUESTRA = ["99bde658ddc3", "d1d2a29820d5", "da8267523ca6", "63b50fab80b2", "ce0459996471",
           "e8d30fb1ab42", "2a6d938e122d", "d2fa26a94548", "6d41f3e59729", "39f8b631dfed"]


def main() -> None:
    ids = sys.argv[1:] or MUESTRA
    traces = load_traces()

    def one(fid: str) -> dict:
        try:
            return generate(fid, traces)
        except Exception as e:  # noqa: BLE001 — la prueba sigue con el resto
            return {"finding_id": fid, "error": repr(e)}

    with ThreadPoolExecutor(5) as ex:
        out = list(ex.map(one, ids))
    for p in out:
        print("=" * 100)
        if "error" in p:
            print(p["finding_id"], "ERROR", p["error"])
            continue
        print(f"{p['finding_id']} · {p['documento']} · modo {p['modo']} · {p['modelo']}")
        print(f"  CITA      : {p['cita']}")
        print(f"  PROPUESTA : {p['propuesta']}")
        if p["donde"]:
            print(f"  DÓNDE     : {p['donde']}")
        print(f"  NORMA     : {p['referencia']} — «{p['fragmento_norma']}»")
        print(f"  POR QUÉ   : {p['explicacion']}")
        for s in p["supuestos"]:
            print(f"  SUPUESTO  : {s}")
        for a in p["avisos"]:
            print(f"  AVISO     : {a}")
    (ROOT / "out" / "prueba_propuestas.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
