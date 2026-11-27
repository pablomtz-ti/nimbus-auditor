"""Cronómetro por módulo → eval/timings.jsonl (lo analiza Álvaro).

    with timed("extraction", doc="REG-VUL-2026"):
        ...
"""
from __future__ import annotations

import json
import os
import threading
import time
from contextlib import contextmanager
from datetime import UTC, datetime

from shared.config import load_config

_lock = threading.Lock()
_run_id: str | None = None


def set_run_id(run_id: str | None) -> None:
    """Etiqueta los registros de timings/usage con el run (lo fija run_audit; el benchmark filtra por él)."""
    global _run_id
    _run_id = run_id


def get_run_id() -> str | None:
    return _run_id or os.environ.get("AUDIT_RUN_ID")


@contextmanager
def timed(module: str, **meta):
    t0 = time.perf_counter()
    error = None
    try:
        yield
    except Exception as e:  # se registra y se relanza
        error = repr(e)
        raise
    finally:
        rec = {
            "ts": datetime.now(UTC).isoformat(),
            "module": module,
            "seconds": round(time.perf_counter() - t0, 3),
            "error": error,
            "run_id": get_run_id(),
            **meta,
        }
        path = load_config().path(load_config().paths.timings_file)
        path.parent.mkdir(parents=True, exist_ok=True)
        with _lock, open(path, "a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
