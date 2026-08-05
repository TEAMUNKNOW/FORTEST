"""Chat keyword filters."""
from pyrogram import Client, filters as pyro_filters
from pyrogram.types import Message
from Powers.database import filters
from Powers.utils.decorators import admin_only, command, group_only, rate_limited
from Powers.utils.helpers import args_text, smart_reply

@Client.on_message(command("filter"))
@rate_limited("filters")
@group_only
@admin_only
async def add_filter(_: Client, message: Message) -> None:
    text = args_text(message)
    if " " not in text:
        return await smart_reply(message, "Usage: /filter trigger response")
    trigger, response = text.split(maxsplit=1)
    await filters.set_item(message.chat.id, trigger, response)
    await smart_reply(message, f"Filter `{trigger}` saved.")

@Client.on_message(pyro_filters.group & pyro_filters.text, group=50)
async def run_filters(_: Client, message: Message) -> None:
    if not message.text:
        return
    for word in message.text.lower().split():
        value = await filters.get_item(message.chat.id, word)
        if value:
            await message.reply_text(str(value))
            return
