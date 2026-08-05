from __future__ import annotations
import random
from pyrogram import Client
from pyrogram.types import Message
from Powers.utils.decorators import command

@Client.on_message(command("dice"))
async def dice(_: Client, message: Message) -> None:
    await message.reply_text(f"🎲 {random.randint(1, 6)}")
