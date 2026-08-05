"""Join captcha using inline callbacks."""
from __future__ import annotations
from pyrogram import Client, filters
from pyrogram.types import CallbackQuery, InlineKeyboardButton, InlineKeyboardMarkup, Message
from Powers.database.captcha import CaptchaRepository

@Client.on_message(filters.new_chat_members, group=4)
async def captcha(_: Client, message: Message) -> None:
    repo = CaptchaRepository()
    for user in message.new_chat_members or []:
        key = f"{message.chat.id}:{user.id}"
        await repo.upsert(key, {"chat_id": message.chat.id, "user_id": user.id, "verified": False})
        await message.reply_text(
            f"{user.mention}, tap to verify.",
            reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("I am human", callback_data=f"captcha:{message.chat.id}:{user.id}")]]),
        )

@Client.on_callback_query(filters.regex(r"^captcha:"))
async def captcha_callback(_: Client, query: CallbackQuery) -> None:
    _, chat_id, user_id = query.data.split(":")
    if not query.from_user or query.from_user.id != int(user_id):
        return await query.answer("This captcha is not for you.", show_alert=True)
    await CaptchaRepository().upsert(f"{chat_id}:{user_id}", {"chat_id": int(chat_id), "user_id": int(user_id), "verified": True})
    await query.answer("Verified.", show_alert=False)
    if query.message:
        await query.message.edit_text("Captcha verified ✅")
