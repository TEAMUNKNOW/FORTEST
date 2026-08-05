"""Environment-backed configuration."""
from __future__ import annotations
from functools import lru_cache
from pathlib import Path
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    """Runtime settings loaded from environment or .env."""
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")
    api_id: int = Field(alias="API_ID")
    api_hash: str = Field(alias="API_HASH")
    bot_token: str | None = Field(default=None, alias="BOT_TOKEN")
    session_string: str | None = Field(default=None, alias="SESSION_STRING")
    mongo_uri: str = Field(default="mongodb://mongo:27017", alias="MONGO_URI")
    mongo_db: str = Field(default="powers", alias="MONGO_DB")
    app_name: str = Field(default="Powers", alias="APP_NAME")
    command_prefixes: str = Field(default="/ ! .", alias="COMMAND_PREFIXES")
    owners: str = Field(default="", alias="OWNER_IDS")
    log_level: str = Field(default="INFO", alias="LOG_LEVEL")
    log_file: Path = Field(default=Path("logs/powers.log"), alias="LOG_FILE")
    plugins_package: str = Field(default="Powers.plugins", alias="PLUGINS_PACKAGE")
    rate_limit_per_minute: int = Field(default=30, alias="RATE_LIMIT_PER_MINUTE")
    cache_ttl_seconds: int = Field(default=300, alias="CACHE_TTL_SECONDS")
    openai_api_key: str | None = Field(default=None, alias="OPENAI_API_KEY")
    weather_api_key: str | None = Field(default=None, alias="WEATHER_API_KEY")

    @property
    def prefixes(self) -> list[str]:
        return [p.strip() for p in self.command_prefixes.split() if p.strip()]

    @property
    def owner_ids(self) -> set[int]:
        return {int(x) for x in self.owners.replace(",", " ").split() if x.strip().lstrip("-").isdigit()}

@lru_cache
def get_settings() -> Settings:
    return Settings()  # type: ignore[call-arg]
