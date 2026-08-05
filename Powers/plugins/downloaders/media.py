"""Media downloader commands powered by yt-dlp."""
from __future__ import annotations
import asyncio
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import Any
import yt_dlp
from pyrogram import Client
from pyrogram.types import Message
from Powers.utils.decorators import command

YDL_OPTS: dict[str, Any] = {
    "format": "bestvideo[height<=720]+bestaudio/best[height<=720]/best",
    "noplaylist": True,
    "quiet": True,
    "no_warnings": True,
    "max_filesize": 1_900_000_000,
}

async def _download(url: str, directory: Path) -> Path:
    opts = {**YDL_OPTS, "outtmpl": str(directory / "%(title).80s.%(ext)s")}
    def run() -> Path:
        with yt_dlp.YoutubeDL(opts) as ydl:
            info = ydl.extract_info(url, download=True)
            filename = ydl.prepare_filename(info)
            return Path(filename)
    return await asyncio.to_thread(run)

@Client.on_message(command(["dl", "download", "instagram", "youtube", "ytdl", "igdl"]))
async def downloader(client: Client, message: Message) -> None:
    if len(message.command) < 2:
        return await message.reply_text("Usage: /download <media-url>")
    status = await message.reply_text("Downloading media…")
    url = message.text.split(maxsplit=1)[1]
    with TemporaryDirectory(prefix="powers-dl-") as tmp:
        try:
            path = await _download(url, Path(tmp))
            await client.send_document(message.chat.id, path, caption=path.name, reply_to_message_id=message.id)
            await status.delete()
        except Exception as exc:
            await status.edit_text(f"Download failed: `{type(exc).__name__}: {exc}`")
