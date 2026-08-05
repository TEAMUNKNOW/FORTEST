from __future__ import annotations
from pyrogram import Client, filters
from pyrogram.types import Message

@Client.on_message(filters.group & filters.text, group=2)
async def antispam(client: Client, message: Message) -> None:
    limiter = getattr(client, "rate_limiter", None)
    if message.from_user and limiter and not await limiter.allow(f"spam:{message.chat.id}:{message.from_user.id}"):
        await message.delete()
