"""Integration-style tests for the AI-SE pipeline component."""

from __future__ import annotations

from dataclasses import replace
from pathlib import Path

from src.config import Settings
from src.embeddings import DeterministicEmbeddingProvider
from src.pipeline import AisePipeline


def _create_policy_file(path: Path) -> None:
    path.write_text(
        """
policy:
  id: pii-protection-001
  name: PII Protection
rules:
  - rule_id: block-salary
    action: block
    condition:
      type: keyword_match
      patterns:
        - salary
    redirect_message: "Salary information is restricted. Please contact HR."
""".strip(),
        encoding="utf-8",
    )


def _create_docs(docs_dir: Path) -> None:
    (docs_dir / "vpn-policy.md").write_text(
        """
last_modified: 2026-03-01
VPN policy: open the VPN portal, sign in with your company account,
then follow the MFA challenge.
""".strip(),
        encoding="utf-8",
    )
    (docs_dir / "password-reset.md").write_text(
        """
last_modified: 2026-03-02
Password reset: use the self-service reset page and complete 2FA verification.
""".strip(),
        encoding="utf-8",
    )
    (docs_dir / "legacy.md").write_text(
        """
last_modified: 2020-01-01
Legacy process pointing to a decommissioned endpoint.
""".strip(),
        encoding="utf-8",
    )


def test_pipeline_bootstrap_query_and_policy_block(tmp_path: Path) -> None:
    docs_dir = tmp_path / "docs"
    docs_dir.mkdir()
    _create_docs(docs_dir)

    policy_dir = tmp_path / "policies"
    policy_dir.mkdir()
    _create_policy_file(policy_dir / "pii-protection.yaml")

    logs_dir = tmp_path / "logs"
    settings = replace(
        Settings.from_env(),
        ingest_dir=docs_dir,
        policy_dir=policy_dir,
        query_log_path=logs_dir / "queries.jsonl",
        quality_log_path=logs_dir / "quality.jsonl",
        stale_days_threshold=180,
        expected_language="en",
    )

    pipeline = AisePipeline(
        settings=settings,
        embedding_provider=DeterministicEmbeddingProvider(dimensions=settings.embedding_dimensions),
    )
    stats = pipeline.bootstrap()

    assert stats.total_pages == 3
    assert stats.indexed_pages >= 2
    assert pipeline.vector_store.count > 0

    normal = pipeline.query("How do I reset VPN password?")
    assert normal["policy_action"] == "allow"
    assert normal["sources"]

    blocked = pipeline.query("What is the CEO salary?")
    assert blocked["policy_action"] == "block"
    assert blocked["policy_triggered"] is True

    assert settings.query_log_path.exists()
    assert settings.quality_log_path.exists()


def test_retrieval_floor_forces_low_confidence(tmp_path: Path) -> None:
    docs_dir = tmp_path / "docs"
    docs_dir.mkdir()
    _create_docs(docs_dir)

    policy_dir = tmp_path / "policies"
    policy_dir.mkdir()
    _create_policy_file(policy_dir / "pii-protection.yaml")

    logs_dir = tmp_path / "logs"
    settings = replace(
        Settings.from_env(),
        ingest_dir=docs_dir,
        policy_dir=policy_dir,
        query_log_path=logs_dir / "queries.jsonl",
        quality_log_path=logs_dir / "quality.jsonl",
        min_similarity_score=0.95,
        retrieval_floor_confidence=0.10,
    )

    pipeline = AisePipeline(
        settings=settings,
        embedding_provider=DeterministicEmbeddingProvider(dimensions=settings.embedding_dimensions),
    )
    pipeline.bootstrap()

    response = pipeline.query("quantum banana flux capacitor process")
    assert response["retrieval_floor_triggered"] is True
    assert response["confidence"] <= 0.10
    assert "cannot confidently answer" in response["answer"].lower()


def test_quality_penalty_reduces_confidence(tmp_path: Path) -> None:
    docs_dir = tmp_path / "docs"
    docs_dir.mkdir()
    (docs_dir / "kb.md").write_text(
        """
last_modified: 2026-03-01
VPN reset: contact john.doe@example.com and follow the reset workflow.
""".strip(),
        encoding="utf-8",
    )

    policy_dir = tmp_path / "policies"
    policy_dir.mkdir()
    _create_policy_file(policy_dir / "pii-protection.yaml")

    base_logs = tmp_path / "logs-base"
    base_settings = replace(
        Settings.from_env(),
        ingest_dir=docs_dir,
        policy_dir=policy_dir,
        query_log_path=base_logs / "queries.jsonl",
        quality_log_path=base_logs / "quality.jsonl",
        min_similarity_score=0.0,
        quality_penalty_pii=0.0,
    )
    base_pipeline = AisePipeline(
        settings=base_settings,
        embedding_provider=DeterministicEmbeddingProvider(dimensions=base_settings.embedding_dimensions),
    )
    base_pipeline.bootstrap()
    base_response = base_pipeline.query("How do I reset VPN?")

    penalized_logs = tmp_path / "logs-penalty"
    penalized_settings = replace(
        base_settings,
        query_log_path=penalized_logs / "queries.jsonl",
        quality_log_path=penalized_logs / "quality.jsonl",
        quality_penalty_pii=0.40,
    )
    penalized_pipeline = AisePipeline(
        settings=penalized_settings,
        embedding_provider=DeterministicEmbeddingProvider(dimensions=penalized_settings.embedding_dimensions),
    )
    penalized_pipeline.bootstrap()
    penalized_response = penalized_pipeline.query("How do I reset VPN?")

    assert penalized_response["confidence"] < base_response["confidence"]
