"""Shared support primitives: logging, retries, cache, and permissions."""
from __future__ import annotations

import asyncio
import logging
import sys
from collections import OrderedDict
from collections.abc import Awaitable, Callable
from functools import wraps
from logging.handlers import RotatingFileHandler
from pathlib import Path
from time import monotonic
from typing import Any, ParamSpec, TypeVar

from pyrogram.errors import FloodWait
from pyrogram.types import Message

from Powers.vars import get_settings

P = ParamSpec("P")
T = TypeVar("T")


def setup_logging() -> None:
    """Configure console and rotating file logging."""
    Path("logs").mkdir(exist_ok=True)
    level = getattr(logging, get_settings().log_level.upper(), logging.INFO)
    fmt = logging.Formatter("%(asctime)s | %(levelname)-8s | %(name)s | %(message)s")
    root = logging.getLogger()
    root.setLevel(level)
    root.handlers.clear()
    for handler in (logging.StreamHandler(sys.stdout), RotatingFileHandler("logs/powers.log", maxBytes=5_000_000, backupCount=5)):
        handler.setFormatter(fmt)
        root.addHandler(handler)


class TTLCache:
    """Small async-safe TTL/LRU cache."""

    def __init__(self, max_size: int = 4096, ttl: int | None = None) -> None:
        self.max_size = max_size
        self.ttl = ttl if ttl is not None else get_settings().cache_ttl_seconds
        self._data: OrderedDict[str, tuple[float, Any]] = OrderedDict()
        self._lock = asyncio.Lock()

    async def get(self, key: str, default: Any = None) -> Any:
        async with self._lock:
            item = self._data.get(key)
            if not item:
                return default
            expires, value = item
            if expires < monotonic():
                self._data.pop(key, None)
                return default
            self._data.move_to_end(key)
            return value

    async def set(self, key: str, value: Any) -> None:
        async with self._lock:
            self._data[key] = (monotonic() + self.ttl, value)
            self._data.move_to_end(key)
            while len(self._data) > self.max_size:
                self._data.popitem(last=False)

    async def delete(self, key: str) -> None:
        async with self._lock:
            self._data.pop(key, None)


cache = TTLCache()


def retryable(func: Callable[P, Awaitable[T]]) -> Callable[P, Awaitable[T]]:
    """Retry coroutine on transient exceptions and honor Telegram FloodWait."""

    @wraps(func)
    async def wrapper(*args: P.args, **kwargs: P.kwargs) -> T:
        delay = 0.5
        for attempt in range(1, get_settings().max_retries + 1):
            try:
                return await func(*args, **kwargs)
            except FloodWait as exc:
                logging.getLogger(func.__module__).warning("FloodWait: sleeping %ss", exc.value)
                await asyncio.sleep(exc.value + 1)
            except (OSError, TimeoutError, ConnectionError):
                if attempt >= get_settings().max_retries:
                    raise
                await asyncio.sleep(delay)
                delay *= 2
        return await func(*args, **kwargs)

    return wrapper


def is_sudo(user_id: int | None) -> bool:
    return bool(user_id and user_id in get_settings().sudoers)


def require_sudo(func: Callable[..., Awaitable[Any]]) -> Callable[..., Awaitable[Any]]:
    @wraps(func)
    async def wrapper(client: Any, message: Message, *args: Any, **kwargs: Any) -> Any:
        if not is_sudo(message.from_user.id if message.from_user else None):
            return await message.reply_text("You are not allowed to use this command.")
        return await func(client, message, *args, **kwargs)

    return wrapper
