from fastapi import APIRouter, HTTPException

from backend.agents.registry import get_agent


router = APIRouter(
    prefix="/agents",
    tags=["Agents"],
)


@router.get("/{agent_id}")
def get_agent_identity(agent_id: str):
    agent = get_agent(agent_id)

    if agent is None:
        raise HTTPException(
            status_code=404,
            detail="Agent not registered",
        )

    return agent