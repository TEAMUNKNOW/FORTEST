"""Group settings inspection."""
from __future__ import annotations
from pyrogram import Client
from pyrogram.types import Message
from Powers.database.settings import SettingsRepository
from Powers.utils.decorators import command

@Client.on_message(command("settings"))
async def settings(_: Client, message: Message) -> None:
    rows = await SettingsRepository().list_by_chat(message.chat.id, limit=50)
    if not rows:
        return await message.reply_text("No custom settings saved for this chat.")
    text = "\n".join(f"- `{row.get('key', row.get('_id'))}` = `{row.get('value')}`" for row in rows)
    await message.reply_text(text[:4096])
