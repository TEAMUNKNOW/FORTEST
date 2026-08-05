"""Environment configuration for Powers."""
from __future__ import annotations

from functools import lru_cache
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Validated application settings loaded from environment variables."""

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    api_id: int = Field(..., alias="API_ID")
    api_hash: str = Field(..., alias="API_HASH")
    session_string: str = Field(..., alias="SESSION_STRING")
    bot_token: str | None = Field(default=None, alias="BOT_TOKEN")
    mongo_uri: str = Field("mongodb://mongo:27017", alias="MONGO_URI")
    mongo_db: str = Field("powers", alias="MONGO_DB")
    log_level: str = Field("INFO", alias="LOG_LEVEL")
    command_prefixes: str = Field("!,.,/", alias="COMMAND_PREFIXES")
    owner_ids: str = Field("", alias="OWNER_IDS")
    sudo_ids: str = Field("", alias="SUDO_IDS")
    plugins_package: str = Field("Powers.plugins", alias="PLUGINS_PACKAGE")
    rate_limit_seconds: float = Field(1.0, alias="RATE_LIMIT_SECONDS")
    cache_ttl_seconds: int = Field(300, alias="CACHE_TTL_SECONDS")
    max_retries: int = Field(3, alias="MAX_RETRIES")

    @property
    def prefixes(self) -> list[str]:
        return [p.strip() for p in self.command_prefixes.split(",") if p.strip()]

    @staticmethod
    def _ids(raw: str) -> set[int]:
        return {int(x.strip()) for x in raw.split(",") if x.strip().lstrip("-").isdigit()}

    @property
    def owners(self) -> set[int]:
        return self._ids(self.owner_ids)

    @property
    def sudoers(self) -> set[int]:
        return self._ids(self.sudo_ids) | self.owners


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Return cached settings instance."""
    return Settings()  # type: ignore[call-arg]
