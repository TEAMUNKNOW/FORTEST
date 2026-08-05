from __future__ import annotations
from pyrogram import Client
from pyrogram.types import Message
from Powers.database.settings import SettingsRepository
from Powers.utils.decorators import admin_only, command

@Client.on_message(command("nightmode"))
@admin_only
async def nightmode(_: Client, message: Message) -> None:
    value = len(message.command) > 1 and message.command[1].lower() in {"on", "yes", "1"}
    await SettingsRepository().upsert(f"{message.chat.id}:nightmode", {"chat_id": message.chat.id, "key": "nightmode", "value": value})
    await message.reply_text(f"Night mode {'enabled' if value else 'disabled'}.")
