"""Media, Instagram and YouTube downloader command stubs using yt-dlp when installed."""
import asyncio
from pyrogram import Client
from pyrogram.types import Message
from Powers.utils.decorators import command, rate_limited
from Powers.utils.helpers import args_text, smart_reply

@Client.on_message(command(["dl", "ytdl", "instadl"]))
@rate_limited("download", 5)
async def download(_: Client, message: Message) -> None:
    url = args_text(message)
    if not url:
        return await smart_reply(message, "Usage: /ytdl <url>")
    proc = await asyncio.create_subprocess_exec("yt-dlp", "--get-title", url, stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE)
    out, err = await proc.communicate()
    if proc.returncode:
        return await smart_reply(message, "Downloader unavailable or URL unsupported: " + err.decode(errors="ignore")[:300])
    await smart_reply(message, "Download source detected: " + out.decode(errors="ignore")[:200])
