# Pipeline Validation — AI-SE (Day 17)

## Objective

Build an automated validation layer that executes before indexing any KB page into the vector store.

## Implemented Checks

| Check | Rule | Result State | Action |
|---|---|---|---|
| Staleness scan | `last_modified` older than 180 days | `FAIL:STALE_xd` | Block indexing |
| Duplicate detection | SHA-256 hash already seen | `FAIL:DUPLICATE_OF:<page>` | Block indexing |
| Language detection | non-English when expected `en` | `FAIL:<lang>` | Block indexing |
| PII regex scan | email/phone/CZ ID detected | `WARN:...` | Index only redacted text |

## Error Handling and Retry Logic

- Ingestion retries each page up to 3 times.
- Failures are logged with page path, attempt number, and error reason.
- Terminal failures produce `ingestion_failed_after_retries` event in `logs/data-quality.jsonl`.

## Data Quality Logging

Each page produces a JSONL record with:

- `page_id`
- `checks` (staleness, duplicate, language, pii)
- `source_path`
- `result` (`INDEXED` or `BLOCKED`)

## Verification Commands

```bash
python -m pytest eurohealth-ai-se/tests/test_validation.py -v
python -m eurohealth-ai-se.src.pipeline --query "How do I reset VPN password?"
```
