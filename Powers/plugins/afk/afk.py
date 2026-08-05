"""AFK status plugin."""
from pyrogram import Client, filters
from pyrogram.types import Message
from Powers.database import afk
from Powers.utils.decorators import command, rate_limited
from Powers.utils.helpers import args_text, mention, smart_reply

@Client.on_message(command("afk"))
@rate_limited("afk")
async def set_afk(_: Client, message: Message) -> None:
    if message.from_user:
        await afk.upsert(message.from_user.id, {"reason": args_text(message) or "AFK"})
        await smart_reply(message, "AFK enabled.")

@Client.on_message(filters.text, group=60)
async def afk_watch(_: Client, message: Message) -> None:
    if message.from_user and await afk.get(message.from_user.id):
        await afk.delete(message.from_user.id)
        await message.reply_text("Welcome back, AFK removed.")
    if message.reply_to_message and message.reply_to_message.from_user:
        doc = await afk.get(message.reply_to_message.from_user.id)
        if doc:
            u = message.reply_to_message.from_user
            await message.reply_text(f"{mention(u.id, u.first_name)} is AFK: {doc.get('reason')}")
