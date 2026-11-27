"""respuestas.csv (progresivo + reescritura final atómica) y audit_traces.json."""
from __future__ import annotations

import csv
import logging
import os
import tempfile
import threading
import time
from pathlib import Path

from shared.schemas import CSV_COLUMNS, AuditTrace, Finding, Status

from .validator import sort_for_writing

log = logging.getLogger(__name__)
REPLACE_RETRIES = 20  # ~6 s en total: en Windows, OneDrive/antivirus bloquean el fichero unos instantes


def _atomic_write(path: Path, write_fn) -> None:
    """tmp + os.replace. Si el destino está bloqueado (PermissionError en Windows), reintenta y, como último
    recurso, escribe directamente: perder la atomicidad es mejor que tumbar la ejecución."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=path.parent, suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as f:
            write_fn(f)
        for attempt in range(REPLACE_RETRIES):
            try:
                os.replace(tmp, path)
                return
            except PermissionError:
                time.sleep(min(0.05 * 2**attempt, 0.5))
        log.warning("%s bloqueado tras %d intentos: se escribe sin reemplazo atómico", path, REPLACE_RETRIES)
        with open(path, "w", encoding="utf-8", newline="") as f:
            write_fn(f)
    finally:
        if os.path.exists(tmp):
            try:
                os.remove(tmp)
            except OSError:
                pass


class ResultWriter:
    """Un único escritor (thread-safe). Tras cada documento el CSV en disco es válido."""

    def __init__(self, csv_path: str | Path, trace: AuditTrace, trace_path: str | Path):
        self.csv_path = Path(csv_path)
        self.trace_path = Path(trace_path)
        self.trace = trace
        self._lock = threading.Lock()
        self.flush()

    def add(self, findings: list[Finding]) -> None:
        with self._lock:
            self.trace.findings.extend(findings)
            try:
                self.flush()
            except OSError as e:  # escritura intermedia: los hallazgos siguen en memoria; el flush final reintenta
                log.warning("No se pudo escribir el progreso (%r); se reintentará en la escritura final", e)

    def defects(self) -> list[Finding]:
        return sort_for_writing([f for f in self.trace.findings if f.status == Status.DEFECTO])

    def flush(self) -> None:
        rows = [f.csv_row() for f in self.defects()]

        def write_csv(fh):
            w = csv.DictWriter(fh, fieldnames=CSV_COLUMNS, quoting=csv.QUOTE_MINIMAL)
            w.writeheader()
            w.writerows(rows)

        _atomic_write(self.csv_path, write_csv)
        _atomic_write(self.trace_path, lambda fh: fh.write(self.trace.model_dump_json(indent=1)))
