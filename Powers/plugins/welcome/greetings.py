"""Welcome and goodbye handlers."""
from __future__ import annotations
from pyrogram import Client, filters
from pyrogram.types import Message

@Client.on_message(filters.new_chat_members)
async def welcome(_: Client, message: Message) -> None:
    for user in message.new_chat_members or []:
        await message.reply_text(f"Welcome {user.mention}!")

@Client.on_message(filters.left_chat_member)
async def goodbye(_: Client, message: Message) -> None:
    if message.left_chat_member:
        await message.reply_text(f"Goodbye {message.left_chat_member.first_name}.")
