from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field

from backend.agents.registry import Agent
from backend.auth.dependencies import get_authenticated_agent
from backend.authorization.permissions import has_permission
from backend.policy.engine import evaluate_policy
from backend.risk.engine import classify_risk
from backend.services.governance import approval_manager


router = APIRouter(
    prefix="/actions",
    tags=["Actions"],
)


class ActionRequest(BaseModel):
    agent_id: str
    action: str
    target: str
    parameters: dict = Field(default_factory=dict)


@router.post("/request")
def request_action(
    request: ActionRequest,
    agent: Agent = Depends(get_authenticated_agent),
):
    # 1. Authorization
    if not has_permission(agent, request.action):
        raise HTTPException(
            status_code=403,
            detail="Agent does not have permission for this action",
        )

    # 2. Policy evaluation
    policy_result = evaluate_policy(
        agent,
        request.action,
    )

    if not policy_result["allowed"]:
        raise HTTPException(
            status_code=403,
            detail=policy_result["reason"],
        )

    # 3. Risk classification
    risk_result = classify_risk(
        request.action,
        request.target,
        request.parameters,
    )

    risk_level = risk_result["level"]

    # 4. Determine whether human approval is required
    requires_approval = (
        policy_result["requires_human_approval"]
        or risk_level in {"HIGH", "CRITICAL"}
    )

    # 5. Create HITL approval request
    if requires_approval:
        approval = approval_manager.create_request(
            agent_id=agent.agent_id,
            action=request.action,
            target=request.target,
            parameters=request.parameters,
            risk_level=risk_level,
            reason="Human approval required by governance policy",
        )

        return {
            "status": "approval_required",
            "agent_id": agent.agent_id,
            "agent_name": agent.name,
            "action": request.action,
            "target": request.target,
            "parameters": request.parameters,
            "policy": policy_result,
            "risk": risk_result,
            "approval": {
                "request_id": approval.request_id,
                "status": approval.status,
                "risk_level": approval.risk_level,
                "reason": approval.reason,
            },
        }

    # 6. Low/medium-risk action
    return {
        "status": "governed",
        "agent_id": agent.agent_id,
        "agent_name": agent.name,
        "action": request.action,
        "target": request.target,
        "parameters": request.parameters,
        "policy": policy_result,
        "risk": risk_result,
    }