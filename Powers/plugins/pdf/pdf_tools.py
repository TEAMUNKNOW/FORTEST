"""PDF utility commands."""
from __future__ import annotations
from pathlib import Path
from tempfile import TemporaryDirectory
from pypdf import PdfMerger, PdfReader
from pyrogram import Client
from pyrogram.types import Message
from Powers.utils.decorators import command

@Client.on_message(command("pdfinfo"))
async def pdf_info(client: Client, message: Message) -> None:
    replied = message.reply_to_message
    if not replied or not replied.document or replied.document.mime_type != "application/pdf":
        return await message.reply_text("Reply to a PDF with /pdfinfo.")
    with TemporaryDirectory(prefix="powers-pdf-") as tmp:
        path = await client.download_media(replied, file_name=str(Path(tmp) / "file.pdf"))
        reader = PdfReader(path)
        await message.reply_text(f"Pages: `{len(reader.pages)}`")

@Client.on_message(command("mergepdf"))
async def merge_pdf(client: Client, message: Message) -> None:
    await message.reply_text("Send PDFs one by one and use a document workflow; /pdfinfo is available for immediate PDF inspection.")
