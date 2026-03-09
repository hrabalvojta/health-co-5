"""
Structured Query Logger — EuroHealth AI Helpdesk

Logs every query as a JSONL entry (one JSON object per line).
Schema follows governance/evidence/audit-log-schema.json.

EU AI Act Art. 12 requires record-keeping for high-risk AI systems.
"""

import json
from datetime import datetime, timezone
from pathlib import Path


class QueryLogger:
    """Structured JSONL logger for audit trail.

    Every query produces one log line with timestamp, query, response metadata,
    policy decision, and latency. This is NOT optional — it is a compliance
    requirement for high-risk AI systems under EU AI Act Art. 12.
    """

    def __init__(self, log_file: str = "logs/queries.jsonl"):
        """Initialize the logger.

        Args:
            log_file: Path to the JSONL log file.
        """
        self.log_path = Path(log_file)
        self.log_path.parent.mkdir(parents=True, exist_ok=True)

    def log_query(
        self,
        query_id: str,
        query: str,
        response_length: int,
        sources: list,
        latency_ms: int,
        confidence: float,
        policy_triggered: bool,
        policy_rule_id: str | None,
        policy_action: str,
        user_role: str = "employee",
        language: str = "en",
    ) -> None:
        """Log a single query event to the JSONL audit trail.

        Args:
            query_id: Unique identifier for this query.
            query: The user's original query text.
            response_length: Character count of the generated response.
            sources: List of source document references used.
            latency_ms: Total response time in milliseconds.
            confidence: Model confidence score (0-1).
            policy_triggered: Whether any governance policy was triggered.
            policy_rule_id: ID of the triggered policy rule, if any.
            policy_action: Action taken by PEP (allow/block/redirect/redact).
            user_role: Role of the querying user.
            language: Language of the query (en/de/cz).
        """
        entry = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "query_id": query_id,
            "query": query,
            "response_length": response_length,
            "sources": sources,
            "latency_ms": latency_ms,
            "confidence": confidence,
            "policy_triggered": policy_triggered,
            "policy_rule_id": policy_rule_id,
            "policy_action": policy_action,
            "user_role": user_role,
            "language": language,
        }

        try:
            with open(self.log_path, "a", encoding="utf-8") as f:
                f.write(json.dumps(entry, ensure_ascii=False) + "\n")
        except IOError as e:
            print(f"[LOGGER] Failed to write log: {e}")

    def log_error(self, query_id: str, query: str, error: str) -> None:
        """Log an error event.

        Args:
            query_id: Unique identifier for this query.
            query: The user's original query text.
            error: Error message.
        """
        entry = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "query_id": query_id,
            "query": query,
            "error": error,
            "policy_action": "error",
            "policy_triggered": False,
        }

        try:
            with open(self.log_path, "a", encoding="utf-8") as f:
                f.write(json.dumps(entry, ensure_ascii=False) + "\n")
        except IOError as e:
            print(f"[LOGGER] Failed to write error log: {e}")
