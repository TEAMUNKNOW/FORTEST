"""Developer diagnostics."""
import os, platform
from pyrogram import Client
from pyrogram.types import Message
from Powers.supports import require_sudo
from Powers.utils.decorators import command, rate_limited
from Powers.utils.helpers import smart_reply

@Client.on_message(command(["sysinfo", "logs"]))
@rate_limited("dev")
@require_sudo
async def sysinfo(_: Client, message: Message) -> None:
    await smart_reply(message, f"Python: `{platform.python_version()}`\nPID: `{os.getpid()}`\nOS: `{platform.platform()}`")
