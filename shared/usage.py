"""Uso de LLM por llamada → eval/usage.jsonl (tokens, latencia, caché). Lo agrega eval/metrics.py.

El gateway llama a `record()` tras cada `chat`. Las respuestas servidas desde caché se marcan
`cached=True` y NO cuentan para el coste: una ejecución en frío (AUDIT_CACHE_DIR vacío) refleja el coste real.
"""
from __future__ import annotations

import json
import threading
from datetime import UTC, datetime

from shared.config import load_config
from shared.timing import get_run_id

_lock = threading.Lock()


def record(pool: str, model: str, tokens_in: int, tokens_out: int, latency_ms: int, cached: bool) -> None:
    cfg = load_config()
    rec = {
        "ts": datetime.now(UTC).isoformat(),
        "run_id": get_run_id(),
        "pool": pool,
        "model": model,
        "tokens_in": tokens_in,
        "tokens_out": tokens_out,
        "latency_ms": latency_ms,
        "cached": cached,
    }
    try:
        path = cfg.path(cfg.paths.usage_file)
        path.parent.mkdir(parents=True, exist_ok=True)
        with _lock, open(path, "a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    except OSError:  # la métrica nunca debe tumbar una llamada
        pass
