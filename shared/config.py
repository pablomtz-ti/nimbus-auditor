"""Carga config.yaml (sin secretos) + .env (secretos). Nunca claves en código."""
from __future__ import annotations

import os
from functools import lru_cache
from pathlib import Path
from typing import Literal

import yaml
from pydantic import BaseModel

ROOT = Path(__file__).resolve().parent.parent


class Budget(BaseModel):
    total_s: int = 1500  # objetivo 25 min (límite oficial 45): solo aviso, no degrada (calidad máxima)


class Thresholds(BaseModel):
    tau: float = 0.6
    max_llm_findings_per_doc: int = 12
    light_verify_conf: float = 0.8
    rule_confidence: float = 0.95


class Concurrency(BaseModel):
    extraction_workers: int = 12
    audit_workers: int = 1
    llm_max_concurrency: int = 16
    per_endpoint: int = 8


class EndpointCfg(BaseModel):
    provider: Literal["databricks", "azure_openai", "openai_compat", "anthropic_foundry"]
    model: str | None = None  # nombre del serving endpoint / modelo / deployment de Foundry
    deployment_env: str | None = None  # azure: variable de entorno con el deployment
    api: Literal["chat", "responses"] = "chat"  # azure_openai: Chat Completions o Responses API
    effort: Literal["low", "medium", "high", "xhigh", "max"] | None = None  # anthropic_foundry: output_config.effort
    max_concurrency: int | None = None  # llamadas simultáneas a este endpoint (por defecto concurrency.per_endpoint)
    extra_tokens: int = 0  # margen para el razonamiento interno, que cuenta dentro del límite de salida
    enabled: bool = True


class Paths(BaseModel):
    cache_dir: str = ".cache"
    timings_file: str = "eval/timings.jsonl"
    usage_file: str = "eval/usage.jsonl"  # tokens por llamada LLM (shared/usage.py)
    easa_clauses: str = "data/easa_clauses.json"
    easa_xml_dir: str = "data/normativa/easa_part_is"


class Pricing(BaseModel):
    """USD por millón de tokens de un modelo (config.yaml → pricing). Sin precio no se calcula coste."""

    input: float = 0.0
    output: float = 0.0


class Config(BaseModel):
    budget: Budget = Budget()
    thresholds: Thresholds = Thresholds()
    concurrency: Concurrency = Concurrency()
    endpoints: dict[str, EndpointCfg] = {}
    pools: dict[str, list[str]] = {}
    pool_mode: Literal["priority", "round_robin"] = "round_robin"  # priority: siempre el 1.º, el resto de respaldo
    pool_modes: dict[str, Literal["priority", "round_robin"]] = {}  # modo por pool (sobrescribe pool_mode)
    fallbacks: dict[str, list[str]] = {}  # solo si fallan todos los del pool (no entran en el reparto)
    embedding_endpoint: str = "az-embed"
    skip_audit_prefixes: list[str] = ["STD-SEC-001", "LISTA-DOC"]
    family_order: list[str] = []
    paths: Paths = Paths()
    pricing: dict[str, Pricing] = {}  # clave: nombre del modelo tal como lo devuelve el gateway

    def path(self, rel: str) -> Path:
        p = Path(rel)
        return p if p.is_absolute() else ROOT / p


def _load_dotenv() -> None:
    try:
        from dotenv import load_dotenv

        load_dotenv(ROOT / ".env")
    except ImportError:  # python-dotenv es opcional
        pass


@lru_cache(maxsize=1)
def load_config(path: str | None = None) -> Config:
    _load_dotenv()
    cfg_path = Path(path) if path else ROOT / "config.yaml"
    data = yaml.safe_load(cfg_path.read_text(encoding="utf-8")) if cfg_path.exists() else {}
    cfg = Config.model_validate(data or {})
    if cache := os.environ.get("AUDIT_CACHE_DIR"):  # ejecuciones en frío del benchmark: caché aislada
        cfg.paths.cache_dir = cache
    return cfg


def env(name: str, default: str | None = None) -> str | None:
    return os.environ.get(name, default)
