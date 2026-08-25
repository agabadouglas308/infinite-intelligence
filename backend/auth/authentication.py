import os
import secrets

from dotenv import load_dotenv

from backend.agents.registry import get_agent
from backend.humans.registry import get_human


load_dotenv()


ZUKO_API_KEY = os.getenv("ZUKO_API_KEY")
HUMAN_API_KEY = os.getenv("HUMAN_API_KEY")


def validate_api_key(api_key: str) -> bool:
    if not ZUKO_API_KEY:
        return False

    return secrets.compare_digest(
        api_key,
        ZUKO_API_KEY,
    )


def authenticate_agent(
    agent_id: str,
    api_key: str,
):
    if not validate_api_key(api_key):
        return None

    agent = get_agent(agent_id)

    if agent is None:
        return None

    if agent.status != "active":
        return None

    return agent


def validate_human_api_key(
    api_key: str,
) -> bool:

    if not HUMAN_API_KEY:
        return False

    return secrets.compare_digest(
        api_key,
        HUMAN_API_KEY,
    )


def authenticate_human(
    human_id: str,
    api_key: str,
):
    if not validate_human_api_key(api_key):
        return None

    human = get_human(human_id)

    if human is None:
        return None

    if human.status != "active":
        return None

    return human