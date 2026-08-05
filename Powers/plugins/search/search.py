"""Search and Wikipedia commands."""
import wikipedia
from pyrogram import Client
from pyrogram.types import Message
from Powers.utils.decorators import command, rate_limited
from Powers.utils.helpers import args_text, smart_reply

@Client.on_message(command(["wiki", "wikipedia"]))
@rate_limited("wiki")
async def wiki(_: Client, message: Message) -> None:
    query = args_text(message)
    if not query:
        return await smart_reply(message, "Usage: /wiki topic")
    await smart_reply(message, wikipedia.summary(query, sentences=3, auto_suggest=False)[:3500])

@Client.on_message(command("search"))
@rate_limited("search")
async def search(_: Client, message: Message) -> None:
    query = args_text(message)
    await smart_reply(message, f"Search query received: `{query}`")
