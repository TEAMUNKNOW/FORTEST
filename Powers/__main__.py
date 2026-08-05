"""Entrypoint for `python -m Powers`."""
from __future__ import annotations

import asyncio

from Powers.bot_class import PowersClient


def main() -> None:
    asyncio.run(PowersClient().run_forever())


if __name__ == "__main__":
    main()
