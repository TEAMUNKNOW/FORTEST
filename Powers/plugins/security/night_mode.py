"""Night mode settings command."""
from pyrogram import Client
from pyrogram.types import Message
from Powers.database import settings
from Powers.utils.decorators import admin_only, command, group_only, rate_limited
from Powers.utils.helpers import args_text, smart_reply

@Client.on_message(command("nightmode"))
@rate_limited("night")
@group_only
@admin_only
async def nightmode(_: Client, message: Message) -> None:
    enabled = args_text(message).lower() in {"on", "yes", "1"}
    await settings.upsert(f"night:{message.chat.id}", {"enabled": enabled})
    await smart_reply(message, f"Night mode {'enabled' if enabled else 'disabled'}.")
