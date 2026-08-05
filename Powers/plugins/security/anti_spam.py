"""Anti-spam, anti-link, blacklist, captcha and night-mode primitives."""
from time import monotonic
from pyrogram import Client, filters
from pyrogram.types import Message
from Powers.database import blacklist, settings
from Powers.utils.decorators import admin_only, command, group_only, rate_limited
from Powers.utils.helpers import args_text, smart_reply

_hits: dict[tuple[int, int], list[float]] = {}

@Client.on_message(command("antlink"))
@rate_limited("security")
@group_only
@admin_only
async def antilink(_: Client, message: Message) -> None:
    mode = args_text(message).lower() in {"on", "yes", "true", "1"}
    await settings.upsert(f"antilink:{message.chat.id}", {"enabled": mode})
    await smart_reply(message, f"Anti-link {'enabled' if mode else 'disabled'}.")

@Client.on_message(command("blacklist"))
@rate_limited("security")
@group_only
@admin_only
async def add_blacklist(_: Client, message: Message) -> None:
    word = args_text(message).lower()
    if not word:
        return await smart_reply(message, "Usage: /blacklist word")
    await blacklist.set_item(message.chat.id, word, True)
    await smart_reply(message, f"Blacklisted `{word}`.")

@Client.on_message(filters.group & filters.text, group=70)
async def security_scan(client: Client, message: Message) -> None:
    if not message.from_user or not message.text:
        return
    now = monotonic(); key = (message.chat.id, message.from_user.id)
    _hits[key] = [t for t in _hits.get(key, []) if now - t < 8] + [now]
    if len(_hits[key]) > 6:
        await message.delete(); return
    text = message.text.lower()
    antilink = await settings.get(f"antilink:{message.chat.id}", {}) or {}
    if antilink.get("enabled") and ("http://" in text or "https://" in text or "t.me/" in text):
        await message.delete(); return
    for word in text.split():
        if await blacklist.get_item(message.chat.id, word):
            await message.delete(); return
