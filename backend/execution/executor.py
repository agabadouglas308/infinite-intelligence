
from uuid import uuid4

from backend.approval.manager import ApprovalManager
from backend.audit.logger import AuditLogger
from backend.audit.models import AuditEvent
from backend.execution.gate import can_execute


class ExecutionService:
    def __init__(
        self,
        approval_manager: ApprovalManager,
        audit_logger: AuditLogger,
    ):
        self.approval_manager = approval_manager
        self._audit_logger = audit_logger

    def execute(
        self,
        request_id: str,
        action: str,
        target: str,
    ) -> dict:

        allowed = can_execute(
            self.approval_manager,
            request_id,
            action,
            target,
        )

        if not allowed:
            raise PermissionError(
                "Execution blocked by governance policy"
            )

        approval = self.approval_manager.get_request(request_id)

        if approval is None:
            raise PermissionError(
                "Approval request no longer exists"
            )
        # Mark this approval as consumed and persist it.
        approval = self.approval_manager.mark_executed(
            request_id
        )

        result = {
            "status": "executed",
            "request_id": request_id,
            "agent_id": approval.agent_id,
            "action": approval.action,
            "target": approval.target,
            "parameters": approval.parameters,
            "approved_by": approval.approved_by,
        }

        self._audit_logger.log(
            AuditEvent(
                event_id=f"AUDIT-{uuid4().hex[:8].upper()}",
                event_type="execution_completed",
                agent_id=approval.agent_id,
                human_id=approval.approved_by,
                action=approval.action,
                target=approval.target,
                risk_level=approval.risk_level,
                details={
                    "request_id": approval.request_id,
                    "parameters": approval.parameters,
                },
            )
        )

        return result

        