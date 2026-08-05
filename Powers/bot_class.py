"""Powers Telegram client with plugin discovery and lifecycle hooks."""
from __future__ import annotations

import importlib
import logging
import pkgutil
from types import ModuleType

from pyrogram import Client, idle

from Powers.database import close_db, ensure_indexes
from Powers.supports import retryable, setup_logging
from Powers.vars import get_settings

LOG = logging.getLogger(__name__)


class PowersClient(Client):
    """Production-ready Pyrogram userbot client."""

    def __init__(self) -> None:
        self.settings = get_settings()
        super().__init__(
            name="powers",
            api_id=self.settings.api_id,
            api_hash=self.settings.api_hash,
            session_string=self.settings.session_string,
            bot_token=self.settings.bot_token,
            plugins=None,
            workdir="sessions",
        )
        self.loaded_plugins: list[str] = []

    def discover_plugins(self) -> list[ModuleType]:
        """Import every module under the configured plugin package."""
        package = importlib.import_module(self.settings.plugins_package)
        modules: list[ModuleType] = []
        for info in pkgutil.walk_packages(package.__path__, prefix=f"{package.__name__}."):
            if info.ispkg:
                continue
            module = importlib.import_module(info.name)
            modules.append(module)
            self.loaded_plugins.append(info.name)
        return modules

    @retryable
    async def start(self) -> None:  # type: ignore[override]
        setup_logging()
        await ensure_indexes()
        self.discover_plugins()
        await super().start()
        me = await self.get_me()
        LOG.info("Powers started as %s (%s) with %d plugins", me.first_name, me.id, len(self.loaded_plugins))

    async def stop(self, *args, **kwargs) -> None:  # type: ignore[override]
        await super().stop(*args, **kwargs)
        await close_db()
        LOG.info("Powers stopped")

    async def run_forever(self) -> None:
        await self.start()
        await idle()
        await self.stop()
