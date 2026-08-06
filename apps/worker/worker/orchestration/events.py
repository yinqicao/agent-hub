"""Normalized runtime events emitted by the harness and consumed through SSE."""

import json
from dataclasses import asdict, dataclass
from datetime import UTC, datetime
from typing import Any, Protocol


@dataclass(frozen=True, slots=True)
class RunEvent:
    run_id: str
    type: str
    data: dict[str, Any]
    occurred_at: str

    @classmethod
    def create(cls, run_id: str, event_type: str, data: dict[str, Any]) -> "RunEvent":
        return cls(run_id=run_id, type=event_type, data=data, occurred_at=datetime.now(UTC).isoformat())

    def as_dict(self) -> dict[str, Any]:
        return asdict(self)


class EventPublisher(Protocol):
    async def publish(self, event: RunEvent) -> None: ...


class RedisEventPublisher:
    """Publishes each run to an isolated Redis channel for the API SSE bridge."""

    def __init__(self, client: Any, channel_prefix: str = "agent-hub:runs") -> None:
        self.client = client
        self.channel_prefix = channel_prefix

    async def publish(self, event: RunEvent) -> None:
        channel = f"{self.channel_prefix}:{event.run_id}"
        await self.client.publish(channel, json.dumps(event.as_dict(), default=str))


class InMemoryEventPublisher:
    """Useful for tests and local execution before Redis is configured."""

    def __init__(self) -> None:
        self.events: list[RunEvent] = []

    async def publish(self, event: RunEvent) -> None:
        self.events.append(event)
