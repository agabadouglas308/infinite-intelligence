from datetime import datetime, timezone
from typing import Any

from pydantic import BaseModel, Field


class AuditEvent(BaseModel):
    event_id: str

    event_type: str

    agent_id: str | None = None
    human_id: str | None = None

    action: str | None = None
    target: str | None = None

    risk_level: str | None = None

    details: dict[str, Any] = Field(default_factory=dict)

    timestamp: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )