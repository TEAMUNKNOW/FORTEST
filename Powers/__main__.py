"""Entrypoint: python -m Powers."""
from __future__ import annotations
import asyncio, logging
from Powers.bot_class import PowersBot
from Powers.vars import get_settings

async def main() -> None:
    bot = PowersBot(get_settings())
    try:
        await bot.start_framework()
    finally:
        if bot.is_connected:
            await bot.stop_framework()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logging.getLogger(__name__).info("Interrupted")
