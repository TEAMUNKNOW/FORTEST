"""OCR command for replied photos/documents."""
from __future__ import annotations
import asyncio
from pathlib import Path
from tempfile import TemporaryDirectory
import pytesseract
from PIL import Image
from pyrogram import Client
from pyrogram.types import Message
from Powers.utils.decorators import command

@Client.on_message(command("ocr"))
async def ocr(client: Client, message: Message) -> None:
    replied = message.reply_to_message
    if not replied or not (replied.photo or (replied.document and (replied.document.mime_type or "").startswith("image/"))):
        return await message.reply_text("Reply to an image with /ocr.")
    status = await message.reply_text("Reading image…")
    with TemporaryDirectory(prefix="powers-ocr-") as tmp:
        path = await client.download_media(replied, file_name=str(Path(tmp) / "ocr"))
        if not path:
            return await status.edit_text("Could not download image.")
        text = await asyncio.to_thread(lambda: pytesseract.image_to_string(Image.open(path)).strip())
    await status.edit_text(text[:4096] or "No text detected.")
