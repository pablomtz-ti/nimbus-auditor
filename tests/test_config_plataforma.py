"""La ejecución usa SOLO los recursos de Azure facilitados: ningún pool ni respaldo puede llevar a Databricks."""
from shared.config import load_config


def test_ningun_pool_usa_databricks():
    cfg = load_config()
    activos = {n: e for n, e in cfg.endpoints.items() if e.enabled}
    assert not [n for n, e in activos.items() if e.provider == "databricks"]
    usados = {n for p in cfg.pools.values() for n in p} | {n for p in cfg.fallbacks.values() for n in p}
    assert usados <= set(activos), f"pools con endpoints inexistentes o desactivados: {usados - set(activos)}"
    assert cfg.endpoints[cfg.embedding_endpoint].provider != "databricks"
