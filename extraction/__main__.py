"""CLI de extracción.

    python -m extraction --input databricks_shared/03_corpus_trabajo_NIMBUS --out out/extraction
    python -m extraction --input <carpeta> --out out/extraction --vision          # + grafos de figuras
    python -m extraction --input <carpeta> --only REG-VUL-2026 SRS-SEC-C2L        # filtra por código
"""
from __future__ import annotations

import argparse
import logging
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from extraction import extract_corpus  # noqa: E402
from shared.config import load_config  # noqa: E402


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="PDF → JSON + Markdown con metadatos (Document Intelligence)")
    p.add_argument("--input", type=Path, required=True, help="Carpeta con PDFs (recursiva)")
    p.add_argument("--out", type=Path, default=Path("out/extraction"))
    p.add_argument("--workers", type=int, default=None, help="Peticiones DI simultáneas (def. config.yaml)")
    p.add_argument("--vision", action="store_true", help="Describir figuras con GPT visión (pool VISION)")
    p.add_argument("--no-cache", action="store_true", help="Ignorar caché de DI y de extracción")
    p.add_argument("--no-hybrid", action="store_true",
                   help="Solo DI (sin texto PyMuPDF en digitales ni consenso Claude/GPT en escaneados)")
    p.add_argument("--only", nargs="*", default=None, help="Escribir solo estos doc_code (se extrae todo)")
    p.add_argument("-v", "--verbose", action="store_true")
    a = p.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):  # consola de Windows (cp1252) no imprime «→», «§»…
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    logging.basicConfig(level=logging.DEBUG if a.verbose else logging.INFO,
                        format="%(asctime)s %(levelname)s %(name)s %(message)s")
    for noisy in ("azure", "httpx", "urllib3"):
        logging.getLogger(noisy).setLevel(logging.WARNING)

    cfg = load_config()
    t0 = time.perf_counter()
    recs = extract_corpus(a.input, out_dir=None if a.only else a.out,
                          workers=a.workers or cfg.concurrency.extraction_workers, vision=a.vision,
                          use_cache=not a.no_cache, hybrid=not a.no_hybrid)
    if a.only:
        from extraction.writer import write_index, write_record

        recs = [r for r in recs if r.doc_code in set(a.only)]
        for r in recs:
            write_record(r, a.out)
        write_index(recs, a.out)

    print(f"\n{len(recs)} documentos en {time.perf_counter() - t0:.0f}s → {a.out}/docs/")
    print(f"{'doc_code':28} {'ver':5} {'pág':>3} {'esc':3} {'§':>3} {'req':>4} {'tab':>3} {'filas':>5} {'fig':>3} "
          f"{'texto':>9} {'consenso':>16}  avisos")
    for r in recs:
        content = [t for t in r.tables if t.kind == "contenido"]
        ex = r.extraction
        tl = f"{ex.text_layer.get('cambiados', 0)}/{ex.text_layer.get('reemplazados', 0)}" if ex and ex.text_layer else "-"
        cs = (f"{ex.consensus.get('mayoria', 0)}m {ex.consensus.get('menor', 0)}f {ex.consensus.get('dudoso', 0)}d "
              f"{len(ex.scan_readers)}L") if ex and ex.consensus else "-"
        print(f"{r.doc_code:28} {r.version or '-':5} {r.n_pages:>3} {'sí' if r.is_scanned else '':3} "
              f"{len(r.sections):>3} {len(r.requirements):>4} {len(content):>3} "
              f"{sum(len(t.rows) for t in content):>5} {len(r.figures):>3} {tl:>9} {cs:>16}  {len(r.warnings) or ''}")
    print("texto = celdas/párrafos corregidos con la capa PDF / reemplazados · "
          "consenso = celdas por mayoría (m), solo formato (f), dudosas (d), nº de lectores (L)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
