from fastapi import APIRouter, Cookie, Depends, HTTPException, Response
from pydantic import BaseModel

from backend.auth.authentication import authenticate_human
from backend.auth.sessions import create_session, delete_session, get_session
from backend.humans.registry import Human, get_human


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"],
)


class LoginRequest(BaseModel):
    human_id: str
    api_key: str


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


@router.post("/login")
def login(
    request: LoginRequest,
    response: Response,
):
    human = authenticate_human(
        request.human_id,
        request.api_key,
    )

    if human is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid human credentials",
        )

    session_token = create_session(human.human_id)

    response.set_cookie(
        key="session_token",
        value=session_token,
        httponly=True,
        secure=False,
        samesite="lax",
        max_age=8 * 60 * 60,
    )

    return {
        "status": "success",
        "human_id": human.human_id,
        "name": human.name,
    }


@router.get("/me")
def me(
    human: Human = Depends(get_current_human),
):
    return {
        "status": "success",
        "human_id": human.human_id,
        "name": human.name,
        "permissions": human.permissions,
    }


@router.post("/logout")
def logout(
    response: Response,
    session_token: str | None = Cookie(default=None),
):
    if session_token:
        delete_session(session_token)

    response.delete_cookie(
        key="session_token",
    )

    return {
        "status": "success",
    }