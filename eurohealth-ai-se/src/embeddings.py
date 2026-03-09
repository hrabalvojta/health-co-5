"""Embedding providers for OpenAI and deterministic local fallback."""

from __future__ import annotations

from dataclasses import dataclass
import hashlib
import json
import math
from typing import Protocol
import urllib.request

from .config import Settings


class EmbeddingProvider(Protocol):
    """Interface for turning text into embedding vectors."""

    def embed_texts(self, texts: list[str]) -> list[list[float]]:
        """Embed a list of input strings."""


@dataclass
class OpenAIEmbeddingProvider:
    """OpenAI embeddings provider using the REST API directly."""

    api_key: str
    model: str
    dimensions: int
    timeout_seconds: int = 30

    def embed_texts(self, texts: list[str]) -> list[list[float]]:
        """Request embeddings from OpenAI's embeddings endpoint."""
        if not texts:
            return []

        body = {
            "input": texts,
            "model": self.model,
            "dimensions": self.dimensions,
        }
        request = urllib.request.Request(
            url="https://api.openai.com/v1/embeddings",
            data=json.dumps(body).encode("utf-8"),
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
            },
            method="POST",
        )

        with urllib.request.urlopen(request, timeout=self.timeout_seconds) as response:
            payload = json.loads(response.read().decode("utf-8"))

        data = payload.get("data", [])
        embeddings = [item.get("embedding", []) for item in data]
        if len(embeddings) != len(texts):
            raise RuntimeError("Embedding API returned an unexpected number of vectors")

        for vector in embeddings:
            if len(vector) != self.dimensions:
                raise RuntimeError("Embedding dimensions did not match expected size")

        return embeddings


@dataclass
class DeterministicEmbeddingProvider:
    """Deterministic local embedding provider for offline execution/tests."""

    dimensions: int

    def embed_texts(self, texts: list[str]) -> list[list[float]]:
        """Create deterministic embeddings without external API calls."""
        return [self._embed_single(text) for text in texts]

    def _embed_single(self, text: str) -> list[float]:
        vector = [0.0] * self.dimensions
        tokens = [token for token in text.lower().split() if token]

        if not tokens:
            vector[0] = 1.0
            return vector

        for token in tokens:
            digest = hashlib.sha256(token.encode("utf-8")).digest()
            for offset in range(0, len(digest), 4):
                chunk = digest[offset : offset + 4]
                value = int.from_bytes(chunk, "big", signed=False)
                index = value % self.dimensions
                sign = 1.0 if value % 2 == 0 else -1.0
                vector[index] += sign

        norm = math.sqrt(sum(value * value for value in vector))
        if norm == 0:
            vector[0] = 1.0
            return vector
        return [value / norm for value in vector]


def build_embedding_provider(settings: Settings) -> EmbeddingProvider:
    """Use OpenAI provider when API key is set, deterministic provider otherwise."""
    if settings.openai_api_key:
        return OpenAIEmbeddingProvider(
            api_key=settings.openai_api_key,
            model=settings.embedding_model,
            dimensions=settings.embedding_dimensions,
        )
    return DeterministicEmbeddingProvider(dimensions=settings.embedding_dimensions)
