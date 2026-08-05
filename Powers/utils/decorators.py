"""Pyrogram handler decorators and guards."""
from __future__ import annotations

import asyncio
import logging
from collections import defaultdict
from collections.abc import Awaitable, Callable
from functools import wraps
from time import monotonic
from typing import Any

from pyrogram import filters
from pyrogram.enums import ChatMemberStatus, ChatType
from pyrogram.types import Message

from Powers.vars import get_settings

LOG = logging.getLogger(__name__)
_user_locks: dict[tuple[int, str], float] = defaultdict(float)
_lock = asyncio.Lock()


def command(names: str | list[str], **kwargs: Any):
    """Return a Pyrogram command filter with configured prefixes."""
    return filters.command(names, prefixes=get_settings().prefixes, **kwargs)


def rate_limited(bucket: str = "default", seconds: float | None = None) -> Callable[[Callable[..., Awaitable[Any]]], Callable[..., Awaitable[Any]]]:
    """Per-user coroutine rate limiter."""
    window = seconds if seconds is not None else get_settings().rate_limit_seconds

    def outer(func: Callable[..., Awaitable[Any]]) -> Callable[..., Awaitable[Any]]:
        @wraps(func)
        async def inner(client: Any, message: Message, *args: Any, **kwargs: Any) -> Any:
            user_id = message.from_user.id if message.from_user else 0
            key = (user_id, bucket)
            async with _lock:
                now = monotonic()
                if now - _user_locks[key] < window:
                    return None
                _user_locks[key] = now
            try:
                return await func(client, message, *args, **kwargs)
            except Exception:
                LOG.exception("Unhandled plugin error in %s", func.__name__)
                await message.reply_text("An error occurred while processing that command.")
                return None

        return inner

    return outer


def group_only(func: Callable[..., Awaitable[Any]]) -> Callable[..., Awaitable[Any]]:
    @wraps(func)
    async def inner(client: Any, message: Message, *args: Any, **kwargs: Any) -> Any:
        if message.chat.type not in {ChatType.GROUP, ChatType.SUPERGROUP}:
            return await message.reply_text("This command works only in groups.")
        return await func(client, message, *args, **kwargs)
    return inner


def admin_only(func: Callable[..., Awaitable[Any]]) -> Callable[..., Awaitable[Any]]:
    @wraps(func)
    async def inner(client: Any, message: Message, *args: Any, **kwargs: Any) -> Any:
        if not message.from_user:
            return None
        member = await client.get_chat_member(message.chat.id, message.from_user.id)
        if member.status not in {ChatMemberStatus.ADMINISTRATOR, ChatMemberStatus.OWNER}:
            return await message.reply_text("Admins only.")
        return await func(client, message, *args, **kwargs)
    return inner
