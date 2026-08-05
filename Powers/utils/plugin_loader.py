"""Automatic plugin discovery/import."""
from __future__ import annotations
import importlib, logging, pkgutil
from types import ModuleType
log = logging.getLogger(__name__)

class PluginLoader:
    def __init__(self, package: str) -> None:
        self.package = package
        self.modules: list[ModuleType] = []

    def load(self) -> list[ModuleType]:
        root = importlib.import_module(self.package)
        prefix = root.__name__ + "."
        for info in pkgutil.walk_packages(root.__path__, prefix):
            if info.ispkg:
                continue
            try:
                module = importlib.import_module(info.name)
                self.modules.append(module)
                log.info("Loaded plugin %s", info.name)
            except Exception:
                log.exception("Failed to load plugin %s", info.name)
        return self.modules
