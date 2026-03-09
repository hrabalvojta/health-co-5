# Sprint Board — EuroHealth AI Helpdesk

**Sprint**: Sprint 1 (Week 5: Days 16-20)
**Goal**: Each role delivers a working MVP artifact
**Sprint Owner**: AI-PM

---

## Board

### TODO

| ID | Task | Role | Priority | Estimate |
|----|------|------|----------|----------|
| T-15 | Add DE/CZ test cases to golden dataset | AI-DS | Medium | 2h |
| T-16 | Create Grafana dashboard from SQL queries | AI-DA | Medium | 3h |
| T-17 | Add streaming response to Chat UI | AI-FE | Medium | 2h |
| T-18 | Configure 3-year log retention | AI-SE | Medium | 1h |
| T-19 | Add second PII pattern (German ID) | AI-SEC | Low | 1h |
| T-20 | Prepare Sprint 1 demo for stakeholders | AI-PM | High | 2h |
| T-21 | Integrate real LLM (Llama 4 Scout via Ollama) | FDE | High | 4h |

### IN PROGRESS

| ID | Task | Role | Priority | Started |
|----|------|------|----------|---------|
| T-01 | Build RAG pipeline skeleton | FDE | Critical | Day 16 |
| T-02 | Set up Docker + CI pipeline | AI-SE | Critical | Day 16 |
| T-03 | Create golden dataset (20 Q&A) | AI-DS | Critical | Day 16 |
| T-04 | Define log schema + first query | AI-DA | High | Day 16 |
| T-05 | Create sprint board + templates | AI-PM | High | Day 16 |
| T-06 | Build chat UI (HTML/CSS/JS) | AI-FE | High | Day 16 |
| T-07 | Build input validator + PII detector | AI-SEC | Critical | Day 16 |

### DONE

| ID | Task | Role | Completed |
|----|------|------|-----------|
| T-08 | Consolidated Discovery Report | All | Day 13 |
| T-09 | Solution Design document | All | Day 13 |
| T-10 | Interface Contracts | All | Day 13 |
| T-11 | EU AI Act Classification | All | Day 14 |
| T-12 | Policy YAML files | AI-SEC | Day 14 |
| T-13 | Governance Charter | AI-PM + FDE | Day 14 |
| T-14 | Go/No-Go pitch + approval | All | Day 15 |

---

## Role Task Summary

| Role | Total Tasks | TODO | In Progress | Done |
|------|-------------|------|-------------|------|
| FDE | 4 | 1 | 1 | 2 |
| AI-SE | 4 | 1 | 1 | 2 |
| AI-DS | 4 | 1 | 1 | 2 |
| AI-DA | 4 | 1 | 1 | 2 |
| AI-PM | 4 | 1 | 1 | 2 |
| AI-FE | 3 | 1 | 1 | 1 |
| AI-SEC | 4 | 1 | 1 | 2 |

## Blockers

| Blocker | Affects | Owner | Status |
|---------|---------|-------|--------|
| No real LLM deployed yet | FDE pipeline returns raw chunks | FDE + AI-SE | Day 17 planned |
| CZ language test data missing | AI-DS eval incomplete for CZ | AI-DS | Day 17 planned |
