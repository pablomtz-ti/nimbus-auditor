"""Extrae PDFs de data/airpdf UNO A UNO a <out>/<stem_del_pdf>/ (la salida estándar escribe <doc_code>.md y varias
versiones del mismo documento —digital y escaneadas— se pisan). Luego: vs_esperado.py <out>.

    python eval/extraction/extraer_airpdf.py out/airpdf_out [--muestra N] [--grados digital leve medio fuerte fax] [--workers 4]
"""
from __future__ import annotations

import argparse
import json
import random
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))


def main(argv=None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("out", type=Path)
    ap.add_argument("--manifest", type=Path, default=ROOT / "data/airpdf/manifest.json")
    ap.add_argument("--grados", nargs="*", default=None, help="digital leve medio fuerte fax (def. todos)")
    ap.add_argument("--muestra", type=int, default=None, help="N documentos por grado (aleatorio con semilla 3)")
    ap.add_argument("--solo", nargs="*", default=None, help="códigos de documento")
    ap.add_argument("--workers", type=int, default=4)
    a = ap.parse_args(argv)

    from extraction import extract_pdf
    from extraction.writer import write_record

    docs = json.loads(a.manifest.read_text(encoding="utf-8"))["documentos"]
    docs = [d for d in docs if (a.grados is None or (d["escaneado"] or "digital") in a.grados)
            and (a.solo is None or d["codigo"] in a.solo)]
    if a.muestra:
        rng, sel = random.Random(3), []
        for g in sorted({d["escaneado"] or "digital" for d in docs}):
            grp = [d for d in docs if (d["escaneado"] or "digital") == g]
            sel += rng.sample(grp, min(a.muestra, len(grp)))
        docs = sel

    def one(d):
        pdf = a.manifest.parent / d["pdf"]
        try:
            write_record(extract_pdf(pdf), a.out / pdf.stem)
            return d["codigo"], pdf.stem, None
        except Exception as e:  # noqa: BLE001 — un PDF roto no debe abortar el lote: se anota y se sigue
            return d["codigo"], pdf.stem, repr(e)

    with ThreadPoolExecutor(max_workers=a.workers) as ex:
        fallos = []
        for i, (code, stem, err) in enumerate(ex.map(one, docs), 1):
            print(f"[{i}/{len(docs)}] {'FALLO ' if err else ''}{code}  {stem[:60]}{'  ' + err if err else ''}", flush=True)
            if err:
                fallos.append({"codigo": code, "pdf": stem, "error": err})
    (a.out / "fallos.json").write_text(json.dumps(fallos, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"\nextraídos {len(docs) - len(fallos)}/{len(docs)} · fallos {len(fallos)}")
    return 1 if fallos else 0


if __name__ == "__main__":
    sys.exit(main())
