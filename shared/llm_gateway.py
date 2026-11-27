"""Gateway LLM único para todos los módulos (ARQUITECTURA.md §7.6).

    from shared.llm_gateway import get_gateway
    res = get_gateway().chat("FAST", [{"role": "user", "content": "..."}], schema=MiModelo)
    res.parsed  # instancia de MiModelo validada

- Pools (FAST / REASONING / VERIFY / VISION) definidos en config.yaml.
- Round-robin (o `pool_mode: priority`) por pool + failover en 429 / 5xx / timeout al siguiente endpoint;
  401 / 403 / 404 o falta de configuración marcan el endpoint como no disponible y se salta.
- `fallbacks` (config.yaml): endpoints de respaldo que solo se prueban si falla todo el pool.
- Caché de respuestas por sha256(modelo + mensajes): reejecuciones casi gratis.
- Claves y hosts SOLO desde .env.
"""
from __future__ import annotations

import base64
import itertools
import json
import logging
import random
import re
import threading
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

from pydantic import BaseModel, ValidationError

from shared.cache import DiskCache, sha256_text
from shared import usage
from shared.config import Config, EndpointCfg, env, load_config

log = logging.getLogger(__name__)


class LLMError(RuntimeError):
    pass


class EndpointUnavailable(LLMError):
    """Endpoint sin credenciales / deployment: el pool pasa al siguiente en vez de fallar."""


class Truncated(LLMError):
    """Respuesta cortada por el límite de tokens (los modelos con razonamiento lo gastan pensando):
    no es un fallo del endpoint para siempre, así que el pool prueba el siguiente en vez de abortar."""


@dataclass
class LLMResult:
    text: str
    model: str
    latency_ms: int
    parsed: Any = None
    tokens_in: int = 0
    tokens_out: int = 0
    cached: bool = False


@dataclass
class _Endpoint:
    name: str
    cfg: EndpointCfg
    sem: threading.Semaphore
    _client: Any = field(default=None, repr=False)
    no_temperature: bool = False  # el modelo no admite `temperature` (Claude 5.x)

    @property
    def model(self) -> str:
        if self.cfg.provider == "azure_openai" and self.cfg.deployment_env:
            dep = env(self.cfg.deployment_env, None)
            if not dep:
                raise EndpointUnavailable(f"{self.name}: falta la variable {self.cfg.deployment_env}")
            return dep
        return self.cfg.model or self.name

    def client(self):
        if self._client is not None:
            return self._client
        p = self.cfg.provider
        if p == "anthropic_foundry":
            from anthropic import AnthropicFoundry  # SDK oficial de Anthropic (Microsoft Foundry)

            key = env("AZURE_LLM_KEY") or env("ANTHROPIC_FOUNDRY_API_KEY")
            resource = env("AZURE_ANTHROPIC_RESOURCE") or env("ANTHROPIC_FOUNDRY_RESOURCE")
            if not key or not resource:
                raise EndpointUnavailable("Faltan AZURE_LLM_KEY / AZURE_ANTHROPIC_RESOURCE en .env")
            self._client = AnthropicFoundry(api_key=key, resource=resource)
            return self._client

        from openai import AzureOpenAI, OpenAI  # import perezoso: --mock no necesita openai

        if p == "databricks":
            host, token = env("DATABRICKS_HOST"), env("DATABRICKS_TOKEN")
            if not host or not token:
                raise EndpointUnavailable("Faltan DATABRICKS_HOST / DATABRICKS_TOKEN en .env")
            self._client = OpenAI(api_key=token, base_url=f"{host.rstrip('/')}/serving-endpoints")
        elif p == "azure_openai":
            self._client = AzureOpenAI(
                api_key=env("AZURE_OPENAI_API_KEY") or env("AZURE_LLM_KEY"),
                azure_endpoint=_host(env("AZURE_OPENAI_ENDPOINT")),  # puede traer ruta (/openai/responses?...)
                api_version=env("AZURE_OPENAI_API_VERSION", "2024-10-21"),
            )
        elif p == "openai_compat":
            keys = [k for k in (env("LLM_API_KEYS") or "").split(",") if k.strip()]
            if not keys:
                raise EndpointUnavailable("openai_compat sin LLM_API_KEYS")
            self._client = OpenAI(api_key=random.choice(keys).strip(), base_url=env("LLM_BASE_URL"))
        else:
            raise LLMError(f"Proveedor desconocido: {p}")
        return self._client


def _content_text(content) -> str:
    """`message.content` puede ser str o, con modelos de razonamiento, una lista de bloques
    ([{"type": "reasoning", ...}, {"type": "text", "text": "..."}]): se devuelve solo el texto."""
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    parts = []
    for b in content:
        b = b if isinstance(b, dict) else getattr(b, "__dict__", {})
        if b.get("type") == "text" and b.get("text"):
            parts.append(b["text"])
    return "".join(parts)


_DATA_URL = re.compile(r"^data:(image/[\w.+-]+);base64,(.*)$", re.DOTALL)


def _parts(content) -> list[dict]:
    return [{"type": "text", "text": content}] if isinstance(content, str) else list(content)


def _to_anthropic(messages: list[dict]) -> tuple[str, list[dict]]:
    """Chat (OpenAI) → Messages API: `system` aparte; imágenes data-URL → bloques image base64."""
    system, out = [], []
    for m in messages:
        if m["role"] == "system":
            system += [p["text"] for p in _parts(m["content"]) if p.get("type") == "text"]
            continue
        blocks = []
        for p in _parts(m["content"]):
            if p.get("type") == "text":
                blocks.append({"type": "text", "text": p["text"]})
            elif p.get("type") == "image_url":
                url = p["image_url"]["url"] if isinstance(p["image_url"], dict) else p["image_url"]
                if mm := _DATA_URL.match(url):
                    blocks.append({"type": "image", "source": {"type": "base64", "media_type": mm.group(1),
                                                               "data": mm.group(2)}})
                else:
                    blocks.append({"type": "image", "source": {"type": "url", "url": url}})
        # imágenes antes del texto (recomendación de Anthropic para visión)
        blocks.sort(key=lambda b: 0 if b["type"] == "image" else 1)
        out.append({"role": m["role"], "content": blocks})
    return "\n\n".join(system), out


def _to_responses(messages: list[dict]) -> tuple[str, list[dict]]:
    """Chat (OpenAI) → Responses API: input_text / input_image / output_text."""
    instructions, items = [], []
    for m in messages:
        if m["role"] == "system":
            instructions += [p["text"] for p in _parts(m["content"]) if p.get("type") == "text"]
            continue
        content = []
        for p in _parts(m["content"]):
            if p.get("type") == "text":
                content.append({"type": "output_text" if m["role"] == "assistant" else "input_text", "text": p["text"]})
            elif p.get("type") == "image_url":
                url = p["image_url"]["url"] if isinstance(p["image_url"], dict) else p["image_url"]
                content.append({"type": "input_image", "image_url": url})
        items.append({"role": m["role"], "content": content})
    return "\n\n".join(instructions), items


_JSON_RE = re.compile(r"```(?:json)?\s*(.*?)```", re.DOTALL)


def _extract_json(text: str) -> str:
    m = _JSON_RE.search(text)
    if m:
        return m.group(1).strip()
    starts = [i for i in (text.find("{"), text.find("[")) if i >= 0]
    return text[min(starts):].strip() if starts else text.strip()


def _host(url: str | None) -> str | None:
    u = urlparse(url or "")
    return f"{u.scheme}://{u.netloc}" if u.netloc else url


def _status(exc: Exception) -> int | None:
    s = getattr(exc, "status_code", None)
    if s is None:  # httpx.HTTPStatusError
        s = getattr(getattr(exc, "response", None), "status_code", None)
    return s


def _is_unavailable(exc: Exception) -> bool:
    """Clave mala / sin permiso / deployment inexistente: este endpoint no sirve, probar el siguiente."""
    return _status(exc) in (401, 403, 404)


def _is_retryable(exc: Exception) -> bool:
    status = _status(exc)
    if status is not None:
        return status == 429 or status >= 500
    name = type(exc).__name__
    return any(s in name for s in ("Timeout", "Connection", "RateLimit"))


class LLMGateway:
    def __init__(self, cfg: Config | None = None):
        self.cfg = cfg or load_config()
        conc = self.cfg.concurrency
        self._global = threading.Semaphore(conc.llm_max_concurrency)
        self._endpoints = {
            name: _Endpoint(name, ec, threading.Semaphore(ec.max_concurrency or conc.per_endpoint))
            for name, ec in self.cfg.endpoints.items()
            if ec.enabled
        }
        self._rr = {pool: itertools.count() for pool in self.cfg.pools}
        self._unavailable: set[str] = set()  # endpoints mal configurados o deployment inexistente (404)
        self._lock = threading.Lock()
        self._cache = DiskCache("llm")

    # ------------------------------------------------------------------ API
    def chat(self, pool: str, messages: list[dict], **kw) -> LLMResult:
        res = self._chat(pool, messages, **kw)
        usage.record(pool, res.model, res.tokens_in, res.tokens_out, res.latency_ms, res.cached)
        return res

    def _chat(
        self,
        pool: str,
        messages: list[dict],
        *,
        schema: type[BaseModel] | None = None,
        images: list[str | Path] = (),
        temperature: float = 0.0,
        max_tokens: int = 2000,
        timeout: int = 60,
        use_cache: bool = True,
    ) -> LLMResult:
        eps = [e for e in self._pool(pool) if e.name not in self._unavailable]
        backup = [e for e in self._fallbacks(pool) if e not in eps and e.name not in self._unavailable]
        if not eps and not backup:
            raise LLMError(f"Pool {pool}: ningún endpoint disponible ({sorted(self._unavailable)})")
        messages = self._attach_images(messages, images) if images else messages
        last_exc: Exception | None = None
        if self.cfg.pool_modes.get(pool, self.cfg.pool_mode) == "priority":  # siempre el 1.º; el resto si falla
            order = eps
        else:
            with self._lock:
                start = next(self._rr[pool]) % len(eps) if eps else 0
            order = eps[start:] + eps[:start]
        order = order + backup  # respaldo: solo si falla todo el pool, fuera del reparto
        for attempt, ep in enumerate(order):
            key = sha256_text(json.dumps([ep.name, messages, temperature, max_tokens], ensure_ascii=False))
            if use_cache and (hit := self._cache.get(key)):
                res = LLMResult(**hit, cached=True)
                return self._parse(res, schema, pool, messages, ep, timeout, max_tokens)
            try:
                res = self._call(ep, messages, temperature, max_tokens, timeout)
                self._cache.put(key, {k: v for k, v in res.__dict__.items() if k not in ("parsed", "cached")})
                return self._parse(res, schema, pool, messages, ep, timeout, max_tokens)
            except EndpointUnavailable as e:
                self._mark_unavailable(ep, e)
                last_exc = e
            except Truncated as e:
                log.warning("%s; se prueba el siguiente endpoint del pool %s", e, pool)
                last_exc = e
            except LLMError:
                raise
            except Exception as e:
                last_exc = e
                if _is_unavailable(e):  # 404 deployment inexistente · 401/403 clave o permiso: se salta
                    self._mark_unavailable(ep, e)
                    continue
                if not _is_retryable(e):
                    raise LLMError(f"{ep.name}: {e!r}") from e
                time.sleep(min(8, 0.5 * 2**attempt) + random.random() * 0.3)
        raise LLMError(f"Pool {pool}: todos los endpoints fallaron ({last_exc!r})")

    def _mark_unavailable(self, ep: _Endpoint, exc: Exception) -> None:
        with self._lock:
            if ep.name not in self._unavailable:
                self._unavailable.add(ep.name)
                log.warning("Endpoint %s no disponible, se usa el siguiente del pool: %s", ep.name, str(exc)[:160])

    def embed(self, texts: list[str], endpoint: str | None = None) -> list[list[float]]:
        ep = self._endpoints[endpoint or self.cfg.embedding_endpoint]
        with self._global, ep.sem:
            out = ep.client().embeddings.create(model=ep.model, input=texts)
        return [d.embedding for d in out.data]

    # ------------------------------------------------------------- internos
    def _pool(self, pool: str) -> list[_Endpoint]:
        names = self.cfg.pools.get(pool)
        if not names:
            raise LLMError(f"Pool desconocido o vacío: {pool}")
        return [self._endpoints[n] for n in names if n in self._endpoints]  # puede quedar vacío: respaldo

    def _fallbacks(self, pool: str) -> list[_Endpoint]:
        return [self._endpoints[n] for n in self.cfg.fallbacks.get(pool, []) if n in self._endpoints]

    def _call(self, ep: _Endpoint, messages, temperature, max_tokens, timeout) -> LLMResult:
        if ep.cfg.provider == "anthropic_foundry":
            return self._call_anthropic(ep, messages, max_tokens, timeout)
        if ep.cfg.provider == "azure_openai" and ep.cfg.api == "responses":
            return self._call_responses(ep, messages, max_tokens, timeout)
        t0 = time.perf_counter()
        kw = dict(model=ep.model, messages=messages, max_tokens=max_tokens, timeout=timeout)
        if not ep.no_temperature:
            kw["temperature"] = temperature
        with self._global, ep.sem:
            try:
                r = ep.client().chat.completions.create(**kw)
            except Exception as e:
                # Claude 5.x en Databricks rechaza `temperature`: se recuerda y se reintenta sin él
                if "temperature" in str(e) and getattr(e, "status_code", None) == 400 and "temperature" in kw:
                    ep.no_temperature = True
                    kw.pop("temperature")
                    r = ep.client().chat.completions.create(**kw)
                else:
                    raise
        usage = getattr(r, "usage", None)
        return LLMResult(
            text=_content_text(r.choices[0].message.content),
            model=ep.name,
            latency_ms=int((time.perf_counter() - t0) * 1000),
            tokens_in=getattr(usage, "prompt_tokens", 0) or 0,
            tokens_out=getattr(usage, "completion_tokens", 0) or 0,
        )

    # --- Claude en Microsoft Foundry (Messages API nativa del SDK de Anthropic) -------------------
    def _call_anthropic(self, ep: _Endpoint, messages, max_tokens, timeout) -> LLMResult:
        """Mensajes en formato chat (OpenAI) → Messages API. Sin `temperature` (Claude 5.x la rechaza);
        el pensamiento adaptativo va siempre activo en Opus 5.5 y se regula con `effort`."""
        system, msgs = _to_anthropic(messages)
        budget = max_tokens + (ep.cfg.extra_tokens or 0)  # el pensamiento adaptativo cuenta dentro de max_tokens
        kw: dict[str, Any] = dict(model=ep.model, max_tokens=budget, messages=msgs, timeout=timeout)
        if system:
            kw["system"] = system
        if ep.cfg.effort:
            kw["output_config"] = {"effort": ep.cfg.effort}
        t0 = time.perf_counter()
        with self._global, ep.sem:
            r = ep.client().messages.create(**kw)
        if r.stop_reason == "refusal":
            cat = getattr(r.stop_details, "category", None) if getattr(r, "stop_details", None) else None
            raise LLMError(f"{ep.name}: el modelo declinó la petición (refusal, {cat})")
        if r.stop_reason == "max_tokens":
            raise Truncated(f"{ep.name}: respuesta cortada por max_tokens={budget}")
        return LLMResult(
            text="".join(b.text for b in r.content if b.type == "text"),
            model=ep.name,
            latency_ms=int((time.perf_counter() - t0) * 1000),
            tokens_in=r.usage.input_tokens or 0,
            tokens_out=r.usage.output_tokens or 0,
        )

    # --- GPT en Azure OpenAI (Responses API) ----------------------------------------------------
    def _call_responses(self, ep: _Endpoint, messages, max_tokens, timeout) -> LLMResult:
        instructions, items = _to_responses(messages)
        budget = max_tokens + (ep.cfg.extra_tokens or 0)  # el razonamiento cuenta dentro de max_output_tokens
        kw: dict[str, Any] = dict(model=ep.model, input=items, max_output_tokens=budget, timeout=timeout)
        if instructions:
            kw["instructions"] = instructions
        t0 = time.perf_counter()
        with self._global, ep.sem:
            r = ep.client().responses.create(**kw)
        if getattr(r, "status", None) == "incomplete":
            raise Truncated(f"{ep.name}: respuesta incompleta con max_output_tokens={budget} "
                            f"({getattr(r, 'incomplete_details', None)})")
        usage = getattr(r, "usage", None)
        return LLMResult(
            text=r.output_text or "",
            model=ep.name,
            latency_ms=int((time.perf_counter() - t0) * 1000),
            tokens_in=getattr(usage, "input_tokens", 0) or 0,
            tokens_out=getattr(usage, "output_tokens", 0) or 0,
        )

    def _parse(self, res, schema, pool, messages, ep, timeout, max_tokens) -> LLMResult:
        if schema is None:
            return res
        try:
            res.parsed = schema.model_validate_json(_extract_json(res.text))
            return res
        except (ValidationError, ValueError) as e:
            # 1 reintento pidiendo solo JSON válido
            fix = messages + [
                {"role": "assistant", "content": res.text},
                {"role": "user", "content": f"JSON inválido ({e.__class__.__name__}). Devuelve SOLO el JSON válido según el esquema."},
            ]
            res2 = self._call(ep, fix, 0.0, max_tokens, timeout)
            res2.parsed = schema.model_validate_json(_extract_json(res2.text))
            return res2

    @staticmethod
    def _attach_images(messages: list[dict], images) -> list[dict]:
        msgs = [dict(m) for m in messages]
        last = msgs[-1]
        parts = [{"type": "text", "text": last["content"]}] if isinstance(last["content"], str) else list(last["content"])
        for img in images:
            b64 = base64.b64encode(Path(img).read_bytes()).decode()
            parts.append({"type": "image_url", "image_url": {"url": f"data:image/png;base64,{b64}"}})
        last["content"] = parts
        return msgs


_gateway: LLMGateway | None = None


def get_gateway() -> LLMGateway:
    global _gateway
    if _gateway is None:
        _gateway = LLMGateway()
    return _gateway
