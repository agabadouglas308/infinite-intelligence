from datetime import datetime, timezone
from uuid import uuid4

from backend.approval.models import ApprovalRequest
from backend.approval.repository import ApprovalRepository
from backend.audit.logger import AuditLogger
from backend.audit.models import AuditEvent
from backend.humans.registry import (
    get_human,
    is_human_active,
    human_has_permission,
)


class ApprovalManager:

    def __init__(
        self,
        audit_logger: AuditLogger | None = None,
        repository: ApprovalRepository | None = None,
    ):
        self._repository = repository or ApprovalRepository()
        self._audit_logger = audit_logger or AuditLogger()

    def create_request(
        self,
        agent_id: str,
        action: str,
        target: str,
        parameters: dict,
        risk_level: str,
        reason: str,
    ) -> ApprovalRequest:

        request_id = f"APR-{uuid4().hex[:8].upper()}"

        approval = ApprovalRequest(
            request_id=request_id,
            agent_id=agent_id,
            action=action,
            target=target,
            parameters=parameters,
            risk_level=risk_level,
            reason=reason,
        )

        self._repository.save(approval)

        self._audit_logger.log(
            AuditEvent(
                event_id=f"AUDIT-{uuid4().hex[:8].upper()}",
                event_type="approval_requested",
                agent_id=agent_id,
                action=action,
                target=target,
                risk_level=risk_level,
                details={
                    "request_id": request_id,
                    "reason": reason,
                    "parameters": parameters,
                },
            )
        )

        return approval

    def get_request(
        self,
        request_id: str,
    ) -> ApprovalRequest | None:

        return self._repository.get(request_id)
    def mark_executed(
        self,
        request_id: str,
    ) -> ApprovalRequest:

        approval = self._repository.get(request_id)

        if approval is None:
            raise ValueError(
                "Approval request not found"
            )

        if approval.status != "approved":
            raise ValueError(
                "Approval request is not approved"
            )

        if approval.executed_at is not None:
            raise ValueError(
                "Approval request has already been executed"
            )

        approval.executed_at = datetime.now(timezone.utc)

        self._repository.save(approval)

        return approval


    def list_requests(self) -> list[ApprovalRequest]:

        return self._repository.list_all()

    def approve_request(
        self,
        request_id: str,
        human_id: str,
    ) -> ApprovalRequest:

        approval = self._repository.get(request_id)

        if approval is None:
            raise ValueError(
                "Approval request not found"
            )

        if approval.status != "pending":
            raise ValueError(
                "Approval request is no longer pending"
            )

        human = get_human(human_id)

        if human is None:
            raise ValueError(
                "Human is not registered"
            )

        if not is_human_active(human):
            raise ValueError(
                "Human account is not active"
            )

        required_permission = "approve.standard"

        if approval.risk_level in {
            "HIGH",
            "CRITICAL",
        }:
            required_permission = "approve.sensitive"

        if not human_has_permission(
            human,
            required_permission,
        ):
            raise ValueError(
                "Human does not have permission to approve this request"
            )

        approval.status = "approved"
        approval.approved_by = human_id
        approval.approved_at = datetime.now(timezone.utc)

        self._repository.save(approval)

        self._audit_logger.log(
            AuditEvent(
                event_id=f"AUDIT-{uuid4().hex[:8].upper()}",
                event_type="approval_granted",
                agent_id=approval.agent_id,
                human_id=human_id,
                action=approval.action,
                target=approval.target,
                risk_level=approval.risk_level,
                details={
                    "request_id": approval.request_id,
                },
            )
        )

        return approval

    def reject_request(
        self,
        request_id: str,
        human_id: str,
        reason: str,
    ) -> ApprovalRequest:

        approval = self._repository.get(request_id)

        if approval is None:
            raise ValueError(
                "Approval request not found"
            )

        if approval.status != "pending":
            raise ValueError(
                "Approval request is no longer pending"
            )

        human = get_human(human_id)

        if human is None:
            raise ValueError(
                "Human is not registered"
            )

        if not is_human_active(human):
            raise ValueError(
                "Human account is not active"
            )

        required_permission = "approve.standard"

        if approval.risk_level in {
            "HIGH",
            "CRITICAL",
        }:
            required_permission = "approve.sensitive"

        if not human_has_permission(
            human,
            required_permission,
        ):
            raise ValueError(
                "Human does not have permission to reject this request"
            )

        approval.status = "rejected"
        approval.approved_by = human_id
        approval.rejection_reason = reason

        self._repository.save(approval)

        self._audit_logger.log(
            AuditEvent(
                event_id=f"AUDIT-{uuid4().hex[:8].upper()}",
                event_type="approval_rejected",
                agent_id=approval.agent_id,
                human_id=human_id,
                action=approval.action,
                target=approval.target,
                risk_level=approval.risk_level,
                details={
                    "request_id": approval.request_id,
                    "reason": reason,
                },
            )
        )

        return approval