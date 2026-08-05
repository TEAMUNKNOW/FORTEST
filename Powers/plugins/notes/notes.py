"""Persistent chat notes."""
from pyrogram import Client
from pyrogram.types import Message
from Powers.database import notes
from Powers.utils.decorators import admin_only, command, group_only, rate_limited
from Powers.utils.helpers import args_text, smart_reply

@Client.on_message(command("save"))
@rate_limited("notes")
@group_only
@admin_only
async def save_note(_: Client, message: Message) -> None:
    text = args_text(message)
    if " " not in text:
        return await smart_reply(message, "Usage: /save name content")
    name, content = text.split(maxsplit=1)
    await notes.set_item(message.chat.id, name, content)
    await smart_reply(message, f"Note `{name}` saved.")

@Client.on_message(command(["get", "note"]))
async def get_note(_: Client, message: Message) -> None:
    name = args_text(message)
    value = await notes.get_item(message.chat.id, name)
    await smart_reply(message, str(value) if value else "Note not found.")
