"""Smoke tests for repo-level AI-SE prerequisites."""

from __future__ import annotations

from pathlib import Path

from src.config import repo_root


def test_expected_governance_paths_exist() -> None:
    root = repo_root()
    policies = root / "governance" / "policies"
    assert policies.exists()
    assert (policies / "pii-protection.yaml").exists()


def test_env_is_ignored_by_gitignore() -> None:
    root = repo_root()
    gitignore = root / ".gitignore"
    content = gitignore.read_text(encoding="utf-8")
    assert ".env" in content
