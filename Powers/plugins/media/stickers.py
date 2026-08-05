"""Sticker tools."""
from pyrogram import Client
from pyrogram.types import Message
from Powers.utils.decorators import command, rate_limited
from Powers.utils.helpers import smart_reply

@Client.on_message(command(["kang", "stickerid"]))
@rate_limited("sticker")
async def sticker(_: Client, message: Message) -> None:
    if message.reply_to_message and message.reply_to_message.sticker:
        return await smart_reply(message, f"Sticker file id:\n`{message.reply_to_message.sticker.file_id}`")
    await smart_reply(message, "Reply to a sticker.")
