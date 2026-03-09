"""Configuration helpers for the AI-SE platform component."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import os


def role_root() -> Path:
    """Return the path to the `eurohealth-ai-se` directory."""
    return Path(__file__).resolve().parents[1]


def repo_root() -> Path:
    """Return the repository root path."""
    return role_root().parent


def _env_int(name: str, default: int) -> int:
    raw = os.getenv(name)
    if raw is None:
        return default
    try:
        return int(raw)
    except ValueError:
        return default


def _env_float(name: str, default: float) -> float:
    raw = os.getenv(name)
    if raw is None:
        return default
    try:
        return float(raw)
    except ValueError:
        return default


@dataclass(frozen=True)
class Settings:
    """Runtime settings for ingestion, retrieval, and serving."""

    openai_api_key: str | None
    embedding_model: str
    embedding_dimensions: int
    top_k: int
    chunk_size: int
    chunk_overlap: int
    max_retries: int
    retry_delay_seconds: float
    stale_days_threshold: int
    expected_language: str
    min_similarity_score: float
    min_unique_sources: int
    retrieval_floor_confidence: float
    confidence_weight_top1: float
    confidence_weight_mean: float
    confidence_weight_margin: float
    quality_penalty_stale: float
    quality_penalty_language: float
    quality_penalty_duplicate: float
    quality_penalty_pii: float
    host: str
    port: int
    policy_dir: Path
    ingest_dir: Path
    query_log_path: Path
    quality_log_path: Path

    @staticmethod
    def from_env() -> "Settings":
        """Load settings from environment variables with sensible defaults."""
        role_dir = role_root()
        root_dir = repo_root()

        return Settings(
            openai_api_key=os.getenv("OPENAI_API_KEY"),
            embedding_model=os.getenv("EMBEDDING_MODEL", "text-embedding-3-small"),
            embedding_dimensions=_env_int("EMBEDDING_DIMENSIONS", 1536),
            top_k=_env_int("TOP_K", 3),
            chunk_size=_env_int("CHUNK_SIZE", 500),
            chunk_overlap=_env_int("CHUNK_OVERLAP", 100),
            max_retries=_env_int("MAX_RETRIES", 3),
            retry_delay_seconds=_env_float("RETRY_DELAY_SECONDS", 0.25),
            stale_days_threshold=_env_int("STALE_DAYS_THRESHOLD", 180),
            expected_language=os.getenv("EXPECTED_LANGUAGE", "en"),
            min_similarity_score=_env_float("MIN_SIMILARITY_SCORE", 0.35),
            min_unique_sources=_env_int("MIN_UNIQUE_SOURCES", 1),
            retrieval_floor_confidence=_env_float("RETRIEVAL_FLOOR_CONFIDENCE", 0.15),
            confidence_weight_top1=_env_float("CONFIDENCE_WEIGHT_TOP1", 0.55),
            confidence_weight_mean=_env_float("CONFIDENCE_WEIGHT_MEAN", 0.30),
            confidence_weight_margin=_env_float("CONFIDENCE_WEIGHT_MARGIN", 0.15),
            quality_penalty_stale=_env_float("QUALITY_PENALTY_STALE", 0.20),
            quality_penalty_language=_env_float("QUALITY_PENALTY_LANGUAGE", 0.20),
            quality_penalty_duplicate=_env_float("QUALITY_PENALTY_DUPLICATE", 0.15),
            quality_penalty_pii=_env_float("QUALITY_PENALTY_PII", 0.05),
            host=os.getenv("HOST", "0.0.0.0"),
            port=_env_int("PORT", 8000),
            policy_dir=Path(
                os.getenv(
                    "POLICY_DIR",
                    str(root_dir / "governance" / "policies"),
                )
            ),
            ingest_dir=Path(
                os.getenv(
                    "INGEST_DIR",
                    str(role_dir / "data" / "sample_kb"),
                )
            ),
            query_log_path=Path(
                os.getenv(
                    "QUERY_LOG_PATH",
                    str(role_dir / "logs" / "queries.jsonl"),
                )
            ),
            quality_log_path=Path(
                os.getenv(
                    "QUALITY_LOG_PATH",
                    str(role_dir / "logs" / "data-quality.jsonl"),
                )
            ),
        )
