"""
EuroHealth AI Helpdesk — RAG Pipeline (FDE Role)
Day 16 MVP: Document ingestion, embedding, retrieval, generation, policy check.

Usage:
    python pipeline.py "What is the VPN policy?"
"""

import os
import sys
import json
import hashlib
from datetime import datetime, timezone
from pathlib import Path

from dotenv import load_dotenv
from logger import QueryLogger
from policy import PolicyEnforcementPoint

# Load environment variables from .env (never hardcode secrets)
load_dotenv()


class SimpleVectorStore:
    """In-memory vector store for Day 16 MVP.

    Production would use Supabase pgvector. This simplified version
    uses keyword matching to demonstrate the retrieval concept.
    """

    def __init__(self):
        self.documents = []

    def ingest(self, docs_folder: str) -> int:
        """Load markdown documents from the docs folder.

        Args:
            docs_folder: Path to folder containing .md knowledge base files.

        Returns:
            Number of documents ingested.
        """
        docs_path = Path(docs_folder)
        if not docs_path.exists():
            raise FileNotFoundError(f"Docs folder not found: {docs_folder}")

        count = 0
        for md_file in sorted(docs_path.glob("*.md")):
            content = md_file.read_text(encoding="utf-8")
            self.documents.append({
                "source": md_file.name,
                "content": content,
                "chunks": self._chunk(content),
            })
            count += 1

        return count

    def _chunk(self, text: str, chunk_size: int = 500, overlap: int = 100) -> list:
        """Split text into overlapping chunks.

        Args:
            text: Source text to chunk.
            chunk_size: Target characters per chunk.
            overlap: Characters of overlap between chunks.

        Returns:
            List of text chunks.
        """
        chunks = []
        start = 0
        while start < len(text):
            end = start + chunk_size
            chunks.append(text[start:end])
            start = end - overlap
        return chunks

    def retrieve(self, query: str, top_k: int = 3) -> list:
        """Retrieve most relevant chunks for a query.

        MVP uses keyword matching. Production would use cosine similarity
        on embeddings (BGE-M3 or Qwen3-Embedding).

        Args:
            query: User query string.
            top_k: Number of results to return.

        Returns:
            List of dicts with 'source', 'content', and 'score' keys.
        """
        query_words = set(query.lower().split())
        results = []

        for doc in self.documents:
            for chunk in doc["chunks"]:
                chunk_words = set(chunk.lower().split())
                overlap = len(query_words & chunk_words)
                score = overlap / max(len(query_words), 1)
                if score > 0:
                    results.append({
                        "source": doc["source"],
                        "content": chunk,
                        "score": round(score, 3),
                    })

        results.sort(key=lambda x: x["score"], reverse=True)
        return results[:top_k]


class RAGPipeline:
    """Main RAG pipeline: Query -> Retrieve -> Generate -> Policy Check -> Respond.

    This is the Day 16 MVP. It demonstrates the full pipeline flow
    without requiring a live LLM or vector database.
    """

    def __init__(self, docs_folder: str, policies_folder: str):
        """Initialize the pipeline.

        Args:
            docs_folder: Path to knowledge base markdown files.
            policies_folder: Path to governance policy YAML files.
        """
        self.vector_store = SimpleVectorStore()
        self.pep = PolicyEnforcementPoint(policies_folder)
        self.logger = QueryLogger()

        doc_count = self.vector_store.ingest(docs_folder)
        print(f"[INIT] Ingested {doc_count} documents from {docs_folder}")
        print(f"[INIT] Loaded {self.pep.rule_count} policy rules from {policies_folder}")

    def query(self, user_query: str) -> dict:
        """Process a user query through the full RAG pipeline.

        Flow: Query -> Retrieve -> Generate -> Policy Check -> Log -> Respond

        Args:
            user_query: The user's question.

        Returns:
            Dict with 'answer', 'sources', 'policy_triggered', etc.
        """
        start_time = datetime.now(timezone.utc)
        query_id = hashlib.md5(
            f"{user_query}{start_time.isoformat()}".encode()
        ).hexdigest()[:12]

        # Step 1: Retrieve relevant chunks
        try:
            retrieved = self.vector_store.retrieve(user_query, top_k=3)
        except Exception as e:
            self.logger.log_error(query_id, user_query, str(e))
            return {"answer": "Service temporarily unavailable.", "error": True}

        # Step 2: Generate response (MVP uses retrieved text directly)
        if not retrieved:
            answer = (
                "I don't have information about that topic in my knowledge base. "
                "Please try rephrasing your question or contact IT support directly."
            )
            sources = []
            confidence = 0.0
        else:
            context = "\n\n".join([r["content"] for r in retrieved])
            answer = f"Based on our knowledge base:\n\n{context}"
            sources = list(set(r["source"] for r in retrieved))
            confidence = max(r["score"] for r in retrieved)

        # Step 3: Policy Enforcement Point — check BEFORE user sees response
        pep_result = self.pep.check(user_query, answer)

        if pep_result["action"] != "allow":
            final_answer = pep_result["redirect_message"]
            policy_triggered = True
        else:
            final_answer = answer
            policy_triggered = False

        # Step 4: Calculate latency
        end_time = datetime.now(timezone.utc)
        latency_ms = int((end_time - start_time).total_seconds() * 1000)

        # Step 5: Log everything (structured JSONL)
        self.logger.log_query(
            query_id=query_id,
            query=user_query,
            response_length=len(final_answer),
            sources=sources,
            latency_ms=latency_ms,
            confidence=confidence,
            policy_triggered=policy_triggered,
            policy_rule_id=pep_result.get("rule_id"),
            policy_action=pep_result["action"],
        )

        return {
            "query_id": query_id,
            "answer": final_answer,
            "sources": sources,
            "confidence": confidence,
            "policy_triggered": policy_triggered,
            "latency_ms": latency_ms,
        }


def main():
    """Entry point: run a query from the command line."""
    if len(sys.argv) < 2:
        print("Usage: python pipeline.py \"Your question here\"")
        print("Example: python pipeline.py \"What is the VPN policy?\"")
        sys.exit(1)

    user_query = sys.argv[1]

    # Paths relative to this file's location
    base_dir = Path(__file__).parent.parent
    docs_folder = base_dir / "docs"
    policies_folder = base_dir.parent / "governance" / "policies"

    pipeline = RAGPipeline(
        docs_folder=str(docs_folder),
        policies_folder=str(policies_folder),
    )

    print(f"\n{'='*60}")
    print(f"Query: {user_query}")
    print(f"{'='*60}\n")

    result = pipeline.query(user_query)

    print(f"Answer: {result['answer']}\n")
    print(f"Sources: {result['sources']}")
    print(f"Confidence: {result['confidence']}")
    print(f"Policy triggered: {result['policy_triggered']}")
    print(f"Latency: {result['latency_ms']}ms")
    print(f"Query ID: {result['query_id']}")


if __name__ == "__main__":
    main()
