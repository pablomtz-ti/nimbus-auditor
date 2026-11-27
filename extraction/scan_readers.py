"""Lectores independientes de tablas para páginas escaneadas (Claude y GPT con visión, en paralelo).

Cada lector recibe SOLO la imagen de la página (no la lectura de DI) para que su voto sea
independiente. Pools en config.yaml:
    SCAN_CLAUDE: [az-opus, az-sonnet]     (Microsoft Foundry, Messages API — SDK anthropic)
    SCAN_GPT:    [az-gpt55]               (Azure OpenAI, Responses API — deployment en AZURE_OPENAI_DEPLOYMENT_GPT55)
Un lector que no está configurado o falla no detiene nada: el consenso sigue con los que haya.
Las respuestas quedan en la caché del gateway (reejecutar no vuelve a pagar).
"""
from __future__ import annotations

import logging
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from pydantic import BaseModel

from shared.cache import DiskCache

log = logging.getLogger(__name__)

PROMPT_FILE = Path(__file__).with_name("prompts") / "scan_tables.txt"
READERS = {"claude": "SCAN_CLAUDE", "gpt": "SCAN_GPT"}
DPI = 200
MAX_TOKENS = 8000  # algunos endpoints (Llama 4) no admiten más de 8192
TIMEOUT_S = 240


class ReadTable(BaseModel):
    titulo: str = ""
    cabeceras: list[str] = []
    filas: list[list[str]] = []
    continua: bool = False


class PageRead(BaseModel):
    tablas: list[ReadTable] = []
    dudas: list[str] = []


def render_pages(pdf_path: str | Path, sha: str, pages: list[int]) -> dict[int, Path]:
    import pymupdf

    out = DiskCache("scan_pages").dir / sha[:16]
    out.mkdir(parents=True, exist_ok=True)
    paths = {}
    with pymupdf.open(pdf_path) as pdf:
        for n in pages:
            p = out / f"p{n:03d}.png"
            if not p.exists():
                pdf[n - 1].get_pixmap(dpi=DPI).save(p)
            paths[n] = p
    return paths


def _read(gw, pool: str, png: Path, page: int, n_pages: int) -> tuple[PageRead, str]:
    prompt = PROMPT_FILE.read_text(encoding="utf-8").format(page=page, n_pages=n_pages)
    res = gw.chat(pool, [{"role": "user", "content": prompt}], schema=PageRead, images=[png],
                  max_tokens=MAX_TOKENS, timeout=TIMEOUT_S)
    return res.parsed, res.model


def read_scanned(pdf_path: str | Path, sha: str, pages: list[int], n_pages: int,
                 readers: dict[str, str] | None = None) -> tuple[dict[str, dict[int, PageRead]], dict[str, str], list[str]]:
    """→ ({lector: {página: PageRead}}, {lector: modelo}, avisos). Todas las llamadas en paralelo."""
    readers = readers or READERS
    warnings: list[str] = []
    skipped: list[str] = []  # lectores sin deployment: el resultado no se cachea (al configurarlo, se relee)
    try:
        from shared.llm_gateway import get_gateway

        gw = get_gateway()
    except Exception as e:  # noqa: BLE001
        return {}, {}, [f"lectores LLM no disponibles: {e!r}"]
    usable = {}
    for name, pool in readers.items():
        try:
            eps = gw._pool(pool)  # noqa: SLF001  (valida que el pool existe y tiene endpoints)
            ready = []
            for ep in eps:  # ¿algún endpoint con deployment configurado?
                try:
                    _ = ep.model
                    ready.append(ep.name)
                except Exception:  # noqa: BLE001
                    pass
            if ready:
                usable[name] = pool
            else:
                log.info("lector %s omitido: ningún endpoint de %s configurado", name, pool)
                skipped.append(f"lector {name} omitido ({pool} sin deployment configurado)")
        except Exception as e:  # noqa: BLE001
            warnings.append(f"lector {name} sin configurar ({pool}): {e}")
    if not usable:
        return {}, {}, warnings + skipped

    pngs = render_pages(pdf_path, sha, pages)
    jobs = [(name, pool, n) for name, pool in usable.items() for n in pages]
    reads: dict[str, dict[int, PageRead]] = {name: {} for name in usable}
    models: dict[str, str] = {}
    with ThreadPoolExecutor(max_workers=min(16, len(jobs))) as ex:
        futs = {ex.submit(_read, gw, pool, pngs[n], n, n_pages): (name, n) for name, pool, n in jobs}
        for fut, (name, n) in futs.items():
            try:
                page_read, model = fut.result()
                reads[name][n] = page_read
                used = set(filter(None, models.get(name, "").split("+"))) | {model}
                models[name] = "+".join(sorted(used))  # el pool reparte páginas entre endpoints
            except Exception as e:  # noqa: BLE001
                log.warning("lector %s falló en la página %d: %r", name, n, e)
                warnings.append(f"lector {name} falló en la página {n}: {type(e).__name__}")
    reads = {k: v for k, v in reads.items() if v}
    return reads, models, warnings + skipped
