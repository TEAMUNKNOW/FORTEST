from __future__ import annotations
from datetime import datetime, UTC
from pyrogram import Client, filters
from pyrogram.types import Message
from Powers.database.afk import AfkRepository
from Powers.utils.decorators import command

@Client.on_message(command("afk"))
async def set_afk(_: Client, message: Message) -> None:
    if not message.from_user: return
    reason = message.text.split(maxsplit=1)[1] if message.text and len(message.text.split()) > 1 else "AFK"
    await AfkRepository().upsert(message.from_user.id, {"reason": reason, "since": datetime.now(UTC)})
    await message.reply_text(f"AFK enabled: {reason}")

@Client.on_message(filters.text & filters.group, group=1)
async def afk_watch(_: Client, message: Message) -> None:
    if message.from_user:
        repo = AfkRepository(); doc = await repo.get(message.from_user.id)
        if doc: await repo.delete(message.from_user.id); await message.reply_text("Welcome back, AFK removed.")
    if message.reply_to_message and message.reply_to_message.from_user:
        doc = await AfkRepository().get(message.reply_to_message.from_user.id)
        if doc: await message.reply_text(f"User is AFK: {doc.get('reason','AFK')}")
