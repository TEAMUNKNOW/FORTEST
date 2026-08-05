"""Welcome and goodbye management."""
from pyrogram import Client, filters
from pyrogram.types import Message
from Powers.database import greetings
from Powers.utils.decorators import admin_only, command, group_only, rate_limited
from Powers.utils.helpers import args_text, mention, smart_reply

@Client.on_message(command("setwelcome"))
@rate_limited("welcome")
@group_only
@admin_only
async def set_welcome(_: Client, message: Message) -> None:
    text = args_text(message)
    if not text:
        return await smart_reply(message, "Usage: /setwelcome Welcome {mention}")
    await greetings.upsert(message.chat.id, {"welcome": text})
    await smart_reply(message, "Welcome message saved.")

@Client.on_message(filters.new_chat_members)
async def welcome(_: Client, message: Message) -> None:
    doc = await greetings.get(message.chat.id, {}) or {}
    template = doc.get("welcome", "Welcome {mention}!")
    for user in message.new_chat_members:
        await message.reply_text(template.format(mention=mention(user.id, user.first_name), first=user.first_name))
