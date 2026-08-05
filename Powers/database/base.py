"""MongoDB connection and collection base classes."""
from __future__ import annotations
from typing import Any
from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorCollection, AsyncIOMotorDatabase

class Mongo:
    client: AsyncIOMotorClient[Any] | None = None
    db: AsyncIOMotorDatabase[Any] | None = None

    @classmethod
    async def connect(cls, uri: str, db_name: str) -> None:
        cls.client = AsyncIOMotorClient(uri, uuidRepresentation="standard", serverSelectionTimeoutMS=8000)
        await cls.client.admin.command("ping")
        cls.db = cls.client[db_name]

    @classmethod
    async def close(cls) -> None:
        if cls.client:
            cls.client.close()

class Repository:
    collection_name: str
    @property
    def col(self) -> AsyncIOMotorCollection[Any]:
        if Mongo.db is None:
            raise RuntimeError("MongoDB is not connected")
        return Mongo.db[self.collection_name]
