from collections import defaultdict, deque
from time import time

from fastapi import HTTPException, Request


class InMemoryRateLimiter:
    def __init__(self, requests_per_minute: int = 60):
        self.requests_per_minute = requests_per_minute
        self._events: dict[str, deque] = defaultdict(deque)

    def check(self, request: Request) -> None:
        key = request.client.host if request.client else "unknown"
        now = time()
        events = self._events[key]
        while events and now - events[0] > 60:
            events.popleft()
        if len(events) >= self.requests_per_minute:
            raise HTTPException(status_code=429, detail="Rate limit exceeded")
        events.append(now)
