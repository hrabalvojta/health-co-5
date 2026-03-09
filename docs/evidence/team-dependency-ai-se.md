# Cross-Role Dependency Map — AI-SE
## Hackathon Team: TBD

### What I HAVE (ready to share)
| Artifact | Format | Status |
|---|---|---|
| AI-SE runtime service (`src/pipeline.py`) | Python 3.12 | Working |
| Data-quality validation layer | Python module + JSONL logs | Working |
| CI gates (`ci.yml` + policy gate script) | YAML + Python | Working |
| Container/deploy assets | Dockerfile + compose | Working |

### What I NEED from each role
| From Role | What I Need | By When | Priority |
|---|---|---|---|
| FDE | Stable ingestion/retrieval contract and final query payload fields | Monday | HIGH |
| AI-SEC | Final rule set and multilingual sensitive-keyword coverage | Monday | HIGH |
| AI-DA | Confirmation of required log fields for dashboard ingestion | Monday | HIGH |
| AI-DS | Evaluation hooks for CI quality gates (threshold targets) | Tuesday | MED |
| AI-FE | Health/query endpoint assumptions and error response mapping | Tuesday | MED |
| AI-PM | Integration milestone sequencing and dependency lock dates | Monday | HIGH |

### Integration Risks
- FDE and AI-SE may diverge on metadata semantics (`language`, `last_modified`) unless contract is frozen.
- AI-SEC rules may expand after CI baseline, causing false green if policy gate checks stay too shallow.
- AI-DA may require additional audit fields; schema drift can break dashboards late in sprint.
