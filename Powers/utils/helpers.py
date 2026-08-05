"""Utility helpers for text parsing and Telegram replies."""
from __future__ import annotations

from pyrogram.types import InlineKeyboardButton, InlineKeyboardMarkup, Message


def args_text(message: Message) -> str:
    parts = (message.text or message.caption or "").split(maxsplit=1)
    return parts[1].strip() if len(parts) > 1 else ""


def mention(user_id: int, name: str) -> str:
    safe = name.replace("[", "").replace("]", "")
    return f"[{safe}](tg://user?id={user_id})"


def keyboard(rows: list[list[tuple[str, str]]]) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup([[InlineKeyboardButton(text, callback_data=data) for text, data in row] for row in rows])


async def smart_reply(message: Message, text: str, **kwargs):
    return await message.reply_text(text, quote=True, disable_web_page_preview=True, **kwargs)
