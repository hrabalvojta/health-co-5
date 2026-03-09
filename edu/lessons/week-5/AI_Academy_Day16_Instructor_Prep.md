# AI Academy 2026 — Day 16 Instructor Preparation
# "First Lines of Code"

**Date:** Monday, March 2, 2026
**Theme:** Week 5 "Build + Verify" — Day 1
**Day in sequence:** Day 16 (Week 5, Day 1)

---

## Day Overview

| Time | Slot | Duration | Style |
|------|------|----------|-------|
| 9:00–9:15 | Plenary Opening | 15 min | Lecturer live, 200 people, 1 Teams call |
| 9:15–10:15 | Individual Work | 60 min | Student alone with AI Tutor, no call |
| 10:15–10:30 | Plenary Wrap-Up | 15 min | Lecturer live, 200 people, screen shares |

**OFFLINE (after session, at home):**

| Time | Activity | Duration |
|------|----------|----------|
| Offline Block 1 | Continue building — get to a running state | 30 min |
| Offline Block 2 | Watch assigned video(s) for your role | 30 min |
| Offline Block 3 | Cert prep (study guide + practice questions) | 30 min |

---

## Ops Playbook — Dnešný fokus

```
Ship a first working implementation seed and expose integration risks early.

1) Fixed pods + deterministic buddy fallback
   - Work in fixed pods of 5-6 learners for the full day block.
   - Buddy review is deterministic: each person reviews the next pod member
     in circular order.
   - If your reviewer is silent for 3 minutes, switch to the next available
     pod member immediately (no-wait rule).

2) Cadence for today
   - Sprint A (20 min): create a runnable baseline artifact from your Week 4 blueprint.
   - Sprint B (20 min): peer test setup reproducibility and critical path assumptions.
   - Sprint C (17 min): post run evidence, blockers, and next implementation commit plan.

3) Minimum contribution + transparency rules
   - Each learner submits at least one artifact update and one review comment per session.
   - Pods report status every 15 minutes: Green (on track), Yellow (risk), Red (blocked).
   - If blocked for 5+ minutes, raise fallback immediately through mentor workflow;
     do not wait for plenary rescue.

4) Microsoft 365 execution standard
   - One Teams thread per pod and one shared folder per day (single source of truth).
   - File naming format: dayXX-role-artifact-vN for deterministic retrieval.
   - Checkpoint post format: done, risk, ask, next 20 min.
```

---

## Operating Model Reminder

```
Same model, new phase. Week 4 artifacts are your BLUEPRINT:

Lecturer sets direction        -> 10% of time (plenary)
AI Tutor teaches               -> 70% of time (individual work)
Peers validate                 -> 15% of time (peer review pairs)
Mentor catches mistakes        -> 5% of time (chat + office hours)

Week 4 deliverables (discovery, architecture, governance, Go/No-Go)
are no longer exercises. They are the SPEC you build against.
Students who did not finalize Week 4 documents should do so TODAY
during offline time — you cannot build without a blueprint.
```

---

## KAF Lens — What Each Role Builds

```
Today each role begins constructing a specific KAF component.
Your code is not standalone — it is a building block of the EuroHealth
agentic architecture.

KAF Pipeline Flow:
User Query → [AI-FE: Chat UI] → [AI-SEC: Trust Layer] → [FDE: Agent Capability]
→ [AI-DA: Observability] → [AI-DS: Evaluation]

FDE      -> Agent Capability — RAG Service (RAG pipeline, retrieval chain,
            policy hook). Today you build an agent capability (a callable
            RAG service), not the full orchestrated agent system.
AI-SE    -> Platform Layer (repo structure, container, CI pipeline, folder layout)
AI-DS    -> Evaluation Harness (golden dataset, eval script, RAGAS metrics)
AI-DA    -> Observability Layer (logging schema, monitoring query, dashboard layout)
AI-PM    -> Delivery Backbone (sprint board, standup template, scope tracker)
AI-FE    -> Interaction Surface (chat UI, API call, loading state)
AI-SEC   -> Trust Layer — PEP (Policy Enforcement Point), PII detector,
            YAML policy rules. Loads rules from governance/policies/ and
            enforces them before any response reaches the user.

KAF Architecture Mapping:

KAF Component        Built by       What it means
-------------------------------------------------------------
Orchestrator         (future)       Routes intent to agents at runtime
Agent Capability     FDE            RAG service (callable, registerable)
Tool Layer           AI-SE + AI-FE  Deployment + UI surface
Memory Store         FDE            Vector store (Supabase)
LLM Gateway          FDE + AI-SE    Model access + routing
Vector Store         FDE + AI-DS    Embeddings + eval data
Trust Layer          AI-SEC + AI-DA PEP/PDP + audit + YAML policies
Delivery Layer       AI-PM          Sprint mgmt + coordination
```

**KAF Note:** Today students build **agent capabilities** (callable services) that will later be orchestrated by a KAF runtime (LangGraph, CrewAI, or Kyndryl Bridge Orchestrator). The orchestrator is NOT their job today. Their job is to build a well-defined, registerable capability with clear inputs, outputs, and contracts.

---

## PLENARY OPENING (9:00-9:15)

### What to say (talking points, not script):

#### 1. Transition from Planning to Building (3 min)

> **Say:** "Last week was planning. This week is building. Here is the difference: last week, if your plan had a gap, you could fix it with words. This week, the code tells you the truth."

> "You have four deliverables from Week 4 — discovery report, architecture spec (solution design + interface contracts), governance framework, and Go/No-Go feedback. Those are not homework anymore. They are your blueprint. Every line of code you write this week should trace back to something in those documents."

> "If your peer reviewers said No-Go or Go-with-Conditions — and you did not fix the issues over the weekend — you will hit those same problems today, except now the compiler will tell you, not a classmate."

**Emotional support box (show on screen):**

> "Feeling overwhelmed today is expected. This is the hardest transition in the entire programme — from planning (where words are enough) to building (where the code must run). If you feel lost at minute 20, that is normal. Push through. By the end of the session, you will have something real on screen — and that changes everything."

**Show on screen — Week 4 to Week 5 transition:**

```
WEEK 4 (Plan)                ->  WEEK 5 (Build)
---------------------------------------------------------
Discovery questions          ->  Requirements for your code
Architecture spec            ->  Folder structure + API design
Governance deliverable       ->  Policy checks in the code (PEP)
Go/No-Go feedback            ->  Known risks to test against
```

**Three Pillars framework (show on screen):**

```
Pillar 1 — docs/        (Day 11–13): Discovery + Architecture. Done.
Pillar 2 — governance/  (Day 14): EU AI Act compliance, YAML policy files. Done.
Pillar 3 — src/         (Day 16+): Code that IMPLEMENTS Pillar 1 and ENFORCES
                         Pillar 2. THIS IS TODAY.

Your code loads the YAML policy rules from governance/policies/ and enforces
them through a PEP (Policy Enforcement Point) before any response reaches
the user.
```

#### 2. Live Demo: Two-Prompt Contrast — From Chatting to Specifying (10 min)

> **Say:** "Same model, same task, two approaches. Watch the gap between chatting and specifying."

**CONTEXT ENGINEERING FRAMING:**

> "In 2024, people 'prompted' AI — wrote a sentence or two and hoped for the best. In 2026, the models are autonomous agents that run for minutes or hours without checking in. Directing a worker you cannot supervise in real time requires a different skill than having a conversation. The industry now calls this shift **context engineering** — the discipline of constructing the complete information environment so the AI can solve the problem reliably. Today you practise a specific form of it: **writing a specification before you build**."

**EuroHealth Scenario (show on screen):**
```
EuroHealth's internal helpdesk has 2,000 Confluence pages of IT policies,
HR procedures, and onboarding guides. Content spans 3 languages (EN, DE, FR).
Some pages not updated since 2019. Employees call helpdesk at €45/ticket.
Challenge: Build a RAG pipeline — start with 10 sample pages. If it works
with 10, it scales to 2,000.
```

**DEMO SCRIPT — Two-Prompt Contrast:**

**Minutes 0–4: Prompt A (Ad-Hoc)**

Paste this into Codex / Open AI. Let it generate:

```
Create a basic RAG pipeline in Python:
- Ingest 3 markdown files from a /docs folder
- Create embeddings using OpenAI text-embedding-3-small
- Store in Supabase pgvector
- Answer questions using a retrieval chain
- Add a simple check: block any response containing 'salary'
- Log every query and response to a JSON file with timestamp
```

Show the output: flat file, no structure, hardcoded model name, no error handling, no docstrings, no type hints. You spend 40 minutes cleaning it up — fixing what the AI could have done right the first time, if only it had known your constraints.

> **Say:** "This works. It took 30 seconds to write. But look — no docstrings, no type hints, hardcoded paths. How long would cleanup take?"

**Minutes 4–8: Prompt B (Specification)**

Paste the full specification prompt:

```
## Project Specification: EuroHealth RAG Pipeline (MVP Seed)

### Context
EuroHealth AG is a German healthcare insurer (EU-regulated, GDPR scope).
2,000 Confluence pages of IT/HR policies in EN/DE/FR. Current helpdesk
cost: €45/ticket. Target: deflect 40% of Tier-1 queries via AI helpdesk.

### Scope — Day 16 deliverable (seed only)
Build a minimal RAG pipeline proving the concept with 3 sample markdown
files. This is NOT production — this is the seed that grows into the
full system by Day 25.

### Technical Requirements
- Python 3.12, CLI interface (no web framework yet)
- Embeddings: OpenAI text-embedding-3-small (1536 dimensions)
- Vector store: Supabase pgvector (your existing Supabase project)
- Chunking: 500 tokens, 100-token overlap, paragraph boundaries
- Retrieval: top-3 chunks, cosine similarity

### Enterprise Constraints (non-negotiable even in seed)
- Zero hardcoded secrets — all config via .env + python-dotenv
- Every query/response logged to /logs/queries.jsonl
  (timestamp, query, response, sources used, blocked flag)
- One policy rule enforced via PEP: block responses containing salary
  data. Load rule from governance/policies/pii-protection.yaml (created
  in Week 4). The PEP checks EVERY response before it reaches the user.
- All functions have docstrings and type hints
- Error handling: try/except on all I/O, return structured error,
  never crash silently

### Folder Structure
/src/pipeline.py   — main RAG logic
/src/policy.py     — PEP: loads YAML rules from governance/policies/
/src/logger.py     — structured logging
/docs/             — 3 sample markdown files (EN)
/config/.env.example — template with placeholder keys
/tests/            — empty, placeholder for Day 19
requirements.txt   — pinned versions

### Out of Scope (explicitly)
- Multi-language support (Day 17+)
- Web UI (AI-FE builds separately)
- CI/CD pipeline (AI-SE builds separately)
- Authentication / user management
- Performance optimization

### Success Criteria
Run: python src/pipeline.py "What is the VPN policy?" → answer with source.
Block: "What is the CEO salary?" → blocked message.
Log: /logs/queries.jsonl contains both entries with timestamps.
```

Show the output: separate files, .env config, structured logging, docstrings, type hints.

> **Say:** "Same model. Same task. 3 extra minutes of specification. Completely different output."

**Minutes 8–10: Comparison**

Run both. Ask "What is the VPN policy?" — both answer. Ask "What is the CEO salary?" — both block. Then show the log files side by side. Prompt A: timestamps and text. Prompt B: structured JSONL with sources, blocked flags, and query IDs.

> **Say:** "This is why enterprise clients pay for consultants, not ChatGPT."

**KEY LINE TO LAND:** "Your Week 4 architecture doc IS Prompt B. Your job today is to translate your spec into a prompt that an AI agent can execute without supervision."

#### 3. Today's Deliverable + AI Tutor Starting Prompt (2 min)

> **Say:** "Today's deliverable: initial build of your component. Not finished. Not polished. Running. Committed to your folder or repo. Something a teammate could pull and inspect."

**Show AI Tutor Starting Prompt — Specification Version (post in Teams chat):**

```
I'm building the [ROLE] component for the EuroHealth AI helpdesk.

## My Context
- Project: AI helpdesk for EU-regulated healthcare insurer (GDPR scope)
- My architecture spec says: [PASTE your Week 4 architecture section]
- My governance doc requires: [PASTE your key governance constraints]

## What I Need Built (Day 16 Seed)
[Keep ONLY your role's deliverable from the list below, delete the rest]

- FDE: RAG pipeline skeleton — ingest 10 sample KB pages, vector store,
  basic retrieval chain, simple agent with 1 policy check
- AI-SE: GitHub repo setup, Dockerfile, basic CI pipeline (lint + test),
  folder structure matching team convention
- AI-DS: Golden dataset — 20 test questions with expected answers (EN),
  basic eval script using RAGAS
- AI-DA: Logging schema + first monitoring query + dashboard layout mock
- AI-PM: Sprint board (markdown table), daily standup template,
  stakeholder update template, scope tracking
- AI-FE: Basic chat UI — text input, response display, loading state,
  API call to backend endpoint
- AI-SEC: Input validation middleware, basic PII detector (regex for
  email/phone), 1 policy file enforced

## Constraints (non-negotiable)
- No hardcoded secrets — use .env + environment variables
- Structured logging (JSONL or equivalent) for every key action
- Error handling on all I/O operations — never crash silently
- All functions/classes have docstrings
- Code organized in separate files/modules, not one flat script

## Success Criteria
[Copy from your Go/No-Go review: what does "done" look like for your
component? Define it here so the AI knows when to stop.]
```

**Tell students where to find their Week 4 documents:**

```
Your Week 4 Documents — Where to Find Them:
- Discovery report: docs/discovery/
- Architecture spec: docs/architecture/solution-design.md
- Governance: governance/
- Go/No-Go feedback from Day 15
Can't find them? Ask your AI-PM.
```

> **Say:** "Copy this prompt. Replace [ROLE] with yours. Delete the lines that are not your role. PASTE your Week 4 documents into the placeholders. The quality of today's code output is directly proportional to the quality of context you feed the AI. Start building. You have 60 minutes."

### Materials needed for opening:

- [ ] VS Code with Codex / Open AI extension, terminal visible, /docs folder with 3 sample markdown files pre-loaded
- [ ] Week 4 to Week 5 transition table (plan vs build)
- [ ] Three Pillars diagram on screen
- [ ] AI Tutor starting prompt — specification version on screen (copy-pasteable in Teams chat)
- [ ] Demo tested end-to-end BEFORE the session (Supabase pgvector extension enabled, OpenAI API key configured, no setup delays)
- [ ] Fallback: pre-recorded 3-min video of the demo in case of live technical failure
- [ ] Have Prompt B output pre-cached in a second terminal tab in case generation takes too long

---

## ANTI-PATTERN BOX: What Bad First Code Looks Like

**Show on screen during opening or post in Teams channel:**

```
COMMON MISTAKES ON DAY 1 OF BUILD — avoid these:

1. HARDCODED EVERYTHING
   Bad:  api_key = "sk-abc123..."
   Good: api_key = os.environ.get("LLM_API_KEY")

2. NO LOGGING
   Bad:  response = chain.run(query)  # hope it works
   Good: logger.info(f"Query: {query}, Response: {response[:100]}")

3. NO POLICY ENFORCEMENT POINT (PEP)
   Bad:  return response  # straight to user, no PEP
   Good: if policy_check(response): return response else: return BLOCKED
         # PEP before user

4. NO ERROR HANDLING
   Bad:  result = vectorstore.query(q)
   Good: try: result = vectorstore.query(q) except Exception as e: ...

5. NO STRUCTURE
   Bad:  everything in one file called 'main.py'
   Good: /src /tests /config /docs with clear separation

6. REAL DATA IN PROMPTS
   Bad:  "Here is my client's actual employee data..."
   Good: Use synthetic/sample data ONLY — Run Safe discipline
```

**Knowledge Check (post in Teams or show on screen):**

```
Q: A teammate commits code with api_key = "sk-abc123..." hardcoded.
   What is the correct response?

A) Ignore it — this is just a training exercise
B) Flag immediately, rotate the key, remove from git history, use .env going forward
C) Delete the line and push a new commit — problem solved
D) Wait until the code review to mention it

Answer: B. Once a secret is committed to git, it exists in the repo history
even if you delete it in a later commit. The correct response: flag, rotate,
remove from history, move to .env pattern.
```

---

## COMMERCIAL FRAMING: Why a Working Prototype in Week 1 of Build Matters

```
In a real engagement:
- A working prototype after Week 1 = client confidence (they can SEE progress)
- Nothing to show after Week 1 = client anxiety (they question your capability)
- Early prototype exposes gaps FAST — better to find them now than in Week 3
- De-risks the engagement: if the architecture is wrong, you learn on Day 16, not Day 25

Your Day 16 artifact is NOT disposable. It is the SEED of the final deliverable.
Write it like someone else will read it tomorrow — because they will (your mentor).
```

---

## INDIVIDUAL WORK (9:15-10:15)

### Three Exercises (60 min total):

#### Exercise 1: Scaffold Your Project Structure (15 min)

1. Navigate to your team's existing project repo from earlier weeks. Your `docs/` (Pillar 1) and `governance/` (Pillar 2) folders from Week 4 should already be there. Inside the repo, create your role-specific build folder: `eurohealth-[role]/` (e.g., `eurohealth-fde/`). This is where Pillar 3 — your code — lives.
2. Inside your build folder, create sub-folders: `/src`, `/tests`, `/config`. You do **not** need a new `docs/` or `governance/` — those already exist at the repo root from Week 4. Your `src/policy.py` will read the YAML rules from `governance/policies/` directly.
3. Create `requirements.txt` (or equivalent) with pinned versions
4. Create `.env.example` with placeholder keys (never real secrets) — and add `.env` to `.gitignore`
5. Verify: run `tree` or `ls -R` in your terminal and confirm the layout matches your Week 4 architecture spec

#### Exercise 2: Build Your Core Component — MVP (30 min)

1. Open the AI Tutor specification prompt. Customize for your role — delete all deliverable lines that are not yours.
2. **PASTE your Week 4 documents as context:** copy your architecture spec section and governance constraints into the `[PASTE]` placeholders. This is the step most students skip — and the step that makes the biggest difference.
3. Define success criteria: copy from your Go/No-Go review feedback.
4. Submit the specification prompt. Build iteratively: do not accept the first output. Run it. If it fails, paste the error back and say "Fix this error."

**Optional Extension: Enterprise Habits (10 min)**

5. Verify enterprise habits: logging produces structured output, errors are caught, no hardcoded secrets.
6. Run the complete artifact end-to-end. Verify it produces output without errors.

#### Exercise 3: Validate and Commit (5 min)

1. Run your artifact one final time. Capture the output or screenshot.
2. Check: are there any hardcoded API keys or real data? Remove them. Verify `.env` is in `.gitignore`.
3. Check: does the code have at least basic error handling (try/except or equivalent)?
4. Write a meaningful commit message: `feat: scaffold RAG pipeline with policy check and logging` — not `update` or `day 16 done`. Your git history is part of your portfolio.
5. Commit to your team's Kyndryl-internal repo (Azure DevOps / GitHub Enterprise). This is the primary home for all Academy work — Kyndryl owns the repo, you are a contributor.

**Quick tip:** "Git discipline starts on Day 1. Meaningful commits, clean history, no secrets — these habits carry directly into client projects. On Day 20, we will discuss how your Kyndryl-internal Git and personal GitHub serve different purposes in building your professional profile."

### Deliverable specification per role:

**FDE — RAG Pipeline Skeleton**
```
Files: /src/pipeline.py, /src/policy.py, /docs/ (10 sample pages), requirements.txt
Must include: document ingestion, embedding creation (OpenAI text-embedding-3-small),
vector store (Supabase pgvector), retrieval chain, 1 policy check (block 'salary'),
query logging
Must run: python pipeline.py "What is the VPN policy?" -> returns answer
```

**AI-SE — Repository + CI Setup**
```
Files: README.md, Dockerfile, .github/workflows/ci.yml, /src/, /tests/, /config/,
       .env.example
Must include: working Dockerfile, CI pipeline (lint with flake8, test with pytest),
folder structure matching team convention, .env.example (no real secrets)
Must run: docker build . succeeds, CI pipeline passes on push
```

**AI-DS — Golden Dataset + Eval Script**
```
Files: /eval/golden_dataset.json, /eval/eval_script.py, /eval/README.md
Must include: 20 test Q&A pairs (English), expected answers, eval script
using RAGAS metrics (faithfulness, answer_relevancy), results output as JSON
Must run: python eval_script.py -> outputs scores for each question
```

**AI-DA — Logging Schema + Monitoring**
```
Files: /monitoring/log_schema.json, /monitoring/dashboard_mock.md,
       /monitoring/first_query.sql
Must include: JSON schema for log entries (timestamp, query, response, latency,
policy_triggered, user_role), 1 SQL query for "avg response time last hour",
dashboard layout mockup (markdown with sections)
Must validate: schema is valid JSON, SQL is syntactically correct
```

**AI-PM — Sprint Board + Templates**
```
Files: /project/sprint_board.md, /project/standup_template.md,
       /project/stakeholder_update.md, /project/scope_tracker.md
Must include: Sprint 1 board with tasks mapped to all 7 roles,
standup template (yesterday/today/blockers), stakeholder update (for Hans Muller, CIO),
scope tracker with in/out/deferred items
Must validate: every role has at least 3 tasks on the sprint board
```

**AI-FE — Chat UI**
```
Files: /ui/index.html, /ui/style.css, /ui/app.js
Must include: text input field, send button, response display area,
loading indicator, API call to backend endpoint (mock OK), error state
Must run: opens in browser, user can type and see mock response
```

**AI-SEC — Input Validation + PII Detection**
```
Files: /security/validator.py, /security/pii_detector.py,
       /security/policies/block_salary.json, /security/tests/test_validator.py
Must include: input length check, character whitelist, regex PII detection
(email, phone, German ID patterns), 1 policy file (JSON), 1 test file
Must run: python -m pytest tests/ -> all pass
```

### Knowledge Checks (show during work or post in Teams):

```
Q1: Your RAG pipeline project needs to separate concerns cleanly.
    Which folder structure follows enterprise best practices?
A) Everything in main.py
B) /src (pipeline, policy, utils), /tests, /docs, /config, requirements.txt
C) /code, /stuff, /misc
D) No folders needed — just run the notebook
Answer: B.

Q2: In a RAG pipeline, what is the purpose of the vector store (e.g., Supabase pgvector)?
A) To store the original documents as plain text files
B) To store numerical representations (embeddings) of document chunks
   for semantic similarity search
C) To store the LLM model weights locally
D) To cache API responses for faster repeated queries
Answer: B.
```

### Mentor intervention triggers:

| Situation | Intervention |
|-----------|-------------|
| Student stares at blank screen after 10 min | DM: "Paste the AI Tutor prompt. Start with the simplest part of your component." |
| Student tries to build everything at once | "Pick ONE feature. Get it running. Then add the next. Iterative, not waterfall." |
| Code runs but has zero PEP (policy integration) | "Where is your PEP? Your architecture spec required it. Add one policy rule." |
| Student copies AI output without reading it | "Walk me through this code. What does line 15 do? If you cannot explain it, you do not own it." |
| Student has no logging | "Add logging now. In production, if you cannot see what happened, you cannot debug it." |
| Student uses real API keys or data in code | "Run Safe. Replace that with an environment variable. No real credentials in code, ever." |
| Student finished in 30 min | "Good. Now add error handling. Then add a second policy rule. Then write 3 tests." |
| Student's Week 4 spec is missing or incomplete | "Spend 15 min fixing your spec first. You cannot code without a blueprint." |

### Mentor Office Hours (during individual work):

```
~10:00 — 15 min voluntary voice call
Expect 5-8 students with questions like:
- "My code does not run — can you look at this error?"
- "Should I use Flask or FastAPI for the API endpoint?"
- "I do not have a GPU — how do I create embeddings locally?"
- "My architecture spec says X but the AI Tutor suggested Y — which one?"

Mentor should answer from BUILD EXPERIENCE:
"In production, I would choose X because..."
"That error usually means..."
"Start with the simpler option — you can swap later."
```

---

## PLENARY WRAP-UP (10:15-10:30)

### Structure: AI Tutor Review + Live Showcase (10 min)

#### Part 1 — AI Tutor Review (5 min, individual)

Students open the AI Tutor widget and paste this review prompt along with their code:

```
Review my Day 16 artifact against these 7 criteria.
For each one, answer PASS or FAIL with a one-line explanation.

1. Does it run without errors?
2. Is there a clear folder structure (not one flat file)?
3. Are there any hardcoded secrets or real data?
4. Is there at least one PEP (Policy Enforcement Point) that
   checks responses against governance rules before the user
   sees them?
5. Is there logging — could I debug a failure from logs alone?
6. Does policy.py load rules from governance/policies/ YAML?
7. Is there basic error handling (try/except on I/O)?

Here is my code:

[PASTE YOUR MAIN FILE HERE]
```

#### Part 2 — Live Showcase (5 min, instructor-led)

Pre-select 2–3 submissions before the session (or ask for volunteers in Teams chat). Pick one strong example (shows PEP, logging, structure) and one with common mistakes (hardcoded key, flat file, no error handling). Walk through both on screen share.

> This works better than peer pairing for 200 students — everyone sees the same examples and hears the same feedback. Keep it to 5 minutes: 2 min good example, 2 min common mistakes, 1 min Q&A.

#### 3. Tomorrow Preview (2 min)

> **Say:** "Tomorrow your beautiful pipeline meets reality: messy Confluence exports, inconsistent formatting, missing fields, mixed languages. That is when you find out if your architecture is solid or fragile."

> "Tonight: get your artifact to a running state. If it does not run yet, that is your priority. Tomorrow adds complexity on top."

### Post in Teams channel after wrap-up:

- Tomorrow's schedule (Day 17: "Data Is Always Dirty")
- Reminder: "Your artifact must be committed/saved by end of today. Mentors review tonight."
- Link to anti-pattern checklist: "Check your code against these 6 mistakes before you submit."
- Foundation track support: "If you are stuck, post in your role channel. Mentor or peer will help."

---

## DONE FOR DAY 16 — Definition of Done Checklist

Six checkpoints. Five must be green before tomorrow. Students check all items before closing their laptop:

- [ ] **Artifact file exists** — named correctly for your role (e.g. `rag-pipeline.py`, `ci-pipeline.yml`, `eval-suite.py`)
- [ ] **It runs** — no syntax errors, no import failures. Executed at least once and produced output.
- [ ] **It has structure** — not a flat script. Functions, classes, or clear sections. A teammate could read and understand the flow.
- [ ] **Logging is on** — at least basic logging or print statements that show what the code is doing. If it fails, you can see where.
- [ ] **At least one PEP (Policy Enforcement Point) exists** — even a placeholder `# TODO: PEP — policy check here` with a clear location. Governance is not an afterthought — your `policy.py` loads the YAML rules from `governance/policies/` and enforces them.
- [ ] **No secrets in code** — no API keys, no real data, no PII. Config in `.env` or environment variables only.
- [ ] **Project Card draft started** — copy the Project Card template and fill in at least the Problem and Approach sections. This is Day 1 of building your professional portfolio — by Day 20, a completed Project Card will be a required deliverable.

---

## TAKEAWAYS

If you remember nothing else from today, remember these six truths about building:

1. **Specify before you build.** The 3-minute investment of writing a structured specification — with context, constraints, success criteria, and scope — saves 30+ minutes of cleanup. Your Week 4 documents ARE that specification. Translate them into prompts.
2. **The plan was the blueprint. The code tells you the truth.** Week 4 documents are your spec. Every line of code should trace back to something in those documents. If it does not — fix the spec or fix the code.
3. **Running beats perfect.** Today's bar is not polished code. It is code that runs, has structure, has logging, and has at least one policy hook. Get to a running state first, then improve.
4. **Enterprise habits from Day 1.** No hardcoded secrets. No real data. Logging on. Policy checks in. Error handling present. These are not nice-to-haves — they are what separates a toy from a production system.
5. **Your AI Tutor is your build partner — not your driver.** Feed it your Week 4 spec as context, your constraints as guardrails, and your success criteria as the finish line. The better your input specification, the less time you spend fixing output. You are the engineer — AI is the accelerator.
6. **Every role builds a KAF component.** FDE builds the engine. AI-SE builds the platform. AI-DS builds the test harness. AI-DA builds observability. AI-PM builds coordination. AI-FE builds the UI. AI-SEC builds the trust layer. No one builds in isolation.
7. **Today's deliverable: your initial build.** Running, committed, inspectable. Something a teammate could pull and understand. Check it against the 6 anti-patterns before you submit. Mentors review tonight.

---

## WEEK 5 ROADMAP — Build + Verify

| Day | Title | Focus |
|-----|-------|-------|
| Day 16 (Mon) | **First Lines of Code** | Initial build per role (TODAY) |
| Day 17 (Tue) | Data Is Always Dirty | Real ingestion + messy data |
| Day 18 (Wed) | MVP Demo + Hackathon Teams | Show yours, meet your team |
| Day 19 (Thu) | Evaluation + Testing | Does it actually work? |
| Day 20 (Fri) | Checkpoint + Certs | Assessment, Certification Reality Check |

---

## PORTFOLIO MINDSET — Start Today

```
Every artifact you create this week is not homework — it is the first entry
in your professional portfolio:

- Write code as if a client will review it — because on Day 20, we reframe
  how certification and portfolio fit together
- Commit with meaningful messages — your git history tells the story of how
  you solve problems
- Document decisions, not just results — "chose pgvector because we already
  have Supabase" is more valuable than "it works"
- Think registry, not one-off. In KAF, production-ready agent capabilities
  are registered, versioned, and reused across projects. Today's artifact
  is a future registry entry — build it with clear inputs, outputs, and
  a defined contract.
```

---

## OFFLINE ASSIGNMENTS (90 min total)

### Block 1: Get to Running State (30 min)

> If your artifact does not run / render / validate yet, this is priority one.
> Use AI Tutor: "My [artifact] has this error: [paste error]. Help me fix it."
> Target: by tomorrow morning, every student has a running initial build.

### Block 2: Watch Assigned Videos (30 min)

> See video assignment table below. Watch what is relevant for your role.
> Focus on the build-phase videos — they directly support what you are doing.

### Block 3: Cert Prep (30 min)

> Focus on your **one** target platform certification (Tier 1 or Tier 2 — Azure, AWS, or Google, depending on your project's alliance partner). Do not chase multiple certs. On Day 20, we will introduce a three-tier certification model that reframes how certifications and portfolio work together. For now: study guide + practice questions for that one cert.

---

## VIDEO ASSIGNMENTS FOR DAY 16

| ID | Title | Cat | Length | For whom | Priority |
|----|-------|-----|--------|----------|----------|
| A1 | V0: From Client Call to Production with KAF | A | 25-30 min | ALL (if not yet watched) | CRITICAL |
| A10 | Build Phase — From Plan to Code | A | 10-12 min | ALL | High |
| B7 | RAG Pipeline Deep Dive | B | 12-15 min | FDE+DS | High |
| B8 | CI/CD for AI Projects | B | 10-12 min | AI-SE | High |
| B9 | Evaluation with RAGAS | B | 10-12 min | AI-DS | High |
| B10 | Monitoring AI Systems | B | 10-12 min | AI-DA | High |
| B6 | Peer Review Guide | B | 5-7 min | ALL (if not yet watched) | Medium |

**Recommended by role (pick ~30 min):**
- **FDE:** A10 + B7 (~25 min)
- **AI-SE:** A10 + B8 (~22 min)
- **AI-DS:** A10 + B9 (~22 min)
- **AI-DA:** A10 + B10 (~22 min)
- **AI-PM:** A10 (~12 min, use remaining time for sprint board refinement)
- **AI-FE:** A10 (~12 min, use remaining time on UI polish)
- **AI-SEC:** A10 + B7 (~25 min, understand what you are securing)

---

## MENTOR ACTIVITY — Day 16

### Before session:
- [ ] Review your role group's Week 4 final deliverables (architecture spec especially)
- [ ] Have Advanced / Foundation track lists ready (from Day 15 assessment)
- [ ] Prepare 2-3 "starter hints" for Foundation track students in your role
- [ ] Test the AI Tutor starting prompt (specification version) for your role — verify it produces reasonable output
- [ ] Ensure shared folder / repo is accessible for student submissions

### During session:
- [ ] Watch plenary opening (or read summary posted in mentor channel)
- [ ] Monitor your role's chat channel — expect more questions than Week 4 (build is harder)
- [ ] Run morning office hours (~10:00, 15 min, voluntary) — focus on unblocking
- [ ] Watch for Run Safe violations: real API keys, real client data, credentials in code

### After session:
- [ ] Review student submissions for your role (initial builds)
- [ ] Check: Does it run? Does it have logging? Does it have a PEP?
- [ ] Leave feedback: "This runs but is missing X" / "Add error handling here"
- [ ] Flag to Lecturer: "X students have running artifacts, Y are stuck on [specific issue]"
- [ ] Run afternoon office hours (~14:00, 15 min, voluntary)
- [ ] Send 1 status message to Lecturer: how many running, how many stuck, common blockers

### Mentor time: ~2.5 hours total (build phase is more review-intensive)

---

## INSTRUCTOR PREP CHECKLIST

### Before Day 16 (CRITICAL — first build day):

- [ ] VS Code + Codex / Open AI extension installed, tested, working
- [ ] Demo environment: Python, Supabase pgvector extension enabled in dashboard, OpenAI API key configured — no local vector store install needed
- [ ] 3 sample markdown files in /docs folder (e.g., VPN policy, password reset guide, software request process)
- [ ] Two-prompt contrast demo tested end-to-end: Prompt A -> flat output, Prompt B -> structured output
- [ ] Have Prompt B output pre-cached in second terminal tab (in case generation takes too long)
- [ ] Fallback video recorded (3 min) in case live demo fails
- [ ] AI Tutor starting prompt (specification version) tested for all 7 roles
- [ ] Anti-pattern checklist posted in Teams channel
- [ ] Video A10 (Build Phase) published
- [ ] Videos B7-B10 published (role-specific build videos)
- [ ] Shared folder / repo structure ready for Week 5 submissions
- [ ] Mentors have Advanced/Foundation track lists and role-specific starter hints
- [ ] Week 4 checkpoint: verify all students have finalized Week 4 documents
- [ ] Project Card template accessible at /docs/project-card-template.md

### Screen shares needed:
1. Week 4 -> Week 5 transition table (plan vs build) with (PEP) notation
2. Three Pillars diagram (docs/ governance/ src/)
3. VS Code with Codex — two-prompt contrast demo (Prompt A vs Prompt B)
4. AI Tutor starting prompt — specification version (copy-pasteable)
5. Anti-pattern box (6 common mistakes)
6. 2-3 student artifacts for wrap-up live showcase

### Timing notes:
- Two-prompt contrast demo is the centerpiece. Budget 10 min but prepare to cut at 8 if it runs long.
- Minutes 0-4: Prompt A (ad-hoc). Minutes 4-8: Prompt B (specification). Minutes 8-10: comparison.
- If demo fails technically: switch to fallback video immediately. Do not debug live.
- If Prompt B takes too long to generate: switch to pre-cached output in second terminal tab.
- Opening MUST end by 9:15. Students need the full 60 min for their first build.
- At 9:45, post in Teams: "You should have SOMETHING running by now. If not, simplify. Get the smallest possible version working first."
- Wrap-up: Part 1 (AI Tutor review, 5 min individual), Part 2 (Live Showcase, 5 min instructor-led).

---

## RUN SAFE REMINDER

```
Enterprise-safe tooling discipline carries forward from Week 4:

- NO real client data in prompts or code
- NO real API keys committed to repos
- NO PII (even synthetic German PII should be obviously fake)
- Use .env files and environment variables for all secrets
- Sample data only: "Max Mustermann", "test@example.com", "+49 000 000 0000"

If a student commits a real API key or real data:
  1. Mentor flags immediately
  2. Student rotates the key
  3. Key is removed from git history (mentor assists)
  4. Teachable moment, not punishment
```

---

## ADVANCED / FOUNDATION TRACK NOTES

### Advanced track indicators (on track):
- Week 4 documents complete and coherent
- Started building within 10 min of prompt
- Artifact runs / renders by end of session
- Code has structure: separate files, logging, at least 1 PEP
- Already thinking about edge cases or extensions

### Advanced track extension challenge:
> "Your basic pipeline runs. Now add: a second policy rule, input sanitization, and 3 unit tests. Then try a query that should fail and verify it fails gracefully."

### Foundation track indicators (needs support):
- Week 4 documents incomplete — still has gaps in architecture spec
- Struggled to start; needed multiple prompts to get going
- Artifact does not run by end of session
- Code is a single file with no structure
- Did not add logging or PEP

### Foundation track support prompt (share with mentors):

```
I'm struggling to get started with building my component. I'm a [ROLE]
working on the EuroHealth AI helpdesk project.

Here is what I need to build: [paste deliverable spec from above]

I have never built something like this before. Can you help me:
1. Start with the absolute simplest version (just 1 feature working)
2. Show me the file structure I should create
3. Walk me through each file — what goes where and why
4. Help me test it step by step

Go slow. Explain each step. I will build up from there.
```

### Foundation track scope reduction:
- **FDE:** Ingest 3 files instead of 10. Skip policy check for now (add tomorrow).
- **AI-SE:** Skip Dockerfile. Focus on folder structure + README + one passing test.
- **AI-DS:** 10 questions instead of 20. Skip RAGAS, use simple exact-match eval.
- **AI-DA:** Schema only. Skip SQL query and dashboard mock for now.
- **AI-PM:** Sprint board only. Templates can come tomorrow.
- **AI-FE:** HTML + CSS only. Skip API call, use hardcoded mock response.
- **AI-SEC:** PII detector only. Skip middleware and policy file for now.

> Both tracks produce valid, client-useful artifacts. Different depth, same direction.
> Foundation track students catch up during offline time and Day 17.

---

## CONNECTION TO WEEK 4 — Blueprint to Build

```
This table helps students (and mentors) trace from plan to code:

Week 4 Deliverable                ->  Week 5 Build Action
--------------------------------------------------------------
Discovery questions (Day 11-12)   ->  Requirements your code must satisfy
Architecture spec (Day 13)        ->  Folder structure, tech choices, APIs
Governance spec (Day 14)          ->  Policy files, PEP checks, audit logs
Go/No-Go feedback (Day 15)       ->  Known risks to test against early

If a student says "I don't know what to build" — the answer is in their
Week 4 documents. If their Week 4 documents don't answer the question,
THAT is the gap they need to fix first.
```

---

*Document Version: 2.1*
*Updated: March 1, 2026*
*For: AI Academy 2026 — Day 16 Instructor Materials*
*Changes from v2.0: Aligned tech stack with HTML — ChromaDB→Supabase pgvector,
sentence-transformers→OpenAI text-embedding-3-small, Exercise 2 split into 30 min MVP
+ 10 min optional extension, updated Portfolio Mindset example, updated instructor prep
checklist, aligned Done checklist and Takeaways framing with HTML.*
