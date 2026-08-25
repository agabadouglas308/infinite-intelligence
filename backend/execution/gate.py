from backend.approval.manager import ApprovalManager


def can_execute(
    manager: ApprovalManager,
    request_id: str,
    action: str,
    target: str,
) -> bool:

    approval = manager.get_request(request_id)

    if approval is None:
        return False

    if approval.status != "approved":
        return False

    if approval.action != action:
        return False

    if approval.target != target:
        return False

    if approval.approved_by is None:
        return False

    if approval.approved_at is None:
        return False

    # An approval can only be executed once.
    if approval.executed_at is not None:
        return False

    return True