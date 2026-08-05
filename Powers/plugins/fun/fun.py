"""Fun commands."""
import random
from pyrogram import Client
from pyrogram.types import Message
from Powers.utils.decorators import command, rate_limited
from Powers.utils.helpers import smart_reply

@Client.on_message(command(["dice", "coin"]))
@rate_limited("fun")
async def fun(_: Client, message: Message) -> None:
    if (message.text or "").split()[0].endswith("coin"):
        await smart_reply(message, random.choice(["Heads", "Tails"]))
    else:
        await message.reply_dice()
