from pydantic import BaseModel


class Human(BaseModel):
    human_id: str
    name: str
    status: str
    permissions: list[str]


HUMANS = {
    "human-001": Human(
        human_id="human-001",
        name="Authorized Operator",
        status="active",
permissions=[
    "dashboard.read",
    "approve.standard",
    "approve.sensitive",
],
        
    ),
}


def get_human(human_id: str) -> Human | None:
    return HUMANS.get(human_id)


def is_human_active(human: Human) -> bool:
    return human.status == "active"


def human_has_permission(
    human: Human,
    permission: str,
) -> bool:
    return permission in human.permissions