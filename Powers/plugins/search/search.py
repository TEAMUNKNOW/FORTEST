from __future__ import annotations
import httpx
from pyrogram import Client
from pyrogram.types import Message
from Powers.utils.decorators import command

@Client.on_message(command(["wiki", "wikipedia"]))
async def wiki(_: Client, message: Message) -> None:
    if len(message.command) < 2: return await message.reply_text("Usage: /wiki query")
    q = message.text.split(maxsplit=1)[1]
    async with httpx.AsyncClient(timeout=10) as client:
        r = await client.get("https://en.wikipedia.org/api/rest_v1/page/summary/" + q.replace(" ", "_"))
    data = r.json() if r.status_code == 200 else {}
    await message.reply_text(data.get("extract") or "No result found.")

@Client.on_message(command("weather"))
async def weather(_: Client, message: Message) -> None:
    q = message.text.split(maxsplit=1)[1] if message.text and len(message.text.split()) > 1 else "London"
    async with httpx.AsyncClient(timeout=10) as client:
        r = await client.get(f"https://wttr.in/{q}?format=3")
    await message.reply_text(r.text if r.status_code == 200 else "Weather lookup failed.")
