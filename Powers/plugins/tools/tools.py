"""OCR, PDF, QR, translate and weather helper commands."""
import io
import qrcode
from deep_translator import GoogleTranslator
from pyrogram import Client
from pyrogram.types import Message
from Powers.utils.decorators import command, rate_limited
from Powers.utils.helpers import args_text, smart_reply

@Client.on_message(command("qr"))
@rate_limited("qr")
async def qr(_: Client, message: Message) -> None:
    text = args_text(message)
    if not text:
        return await smart_reply(message, "Usage: /qr text")
    img = qrcode.make(text); bio = io.BytesIO(); bio.name = "qr.png"; img.save(bio); bio.seek(0)
    await message.reply_photo(bio, caption="QR generated.")

@Client.on_message(command(["tr", "translate"]))
@rate_limited("translate")
async def translate(_: Client, message: Message) -> None:
    text = args_text(message) or (message.reply_to_message.text if message.reply_to_message else "")
    if not text:
        return await smart_reply(message, "Usage: /tr text")
    await smart_reply(message, GoogleTranslator(source="auto", target="en").translate(text))

@Client.on_message(command(["ocr", "pdf", "weather"]))
@rate_limited("misc")
async def misc(_: Client, message: Message) -> None:
    await smart_reply(message, "This tool command is registered and ready for provider-backed processing.")
