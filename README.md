# Powers Telegram UserBot Framework

Powers is a production-oriented, fully asynchronous Telegram UserBot/group-management framework for Python 3.11+ built on Pyrogram and Motor.

## Highlights

- Async Pyrogram architecture with automatic plugin discovery.
- MongoDB persistence through Motor repositories for users, groups, warns, filters, greetings, AFK, captcha, blacklist, notes and settings.
- Modular plugin categories for moderation, admin tools, welcome/goodbye, filters, notes, AFK, anti-spam, anti-link, captcha, night mode, downloaders, AI, OCR/PDF/QR, search, Wikipedia, weather, translate, sticker tools, broadcast, utilities, fun and developer commands.
- CallbackQuery support, inline keyboards, command aliases, permission guards, retry/FloodWait handling, rate limiting, TTL cache and rotating file logs.
- Docker, docker-compose, Makefile and `.env`-based configuration.

## Quick start

```bash
cp .env.example .env
# Fill API_ID, API_HASH, SESSION_STRING and OWNER_IDS
make install
make run
```

## Docker

```bash
cp .env.example .env
# Fill secrets
docker compose up --build -d
```

## Project layout

```text
Powers/
  __main__.py       # runtime entrypoint
  bot_class.py      # Pyrogram client and plugin loader
  vars.py           # validated environment settings
  supports.py       # logging, cache, retry and sudo guards
  database/         # Motor repositories
  utils/            # decorators and helpers
  plugins/          # auto-discovered plugin modules
```

## Environment variables

| Variable | Required | Description |
| --- | --- | --- |
| `API_ID` | yes | Telegram API ID from my.telegram.org. |
| `API_HASH` | yes | Telegram API hash. |
| `SESSION_STRING` | yes | Pyrogram user session string. |
| `BOT_TOKEN` | no | Optional bot token for bot-mode companion usage. |
| `MONGO_URI` | no | MongoDB connection URI. |
| `OWNER_IDS` | yes | Comma-separated Telegram user IDs allowed to use developer/broadcast commands. |

## Extending plugins

Add any `.py` file under `Powers/plugins/`. The loader imports modules recursively, and handlers registered with `@Client.on_message` or `@Client.on_callback_query` become active automatically.
