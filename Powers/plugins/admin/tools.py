"""Admin convenience commands."""
from __future__ import annotations
from pyrogram import Client
from pyrogram.types import Message
from Powers.utils.decorators import admin_only, command

@Client.on_message(command("purge"))
@admin_only
async def purge(client: Client, message: Message) -> None:
    if not message.reply_to_message:
        return await message.reply_text("Reply to start message.")
    ids = list(range(message.reply_to_message.id, message.id + 1))
    await client.delete_messages(message.chat.id, ids)
