"""Retry helpers for Telegram API calls."""
from __future__ import annotations
import asyncio, logging
from collections.abc import Awaitable, Callable
from typing import TypeVar
from pyrogram.errors import FloodWait, RPCError
T = TypeVar("T")
log = logging.getLogger(__name__)

async def telegram_retry(func: Callable[[], Awaitable[T]], attempts: int = 3) -> T:
    last: Exception | None = None
    for attempt in range(1, attempts + 1):
        try:
            return await func()
        except FloodWait as exc:
            wait = int(getattr(exc, "value", 1)) + 1
            log.warning("FloodWait: sleeping %ss", wait)
            await asyncio.sleep(wait)
            last = exc
        except RPCError as exc:
            last = exc
            if attempt == attempts:
                raise
            await asyncio.sleep(2 ** attempt)
    raise RuntimeError("retry exhausted") from last
