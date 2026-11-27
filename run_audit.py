"""Entrypoint único (ARQUITECTURA.md §2).

    python run_audit.py --input <carpeta_pdfs> --output respuestas.csv
    python run_audit.py --mock --output out/respuestas.csv      # punta a punta sin Azure
"""
from __future__ import annotations

import argparse
import logging
import os
import sys
import time
import uuid
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import UTC, datetime
from pathlib import Path

from shared.config import load_config
from shared.schemas import AuditTrace, DocRun, ParsedDocument, Status
from shared.timing import set_run_id, timed

log = logging.getLogger("run_audit")


class DeadlineGuard:
    """Cronómetro de la ejecución. Ya NO degrada nada con el tiempo (antes: sin visión > 18 min, verificación ligera
    y pool FAST > 24 min, solo reglas > 35 min): se prioriza la calidad máxima en todos los documentos. Solo avisa si
    se supera el objetivo `budget.total_s`; las opciones solo cambian con los flags de la CLI."""

    def __init__(self, budget):
        self.t0 = time.perf_counter()
        self.b = budget
        self._warned = False

    def elapsed(self) -> float:
        return time.perf_counter() - self.t0

    def options(self, args):
        from agents import AuditOptions

        if not self._warned and self.elapsed() > self.b.total_s:
            self._warned = True
            log.warning("Tiempo %.0fs > objetivo %ds: se sigue con calidad completa (sin degradación)",
                        self.elapsed(), self.b.total_s)
        return AuditOptions(llm=not args.no_llm, vision=not args.no_vision, verify=not args.no_verify)


def parse_args(argv=None):
    p = argparse.ArgumentParser(description="Auditor normativo agéntico · NIMBUS / Part-IS")
    p.add_argument("--input", type=Path, help="Carpeta con los PDFs (recursiva)")
    p.add_argument("--output", type=Path, default=Path("respuestas.csv"))
    p.add_argument("--traces", type=Path, default=None, help="Por defecto: audit_traces.json junto al CSV")
    p.add_argument("--workers", type=int, default=None, help="Documentos en paralelo en la fase 3 (def. config)")
    p.add_argument("--only", nargs="*", default=None, help="Solo estos doc_code")
    p.add_argument("--no-llm", action="store_true")
    p.add_argument("--no-vision", action="store_true")
    p.add_argument("--no-verify", action="store_true")
    p.add_argument("--no-rag", action="store_true", help="Sin índice semántico de Part-IS (verificador solo con IR)")
    p.add_argument("--mock", action="store_true", help="Usa mock_data.json de extraction/ y rag/")
    p.add_argument("--parsed", type=Path, nargs="+", default=None,
                   help="Salta la extracción: carga JSON ya parseados de una o varias carpetas (data/extraccion/docs, "
                        "data/sinteticos/docs o salida de python -m extraction)")
    p.add_argument("-v", "--verbose", action="store_true")
    a = p.parse_args(argv)
    if not a.mock and not a.input and not a.parsed:
        p.error("--input es obligatorio (o usa --mock / --parsed)")
    if a.mock:  # --mock = punta a punta SIN servicios externos (README): ni Azure ni LLM
        a.no_llm = True
    return a


def load_parsed_dir(path: Path) -> list[ParsedDocument]:
    """JSON de ParsedDocument (fixtures) o de DocumentRecord (python -m extraction --out X → X/docs)."""
    import json

    from extraction.models import DocumentRecord
    from rag.chunker import is_document_record

    root = path / "docs" if (path / "docs").is_dir() else path
    docs: list[ParsedDocument] = []
    for f in sorted(root.rglob("*.json")):
        try:
            data = json.loads(f.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if not isinstance(data, dict) or not data.get("doc_code"):
            continue
        doc = (DocumentRecord.model_validate(data).to_parsed() if is_document_record(data)
               else ParsedDocument.model_validate(data))
        # salida portable de extraction/ (png_path «figuras/<doc>/Figura_1.png», relativo a la carpeta de
        # resultados): se resuelve aquí para que los auditores de visión encuentren la imagen
        for fig in doc.figures:
            p = Path(fig.png_path) if fig.png_path else None
            if p and not p.is_absolute() and not p.exists():
                for base in (root.parent, f.parent, root):
                    if (base / p).exists():
                        fig.png_path = str((base / p).resolve())
                        break
        docs.append(doc)
    return docs


def load_parsed_dirs(paths) -> list[ParsedDocument]:
    """Varias carpetas de `load_parsed_dir` (p. ej. corpus + sintéticos). Un doc_code repetido: gana la última."""
    by_code: dict[str, ParsedDocument] = {}
    for path in [paths] if isinstance(paths, (str, Path)) else paths:
        for doc in load_parsed_dir(Path(path)):
            if doc.doc_code in by_code:
                log.warning("--parsed: %s aparece en varias carpetas; se usa el de %s", doc.doc_code, path)
            by_code[doc.doc_code] = doc
    return list(by_code.values())


def order_docs(docs: list[ParsedDocument], cfg, only) -> list[ParsedDocument]:
    rank = {fam: i for i, fam in enumerate(cfg.family_order)}
    docs = [d for d in docs if not any(d.doc_code.startswith(p) for p in cfg.skip_audit_prefixes)]
    if only:
        docs = [d for d in docs if d.doc_code in set(only)]
    return sorted(docs, key=lambda d: (rank.get(d.family, len(rank)), d.doc_code))


def main(argv=None) -> int:
    args = parse_args(argv)
    logging.basicConfig(level=logging.DEBUG if args.verbose else logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    cfg = load_config()
    run_id = os.environ.get("AUDIT_RUN_ID") or uuid.uuid4().hex[:8]  # el benchmark lo fija para cruzar métricas
    set_run_id(run_id)
    guard = DeadlineGuard(cfg.budget)

    from agents import audit_document, build_context
    from verify import ResultWriter, validate

    # ---- FASE 1 · extracción
    with timed("phase1_extraction"):
        if args.mock:
            from extraction import load_mock_documents
            docs = load_mock_documents()
        elif args.parsed:
            docs = load_parsed_dirs(args.parsed)
        else:
            from extraction import parse_corpus
            docs = parse_corpus(args.input, workers=cfg.concurrency.extraction_workers)
    log.info("Fase 1: %d documentos extraídos (%.0fs)", len(docs), guard.elapsed())

    # ---- FASE 2 · contexto del corpus
    with timed("phase2_context"):
        if args.mock:
            from rag import load_mock
            rules, norm = load_mock()
        else:
            from rag import load_corpus_rules, load_norm_map
            rules, norm = load_corpus_rules(docs), load_norm_map()
        ctx = build_context(docs, rules, norm)
        if not args.mock and not args.no_rag and not args.no_llm:
            try:  # índice semántico de Part-IS (embeddings en caché); si falla, se audita sin él
                from rag import ensure_norm_index

                info = ensure_norm_index()
                ctx.rag = info.get("status") in ("built", "reused")
                log.info("Fase 2: índice RAG de Part-IS %s", info)
            except Exception as e:  # noqa: BLE001
                log.warning("Fase 2: índice RAG no disponible (%r); el verificador va sin AMC/GM", e)
    for w in ctx.warnings:
        log.warning("Contexto: %s", w)

    trace = AuditTrace(
        run_id=run_id,
        started_at=datetime.now(UTC).isoformat(),
        input_dir=str(args.input or (" ".join(map(str, args.parsed)) if args.parsed else "mock")),
        corpus_rules=rules,
    )
    writer = ResultWriter(args.output, trace, args.traces or args.output.with_name("audit_traces.json"))

    # ---- FASE 3 · auditoría por documento (secuencial por defecto)
    def run_one(doc: ParsedDocument) -> tuple[DocRun, list]:
        t0 = time.perf_counter()
        try:
            found = validate(audit_document(doc, ctx, guard.options(args)), ctx)
            err = None
        except Exception as e:
            log.exception("Auditoría fallida %s", doc.doc_code)
            found, err = [], repr(e)
        run = DocRun(
            doc_code=doc.doc_code, family=doc.family, seconds=round(time.perf_counter() - t0, 2),
            n_defecto=sum(f.status == Status.DEFECTO for f in found),
            n_revisar=sum(f.status == Status.REVISAR for f in found), error=err,
        )
        return run, found

    queue = order_docs(docs, cfg, args.only)
    workers = args.workers or cfg.concurrency.audit_workers
    with timed("phase3_audit", workers=workers, n_docs=len(queue)):
        if workers <= 1:
            results = (run_one(d) for d in queue)
        else:
            pool = ThreadPoolExecutor(max_workers=workers)
            results = (f.result() for f in as_completed([pool.submit(run_one, d) for d in queue]))
        for i, (run, found) in enumerate(results, 1):
            trace.docs.append(run)
            try:
                writer.add(found)  # escritura progresiva: el CSV en disco siempre es válido
            except Exception:  # noqa: BLE001 — un fallo al registrar un documento no tumba los demás
                log.exception("No se pudo registrar %s; se sigue con el resto", run.doc_code)
            log.info("[%d/%d] %s · %d defectos · %d revisar · %.1fs · total %.0fs",
                     i, len(queue), run.doc_code, run.n_defecto, run.n_revisar, run.seconds, guard.elapsed())

    # ---- FASE 4 · salida final
    trace.total_seconds = round(guard.elapsed(), 1)
    writer.flush()
    log.info("Fin: %d defectos → %s (%.0fs)", len(writer.defects()), args.output, trace.total_seconds)
    return 0


if __name__ == "__main__":
    sys.exit(main())
