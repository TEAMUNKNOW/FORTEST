"""Custom Pyrogram application class."""
from __future__ import annotations
import logging
from pyrogram import Client, idle
from pyrogram.errors import FloodWait
from Powers.database.base import Mongo
from Powers.utils.cache import TTLCache
from Powers.utils.logger import setup_logging
from Powers.utils.plugin_loader import PluginLoader
from Powers.utils.rate_limit import RateLimiter
from Powers.vars import Settings

log = logging.getLogger(__name__)

class PowersBot(Client):
    """Production-ready Pyrogram client with database, cache and plugins."""
    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self.cache: TTLCache[str, object] = TTLCache(settings.cache_ttl_seconds)
        self.rate_limiter = RateLimiter(settings.rate_limit_per_minute)
        super().__init__(
            name=settings.app_name,
            api_id=settings.api_id,
            api_hash=settings.api_hash,
            bot_token=settings.bot_token,
            session_string=settings.session_string,
            workdir="sessions",
            sleep_threshold=60,
        )

    async def start_framework(self) -> None:
        setup_logging(self.settings.log_level, self.settings.log_file)
        await Mongo.connect(self.settings.mongo_uri, self.settings.mongo_db)
        PluginLoader(self.settings.plugins_package).load()
        await self.start()
        me = await self.get_me()
        log.info("Started @%s (%s)", me.username, me.id)
        await idle()

    async def stop_framework(self) -> None:
        await self.stop()
        await Mongo.close()
        log.info("Stopped")

    async def invoke(self, *args, **kwargs):  # type: ignore[no-untyped-def]
        try:
            return await super().invoke(*args, **kwargs)
        except FloodWait as exc:
            log.warning("Global FloodWait for %ss", exc.value)
            raise
