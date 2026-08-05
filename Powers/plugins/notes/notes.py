"""Group notes."""
from __future__ import annotations
from pyrogram import Client
from pyrogram.types import Message
from Powers.database.notes import NotesRepository
from Powers.utils.decorators import admin_only, command

@Client.on_message(command("save"))
@admin_only
async def save(_: Client, message: Message) -> None:
    if len(message.command) < 3: return await message.reply_text("Usage: /save name text")
    name = message.command[1].lower(); text = message.text.split(maxsplit=2)[2]
    await NotesRepository().upsert(f"{message.chat.id}:{name}", {"chat_id": message.chat.id, "name": name, "text": text})
    await message.reply_text("Note saved.")

@Client.on_message(command("get"))
async def get_note(_: Client, message: Message) -> None:
    if len(message.command) < 2: return await message.reply_text("Usage: /get name")
    doc = await NotesRepository().get(f"{message.chat.id}:{message.command[1].lower()}")
    await message.reply_text(str(doc.get("text")) if doc else "Note not found.")
