from __future__ import annotations
import io, qrcode
from pyrogram import Client
from pyrogram.types import Message
from Powers.utils.decorators import command

@Client.on_message(command("qr"))
async def qr(_: Client, message: Message) -> None:
    if len(message.command) < 2: return await message.reply_text("Usage: /qr text")
    img = qrcode.make(message.text.split(maxsplit=1)[1]); bio = io.BytesIO(); bio.name = "qr.png"; img.save(bio); bio.seek(0)
    await message.reply_photo(bio)
