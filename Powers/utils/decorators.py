"""Command decorators and permission guards."""
from __future__ import annotations
from collections.abc import Awaitable, Callable
from functools import wraps
from typing import Any, TypeVar
from pyrogram import Client, filters
from pyrogram.enums import ChatMemberStatus, ChatType
from pyrogram.types import Message
from Powers.vars import get_settings
F = TypeVar("F", bound=Callable[..., Awaitable[Any]])

def command(names: str | list[str], **kwargs: Any):
    prefixes = get_settings().prefixes
    return filters.command(names, prefixes=prefixes, **kwargs)

def private_or_group(_: Any, __: Client, m: Message) -> bool:
    return bool(m.chat and m.chat.type in {ChatType.PRIVATE, ChatType.GROUP, ChatType.SUPERGROUP})

chat_filter = filters.create(private_or_group)

def owner_only(func: F) -> F:
    @wraps(func)
    async def wrapper(client: Client, message: Message, *args: Any, **kwargs: Any):
        if not message.from_user or message.from_user.id not in get_settings().owner_ids:
            return await message.reply_text("Owner-only command.")
        return await func(client, message, *args, **kwargs)
    return wrapper  # type: ignore[return-value]

def admin_only(func: F) -> F:
    @wraps(func)
    async def wrapper(client: Client, message: Message, *args: Any, **kwargs: Any):
        if not message.from_user or message.chat.type == ChatType.PRIVATE:
            return await func(client, message, *args, **kwargs)
        member = await client.get_chat_member(message.chat.id, message.from_user.id)
        if member.status not in {ChatMemberStatus.OWNER, ChatMemberStatus.ADMINISTRATOR}:
            return await message.reply_text("Admin rights required.")
        return await func(client, message, *args, **kwargs)
    return wrapper  # type: ignore[return-value]
