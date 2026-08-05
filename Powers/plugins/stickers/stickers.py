from __future__ import annotations
from pyrogram import Client
from pyrogram.types import Message
from Powers.utils.decorators import command

@Client.on_message(command("stickerid"))
async def sticker_id(_: Client, message: Message) -> None:
    sticker = message.reply_to_message.sticker if message.reply_to_message else None
    await message.reply_text(sticker.file_id if sticker else "Reply to a sticker.")
