# Project Card — EuroHealth AI Helpdesk

> **Status:** In Progress
> **Last updated:** 2026-03-03
> **Consultant:** Mateusz Morkisz | **Role:** AI-PM

---

## 1. Problem

EuroHealth needed to reduce helpdesk operating cost while proving that AI support decisions are controlled, auditable, and compliant before the August 2026 board checkpoint. From the client’s perspective, the risk was not only slow ticket handling but fragmented AI initiatives across teams with no single governance mechanism. They required one program that could consolidate effort, show measurable weekly progress, and protect GDPR-sensitive operations. They also required on-prem execution to satisfy data sovereignty and regulatory expectations.

**Industry:** Healthcare (Insurance)
**Client size:** Mid-market
**Region:** DACH / EU multi-country

---

## 2. My Role & Contribution

| Area | What I did |
|------|-----------|
| **Primary responsibility** | Designed and implemented the AI-PM control artifacts: sprint board, daily standup template, stakeholder update template, and scope tracking workflow. |
| **Key decisions I made** | Established evidence-first delivery gates, enforced markdown+JSON audit artifacts as the MVP control plane, and prioritized policy-governed release readiness over feature expansion. |
| **Cross-functional work** | Defined dependency and handoff expectations with AI-SEC (policy baseline), AI-DS (evaluation evidence), AI-DA (KPI evidence), and AI-SE (control environment readiness). |

---

## 3. Approach

The team used an evidence-first build approach: implement the minimum functional helpdesk flow, insert governance checkpoints early, and make every critical action auditable. We aligned execution to build-week milestones and converted role outputs into decision-ready PM artifacts instead of waiting for end-phase reporting. Policy enforcement and logging were integrated directly into runtime flow so governance was operational, not just documented. Scope was intentionally constrained to MVP controls first, with clearly tracked deferred items.

**AI Innovation Lab Phase:** Build

**Design pattern(s):** RAG (MVP pipeline wrapper), Tool Use, Planning

**Key architectural decisions:**

| Decision | Options considered | Chosen | Why |
|----------|-------------------|--------|-----|
| PM control layer format | Slides/docs only / Operational markdown+state files | Operational markdown + persisted scope state | Fastest way to establish transparent governance cadence with low tooling overhead |
| Policy enforcement point timing | Post-hoc audit only / Pre-response enforcement | Pre-response enforcement in pipeline | Prevents unsafe output reaching users and creates deterministic policy traces |
| Decision evidence flow | Ad-hoc team updates / Structured artifact generation | Structured generated artifacts + JSONL logs | Supports repeatable Go/No-Go readiness and board-defensible traceability |

---

## 4. Technology Stack

| Layer | Technology |
|-------|-----------|
| **LLM** | Not yet integrated in current MVP code path (policy-governed pipeline placeholder) |
| **Orchestration** | Custom Python pipeline/service modules |
| **Vector DB** | Not yet integrated in current MVP code path |
| **Infrastructure** | Local/on-prem development baseline (Docker assets present) |
| **CI/CD** | GitHub Actions workflow (`ci-pipeline.yml`) |
| **Monitoring** | Structured JSONL audit logging + dashboard specification artifacts |
| **Frontend** | Not implemented in this codebase snapshot |

---

## 5. Results

| Metric | Before | After | Change |
|--------|--------|-------|--------|
| PM governance artifacts available | 0 standardized AI-PM runtime artifacts | 4 generated artifacts (sprint, standup, stakeholder, scope) | ↑ from none to operational baseline |
| Automated policy enforcement in runtime flow | No enforced PEP in pipeline | Pre-response PEP active with block/redact/redirect outcomes | ↑ governance control coverage |
| Structured debugging traceability | Minimal/no standardized runtime trace for PM flow | JSONL structured events with correlation and policy metadata | ↑ incident diagnosability |

**Qualitative outcomes:**
- Governance moved from static documentation to executable controls with auditable outputs.
- Team can run repeatable readiness checks via evaluation scripts and CI workflow.
- Sensitive prompts (e.g., salary requests) are demonstrably blocked by policy in runtime execution.

---

## 6. Governance & Compliance

- **EU AI Act classification:** High risk (program governance posture)
- **Human oversight model:** Human-in-the-loop escalation for policy/risk conditions
- **Data handling:** No hardcoded secrets; environment-variable configuration; policy controls for PII-sensitive outputs; on-prem deployment target
- **Evaluation framework:** Golden dataset + security dataset tests, plus policy-engine regression checks
- **Incident response:** Policy-triggered block/redact/redirect behavior with structured audit events for replay and analysis

---

## 7. Challenges & Lessons Learned

| Challenge | How we handled it | What I'd do differently |
|-----------|-------------------|------------------------|
| Baseline repo initially had stubbed runtime modules | Implemented modular AI-PM services, policy loading, and pipeline enforcement incrementally with tests | Define minimum executable architecture contracts earlier to reduce bootstrap rework |
| Governance docs were rich but runtime controls were not wired | Added YAML-driven policy engine and PEP path before user-visible response | Introduce contract conformance tests in parallel with documentation authoring |
| Artifact naming expectations differed from implemented file names | Added compatibility artifact files (`rag-pipeline.py`, `eval-suite.py`, `ci-pipeline.yml`) mapped to real logic | Lock naming conventions at project kickoff to avoid late aliasing |

---

## 8. Tags

**Domain:** `healthcare-insurance` `it-support` `knowledge-management`
**AI Pattern:** `rag` `policy-enforcement` `tool-use` `planning`
**Platform:** `python` `github-actions` `docker`
**Compliance:** `eu-ai-act` `gdpr` `on-prem`
**KAF Phase:** `build`
**Engagement type:** `academy-capstone`

---

## Metadata

| Field | Value |
|-------|-------|
| **Project duration** | 6 months target program; current implementation snapshot at build-week start |
| **Team size** | 7 role lanes (FDE, AI-SE, AI-DS, AI-DA, AI-PM, AI-FE, AI-SEC) |
| **Engagement model** | Kyndryl-led (academy delivery simulation aligned to client constraints) |
| **Client-shareable** | With anonymization |
| **Version** | 1.0 |
