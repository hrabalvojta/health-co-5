"""AI-SE runtime pipeline with ingestion, retrieval, policy checks, and serving."""

from __future__ import annotations

import argparse
from dataclasses import replace
import json
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import time
from typing import Any
from uuid import uuid4

from .audit import AuditLogger
from .config import Settings
from .data_quality import DataQualityValidator
from .embeddings import EmbeddingProvider, build_embedding_provider
from .ingestion import DocumentIngestor, IngestionStats
from .policy import PolicyEngine
from .vector_store import InMemoryVectorStore, SearchResult


class AisePipeline:
    """Main AI-SE component combining data quality, retrieval, and policy controls."""

    def __init__(self, settings: Settings | None = None, embedding_provider: EmbeddingProvider | None = None) -> None:
        self.settings = settings or Settings.from_env()
        self.embedding_provider = embedding_provider or build_embedding_provider(self.settings)
        self.vector_store = InMemoryVectorStore(dimensions=self.settings.embedding_dimensions)
        self.validator = DataQualityValidator(
            stale_days_threshold=self.settings.stale_days_threshold,
            expected_language=self.settings.expected_language,
        )
        self.logger = AuditLogger(
            query_log_path=self.settings.query_log_path,
            quality_log_path=self.settings.quality_log_path,
        )
        self.policy_engine = PolicyEngine(policy_dir=self.settings.policy_dir)
        self.ingestor = DocumentIngestor(
            validator=self.validator,
            embedding_provider=self.embedding_provider,
            vector_store=self.vector_store,
            logger=self.logger,
            chunk_size=self.settings.chunk_size,
            chunk_overlap=self.settings.chunk_overlap,
            max_retries=self.settings.max_retries,
            retry_delay_seconds=self.settings.retry_delay_seconds,
        )

    def bootstrap(self, ingest_dir: Path | None = None) -> IngestionStats:
        """Ingest local docs and prepare in-memory retrieval index."""
        target_dir = ingest_dir or self.settings.ingest_dir
        if not target_dir.exists():
            self.logger.log_event(
                level="warning",
                message="ingest_directory_missing",
                details={"path": str(target_dir)},
            )
            return IngestionStats(total_pages=0, indexed_pages=0, skipped_pages=0, failed_pages=0)

        stats = self.ingestor.ingest_directory(target_dir)
        self.logger.log_event(
            level="info",
            message="bootstrap_complete",
            details={
                "ingest_dir": str(target_dir),
                "stats": {
                    "total_pages": stats.total_pages,
                    "indexed_pages": stats.indexed_pages,
                    "skipped_pages": stats.skipped_pages,
                    "failed_pages": stats.failed_pages,
                },
                "vector_count": self.vector_store.count,
                "policy_rules": self.policy_engine.rule_count,
            },
        )
        return stats

    def query(self, query_text: str, user_role: str = "employee", language: str = "en") -> dict[str, Any]:
        """Process query with retrieval + policy enforcement + structured logging."""
        query_id = str(uuid4())
        started = time.perf_counter()
        retrieval_floor_triggered = False

        if not query_text.strip():
            response = {
                "query_id": query_id,
                "answer": "Query is empty. Please provide a valid IT support question.",
                "sources": [],
                "confidence": 0.0,
                "policy_triggered": False,
                "policy_action": "allow",
                "policy_rule_id": None,
                "retrieval_floor_triggered": False,
                "latency_ms": 0,
            }
            self._log_query(query_text, response, user_role, language)
            return response

        query_embedding = self.embedding_provider.embed_texts([query_text])[0]
        hits = self.vector_store.similarity_search(query_embedding, top_k=self.settings.top_k)

        if not hits:
            answer = (
                "I cannot find this in the indexed knowledge base. "
                "Please contact IT support or provide more context."
            )
            sources: list[str] = []
            confidence = 0.0
        else:
            top_hits = [hit for hit in hits if hit.score > 0]
            if not top_hits:
                top_hits = hits

            sources = sorted({hit.record.source for hit in top_hits})
            confidence = self._compute_confidence(top_hits)
            retrieval_floor_triggered = self._fails_retrieval_floor(top_hits, sources)

            if retrieval_floor_triggered:
                confidence = min(confidence, self.settings.retrieval_floor_confidence)
                answer = (
                    "I cannot confidently answer this question from the indexed sources. "
                    "Please rephrase or contact IT support."
                )
            else:
                snippets = [hit.record.text[:180] for hit in top_hits[:2]]
                answer = "Based on indexed sources:\n- " + "\n- ".join(snippets)

        decision = self.policy_engine.evaluate(query_text, answer, confidence)
        final_answer = answer

        if decision.action != "allow":
            final_answer = (
                decision.message
                or "This response was intercepted by policy enforcement."
            )

        latency_ms = int((time.perf_counter() - started) * 1000)
        response = {
            "query_id": query_id,
            "answer": final_answer,
            "sources": sources,
            "confidence": confidence,
            "policy_triggered": decision.action != "allow",
            "policy_action": decision.action,
            "policy_rule_id": decision.rule_id,
            "retrieval_floor_triggered": retrieval_floor_triggered,
            "latency_ms": latency_ms,
        }
        self._log_query(query_text, response, user_role, language)
        return response

    def health(self) -> dict[str, Any]:
        """Readiness payload used by smoke tests and Docker healthcheck."""
        return {
            "status": "ok",
            "indexed_chunks": self.vector_store.count,
            "policy_rules": self.policy_engine.rule_count,
            "embedding_model": self.settings.embedding_model,
        }

    def _log_query(
        self,
        query_text: str,
        response: dict[str, Any],
        user_role: str,
        language: str,
    ) -> None:
        self.logger.log_query(
            {
                "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                "query_id": response["query_id"],
                "query": query_text,
                "response_length": len(response["answer"]),
                "sources": response["sources"],
                "latency_ms": response["latency_ms"],
                "confidence": response["confidence"],
                "policy_triggered": response["policy_triggered"],
                "policy_rule_id": response["policy_rule_id"],
                "policy_action": response["policy_action"],
                "retrieval_floor_triggered": response.get("retrieval_floor_triggered", False),
                "user_role": user_role,
                "language": language,
            }
        )

    def _compute_confidence(self, hits: list[SearchResult]) -> float:
        """Build composite confidence from similarity signals and quality penalties."""
        if not hits:
            return 0.0

        similarities = [self._normalize_similarity(hit.score) for hit in hits]
        top1 = similarities[0]
        mean_topk = sum(similarities) / len(similarities)
        margin = 0.0
        if len(similarities) > 1:
            margin = max(0.0, top1 - similarities[1])

        w_top1 = self.settings.confidence_weight_top1
        w_mean = self.settings.confidence_weight_mean
        w_margin = self.settings.confidence_weight_margin
        weight_total = w_top1 + w_mean + w_margin
        if weight_total <= 0:
            weight_total = 1.0

        base = (
            (w_top1 * top1) +
            (w_mean * mean_topk) +
            (w_margin * margin)
        ) / weight_total

        penalty = self._quality_penalty(hits)
        return round(max(0.0, min(base - penalty, 1.0)), 3)

    def _quality_penalty(self, hits: list[SearchResult]) -> float:
        """Apply confidence penalties from retrieved chunk quality metadata."""
        if not hits:
            return 0.0

        stale_fail = False
        language_fail = False
        duplicate_fail = False
        pii_warn_count = 0

        for hit in hits:
            checks = hit.record.metadata.get("checks", {})
            if not isinstance(checks, dict):
                continue

            if str(checks.get("staleness", "")).startswith("FAIL"):
                stale_fail = True
            if str(checks.get("language", "")).startswith("FAIL"):
                language_fail = True
            if str(checks.get("duplicate", "")).startswith("FAIL"):
                duplicate_fail = True
            if str(checks.get("pii", "")).startswith("WARN"):
                pii_warn_count += 1

        penalty = 0.0
        if stale_fail:
            penalty += self.settings.quality_penalty_stale
        if language_fail:
            penalty += self.settings.quality_penalty_language
        if duplicate_fail:
            penalty += self.settings.quality_penalty_duplicate

        pii_warn_ratio = pii_warn_count / len(hits)
        penalty += self.settings.quality_penalty_pii * pii_warn_ratio
        return penalty

    def _fails_retrieval_floor(self, hits: list[SearchResult], sources: list[str]) -> bool:
        """Determine whether retrieval confidence floor should trigger."""
        if not hits:
            return True

        top1_similarity = self._normalize_similarity(hits[0].score)
        if top1_similarity < self.settings.min_similarity_score:
            return True

        if len(sources) < self.settings.min_unique_sources:
            return True
        return False

    @staticmethod
    def _normalize_similarity(score: float) -> float:
        """Map cosine score [-1,1] to [0,1] for confidence math."""
        return max(0.0, min((score + 1.0) / 2.0, 1.0))


def create_http_handler(pipeline: AisePipeline) -> type[BaseHTTPRequestHandler]:
    """Factory for request handler bound to a pipeline instance."""

    class Handler(BaseHTTPRequestHandler):
        """HTTP API with /health and /query endpoints."""

        def do_GET(self) -> None:  # noqa: N802 - required by BaseHTTPRequestHandler
            if self.path != "/health":
                self._send_json(HTTPStatus.NOT_FOUND, {"error": "Not found"})
                return
            self._send_json(HTTPStatus.OK, pipeline.health())

        def do_POST(self) -> None:  # noqa: N802 - required by BaseHTTPRequestHandler
            if self.path != "/query":
                self._send_json(HTTPStatus.NOT_FOUND, {"error": "Not found"})
                return

            body_size = int(self.headers.get("Content-Length", "0"))
            raw_body = self.rfile.read(body_size) if body_size else b"{}"
            try:
                payload = json.loads(raw_body.decode("utf-8"))
            except json.JSONDecodeError:
                self._send_json(HTTPStatus.BAD_REQUEST, {"error": "Invalid JSON payload"})
                return

            query_text = payload.get("query", "")
            user_role = payload.get("user_role", "employee")
            language = payload.get("language", "en")
            response = pipeline.query(query_text=query_text, user_role=user_role, language=language)
            self._send_json(HTTPStatus.OK, response)

        def _send_json(self, status: HTTPStatus, payload: dict[str, Any]) -> None:
            body = json.dumps(payload).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, fmt: str, *args: Any) -> None:
            # Keep HTTP server logs deterministic in CI/tests.
            return

    return Handler


def parse_args() -> argparse.Namespace:
    """Parse CLI arguments."""
    parser = argparse.ArgumentParser(description="Run AI-SE in-memory retrieval service")
    parser.add_argument("--serve", action="store_true", help="Start HTTP service")
    parser.add_argument("--query", type=str, default=None, help="Run one CLI query")
    parser.add_argument("--ingest-dir", type=Path, default=None, help="Directory to index")
    parser.add_argument("--policy-dir", type=Path, default=None, help="Policy YAML directory")
    parser.add_argument("--host", type=str, default=None, help="Host bind for HTTP server")
    parser.add_argument("--port", type=int, default=None, help="Port bind for HTTP server")
    return parser.parse_args()


def main() -> int:
    """CLI entrypoint for local run and Docker service mode."""
    args = parse_args()
    settings = Settings.from_env()

    if args.policy_dir is not None:
        settings = replace(settings, policy_dir=args.policy_dir)
    if args.ingest_dir is not None:
        settings = replace(settings, ingest_dir=args.ingest_dir)
    if args.host is not None:
        settings = replace(settings, host=args.host)
    if args.port is not None:
        settings = replace(settings, port=args.port)

    pipeline = AisePipeline(settings=settings)
    stats = pipeline.bootstrap(settings.ingest_dir)

    if args.query:
        result = pipeline.query(args.query)
        print(json.dumps({"ingestion": stats.__dict__, "result": result}, indent=2))
        return 0

    if args.serve:
        handler = create_http_handler(pipeline)
        server = ThreadingHTTPServer((settings.host, settings.port), handler)
        print(
            f"AI-SE service listening on http://{settings.host}:{settings.port} "
            f"(indexed_chunks={pipeline.vector_store.count})"
        )
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
        finally:
            server.server_close()
        return 0

    print(
        "Bootstrap completed. Use --query \"...\" for CLI mode or --serve for HTTP mode. "
        f"Indexed pages: {stats.indexed_pages}/{stats.total_pages}."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
