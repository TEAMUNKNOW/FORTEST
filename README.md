# Powers

Powers is a production-oriented asynchronous Telegram UserBot/Group Management framework built with Python 3.11+, Pyrogram, asyncio and MongoDB/Motor.

## Features

- Async Pyrogram architecture with automatic plugin discovery.
- Motor MongoDB repositories for users, groups, warns, filters, greetings, AFK, captcha, blacklist, notes and settings.
- CallbackQuery support, inline keyboards, command aliases, decorators, admin/owner checks, rate limiting, TTL cache and FloodWait-aware retry helper.
- Rotating file logging, Docker Compose deployment, environment-driven configuration and scalable package layout.
- Plugin categories for moderation, admin tools, welcome/goodbye, filters, notes, AFK, anti-spam, anti-link, captcha, night mode, downloaders, AI, OCR, PDF, QR, search/Wikipedia/weather, sticker tools, broadcast, utilities, fun and developer commands.

## Quick start

```bash
cp .env.example .env
# Fill API_ID, API_HASH and either BOT_TOKEN or SESSION_STRING
make install
make run
```

## Docker

```bash
cp .env.example .env
# edit .env
docker compose up --build
```

## Configuration

| Variable | Description |
| --- | --- |
| `API_ID` / `API_HASH` | Telegram API credentials from my.telegram.org. |
| `BOT_TOKEN` | Bot token for bot mode. |
| `SESSION_STRING` | Pyrogram user session string for userbot mode. |
| `MONGO_URI` | MongoDB connection string. |
| `MONGO_DB` | Database name. |
| `OWNER_IDS` | Space/comma separated owner user IDs. |
| `COMMAND_PREFIXES` | Command prefixes, default `/ ! .`. |
| `OPENAI_API_KEY` | Optional key for AI integrations. |
| `WEATHER_API_KEY` | Optional key for weather integrations. |

## Extending plugins

Create a new module anywhere under `Powers/plugins/`. The loader imports every module recursively, so standard `@Client.on_message(...)` and `@Client.on_callback_query(...)` handlers are registered automatically.

## Safety notes

Some high-cost external features are intentionally exposed as provider-ready command modules so production deployments can attach their preferred API keys and compliance policies without changing the framework core.
