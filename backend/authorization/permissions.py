from backend.agents.registry import Agent


def has_permission(agent: Agent, action: str) -> bool:
    return action in agent.permissions