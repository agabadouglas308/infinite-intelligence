from fastapi import APIRouter, Depends, HTTPException

from backend.agents.registry import Agent
from backend.auth.dependencies import get_authenticated_agent
from backend.audit.logger import AuditLogger
from backend.authorization.permissions import has_permission


router = APIRouter(
    prefix="/audit",
    tags=["Audit"],
)


audit_logger = AuditLogger()
@router.get("/events")
def get_audit_events(
    agent: Agent = Depends(get_authenticated_agent),
):
    if not has_permission(agent, "audit.read"):
        raise HTTPException(
            status_code=403,
            detail="Audit access denied",
        )

    events = audit_logger.get_events()

    return {
        "status": "success",
        "count": len(events),
        "events": events,
    }


    return {
        "status": "success",
        "count": len(audit_logger.get_events()),
        "events": audit_logger.get_events(),
    }