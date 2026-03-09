"""In-memory vector store for retrieval over embedded chunks."""

from __future__ import annotations

from dataclasses import dataclass
import math
from typing import Any


@dataclass
class VectorRecord:
    """Stored chunk entry."""

    chunk_id: str
    text: str
    source: str
    metadata: dict[str, Any]
    embedding: list[float]


@dataclass
class SearchResult:
    """Search result with cosine similarity score."""

    record: VectorRecord
    score: float


class InMemoryVectorStore:
    """Simple vector store backed by a list of in-memory records."""

    def __init__(self, dimensions: int) -> None:
        self._dimensions = dimensions
        self._records: list[VectorRecord] = []

    @property
    def count(self) -> int:
        """Number of indexed chunks."""
        return len(self._records)

    def add_texts(
        self,
        texts: list[str],
        embeddings: list[list[float]],
        source: str,
        metadata: dict[str, Any],
    ) -> None:
        """Add a batch of texts/embeddings for one source."""
        if len(texts) != len(embeddings):
            raise ValueError("texts and embeddings must have same length")

        for index, (text, embedding) in enumerate(zip(texts, embeddings, strict=True)):
            if len(embedding) != self._dimensions:
                raise ValueError("embedding dimension mismatch")

            chunk_id = f"{source}:{index}"
            self._records.append(
                VectorRecord(
                    chunk_id=chunk_id,
                    text=text,
                    source=source,
                    metadata=metadata,
                    embedding=embedding,
                )
            )

    def similarity_search(self, query_embedding: list[float], top_k: int = 3) -> list[SearchResult]:
        """Return top-k most similar chunks by cosine similarity."""
        if len(query_embedding) != self._dimensions:
            raise ValueError("query embedding dimension mismatch")

        scored = [
            SearchResult(record=record, score=_cosine_similarity(query_embedding, record.embedding))
            for record in self._records
        ]
        scored.sort(key=lambda item: item.score, reverse=True)
        return scored[: max(top_k, 1)]


def _cosine_similarity(left: list[float], right: list[float]) -> float:
    dot_product = sum(a * b for a, b in zip(left, right, strict=True))
    left_norm = math.sqrt(sum(a * a for a in left))
    right_norm = math.sqrt(sum(b * b for b in right))
    if left_norm == 0 or right_norm == 0:
        return 0.0
    return dot_product / (left_norm * right_norm)
