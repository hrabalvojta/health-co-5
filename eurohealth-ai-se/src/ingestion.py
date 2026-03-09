"""Document ingestion with validation, retry logic, and quality logging."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
import time

from .audit import AuditLogger
from .data_quality import DataQualityValidator
from .embeddings import EmbeddingProvider
from .vector_store import InMemoryVectorStore


@dataclass
class IngestionStats:
    """Summary of one ingestion run."""

    total_pages: int
    indexed_pages: int
    skipped_pages: int
    failed_pages: int


class DocumentIngestor:
    """Ingests docs into the vector store after AI-SE data-quality checks."""

    def __init__(
        self,
        validator: DataQualityValidator,
        embedding_provider: EmbeddingProvider,
        vector_store: InMemoryVectorStore,
        logger: AuditLogger,
        chunk_size: int,
        chunk_overlap: int,
        max_retries: int,
        retry_delay_seconds: float,
    ) -> None:
        self.validator = validator
        self.embedding_provider = embedding_provider
        self.vector_store = vector_store
        self.logger = logger
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self.max_retries = max_retries
        self.retry_delay_seconds = retry_delay_seconds

    def ingest_directory(self, ingest_dir: Path) -> IngestionStats:
        """Ingest all markdown/html files from the target directory."""
        candidates = sorted(
            [
                path
                for path in ingest_dir.rglob("*")
                if path.is_file() and path.suffix.lower() in {".md", ".html", ".htm", ".txt"}
            ]
        )

        indexed = 0
        skipped = 0
        failed = 0

        for path in candidates:
            outcome = self._ingest_with_retry(path)
            if outcome == "indexed":
                indexed += 1
            elif outcome == "skipped":
                skipped += 1
            else:
                failed += 1

        return IngestionStats(
            total_pages=len(candidates),
            indexed_pages=indexed,
            skipped_pages=skipped,
            failed_pages=failed,
        )

    def _ingest_with_retry(self, path: Path) -> str:
        last_error: Exception | None = None

        for attempt in range(1, self.max_retries + 1):
            try:
                return self._ingest_once(path)
            except Exception as error:  # noqa: BLE001 - we need robust retry for dirty inputs
                last_error = error
                self.logger.log_event(
                    level="warning",
                    message="ingestion_attempt_failed",
                    details={
                        "page": str(path),
                        "attempt": attempt,
                        "error": str(error),
                    },
                )
                if attempt < self.max_retries:
                    time.sleep(self.retry_delay_seconds)

        self.logger.log_event(
            level="error",
            message="ingestion_failed_after_retries",
            details={"page": str(path), "error": str(last_error)},
        )
        return "failed"

    def _ingest_once(self, path: Path) -> str:
        raw_content = path.read_text(encoding="utf-8")
        if not raw_content.strip():
            raise ValueError("document is empty")

        file_time = datetime.fromtimestamp(path.stat().st_mtime, tz=timezone.utc)
        quality = self.validator.validate_page(
            page_id=path.stem,
            raw_content=raw_content,
            source_path=path,
            file_timestamp=file_time,
        )
        self.logger.log_quality(quality)

        if not self.validator.should_index(quality):
            return "skipped"

        redacted = self.validator.redact_pii(raw_content)
        chunks = chunk_text(redacted, self.chunk_size, self.chunk_overlap)
        if not chunks:
            raise ValueError("no chunks generated")

        embeddings = self.embedding_provider.embed_texts(chunks)
        self.vector_store.add_texts(
            texts=chunks,
            embeddings=embeddings,
            source=path.name,
            metadata={"checks": quality.checks, "path": str(path)},
        )
        return "indexed"


def chunk_text(text: str, chunk_size: int, chunk_overlap: int) -> list[str]:
    """Chunk text by words using chunk-size and overlap constraints."""
    words = text.split()
    if not words:
        return []

    chunks: list[str] = []
    start = 0
    overlap = min(chunk_overlap, max(chunk_size - 1, 0))

    while start < len(words):
        end = min(start + chunk_size, len(words))
        chunk = " ".join(words[start:end]).strip()
        if chunk:
            chunks.append(chunk)

        if end >= len(words):
            break
        start = end - overlap

    return chunks
