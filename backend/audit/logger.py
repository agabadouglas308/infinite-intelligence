import json

from backend.audit.models import AuditEvent
from backend.database.connection import get_connection


class AuditLogger:

    def __init__(self):
        self._initialize_database()

    def _initialize_database(self) -> None:
        with get_connection() as connection:
            connection.execute(
                """
                CREATE TABLE IF NOT EXISTS audit_events (
                    event_id TEXT PRIMARY KEY,
                    event_type TEXT NOT NULL,
                    agent_id TEXT,
                    human_id TEXT,
                    action TEXT,
                    target TEXT,
                    risk_level TEXT,
                    details TEXT NOT NULL,
                    timestamp TEXT NOT NULL
                )
                """
            )

            connection.commit()

    def log(self, event: AuditEvent) -> None:
        with get_connection() as connection:
            connection.execute(
                """
                INSERT INTO audit_events (
                    event_id,
                    event_type,
                    agent_id,
                    human_id,
                    action,
                    target,
                    risk_level,
                    details,
                    timestamp
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    event.event_id,
                    event.event_type,
                    event.agent_id,
                    event.human_id,
                    event.action,
                    event.target,
                    event.risk_level,
                    json.dumps(event.details),
                    event.timestamp.isoformat(),
                ),
            )

            connection.commit()

    def get_events(self) -> list[dict]:
        with get_connection() as connection:
            rows = connection.execute(
                """
                SELECT *
                FROM audit_events
                ORDER BY timestamp ASC
                """
            ).fetchall()

        return [dict(row) for row in rows]