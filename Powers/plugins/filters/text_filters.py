"""Custom text filters."""
from __future__ import annotations
from pyrogram import Client, filters
from pyrogram.types import Message
from Powers.database.filters import FiltersRepository
from Powers.utils.decorators import admin_only, command

@Client.on_message(command("filter"))
@admin_only
async def add_filter(_: Client, message: Message) -> None:
    if len(message.command) < 3: return await message.reply_text("Usage: /filter trigger reply")
    key = f"{message.chat.id}:{message.command[1].lower()}"
    await FiltersRepository().upsert(key, {"chat_id": message.chat.id, "trigger": message.command[1].lower(), "reply": message.text.split(maxsplit=2)[2]})
    await message.reply_text("Filter saved.")

@Client.on_message(filters.text & ~filters.command(["filter"]))
async def run_filter(_: Client, message: Message) -> None:
    if not message.text: return
    doc = await FiltersRepository().get(f"{message.chat.id}:{message.text.lower()}")
    if doc: await message.reply_text(str(doc.get("reply", "")))
