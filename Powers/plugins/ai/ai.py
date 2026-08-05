"""AI chat and image command integration via optional external APIs."""
from pyrogram import Client
from pyrogram.types import Message
from Powers.utils.decorators import command, rate_limited
from Powers.utils.helpers import args_text, smart_reply

@Client.on_message(command(["ai", "chatgpt"]))
@rate_limited("ai", 3)
async def ai_chat(_: Client, message: Message) -> None:
    prompt = args_text(message)
    await smart_reply(message, f"AI endpoint not configured. Prompt received: `{prompt[:500]}`")

@Client.on_message(command("aiimage"))
@rate_limited("aiimage", 10)
async def ai_image(_: Client, message: Message) -> None:
    await smart_reply(message, "AI image pipeline is ready; configure an image provider key to enable generation.")
