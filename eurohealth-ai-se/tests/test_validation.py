"""Unit tests for AI-SE data-quality validator."""

from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path

from src.data_quality import DataQualityValidator


def test_validator_detects_duplicate_and_language_mismatch(tmp_path: Path) -> None:
    validator = DataQualityValidator(stale_days_threshold=180, expected_language="en")
    file_time = datetime(2026, 3, 5, tzinfo=timezone.utc)

    english_doc = """
last_modified: 2026-03-01
VPN reset instructions for every employee.
"""
    first = validator.validate_page("vpn-1", english_doc, tmp_path / "vpn-1.md", file_time)
    assert first.checks["duplicate"] == "PASS"
    assert first.checks["language"].startswith("PASS")

    duplicate = validator.validate_page("vpn-2", english_doc, tmp_path / "vpn-2.md", file_time)
    assert duplicate.checks["duplicate"].startswith("FAIL:DUPLICATE_OF")

    czech_doc = """
last_modified: 2026-03-01
Jak resetovat VPN heslo pro zamestnanec podpora.
"""
    czech = validator.validate_page("vpn-cs", czech_doc, tmp_path / "vpn-cs.md", file_time)
    assert czech.checks["language"].startswith("FAIL")


def test_validator_reports_pii_warnings(tmp_path: Path) -> None:
    validator = DataQualityValidator(stale_days_threshold=180, expected_language="en")
    file_time = datetime(2026, 3, 5, tzinfo=timezone.utc)

    pii_doc = """
last_modified: 2026-03-02
Contact john.doe@example.com or call +420 777 123 456.
"""
    result = validator.validate_page("pii", pii_doc, tmp_path / "pii.md", file_time)
    assert result.checks["pii"].startswith("WARN")

    redacted = validator.redact_pii(pii_doc)
    assert "john.doe@example.com" not in redacted
    assert "+420 777 123 456" not in redacted
