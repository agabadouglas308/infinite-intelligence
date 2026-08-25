import secrets
from datetime import datetime, timedelta, timezone


SESSION_DURATION = timedelta(hours=8)

_sessions: dict[str, dict] = {}


def create_session(human_id: str) -> str:
    token = secrets.token_urlsafe(32)

    _sessions[token] = {
        "human_id": human_id,
        "expires_at": datetime.now(timezone.utc) + SESSION_DURATION,
    }

    return token


def get_session(token: str) -> str | None:
    session = _sessions.get(token)

    if session is None:
        return None

    if datetime.now(timezone.utc) >= session["expires_at"]:
        _sessions.pop(token, None)
        return None

    return session["human_id"]


def delete_session(token: str) -> None:
    _sessions.pop(token, None)