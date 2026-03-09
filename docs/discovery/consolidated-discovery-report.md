# Consolidated Discovery Report — EuroHealth AI Helpdesk

**Date**: Week 4, Day 13 (Sprint 1)
**Status**: FINAL
**Contributors**: All 7 roles

---

## 1. Confirmed Findings (Team Consensus)

### Finding 1: On-Premises Deployment is Non-Negotiable
EuroHealth's data residency requirements (GDPR Art. 44-49) and internal security policy mandate that all AI processing, including LLM inference, must occur on EuroHealth-owned infrastructure. No cloud-hosted LLM APIs (OpenAI, Anthropic, Google) are permitted for production use.

**Impact**: Must select an open-source LLM deployable on-prem (e.g., Llama 4 Scout via Ollama, fits single H100 with INT4 quantization).

### Finding 2: Knowledge Base is Confluence-Based (2,000 Pages)
EuroHealth's IT support documentation lives in Confluence, covering VPN setup, password resets, software installation, hardware requests, and compliance procedures across 8 EU countries. Content exists in EN, DE, and partially in CZ.

**Impact**: RAG pipeline must handle multilingual content. Chunking strategy must account for mixed-language pages.

---

## 2. Key Metrics from Discovery

| Metric | Value | Source |
|--------|-------|--------|
| Monthly IT tickets | ~10,000 | ServiceNow export |
| L1 tickets (AI-eligible) | ~4,000 (40%) | Category analysis |
| Avg. resolution time (L1) | 2.3 hours | ServiceNow SLA report |
| FTE cost per agent | €80,000/year | HR data |
| Target AI deflection rate | 75% of L1 | Industry benchmark |
| Projected annual savings | €168,000 | 3,000 deflected × 2.1 FTE |

---

## 3. Cross-Role Dependency Matrix

| Role | Produces | Consumes | Blocked By |
|------|----------|----------|------------|
| FDE | RAG pipeline API endpoint | Policy rules (YAML), KB documents | AI-SEC (policy format), AI-DA (log schema) |
| AI-SE | Docker image, CI pipeline | All source code, test suite | FDE (code structure), AI-DS (test data) |
| AI-DS | Golden dataset (20 Q&A pairs), eval script | RAG pipeline output, policy decisions | FDE (pipeline API), AI-SEC (policy rules) |
| AI-DA | Dashboard, monitoring queries | Log entries (JSONL) | FDE (log output), AI-SE (log schema) |
| AI-PM | Sprint board, stakeholder updates | All role deliverables, risk items | All roles (status updates) |
| AI-FE | Chat UI (HTML/CSS/JS) | Backend API endpoint | FDE (API contract), AI-SEC (error messages) |
| AI-SEC | Policy YAML files, PII detector, validator | — | — (produces first, others consume) |

---

## 4. Open Questions (To Resolve in Build Phase)

1. **Chunking strategy**: Optimal chunk size for multilingual Confluence pages? (500 vs 1000 tokens, overlap?)
2. **Embedding model**: Use multilingual embedding model or separate models per language?
3. **Escalation threshold**: At what confidence score should the AI escalate to a human agent?
