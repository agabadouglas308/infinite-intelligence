from datetime import datetime, timezone
from typing import Any

from pydantic import BaseModel, Field


class ApprovalRequest(BaseModel):
    request_id: str
    agent_id: str
    action: str
    target: str
    parameters: dict[str, Any] = Field(default_factory=dict)

    risk_level: str
    reason: str

    status: str = "pending"

    requested_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )

    approved_by: str | None = None
    approved_at: datetime | None = None
    rejection_reason: str | None = None

    executed_at: datetime | None = None