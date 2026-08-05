"""Moderation commands."""
from __future__ import annotations
from pyrogram import Client
from pyrogram.types import Message
from Powers.database.warns import WarnsRepository
from Powers.utils.decorators import admin_only, command

async def _target(message: Message) -> int | None:
    if message.reply_to_message and message.reply_to_message.from_user:
        return message.reply_to_message.from_user.id
    if len(message.command) > 1 and message.command[1].lstrip("-").isdigit():
        return int(message.command[1])
    return None

@Client.on_message(command(["ban", "sban"]))
@admin_only
async def ban(client: Client, message: Message) -> None:
    user_id = await _target(message)
    if not user_id: return await message.reply_text("Reply or pass user id.")
    await client.ban_chat_member(message.chat.id, user_id)
    await message.reply_text(f"Banned `{user_id}`")

@Client.on_message(command("unban"))
@admin_only
async def unban(client: Client, message: Message) -> None:
    user_id = await _target(message)
    if not user_id: return await message.reply_text("Reply or pass user id.")
    await client.unban_chat_member(message.chat.id, user_id)
    await message.reply_text(f"Unbanned `{user_id}`")

@Client.on_message(command("kick"))
@admin_only
async def kick(client: Client, message: Message) -> None:
    user_id = await _target(message)
    if not user_id: return await message.reply_text("Reply or pass user id.")
    await client.ban_chat_member(message.chat.id, user_id)
    await client.unban_chat_member(message.chat.id, user_id)
    await message.reply_text(f"Kicked `{user_id}`")

@Client.on_message(command("warn"))
@admin_only
async def warn(_: Client, message: Message) -> None:
    user_id = await _target(message)
    if not user_id: return await message.reply_text("Reply or pass user id.")
    repo = WarnsRepository(); key = f"{message.chat.id}:{user_id}"
    doc = await repo.get(key) or {"count": 0, "chat_id": message.chat.id, "user_id": user_id}
    doc["count"] = int(doc.get("count", 0)) + 1
    await repo.upsert(key, doc)
    await message.reply_text(f"Warned `{user_id}` ({doc['count']}/3)")
