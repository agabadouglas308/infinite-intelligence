from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel

from backend.agents.registry import Agent
from backend.auth.dependencies import get_authenticated_agent
from backend.services.governance import (
    approval_manager,
    execution_service,
)


router = APIRouter(
    prefix="/execution",
    tags=["Execution"],
)


class ExecutionRequest(BaseModel):
    action: str
    target: str


@router.post("/{request_id}")
def execute_approved_action(
    request_id: str,
    request: ExecutionRequest,
    agent: Agent = Depends(get_authenticated_agent),
):
    approval = approval_manager.get_request(request_id)

    if approval is None:
        raise HTTPException(
            status_code=404,
            detail="Approval request not found",
        )

    # The agent requesting execution must be the agent
    # that originally created the approval request.
    if approval.agent_id != agent.agent_id:
        raise HTTPException(
            status_code=403,
            detail="Agent does not own this approval request",
        )

    try:
        result = execution_service.execute(
            request_id=request_id,
            action=request.action,
            target=request.target,
        )

        return result

    except PermissionError as exc:
        raise HTTPException(
            status_code=403,
            detail=str(exc),
        )