"""Owner broadcast command."""
from __future__ import annotations
import asyncio
from pyrogram import Client
from pyrogram.errors import RPCError
from pyrogram.types import Message
from Powers.database.users import UsersRepository
from Powers.utils.decorators import command, owner_only

@Client.on_message(command("broadcast"))
@owner_only
async def broadcast(client: Client, message: Message) -> None:
    text = message.text.split(maxsplit=1)[1] if message.text and len(message.text.split()) > 1 else None
    if not text and not message.reply_to_message:
        return await message.reply_text("Usage: /broadcast text or reply to a message.")
    users = await UsersRepository().col.find({}, {"_id": 1}).to_list(length=None)
    sent = failed = 0
    status = await message.reply_text(f"Broadcasting to {len(users)} users…")
    for doc in users:
        try:
            if message.reply_to_message:
                await message.reply_to_message.copy(int(doc["_id"]))
            else:
                await client.send_message(int(doc["_id"]), text or "")
            sent += 1
            await asyncio.sleep(0.05)
        except RPCError:
            failed += 1
    await status.edit_text(f"Broadcast complete. Sent: `{sent}` Failed: `{failed}`")
