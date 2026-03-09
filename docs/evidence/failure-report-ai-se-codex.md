# Failure Report — AI-SE — Codex
# Day 18 — Break Your Own System

## Summary
- Failures found: 6
- Fixed today: 3
- Fix plans documented: 2
- Remaining open: 1

## Failure Log

### Failure 1: Service started with empty index
- **Severity:** High
- **Input:** Start service without ingest directory
- **Expected behavior:** Explicit warning and stable health response
- **Actual behavior:** Silent empty runtime in previous scaffold
- **Root cause:** No ingestion bootstrap telemetry
- **Status:** Fixed
- **Fix:** Added `bootstrap_complete` event with indexed/skipped/failed counts; logs now explain why index is empty.
- **Evidence:** `src/pipeline.py` bootstrap event logging + `logs/data-quality.jsonl`

### Failure 2: Duplicate Confluence pages polluted retrieval
- **Severity:** High
- **Input:** Two pages with identical content
- **Expected behavior:** Duplicate should be detected and blocked from indexing
- **Actual behavior:** Both pages were indexed previously
- **Root cause:** Missing hash-based duplicate check
- **Status:** Fixed
- **Fix:** Added SHA-256 duplicate detection in `DataQualityValidator`.
- **Evidence:** `tests/test_validation.py::test_validator_detects_duplicate_and_language_mismatch`

### Failure 3: Old KB page was indexed without warning
- **Severity:** Medium
- **Input:** `last_modified: 2020-01-01`
- **Expected behavior:** Mark stale and block indexing
- **Actual behavior:** Previous scaffold had no freshness logic
- **Root cause:** No staleness policy in ingestion path
- **Status:** Fixed
- **Fix:** Added staleness threshold check (default 180 days) and blocking logic.
- **Evidence:** `tests/test_pipeline.py` includes stale legacy page blocked during bootstrap.

### Failure 4: Language mismatch not caught
- **Severity:** Medium
- **Input:** Czech text while expected language is English
- **Expected behavior:** Detect and block for routing
- **Actual behavior:** Not detected in previous scaffold
- **Root cause:** Missing language gate
- **Status:** Fixed
- **Fix:** Added deterministic EN/DE/CZ language heuristic and `FAIL:<lang>` status.
- **Evidence:** `tests/test_validation.py` language mismatch case.

### Failure 5: PII content stored unredacted
- **Severity:** Critical
- **Input:** Text containing personal email and phone number
- **Expected behavior:** Redact before indexing, keep warning in log
- **Actual behavior:** No redaction path in previous scaffold
- **Root cause:** No PII preprocessing step in ingestion
- **Status:** Fix plan
- **Fix:** Redaction implemented for regex-detected PII. Remaining work: add named-entity redaction for person names.
- **Evidence:** `DataQualityValidator.redact_pii()` and validation tests.

### Failure 6: Missing policy directory in container runtime
- **Severity:** Medium
- **Input:** Container run without mounted `governance/policies`
- **Expected behavior:** Non-crashing startup with explicit warning and degraded policy coverage
- **Actual behavior:** Risk of hidden misconfiguration
- **Root cause:** Runtime dependency not enforced at deploy layer
- **Status:** Fix plan
- **Fix:** Added docker-compose mount for `../governance/policies`; remaining work: enforce startup hard-fail in production mode.
- **Evidence:** `docker-compose.yml` volume mount + README runtime notes.

## Cross-Role Dependencies Discovered
- FDE ingestion output and AI-SE validation must share the same metadata contract (`last_modified`, language tag) to avoid duplicate filtering conflicts.
- AI-SEC policy rule coverage and AI-SE deployment gating must stay aligned; otherwise CI may pass while enforcement coverage is incomplete.
- AI-DA dashboard requires AI-SE quality log format stability (`result`, `checks`) for freshness/duplicate alerts.

## Top Priority for Day 19
- Validate CI/CD gates for build + policy validation + smoke tests and document pass/fail in `evaluation-aise.md`.
