from __future__ import annotations
import re
from pyrogram import Client, filters
from pyrogram.types import Message
LINK_RE = re.compile(r"https?://|t\.me/|telegram\.me/", re.I)

@Client.on_message(filters.group & filters.text, group=3)
async def anti_link(_: Client, message: Message) -> None:
    if message.text and LINK_RE.search(message.text):
        await message.delete()
