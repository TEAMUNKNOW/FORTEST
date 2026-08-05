from __future__ import annotations
import os, sys
from pyrogram import Client
from pyrogram.types import Message
from Powers.utils.decorators import command, owner_only

@Client.on_message(command("sysinfo"))
@owner_only
async def sysinfo(_: Client, message: Message) -> None:
    await message.reply_text(f"Python: `{sys.version.split()[0]}`\nPID: `{os.getpid()}`")
