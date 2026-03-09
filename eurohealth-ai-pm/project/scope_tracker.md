# Scope Tracker — EuroHealth AI Helpdesk

**Owner**: AI-PM
**Last Updated**: Day 16

---

## IN SCOPE (Sprint 1)

| Feature | Role | Status | Notes |
|---------|------|--------|-------|
| RAG pipeline (query → retrieve → generate) | FDE | ✅ MVP | Uses keyword matching, real embeddings Day 17 |
| Policy enforcement (PEP) | FDE + AI-SEC | ✅ MVP | 3 YAML policy files, keyword + regex matching |
| Structured logging (JSONL) | FDE + AI-DA | ✅ MVP | Every query logged with full schema |
| Chat UI (text input + response) | AI-FE | ✅ MVP | HTML/CSS/JS, mock API call |
| Golden dataset (20 Q&A pairs) | AI-DS | ✅ MVP | EN only, DE/CZ in Sprint 2 |
| CI pipeline (lint + test + secrets) | AI-SE | ✅ MVP | GitHub Actions workflow |
| Sprint board + PM templates | AI-PM | ✅ MVP | Markdown-based tracking |
| Input validation + PII detection | AI-SEC | ✅ MVP | Regex patterns for email, phone |
| Monitoring dashboard mock | AI-DA | ✅ MVP | Markdown mockup, SQL queries |

## OUT OF SCOPE (Deferred to Sprint 2+)

| Feature | Reason | Target Sprint |
|---------|--------|---------------|
| Real LLM inference (Llama 4 Scout) | Requires GPU server setup | Sprint 2 |
| Supabase pgvector integration | Requires DB provisioning | Sprint 2 |
| Streaming response in UI | Nice-to-have, not MVP | Sprint 2 |
| DE/CZ language test cases | MVP is EN-only | Sprint 2 |
| Grafana dashboard (live) | Requires infrastructure | Sprint 3 |
| Load testing | Premature for MVP | Sprint 3 |
| User authentication | Requires IdP integration | Sprint 3 |
| Mobile responsive UI | Desktop-first for Day 16 | Sprint 3 |

## DEFERRED (Post-Sprint 3 / Phase 2)

| Feature | Reason |
|---------|--------|
| Multi-turn conversation | Architecture not designed for it yet |
| Feedback loop (thumbs up/down) | Requires UI + DB changes |
| A/B testing framework | Premature optimization |
| Automated retraining pipeline | No ML model to retrain yet |
