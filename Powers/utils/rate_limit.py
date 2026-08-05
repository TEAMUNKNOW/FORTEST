"""In-memory token-bucket rate limiter."""
from __future__ import annotations
import asyncio, time
from collections import defaultdict, deque

class RateLimiter:
    def __init__(self, limit: int, window: int = 60) -> None:
        self.limit = limit; self.window = window
        self._events: dict[str, deque[float]] = defaultdict(deque)
        self._lock = asyncio.Lock()

    async def allow(self, key: str) -> bool:
        now = time.monotonic()
        async with self._lock:
            q = self._events[key]
            while q and q[0] <= now - self.window:
                q.popleft()
            if len(q) >= self.limit:
                return False
            q.append(now)
            return True
