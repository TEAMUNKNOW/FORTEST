from __future__ import annotations
from pyrogram import Client, filters
from pyrogram.types import Message
from Powers.database.groups import GroupsRepository
from Powers.database.users import UsersRepository

@Client.on_message(filters.all, group=-10)
async def track(_: Client, message: Message) -> None:
    if message.from_user:
        await UsersRepository().upsert(message.from_user.id, {"first_name": message.from_user.first_name, "username": message.from_user.username})
    if message.chat:
        await GroupsRepository().upsert(message.chat.id, {"title": message.chat.title or message.chat.first_name or "", "username": message.chat.username})
