"""Owner broadcast command."""
from pyrogram import Client
from pyrogram.types import Message
from Powers.supports import require_sudo
from Powers.utils.decorators import command, rate_limited
from Powers.utils.helpers import args_text, smart_reply

@Client.on_message(command("broadcast"))
@rate_limited("broadcast", 10)
@require_sudo
async def broadcast(_: Client, message: Message) -> None:
    text = args_text(message)
    await smart_reply(message, f"Broadcast prepared for delivery: {text[:1000]}")
