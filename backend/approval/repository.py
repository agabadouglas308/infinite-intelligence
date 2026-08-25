from datetime import datetime
import json

from backend.approval.models import ApprovalRequest
from backend.database.connection import get_connection


class ApprovalRepository:

    def save(self, approval: ApprovalRequest) -> None:
        connection = get_connection()

        try:
            connection.execute(
                """
                INSERT OR REPLACE INTO approval_requests (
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

        finally:
            connection.close()

    def get(
        self,
        request_id: str,
    ) -> ApprovalRequest | None:

        connection = get_connection()

        try:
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

        finally:
            connection.close()

    def list_all(self) -> list[ApprovalRequest]:

        connection = get_connection()

        try:
            rows = connection.execute(
                """
                SELECT *
                FROM approval_requests
                ORDER BY requested_at DESC
                """
            ).fetchall()

            return [
                self._row_to_model(row)
                for row in rows
            ]

        finally:
            connection.close()

    @staticmethod
    def _row_to_model(row) -> ApprovalRequest:

        return ApprovalRequest(
            request_id=row["request_id"],
            agent_id=row["agent_id"],
            action=row["action"],
            target=row["target"],
            parameters=json.loads(
                row["parameters"]
            ),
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