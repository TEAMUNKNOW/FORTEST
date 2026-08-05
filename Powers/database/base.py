"""Motor database connection and base repository helpers."""
from __future__ import annotations

from collections.abc import Mapping
from datetime import UTC, datetime
from typing import Any

from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorCollection, AsyncIOMotorDatabase

from Powers.vars import get_settings

_client: AsyncIOMotorClient[Any] | None = None
_db: AsyncIOMotorDatabase[Any] | None = None


def get_client() -> AsyncIOMotorClient[Any]:
    global _client
    if _client is None:
        settings = get_settings()
        _client = AsyncIOMotorClient(settings.mongo_uri, serverSelectionTimeoutMS=5000, uuidRepresentation="standard")
    return _client


def get_db() -> AsyncIOMotorDatabase[Any]:
    global _db
    if _db is None:
        _db = get_client()[get_settings().mongo_db]
    return _db


async def close_db() -> None:
    global _client, _db
    if _client is not None:
        _client.close()
    _client = None
    _db = None


def utcnow() -> datetime:
    return datetime.now(UTC)


class Repository:
    """Common CRUD helper used by feature stores."""

    collection_name: str

    def __init__(self) -> None:
        self.collection: AsyncIOMotorCollection[Any] = get_db()[self.collection_name]

    async def ensure_indexes(self) -> None:
        await self.collection.create_index("_id", unique=True)

    async def get(self, key: Any, default: dict[str, Any] | None = None) -> dict[str, Any] | None:
        return await self.collection.find_one({"_id": key}) or default

    async def upsert(self, key: Any, data: Mapping[str, Any]) -> None:
        payload = dict(data) | {"updated_at": utcnow()}
        await self.collection.update_one({"_id": key}, {"$set": payload, "$setOnInsert": {"created_at": utcnow()}}, upsert=True)

    async def delete(self, key: Any) -> None:
        await self.collection.delete_one({"_id": key})
