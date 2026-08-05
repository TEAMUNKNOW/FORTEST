"""afk repository."""
from __future__ import annotations
from datetime import datetime, UTC
from typing import Any
from .base import Repository

class AFKRepository(Repository):
    collection_name = "afk"

    async def ensure_indexes(self) -> None:
        await self.col.create_index("chat_id")
        await self.col.create_index("user_id")

    async def get(self, key: int | str) -> dict[str, Any] | None:
        return await self.col.find_one({"_id": key})

    async def upsert(self, key: int | str, data: dict[str, Any]) -> None:
        now = datetime.now(UTC)
        await self.col.update_one({"_id": key}, {"$set": {**data, "updated_at": now}, "$setOnInsert": {"created_at": now}}, upsert=True)

    async def delete(self, key: int | str) -> None:
        await self.col.delete_one({"_id": key})

    async def list_by_chat(self, chat_id: int, limit: int = 100) -> list[dict[str, Any]]:
        return await self.col.find({"chat_id": chat_id}).limit(limit).to_list(length=limit)

AfkRepository = AFKRepository
