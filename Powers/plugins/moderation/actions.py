"""Moderation commands: ban, mute, warn, purge."""
from pyrogram import Client
from pyrogram.types import Message

from Powers.database import warns
from Powers.utils.decorators import admin_only, command, group_only, rate_limited
from Powers.utils.helpers import args_text, smart_reply


def target_id(message: Message) -> int | None:
    if message.reply_to_message and message.reply_to_message.from_user:
        return message.reply_to_message.from_user.id
    parts = args_text(message).split()
    return int(parts[0]) if parts and parts[0].lstrip("-").isdigit() else None


@Client.on_message(command(["ban", "dban"]))
@rate_limited("mod")
@group_only
@admin_only
async def ban(client: Client, message: Message) -> None:
    uid = target_id(message)
    if not uid:
        return await smart_reply(message, "Reply to a user or provide a numeric user id.")
    await client.ban_chat_member(message.chat.id, uid)
    await smart_reply(message, f"Banned `{uid}`.")


@Client.on_message(command("unban"))
@rate_limited("mod")
@group_only
@admin_only
async def unban(client: Client, message: Message) -> None:
    uid = target_id(message)
    if not uid:
        return await smart_reply(message, "Provide a numeric user id.")
    await client.unban_chat_member(message.chat.id, uid)
    await smart_reply(message, f"Unbanned `{uid}`.")


@Client.on_message(command("warn"))
@rate_limited("warn")
@group_only
@admin_only
async def warn(_: Client, message: Message) -> None:
    uid = target_id(message)
    if not uid:
        return await smart_reply(message, "Reply to a user to warn them.")
    reason = args_text(message) or "No reason provided"
    count = await warns.add(message.chat.id, uid, reason)
    await smart_reply(message, f"Warned `{uid}`. Total warns: `{count}`")


@Client.on_message(command("resetwarns"))
@rate_limited("warn")
@group_only
@admin_only
async def reset_warns(_: Client, message: Message) -> None:
    uid = target_id(message)
    if not uid:
        return await smart_reply(message, "Reply to a user or provide a numeric user id.")
    await warns.reset(message.chat.id, uid)
    await smart_reply(message, f"Warns reset for `{uid}`.")
