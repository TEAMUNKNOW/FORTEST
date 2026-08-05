"""AI chat and image commands using OpenAI-compatible HTTP APIs."""
from __future__ import annotations
import httpx
from pyrogram import Client
from pyrogram.types import Message
from Powers.utils.decorators import command
from Powers.vars import get_settings

@Client.on_message(command(["ai", "ask"]))
async def ai_chat(_: Client, message: Message) -> None:
    settings = get_settings()
    if not settings.openai_api_key:
        return await message.reply_text("AI is disabled: set OPENAI_API_KEY in .env.")
    prompt = message.text.split(maxsplit=1)[1] if message.text and len(message.text.split()) > 1 else "Say hello."
    headers = {"Authorization": f"Bearer {settings.openai_api_key}"}
    payload = {"model": "gpt-4o-mini", "messages": [{"role": "user", "content": prompt}], "temperature": 0.7}
    async with httpx.AsyncClient(timeout=45) as client:
        res = await client.post("https://api.openai.com/v1/chat/completions", headers=headers, json=payload)
    if res.status_code >= 400:
        return await message.reply_text(f"AI request failed: `{res.status_code}`")
    await message.reply_text(res.json()["choices"][0]["message"]["content"][:4096])

@Client.on_message(command("image"))
async def ai_image(_: Client, message: Message) -> None:
    settings = get_settings()
    if not settings.openai_api_key:
        return await message.reply_text("AI images are disabled: set OPENAI_API_KEY in .env.")
    prompt = message.text.split(maxsplit=1)[1] if message.text and len(message.text.split()) > 1 else "Telegram bot mascot"
    headers = {"Authorization": f"Bearer {settings.openai_api_key}"}
    payload = {"model": "gpt-image-1", "prompt": prompt, "size": "1024x1024"}
    async with httpx.AsyncClient(timeout=90) as client:
        res = await client.post("https://api.openai.com/v1/images/generations", headers=headers, json=payload)
    if res.status_code >= 400:
        return await message.reply_text(f"Image request failed: `{res.status_code}`")
    data = res.json()["data"][0]
    await message.reply_text(data.get("url") or "Image generated; this API account returned binary/base64 output.")
