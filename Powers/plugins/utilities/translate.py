"""Translation command."""
from __future__ import annotations
from deep_translator import GoogleTranslator
from pyrogram import Client
from pyrogram.types import Message
from Powers.utils.decorators import command

@Client.on_message(command(["tr", "translate"]))
async def translate(_: Client, message: Message) -> None:
    if len(message.command) < 3 and not message.reply_to_message:
        return await message.reply_text("Usage: /tr <target-lang> <text> or reply with /tr <target-lang>.")
    target = message.command[1]
    text = message.text.split(maxsplit=2)[2] if len(message.command) >= 3 else (message.reply_to_message.text or "")
    translated = GoogleTranslator(source="auto", target=target).translate(text)
    await message.reply_text(translated[:4096])
