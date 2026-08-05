"""Core utility commands."""
from pyrogram import Client, filters
from pyrogram.types import CallbackQuery, Message

from Powers.utils.decorators import command, rate_limited
from Powers.utils.helpers import keyboard, smart_reply


@Client.on_message(command(["start", "help"]))
@rate_limited("help")
async def help_cmd(_: Client, message: Message) -> None:
    text = "**Powers Framework**\nUse `/ping`, `/id`, `/settings`, `/notes`, `/filters`, moderation and utility plugins."
    await smart_reply(message, text, reply_markup=keyboard([[("Status", "core:status"), ("Close", "core:close")]]))


@Client.on_message(command("ping"))
@rate_limited("ping")
async def ping(_: Client, message: Message) -> None:
    await smart_reply(message, "Pong! ⚡")


@Client.on_message(command("id"))
@rate_limited("id")
async def ids(_: Client, message: Message) -> None:
    target = message.reply_to_message.from_user if message.reply_to_message and message.reply_to_message.from_user else message.from_user
    await smart_reply(message, f"Chat ID: `{message.chat.id}`\nUser ID: `{target.id if target else 'unknown'}`")


@Client.on_callback_query(filters.regex(r"^core:"))
async def core_callbacks(_: Client, query: CallbackQuery) -> None:
    if query.data == "core:close":
        await query.message.delete()
    else:
        await query.answer("Powers is online and plugins are loaded.", show_alert=True)
