"""Core utility commands."""
from __future__ import annotations
from pyrogram import Client, filters
from pyrogram.types import CallbackQuery, InlineKeyboardButton, InlineKeyboardMarkup, Message
from Powers.utils.decorators import command, chat_filter

@Client.on_message(command(["start", "help"]) & chat_filter)
async def start_cmd(_: Client, message: Message) -> None:
    await message.reply_text(
        "**Powers is online.**\nUse /ping, /id, /settings and moderation commands.",
        reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("Status", callback_data="status")]]),
    )

@Client.on_message(command("ping") & chat_filter)
async def ping(_: Client, message: Message) -> None:
    await message.reply_text("Pong ⚡")

@Client.on_message(command("id") & chat_filter)
async def ids(_: Client, message: Message) -> None:
    uid = message.from_user.id if message.from_user else 0
    await message.reply_text(f"chat_id: `{message.chat.id}`\nuser_id: `{uid}`")

@Client.on_callback_query(filters.regex("^status$"))
async def status(_: Client, query: CallbackQuery) -> None:
    await query.answer("Powers running", show_alert=False)
