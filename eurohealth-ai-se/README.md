# EuroHealth AI-SE Platform Component

Week 5 AI-SE implementation for EuroHealth AI Academy.

## Scope Implemented

- Python 3.12 runtime.
- Embeddings provider aligned to `text-embedding-3-small` (OpenAI) with deterministic local fallback for offline/test runs.
- In-memory vector store (cosine similarity retrieval, top-k).
- Day 17 AI-SE pipeline validation layer:
  - staleness scan
  - duplicate hash detection
  - language detection
  - PII regex scan
  - data-quality JSONL logging
  - retry logic for malformed/failed ingestion
- Composite confidence scoring (top-1 similarity + top-k mean + margin) with retrieval floors and data-quality penalties.
- Policy enforcement loading YAML rules from `governance/policies`.
- Structured audit logging for query events.
- HTTP service endpoints:
  - `GET /health`
  - `POST /query`
- Deployment artifacts: Dockerfile, docker-compose, CI workflow, policy validation gate.

## Folder Layout

```text
eurohealth-ai-se/
├── .github/workflows/ci.yml
├── Dockerfile
├── docker-compose.yml
├── config/.env.example
├── data/sample_kb/
├── src/
│   ├── config.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── data_quality.py
│   ├── ingestion.py
│   ├── policy.py
│   ├── policy_gate.py
│   ├── audit.py
│   └── pipeline.py
└── tests/
```

## Local Commands

```bash
# from repository root
python3 -m pip install -r eurohealth-ai-se/requirements.txt

# run tests
python3 -m pytest eurohealth-ai-se/tests -v

# run policy validation gate
python3 eurohealth-ai-se/src/policy_gate.py --policy-dir governance/policies

# one-shot CLI query (indexes sample docs first)
cd eurohealth-ai-se
python3 -m src.pipeline --query "How do I reset VPN password?"

# run service
python3 -m src.pipeline --serve
```

## Docker

```bash
# build image
cd eurohealth-ai-se
docker build .

# run with governance policies mounted from repo root
docker compose up --build
```

## Runtime Notes

- If `OPENAI_API_KEY` is set, embeddings call OpenAI `text-embedding-3-small` with 1536 dimensions.
- Without `OPENAI_API_KEY`, deterministic local embeddings are used so CI/tests stay stable offline.
- Vector storage remains in-memory by design (Week 5 requirement).
- Confidence can be tuned via `.env` variables (`MIN_SIMILARITY_SCORE`, `MIN_UNIQUE_SOURCES`, `QUALITY_PENALTY_*`).
