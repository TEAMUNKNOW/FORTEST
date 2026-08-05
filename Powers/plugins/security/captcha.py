"""Captcha command controls."""
from pyrogram import Client
from pyrogram.types import Message
from Powers.database import captcha
from Powers.utils.decorators import admin_only, command, group_only, rate_limited
from Powers.utils.helpers import args_text, smart_reply

@Client.on_message(command("captcha"))
@rate_limited("captcha")
@group_only
@admin_only
async def captcha_cmd(_: Client, message: Message) -> None:
    enabled = args_text(message).lower() in {"on", "yes", "1"}
    await captcha.upsert(message.chat.id, {"enabled": enabled})
    await smart_reply(message, f"Captcha {'enabled' if enabled else 'disabled'}.")
