from backend.agents.registry import Agent


SENSITIVE_ACTIONS = {
    "transfer_money",
    "access_sensitive_data",
    "delete_data",
}


def requires_human_approval(action: str) -> bool:
    return action in SENSITIVE_ACTIONS


def evaluate_policy(agent: Agent, action: str) -> dict:
    if requires_human_approval(action):
        return {
            "allowed": True,
            "requires_human_approval": True,
            "reason": "Sensitive action requires human approval",
        }

    return {
        "allowed": True,
        "requires_human_approval": False,
        "reason": "Action does not require human approval",
    }