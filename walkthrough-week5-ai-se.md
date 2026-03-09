# Week 5 AI-SE Walkthrough (AI Academy)

## 1) Analysis Order Followed

1. Instructor material: `edu/lessons/week-5/*.md`
2. Educational material: `edu/lessons/html/week-5/*.html`
3. Whole project audit (root + role folders + governance + architecture contracts)

No files under `edu/` were modified.

## 2) Consolidated AI-SE Requirements (Week 5)

### Day 16 (Initial Build)

- Deliver AI-SE platform scaffold with:
  - `README.md`
  - `Dockerfile`
  - `.github/workflows/ci.yml`
  - `src/`, `tests/`, `config/`, `.env.example`
- CI gates required: lint + test + policy YAML validation + secrets hygiene.
- Running baseline required (build/test reproducibility).

### Day 17 (Dirty Data / Pipeline Validation)

- Deliver `pipeline-validation.md` + code.
- Add validation layer before vector indexing:
  - staleness scan
  - duplicate detection
  - language detection
  - PII detection
- Add malformed-input handling + retry logic.
- Add data-quality logging output.

### Day 18 (Break It)

- Deliver failure report (`failure-report-[role]-[name].md`).
- Minimum: 5+ failure findings, top 3 fixed or fix-planned.
- Include cross-role dependency findings.

### Day 19 (Prove It)

- Deliver `evaluation-aise.md`.
- Validate CI/CD gates with evidence:
  - build tests
  - policy validation gate tests
  - smoke tests after deploy (`/health`, query, policy active, logging active)

### Day 20 (Mission Control)

- Deliver planning/operability artifacts:
  - `sprint-retro-[role].md`
  - `team-dependency-[role].md`
- Provide G/Y/R status, blockers, recovery plan, dependencies.

### Technical Constraints Applied

- Language/runtime: **Python 3.12**
- Embeddings model: **OpenAI `text-embedding-3-small` (1536 dimensions)**
- Vector storage: **in-memory**

## 3) Project Gaps Found Before Implementation

- `eurohealth-ai-se` had Day-16-style placeholders only.
- Dockerfile referenced non-existent files and invalid parent `COPY` usage.
- No actual application runtime in `eurohealth-ai-se/src`.
- No Day 17/18/19/20 AI-SE role artifacts in repo.
- CI file existed but was not aligned to real build/test/policy gates.

## 4) Implementation Completed

## Core AI-SE component (`eurohealth-ai-se/src`)

- `config.py`: central settings + env loading.
- `embeddings.py`: OpenAI embeddings provider + deterministic offline fallback.
- `vector_store.py`: in-memory cosine-similarity vector store.
- `data_quality.py`: staleness/duplicate/language/PII checks + redaction.
- `ingestion.py`: validated ingestion with retry logic + chunking.
- `policy.py`: YAML policy loading + enforcement decisions.
- `audit.py`: structured JSONL logging (queries + quality events).
- `policy_gate.py`: CI validation gate for governance policy files.
- `pipeline.py`: bootstrap ingest, query path, health endpoint, HTTP service.

## Deployment and CI (`eurohealth-ai-se`)

- Replaced `Dockerfile` with runnable Python 3.12 service image.
- Added `docker-compose.yml` with governance policy mount and healthcheck.
- Replaced CI workflow with jobs for:
  - lint
  - tests
  - policy validation gate
  - docker build
  - secrets scan
- Updated `config/.env.example` with full runtime/config knobs.
- Updated `requirements.txt` and `README.md`.

## Tests (`eurohealth-ai-se/tests`)

- Added import setup (`conftest.py`).
- Added policy gate tests.
- Added data-quality validator tests.
- Added pipeline integration test (ingestion + query + policy block).
- Updated smoke tests for governance and env hygiene expectations.

## Week 5 AI-SE deliverable docs created

- `eurohealth-ai-se/pipeline-validation.md`
- `eurohealth-ai-se/failure-report-ai-se-codex.md`
- `eurohealth-ai-se/evaluation-aise.md`
- `eurohealth-ai-se/sprint-retro-ai-se.md`
- `eurohealth-ai-se/team-dependency-ai-se.md`

## 5) Verification Commands

```bash
python3 -m pip install -r eurohealth-ai-se/requirements.txt
python3 -m pytest eurohealth-ai-se/tests -v
python3 eurohealth-ai-se/src/policy_gate.py --policy-dir governance/policies
cd eurohealth-ai-se && python3 -m src.pipeline --query "How do I reset VPN password?"
```

Docker:

```bash
cd eurohealth-ai-se
docker build .
docker compose up --build
```

## 6) File Change Summary

- All docker/compose/CI/application/deployment changes were made inside `eurohealth-ai-se`.
- `walkthrough-week5-ai-se.md` added at repository root per request.
- `edu/` was analyzed only; no modifications were made.
