from backend.approval.manager import ApprovalManager
from backend.audit.logger import AuditLogger
from backend.execution.executor import ExecutionService


audit_logger = AuditLogger()

approval_manager = ApprovalManager(
    audit_logger=audit_logger,
)

execution_service = ExecutionService(
    approval_manager=approval_manager,
    audit_logger=audit_logger,
)