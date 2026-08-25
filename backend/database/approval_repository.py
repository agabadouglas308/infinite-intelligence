import json
from datetime import datetime

from backend.approval.models import ApprovalRequest
from backend.database.connection import get_connection


class ApprovalRepository:
    def create(
        self,
        approval: ApprovalRequest,
    ) -> None:

        with get_connection() as connection:
            connection.execute(
                """
                INSERT INTO approval_requests (
                    request_id,
                    agent_id,
                    action,
                    target,
                    parameters,
                    risk_level,
                    reason,
                    status,
                    requested_at,
                    approved_by,
                    approved_at,
                    rejection_reason,
                    executed_at
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    approval.request_id,
                    approval.agent_id,
                    approval.action,
                    approval.target,
                    json.dumps(approval.parameters),
                    approval.risk_level,
                    approval.reason,
                    approval.status,
                    approval.requested_at.isoformat(),
                    approval.approved_by,
                    (
                        approval.approved_at.isoformat()
                        if approval.approved_at
                        else None
                    ),
                    approval.rejection_reason,
                    (
                        approval.executed_at.isoformat()
                        if approval.executed_at
                        else None
                    ),
                ),
            )

            connection.commit()

    def get(
        self,
        request_id: str,
    ) -> ApprovalRequest | None:

        with get_connection() as connection:
            row = connection.execute(
                """
                SELECT *
                FROM approval_requests
                WHERE request_id = ?
                """,
                (request_id,),
            ).fetchone()

        if row is None:
            return None

        return self._row_to_model(row)

    def update(
        self,
        approval: ApprovalRequest,
    ) -> None:

        with get_connection() as connection:
            connection.execute(
                """
                UPDATE approval_requests
                SET
                    status = ?,
                    approved_by = ?,
                    approved_at = ?,
                    rejection_reason = ?,
                    executed_at = ?
                WHERE request_id = ?
                """,
                (
                    approval.status,
                    approval.approved_by,
                    (
                        approval.approved_at.isoformat()
                        if approval.approved_at
                        else None
                    ),
                    approval.rejection_reason,
                    (
                        approval.executed_at.isoformat()
                        if approval.executed_at
                        else None
                    ),
                    approval.request_id,
                ),
            )

            connection.commit()

    def _row_to_model(self, row) -> ApprovalRequest:
        return ApprovalRequest(
            request_id=row["request_id"],
            agent_id=row["agent_id"],
            action=row["action"],
            target=row["target"],
            parameters=json.loads(row["parameters"]),
            risk_level=row["risk_level"],
            reason=row["reason"],
            status=row["status"],
            requested_at=datetime.fromisoformat(
                row["requested_at"]
            ),
            approved_by=row["approved_by"],
            approved_at=(
                datetime.fromisoformat(row["approved_at"])
                if row["approved_at"]
                else None
            ),
            rejection_reason=row["rejection_reason"],
            executed_at=(
                datetime.fromisoformat(row["executed_at"])
                if row["executed_at"]
                else None
            ),
        )