from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel

from backend.auth.dependencies import get_authenticated_human
from backend.humans.registry import Human
from backend.services.governance import approval_manager


router = APIRouter(
    prefix="/approvals",
    tags=["Approvals"],
)


class ApprovalDecision(BaseModel):
    human_id: str


class RejectionDecision(BaseModel):
    human_id: str
    reason: str


@router.get("/{request_id}")
def get_approval(request_id: str):
    approval = approval_manager.get_request(request_id)

    if approval is None:
        raise HTTPException(
            status_code=404,
            detail="Approval request not found",
        )

    return approval


@router.post("/{request_id}/approve")
def approve_request(
    request_id: str,
    decision: ApprovalDecision,
    human: Human = Depends(get_authenticated_human),
):
    if decision.human_id != human.human_id:
        raise HTTPException(
            status_code=403,
            detail="Human identity does not match authenticated user",
        )

    try:
        approval = approval_manager.approve_request(
            request_id=request_id,
            human_id=human.human_id,
        )

        return {
            "status": "approved",
            "approval": approval,
        }

    except ValueError as exc:
        raise HTTPException(
            status_code=400,
            detail=str(exc),
        )


@router.post("/{request_id}/reject")
def reject_request(
    request_id: str,
    decision: RejectionDecision,
    human: Human = Depends(get_authenticated_human),
):
    if decision.human_id != human.human_id:
        raise HTTPException(
            status_code=403,
            detail="Human identity does not match authenticated user",
        )

    try:
        approval = approval_manager.reject_request(
            request_id=request_id,
            human_id=human.human_id,
            reason=decision.reason,
        )

        return {
            "status": "rejected",
            "approval": approval,
        }

    except ValueError as exc:
        raise HTTPException(
            status_code=400,
            detail=str(exc),
        )