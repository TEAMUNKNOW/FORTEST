"""Word blacklist moderation."""
from __future__ import annotations
from pyrogram import Client, filters
from pyrogram.types import Message
from Powers.database.blacklist import BlacklistRepository
from Powers.utils.decorators import admin_only, command

@Client.on_message(command("blacklist"))
@admin_only
async def add_blacklist(_: Client, message: Message) -> None:
    if len(message.command) < 2:
        return await message.reply_text("Usage: /blacklist word")
    word = message.text.split(maxsplit=1)[1].lower()
    await BlacklistRepository().upsert(f"{message.chat.id}:{word}", {"chat_id": message.chat.id, "word": word})
    await message.reply_text("Blacklisted.")

@Client.on_message(command("unblacklist"))
@admin_only
async def remove_blacklist(_: Client, message: Message) -> None:
    if len(message.command) < 2:
        return await message.reply_text("Usage: /unblacklist word")
    word = message.text.split(maxsplit=1)[1].lower()
    await BlacklistRepository().delete(f"{message.chat.id}:{word}")
    await message.reply_text("Removed.")

@Client.on_message(filters.group & filters.text, group=5)
async def enforce_blacklist(_: Client, message: Message) -> None:
    words = {w.strip().lower() for w in (message.text or "").split()}
    if not words:
        return
    repo = BlacklistRepository()
    for word in words:
        if await repo.get(f"{message.chat.id}:{word}"):
            await message.delete()
            return
