"""Admin convenience tools."""
from pyrogram import Client
from pyrogram.types import Message
from Powers.utils.decorators import admin_only, command, group_only, rate_limited
from Powers.utils.helpers import args_text, smart_reply

@Client.on_message(command("pin"))
@rate_limited("admin")
@group_only
@admin_only
async def pin(_: Client, message: Message) -> None:
    if not message.reply_to_message:
        return await smart_reply(message, "Reply to a message to pin it.")
    await message.reply_to_message.pin(disable_notification=True)
    await smart_reply(message, "Pinned.")

@Client.on_message(command("title"))
@rate_limited("admin")
@group_only
@admin_only
async def title(client: Client, message: Message) -> None:
    text = args_text(message)
    if not text:
        return await smart_reply(message, "Usage: /title New group title")
    await client.set_chat_title(message.chat.id, text)
    await smart_reply(message, "Title updated.")
