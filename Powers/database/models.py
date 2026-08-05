"""Feature-specific database repositories."""
from __future__ import annotations

from typing import Any

from Powers.database.base import Repository, utcnow


class Users(Repository):
    collection_name = "users"

    async def touch(self, user_id: int, data: dict[str, Any]) -> None:
        await self.upsert(user_id, data)


class Groups(Repository):
    collection_name = "groups"

    async def touch(self, chat_id: int, title: str | None = None) -> None:
        await self.upsert(chat_id, {"title": title})


class Warns(Repository):
    collection_name = "warns"

    async def add(self, chat_id: int, user_id: int, reason: str) -> int:
        key = f"{chat_id}:{user_id}"
        doc = await self.get(key, {"count": 0, "reasons": []}) or {"count": 0, "reasons": []}
        doc["count"] = int(doc.get("count", 0)) + 1
        doc.setdefault("reasons", []).append({"reason": reason, "at": utcnow()})
        await self.upsert(key, doc)
        return doc["count"]

    async def reset(self, chat_id: int, user_id: int) -> None:
        await self.delete(f"{chat_id}:{user_id}")


class KeyedChatRepository(Repository):
    async def set_item(self, chat_id: int, name: str, value: Any) -> None:
        await self.upsert(f"{chat_id}:{name.lower()}", {"chat_id": chat_id, "name": name.lower(), "value": value})

    async def get_item(self, chat_id: int, name: str) -> Any:
        doc = await self.get(f"{chat_id}:{name.lower()}")
        return doc.get("value") if doc else None

    async def remove_item(self, chat_id: int, name: str) -> None:
        await self.delete(f"{chat_id}:{name.lower()}")


class Filters(KeyedChatRepository):
    collection_name = "filters"


class Notes(KeyedChatRepository):
    collection_name = "notes"


class Greetings(Repository):
    collection_name = "greetings"


class AFK(Repository):
    collection_name = "afk"


class Captcha(Repository):
    collection_name = "captcha"


class Blacklist(KeyedChatRepository):
    collection_name = "blacklist"


class Settings(Repository):
    collection_name = "settings"
