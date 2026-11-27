"""Failover del gateway sin red: 401/403/404 pasan al siguiente endpoint y `fallbacks` va al final."""
import pytest

from shared.config import Config
from shared.llm_gateway import LLMError, LLMGateway, LLMResult


class _HTTPError(Exception):
    def __init__(self, status):
        super().__init__(f"HTTP {status}")
        self.status_code = status


def _gateway(monkeypatch, behaviour, fallbacks=None):
    cfg = Config.model_validate({
        "endpoints": {n: {"provider": "databricks", "model": n} for n in ("a", "b", "z")},
        "pools": {"P": ["a", "b"]},
        "fallbacks": fallbacks or {},
    })
    g = LLMGateway(cfg)
    calls = []

    def fake_call(ep, messages, temperature, max_tokens, timeout):
        calls.append(ep.name)
        outcome = behaviour[ep.name]
        if isinstance(outcome, Exception):
            raise outcome
        return LLMResult(text=outcome, model=ep.name, latency_ms=1)

    monkeypatch.setattr(g, "_call", fake_call)
    monkeypatch.setattr("shared.llm_gateway.time.sleep", lambda s: None)
    return g, calls


def test_404_pasa_al_siguiente_endpoint(monkeypatch):
    g, _ = _gateway(monkeypatch, {"a": _HTTPError(404), "b": "ok", "z": "zz"})
    assert g.chat("P", [{"role": "user", "content": "x"}], use_cache=False).model == "b"


def test_respaldo_solo_si_falla_todo_el_pool(monkeypatch):
    g, calls = _gateway(monkeypatch, {"a": "ok-a", "b": "ok-b", "z": "zz"}, {"P": ["z"]})
    for _ in range(4):
        assert g.chat("P", [{"role": "user", "content": "x"}], use_cache=False).model in ("a", "b")
    assert "z" not in calls

    g, _ = _gateway(monkeypatch, {"a": _HTTPError(503), "b": _HTTPError(401), "z": "zz"}, {"P": ["z"]})
    assert g.chat("P", [{"role": "user", "content": "x"}], use_cache=False).model == "z"


def test_400_no_se_enmascara(monkeypatch):
    g, _ = _gateway(monkeypatch, {"a": _HTTPError(400), "b": _HTTPError(400), "z": "zz"})
    with pytest.raises(LLMError):
        g.chat("P", [{"role": "user", "content": "x"}], use_cache=False)


def test_pool_modes_priority_por_pool(monkeypatch):
    """SCAN_CLAUDE en priority: siempre el 1.º aunque el modo global sea round_robin."""
    cfg = Config.model_validate({
        "endpoints": {n: {"provider": "databricks", "model": n} for n in ("a", "b")},
        "pools": {"RR": ["a", "b"], "PRI": ["a", "b"]},
        "pool_modes": {"PRI": "priority"},
    })
    g = LLMGateway(cfg)
    monkeypatch.setattr(g, "_call", lambda ep, *a, **k: LLMResult(text="x", model=ep.name, latency_ms=1))
    msgs = [{"role": "user", "content": "x"}]
    assert {g.chat("PRI", msgs, use_cache=False).model for _ in range(4)} == {"a"}
    assert {g.chat("RR", msgs, use_cache=False).model for _ in range(4)} == {"a", "b"}


def test_max_concurrency_por_endpoint():
    cfg = Config.model_validate({
        "concurrency": {"per_endpoint": 8},
        "endpoints": {"a": {"provider": "databricks", "model": "a", "max_concurrency": 16},
                      "b": {"provider": "databricks", "model": "b"}},
        "pools": {"P": ["a", "b"]},
    })
    g = LLMGateway(cfg)
    assert g._endpoints["a"].sem._value == 16
    assert g._endpoints["b"].sem._value == 8


def test_respuesta_cortada_pasa_al_siguiente(monkeypatch):
    """Un modelo con razonamiento que agota los tokens no aborta el pool: se prueba el siguiente."""
    from shared.llm_gateway import Truncated

    g, calls = _gateway(monkeypatch, {"a": Truncated("a: respuesta cortada"), "b": "ok", "z": "zz"})
    g._rr["P"] = iter([0])  # empieza por «a»
    assert g.chat("P", [{"role": "user", "content": "x"}], use_cache=False).model == "b"
    assert calls == ["a", "b"]


def test_extra_tokens_se_suma_al_limite():
    cfg = Config.model_validate({"endpoints": {"a": {"provider": "anthropic_foundry", "model": "m",
                                                     "extra_tokens": 16000}}, "pools": {"P": ["a"]}})
    assert cfg.endpoints["a"].extra_tokens == 16000
