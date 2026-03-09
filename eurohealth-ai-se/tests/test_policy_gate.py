"""Tests for the CI policy-validation gate."""

from __future__ import annotations

from pathlib import Path

from src.policy_gate import validate_policy_directory


def _write_policy(path: Path, policy_id: str) -> None:
    path.write_text(
        "\n".join(
            [
                "policy:",
                f"  id: {policy_id}",
                "  name: Test Policy",
                "rules:",
                "  - rule_id: sample-rule",
                "    action: block",
                "    condition:",
                "      type: keyword_match",
                "      patterns:",
                "        - salary",
            ]
        ),
        encoding="utf-8",
    )


def test_policy_gate_passes_with_required_files(tmp_path: Path) -> None:
    policy_dir = tmp_path / "policies"
    policy_dir.mkdir()

    _write_policy(policy_dir / "pii-protection.yaml", "pii")
    _write_policy(policy_dir / "scope-limitation.yaml", "scope")
    _write_policy(policy_dir / "escalation-rules.yaml", "escalation")

    errors = validate_policy_directory(policy_dir)
    assert errors == []


def test_policy_gate_detects_missing_required_file(tmp_path: Path) -> None:
    policy_dir = tmp_path / "policies"
    policy_dir.mkdir()

    _write_policy(policy_dir / "pii-protection.yaml", "pii")

    errors = validate_policy_directory(policy_dir)
    assert any("scope-limitation.yaml" in error for error in errors)
    assert any("escalation-rules.yaml" in error for error in errors)
