"""Nivel 3 determinista. 1 fichero = 1 familia de reglas; se autoimportan al cargar el paquete.

Para añadir una regla: crea agents/rules/<tema>.py y decora la función con @rule(...). Nada más.
"""
import importlib
import pkgutil

from .base import REGISTRY, rule, run_rules  # noqa: F401

for _m in pkgutil.iter_modules(__path__):
    if _m.name not in ("base", "column_roles"):
        importlib.import_module(f"{__name__}.{_m.name}")
