from fastapi import APIRouter, Depends, HTTPException

from backend.auth.dependencies import get_current_human
from backend.audit.logger import AuditLogger
from backend.humans.registry import Human, human_has_permission
from backend.agents.registry import AGENTS
from backend.services.governance import approval_manager


router = APIRouter(
    prefix="/dashboard",
    tags=["Dashboard"],
)


audit_logger = AuditLogger()


@router.get("/summary")
def get_dashboard_summary(
    human: Human = Depends(get_current_human),
):
    if not human_has_permission(human, "dashboard.read"):
        raise HTTPException(
            status_code=403,
            detail="Dashboard access denied",
        )

    audit_events = audit_logger.get_events()

    pending_approvals = 0

    for approval in approval_manager.list_requests():
        if approval.status == "pending":
            pending_approvals += 1

    return {
        "status": "success",
        "agents": len(AGENTS),
        "pending_approvals": pending_approvals,
        "audit_events": len(audit_events),
    }