"""Structured logging for query and data-quality events."""

from __future__ import annotations

from dataclasses import asdict
from datetime import datetime, timezone
import json
from pathlib import Path
from typing import Any

from .data_quality import PageQualityResult


class AuditLogger:
    """Writes JSONL records aligned with governance evidence requirements."""

    def __init__(self, query_log_path: Path, quality_log_path: Path) -> None:
        self.query_log_path = query_log_path
        self.quality_log_path = quality_log_path
        self.query_log_path.parent.mkdir(parents=True, exist_ok=True)
        self.quality_log_path.parent.mkdir(parents=True, exist_ok=True)

    def log_query(self, payload: dict[str, Any]) -> None:
        """Append one query log entry."""
        self._write_jsonl(self.query_log_path, payload)

    def log_quality(self, result: PageQualityResult) -> None:
        """Append one data-quality result entry."""
        payload = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "page_id": result.page_id,
            "checks": result.checks,
            "source_path": result.source_path,
            "result": "INDEXED" if not any(
                value.startswith("FAIL") for value in result.checks.values()
            ) else "BLOCKED",
        }
        self._write_jsonl(self.quality_log_path, payload)

    def log_event(self, level: str, message: str, details: dict[str, Any] | None = None) -> None:
        """Write operational events to quality log for troubleshooting."""
        payload = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "event_level": level.upper(),
            "message": message,
            "details": details or {},
        }
        self._write_jsonl(self.quality_log_path, payload)

    @staticmethod
    def _write_jsonl(path: Path, payload: dict[str, Any]) -> None:
        with path.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(payload, ensure_ascii=False) + "\n")
