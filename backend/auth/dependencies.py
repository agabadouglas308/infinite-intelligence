from fastapi import Cookie
from fastapi import Header, HTTPException


from backend.auth.authentication import (
    authenticate_agent,
    authenticate_human,
)
from backend.humans.registry import Human, get_human
from backend.auth.sessions import get_session

def get_authenticated_agent(
    x_agent_id: str | None = Header(default=None),
    authorization: str | None = Header(default=None),
):
    if x_agent_id is None:
        raise HTTPException(
            status_code=401,
            detail="Agent identity required",
        )

    if authorization is None:
        raise HTTPException(
            status_code=401,
            detail="Authentication required",
        )

    if not authorization.startswith("Bearer "):
        raise HTTPException(
            status_code=401,
            detail="Invalid authentication format",
        )

    api_key = authorization.removeprefix("Bearer ").strip()

    agent = authenticate_agent(
        x_agent_id,
        api_key,
    )

    if agent is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid agent credentials",
        )

    return agent


def get_authenticated_human(
    x_human_id: str | None = Header(default=None),
    authorization: str | None = Header(default=None),
):
    if x_human_id is None:
        raise HTTPException(
            status_code=401,
            detail="Human identity required",
        )

    if authorization is None:
        raise HTTPException(
            status_code=401,
            detail="Authentication required",
        )

    if not authorization.startswith("Bearer "):
        raise HTTPException(
            status_code=401,
            detail="Invalid authentication format",
        )

    api_key = authorization.removeprefix("Bearer ").strip()

    human = authenticate_human(
        x_human_id,
        api_key,
    )

    if human is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid human credentials",
        )

    return human
def get_current_human(
    session_token: str | None = Cookie(default=None),
) -> Human:
    if not session_token:
        raise HTTPException(
            status_code=401,
            detail="Not authenticated",
        )

    human_id = get_session(session_token)

    if human_id is None:
        raise HTTPException(
            status_code=401,
            detail="Session expired or invalid",
        )

    human = get_human(human_id)

    if human is None or human.status != "active":
        raise HTTPException(
            status_code=401,
            detail="Human account unavailable",
        )

    return human