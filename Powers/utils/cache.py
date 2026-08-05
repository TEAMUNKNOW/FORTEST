"""Tiny async-safe TTL cache."""
from __future__ import annotations
import asyncio, time
from typing import Generic, TypeVar
K = TypeVar("K"); V = TypeVar("V")

class TTLCache(Generic[K, V]):
    def __init__(self, ttl: int = 300) -> None:
        self.ttl = ttl
        self._data: dict[K, tuple[float, V]] = {}
        self._lock = asyncio.Lock()

    async def get(self, key: K) -> V | None:
        async with self._lock:
            item = self._data.get(key)
            if not item:
                return None
            expires, value = item
            if expires < time.monotonic():
                self._data.pop(key, None)
                return None
            return value

    async def set(self, key: K, value: V, ttl: int | None = None) -> None:
        async with self._lock:
            self._data[key] = (time.monotonic() + (ttl or self.ttl), value)

    async def delete(self, key: K) -> None:
        async with self._lock:
            self._data.pop(key, None)
