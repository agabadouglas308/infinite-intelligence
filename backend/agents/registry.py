from pydantic import BaseModel


class Agent(BaseModel):
    agent_id: str
    name: str
    status: str
    permissions: list[str]


AGENTS = {
    "zuko-001": Agent(
        agent_id="zuko-001",
        name="Zuko AI",
        status="active",
permissions=[
    "weather.read",
    "calendar.read",
    "email.send",
    "transfer_money",
    "audit.read",
],
       
    )
}


def get_agent(agent_id: str) -> Agent | None:
    return AGENTS.get(agent_id)


def is_agent_active(agent_id: str) -> bool:
    agent = get_agent(agent_id)

    if agent is None:
        return False

    return agent.status == "active"