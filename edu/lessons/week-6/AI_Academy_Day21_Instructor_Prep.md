# AI Academy 2026 — Day 21 Instructor Preparation
# "Deployment — From 'It Works on My Machine' to Production"

**Date:** Monday, March 9, 2026
**Theme:** Week 6 "Ship it, prove it, do it for real" — Day 1
**Day in sequence:** Day 21 (Week 6, Day 1)

---

## Day Overview

| Time | Slot | Duration | Style |
|------|------|----------|-------|
| 9:00-9:15 | Plenary Opening | 15 min | Lecturer live, 200 people, 1 Teams call |
| 9:15-10:15 | Individual Work + Team Coordination | 60 min | Student alone with AI Tutor + hackathon team sync |
| 10:15-10:30 | Plenary Wrap-Up | 15 min | Lecturer live, 200 people, screen shares |

**OFFLINE (after session, at home):**

| Time | Activity | Duration |
|------|----------|----------|
| Offline Block 1 | Finalize deployment artifacts + share with hackathon team | 30 min |
| Offline Block 2 | Prep for tomorrow (production drill, not cert) | 30 min |
| Offline Block 3 | End-to-end integration test with at least one teammate | 30 min |

---

## Operating Model Reminder

```
Same model as Week 5, but team collaboration is now EXPECTED, not optional:

Lecturer sets direction        -> 10% of time (plenary)
AI Tutor teaches            -> 70% of time (individual work)
Peers validate              -> 15% of time (within hackathon teams)
Mentor catches mistakes     -> 5% of time (chat + office hours)

KEY SHIFT: Hackathon teams must coordinate deployment artifacts.
Your component working alone is no longer sufficient.
It must DEPLOY alongside teammates' components.
If you built it in isolation last week, today is the reckoning.
```

---

## Lesson Structure — 12 Sections

The Day 21 HTML page contains 12 sections. The first three (01-03) are new Agentic AI deep-dive topics added before the existing deployment content:

| # | Section | Key Topics |
|---|---------|-----------|
| 01 | Agent Runtime Engineering | Tool schema design (JSON Schema), argument validation, structured outputs, retry strategies (exponential backoff), timeouts, compensation on error, graceful degradation |
| 02 | Durable Orchestration | State machines for agent workflows, durable execution (Temporal/Inngest pattern), idempotency, checkpoint & replay, demo vs production agent boundary |
| 03 | Model Routing & Cost-Aware Execution | Small-to-large escalation, fallback model chains, cost routing, latency budget per step, router config |
| 04 | The Agent Lifecycle | 6 stages: Design, Birth, Operate, Observe, Correct, Retire — with curriculum mapping |
| 05 | The Deployment Gap | "Works on my machine" vs "Runs in production" — 8-row gap table |
| 06 | Key Deployment Concepts | 8 concepts in two layers: Layer A DevOps Foundation (Docker, CI/CD, Blue-Green, Runbook, Secrets) + Layer B Agentic AI (Observability & Tracing, Guardrails & Safety Layer, Prompt & Model Versioning) |
| 07 | KAF Lens — What You Are Deploying | 7 roles mapped to KAF deployment architecture with dependency chains |
| 08 | Today's Deliverable | Role-specific deployment artifacts + AI Tutor starting prompt |
| 09 | Deployment Anti-Patterns | 5 common mistakes with code examples |
| 10 | Operating Model | Ops Playbook Sprints A/B/C structure |
| 11 | Commercial Framing | Deployment as a commercial event, billing, client trust |
| 12 | Takeaways | 3-check deployment readiness test |

---

## KAF Lens — What You Are Deploying

```
Today each role finalizes a DEPLOYABLE artifact mapped to KAF:

FDE      -> Agentic Core: package RAG pipeline + agent into deployable unit
AI-SE    -> Platform Layer: finalize Dockerfile, CI/CD pipeline, deployment runbook
AI-DS    -> Evaluation Harness: document baseline numbers, create re-eval schedule
AI-DA    -> Observability Layer: finalize monitoring dashboard, alert rules, ops playbook
AI-PM    -> Delivery Backbone: deployment plan, rollback criteria, go-live checklist
AI-FE    -> Interaction Surface: production build, error boundaries, fallback states
AI-SEC   -> Trust Layer: final security scan, policy enforcement verification, sec-ops guide

These map to KAF deployment architecture:
  Agent Engine      <- FDE (packaged, not loose scripts)
  CI/CD Pipeline    <- AI-SE (build -> test -> policy-check -> deploy)
  Eval Baseline     <- AI-DS (the numbers at launch)
  Monitoring Stack  <- AI-DA (dashboard + alerts + playbook)
  Deployment Plan   <- AI-PM (timeline + rollback + communication)
  Production UI     <- AI-FE (built, not dev-mode)
  Security Posture  <- AI-SEC (scanned, verified, documented)
```

---

## PLENARY OPENING (9:00-9:15)

### What to say (talking points, not script):

#### 1. New Agentic AI Concepts Preview (2 min)

> **Say:** "Before deployment, three production-grade concepts. These separate demo agents from real ones."

**Briefly mention (students will read details in AI Tutor):**

- **Agent Runtime Engineering** (Section 01): "Your tools need schemas, validation, retries, and timeouts. A tool that hangs forever kills your agent. A tool that silently fails poisons your output."
- **Durable Orchestration** (Section 02): "Demo agents crash and you restart. Production agents checkpoint their state and resume. The difference is idempotency — doing something twice must produce the same result."
- **Model Routing** (Section 03): "Not every query needs GPT-5. Route simple FAQs to a nano model, complex reasoning to a large model. Save 70% on costs without losing quality."

> **Say:** "These are covered in detail in the lesson page. Read them during individual work. Today's hands-on focus is deployment."

#### 2. Agent Lifecycle Framing Diagram (3 min)

> **Say:** "Now the full picture of what you have been doing for three weeks. This is the Agent Lifecycle."

**Show on screen:**

```
AGENT LIFECYCLE — Where You Have Been, Where You Are Going

1. DESIGN    — Task definition, competencies, permissions       (Week 4)
2. BIRTH     — Agent initialization + policy binding            (Day 16)
3. OPERATE   — Decision-making, tool use, memory updates        (Days 17-19)
4. OBSERVE   — Logs, metrics, eval drift                        (Days 19-20)
5. CORRECT   — Policy update, prompt update, retraining         (Day 20 retro)
6. RETIRE    — Agent decommissioning, audit archive             (post-production)

    DESIGN -> BIRTH -> OPERATE -> OBSERVE -> CORRECT -> RETIRE
      |                                        |
      +------------- feedback loop ------------+
```

> **Say:** "Today is the moment the lifecycle becomes real — you deploy."

#### 3. The Deployment Gap (3 min)

> **Say:** "This is the deployment gap: the distance between 'works on my machine' and 'runs in production with monitoring, rollback, and documentation.'"

**Show on screen:**

```
THE DEPLOYMENT GAP

"Works on my machine"                  "Runs in production"
-----------------------------------------------------------------
Python 3.11 on my laptop        ->     Docker container, any host
pip install from requirements   ->     Locked dependencies, no surprises
Manual start: python main.py    ->     CI/CD pipeline: push -> test -> deploy
Print statements for debugging  ->     Structured logging + monitoring dashboard
"I know how to fix it"          ->     Runbook: anyone can diagnose + fix
No rollback plan                ->     Blue-green deployment: instant rollback
Works with my test data         ->     Works with production data + edge cases
No security scan                ->     Vulnerability scan + policy verification
API keys pasted in Slack        ->     Secrets in 1Password/Vault, shared via vault access
```

#### 4. Key Deployment Concepts — 8 Concepts in Two Layers (3 min)

**Show on screen:**

```
KEY DEPLOYMENT CONCEPTS — 8 concepts every team member must know:

LAYER A — DEVOPS FOUNDATION (standard for any production system):

1. DOCKER CONTAINERIZATION  — Package code + deps into portable unit
                               "If it runs in the container, it runs anywhere."
                               Source: Docker Docs, Twelve-Factor App, CNCF

2. CI/CD PIPELINE           — Automated: build -> test -> policy-check -> deploy
                               "No human should manually deploy to production."
                               Source: Martin Fowler, DORA, Google SRE Book

3. BLUE-GREEN DEPLOYMENT    — Two identical environments. Switch traffic instantly.
                               "If the new version fails, switch back in seconds."
                               Source: Martin Fowler, AWS Well-Architected, CNCF

4. RUNBOOK                  — Step-by-step operational guide for non-developers.
                               "The person on-call at 2 AM can follow this."
                               Source: Google SRE Book, PagerDuty, ITIL

5. ENV VARS & SECRETS       — Separate config from code. API keys go in a vault.
                               "If it changes between environments, it is an env var.
                                If it is a secret, it goes in a vault — not in chat."
                               Source: Twelve-Factor App, OWASP, HashiCorp Vault

LAYER B — AGENTIC AI SPECIFICS (unique to AI agent deployments):

6. OBSERVABILITY & TRACING  — Distributed traces for every LLM call, tool invocation.
                               "Without traces, debugging a multi-step agent is archaeology."
                               Source: NVIDIA AI Factory, arXiv 2512.08769, Anthropic

7. GUARDRAILS & SAFETY LAYER — Input validation, PII scrubbing, action gating, topic rails.
                               "A chatbot gives wrong answers. An agent takes wrong actions."
                               Source: NVIDIA NeMo Guardrails, Anthropic, KAF

8. PROMPT & MODEL VERSIONING — Version prompts and model configs like code.
                               "If you can't roll back last Tuesday's prompt, you can't
                                roll back your agent."
                               Source: arXiv 2512.08769, NVIDIA, Deloitte Tech Trends 2026
```

> **Say:** "Layer A is what you need for any production system. Layer B is what you need specifically for an agent. If you only do Layer A, you have a deployed application. If you do both, you have a deployed agent."

> **Say (secrets emphasis):** "One more thing — non-negotiable. API keys, database passwords, tokens — NEVER shared through Slack, Teams, email, or any chat. Use 1Password, Bitwarden, or HashiCorp Vault."

#### 5. Today's Deliverable + AI Tutor Starting Prompt (4 min)

> **Say:** "Today's deliverable: your component in a deployable state with operational documentation."

**Show AI Tutor Starting Prompt on screen (post in Teams chat):**

```
I need to make my EuroHealth component deployment-ready. I'm a [ROLE].
Here is my current state: [paste status from Day 20 retro].
Help me create today's deployment artifact:

- FDE: Package RAG pipeline + agent into deployable unit (Docker or
  equivalent), write config for on-prem deployment, document ALL
  dependencies and environment variables
- AI-SE: Finalize Dockerfile, complete CI/CD pipeline
  (build -> test -> policy-check -> deploy), write deployment runbook
  with step-by-step instructions
- AI-DS: Document evaluation baseline — these are the numbers at launch.
  Create re-evaluation schedule (weekly/monthly) and monitoring thresholds
  (when to alert, when to retrain)
- AI-DA: Finalize monitoring dashboard, set up alert rules (latency,
  error rate, policy triggers), create operational playbook
- AI-PM: Write deployment plan — timeline, rollback criteria,
  communication plan (who to notify), go-live checklist
- AI-FE: Production build of UI (minified, no dev tools), error boundary
  handling, fallback states for when backend is unavailable
- AI-SEC: Final security scan (dependencies, secrets, injection),
  policy enforcement verification, write security operations guide
```

> **Say:** "Copy this prompt. Replace [ROLE] with yours. Delete the lines that are not your role. Start deploying. You have 60 minutes."

### Materials needed for opening:

- [ ] Agent Lifecycle diagram slide (6 stages with Week/Day mapping)
- [ ] Deployment Gap table (8-row "my machine" vs "production" comparison)
- [ ] Key Concepts slide (8 concepts in Layer A + Layer B structure)
- [ ] AI Tutor starting prompt on screen (copy-pasteable in Teams chat)
- [ ] Day 20 retro results summary (how many green/yellow/red across cohort)

---

## ANTI-PATTERN BOX: What Bad Deployment Looks Like

**Show on screen during opening or post in Teams channel:**

```
COMMON DEPLOYMENT MISTAKES — avoid these:

1. HARDCODED PATHS
   Bad:  data_path = "/Users/lukas/Desktop/eurohealth/docs/"
   Good: data_path = os.environ.get("DATA_PATH", "/app/data/")

2. NO HEALTH CHECK
   Bad:  Deploy and hope it runs
   Good: /health endpoint returns 200 + version + uptime + dependency status

3. NO ROLLBACK PLAN
   Bad:  "We'll fix it forward"
   Good: Blue-green: switch back to previous version in < 30 seconds

4. "THE DEVELOPER IS THE RUNBOOK"
   Bad:  Only you know how to restart, debug, or configure
   Good: Written runbook: anyone on the ops team can follow steps 1-10

5. SECRETS IN THE IMAGE
   Bad:  .env file baked into Docker image with real API keys
   Good: Secrets injected at runtime via environment variables or vault

6. SECRETS SHARED VIA CHAT
   Bad:  "Hey, here's the API key: sk-abc123..." pasted in Slack/Teams/email
   Good: Store in 1Password/Bitwarden/Vault, share access through the vault
   Why:  Chat logs are searchable, backed up, and leaked in breaches.
         For agentic AI: a leaked key + autonomous loop = thousands of dollars drained.

7. NO .env.example IN THE REPO
   Bad:  New developer clones repo, has no idea what env vars are needed
   Good: .env.example committed with variable names + descriptions, no real values
         OPENAI_API_KEY=       # Required. Get from 1Password > AI Academy vault
         DB_HOST=              # postgres-staging for staging, localhost for local dev
```

---

## COMMERCIAL FRAMING: Why Deployment Discipline Matters

```
In a real Kyndryl engagement:
- The client pays for a RUNNING SYSTEM, not a repo full of code.
- Deployment is ~30% of total effort. Teams that underestimate this blow budget.
- A deployment runbook is a BILLABLE DELIVERABLE — clients pay for reduced ops risk.
- Blue-green deployment = client confidence. "Roll back in seconds" closes deals.
- Your hackathon demo WILL be judged on "could this actually be deployed?"
  A reproducible deployment with a runbook is a product. A demo is not.
```

---

## INDIVIDUAL WORK (9:15-10:15)

### What students do (step by step):

1. **Read Sections 01-03** (10 min) — Agent Runtime Engineering, Durable Orchestration, Model Routing (new agentic AI concepts)
2. **Review Day 20 sprint retro** (5 min) — know your starting state
3. **Copy the AI Tutor prompt, customize for your role** (2 min)
4. **Build deployment artifact with AI Tutor** (30 min) — config, docs, operational guides
5. **Test deployment locally or validate doc completeness** (5 min)
6. **Share with hackathon team + commit to shared folder** (8 min)

### Deliverable specification per role:

**FDE — Deployable RAG Pipeline Package**
```
Files: Dockerfile, config/settings.yaml, docs/deployment-guide.md
Must include: containerized pipeline (deps locked), env var config (no hardcoded
paths/keys), on-prem config (EuroHealth constraint), health check endpoint
Must validate: docker build succeeds, docker run starts, /health returns 200
New: tool schemas with JSON Schema validation, retry config, timeout settings
```

**AI-SE — CI/CD Pipeline + Deployment Runbook**
```
Files: Dockerfile, .github/workflows/deploy.yml, docs/runbook.md,
       docs/rollback-procedure.md
Must include: 4-stage pipeline (build -> test -> policy-check -> deploy),
runbook (step-by-step for ops, not devs), rollback procedure, env config
Must validate: CI passes, runbook followable by non-developer
New: observability config (OpenTelemetry), guardrail policy deployment, prompt versioning tags
```

**AI-DS — Evaluation Baseline + Re-Evaluation Schedule**
```
Files: eval/baseline-report.md, eval/re-evaluation-schedule.md,
       eval/monitoring-thresholds.json
Must include: actual baseline metrics (faithfulness, relevancy, latency),
re-eval schedule (when, who triggers, retrain thresholds), green/yellow/red ranges
Must validate: numbers are from real eval runs (not made up), thresholds justified
New: model routing cost analysis, evaluation per model tier
```

**AI-DA — Production Monitoring Dashboard + Operational Playbook**
```
Files: monitoring/dashboard-final.md, monitoring/alert-rules.yaml,
       monitoring/operational-playbook.md
Must include: finalized dashboard (response time, error rate, policy triggers),
alert rules (trigger conditions, notification targets, severity levels),
operational playbook (per alert: meaning, diagnosis, fix, escalation path)
Must validate: every alert has a playbook entry, steps are concrete, not vague
New: distributed tracing dashboard, cost tracking per agent run, drift detection
```

**AI-PM — Deployment Plan + Go-Live Checklist**
```
Files: project/deployment-plan.md, project/rollback-criteria.md,
       project/communication-plan.md, project/go-live-checklist.md
Must include: hour-by-hour deployment timeline, measurable rollback criteria
("error rate > 5% for 10 min"), communication plan (Hans Muller, IT ops,
helpdesk staff), go-live checklist (every step verified before traffic switch)
Must validate: timeline covers all 7 roles, rollback criteria are measurable
New: prompt versioning rollback in go-live checklist, guardrail verification step
```

**AI-FE — Production UI Build**
```
Files: ui/dist/ (production build), ui/error-boundaries.md, docs/frontend-deployment.md
Must include: minified production build (no dev tools, no console.logs),
error boundaries (backend down, LLM timeout, policy block), fallback states
(offline, degraded, maintenance), deployment config (hosting, env URLs)
Must validate: build loads without errors, error states show user-friendly messages
```

**AI-SEC — Security Scan + Security Operations Guide**
```
Files: security/final-scan-report.md, security/policy-verification.md,
       security/sec-ops-guide.md, security/incident-response.md
Must include: dependency vulnerability scan, secret detection, injection tests,
policy enforcement verification (every rule tested, pass/fail evidence),
sec-ops guide (key rotation, policy updates, PII leak response),
incident response plan (data breach, policy bypass, prompt injection)
Must validate: scan covers all repo code, every policy has a test
New: guardrail policy config verification, action gating review
```

### Mentor intervention triggers:

| Situation | Intervention |
|-----------|-------------|
| Student starts adding new features instead of deploying | "Feature freeze. Your code works. Now make it deployable. New features do not help if nobody can run it." |
| Dockerfile missing or broken | "This is priority one. If it does not containerize, it does not deploy. Ask your AI Tutor: 'Help me write a Dockerfile for [your stack].'" |
| No runbook or documentation | "Who runs this at 2 AM? If the answer is 'only me,' it is not deployed, it is a prototype." |
| Student confused about CI/CD | "Start simple: build and test. Add policy-check later. A two-stage pipeline beats no pipeline." |
| Hardcoded paths, keys, or local assumptions | "This will break on ANY other machine. Environment variables for everything external." |
| Student shares API key or secret in Teams chat | "Stop. Delete that message NOW. Rotate the key immediately. Secrets go in 1Password or Vault — never in chat. Chat logs are permanent even if you delete the message." |
| Student working alone, not coordinating with team | "Your deployment needs to integrate with teammates' components. Share your config. Check compatibility." |
| Student finished quickly | "Good. Now write the runbook. Then help your AI-SE or AI-PM with integration. Then test your teammate's deployment locally." |
| Student overwhelmed — too many gaps from Week 5 | "Pick ONE: either get your component containerized OR write the operational docs. Doing half of each helps nobody." |
| Student skips Sections 01-03 | "Read them. Runtime engineering, durable orchestration, and model routing are what separate a demo agent from a production agent. 10 minutes." |

### Mentor Office Hours (during individual work):

```
~10:00 — 15 min voluntary voice call. Expect Docker issues, runbook format
questions, and "my eval numbers are bad" anxiety. Answer from deployment
experience. Key message: "Honest baselines that improve > fake good ones."
```

---

## PLENARY WRAP-UP (10:15-10:30)

### Structure:

#### 1. Student Showcase — 2 Deployment Artifacts (8 min)

> **Say:** "I want to show two things: one technical deployment artifact and one operational document."

**Pick 1 technical artifact (FDE Dockerfile, AI-SE CI/CD pipeline, or AI-FE production build).** Screen share:
- Show the Dockerfile or pipeline config ("See the stages: build, test, policy-check, deploy. Automated. No manual steps.")
- Run `docker build .` if possible ("It builds. On any machine. That is the bar.")
- Point out health checks and environment variables ("This is what makes it production-ready.")

**Pick 1 operational document (AI-PM deployment plan, AI-DA operational playbook, or AI-SE runbook).** Screen share:
- Show the structure ("Step-by-step. Numbered. A person who has never seen this code can follow it.")
- Call out rollback criteria ("See — measurable conditions. Not 'if something goes wrong.' Specific numbers.")
- Highlight communication plan ("Who gets notified, when, through what channel. This is consulting maturity.")

#### 2. Common Patterns + Gaps to Call Out (4 min)

> **Say:** "From what I see in submissions and chat, here are patterns:"

Typical patterns to call out:
- "Dockerfile works but no runbook. A container without ops docs is a black box."
- "Runbooks that say 'restart the service' — HOW? What command? Be specific for 2 AM."
- "AI-DS: low baseline numbers are fine. Honest baselines improve. Inflated ones lie."
- "AI-PMs: 'deploy on Monday' without hour-by-hour breakdown is a wish, not a plan."
- "Components that work alone but nobody tested integration — tomorrow's fire drill."
- "No one thought about observability or guardrails — Layer B concepts (6-8) are not optional for agents."

#### 3. New Concepts Callback (1 min)

> **Say:** "Sections 01-03 — runtime engineering, durable orchestration, model routing — are the bridge between your Week 5 demo agent and a production agent. If you have not read them yet, do it tonight. They explain WHY your deployment needs tool schemas, checkpoints, and cost-aware routing."

#### 4. Tomorrow Preview (2 min)

> **Say:** "Tomorrow is the production drill. We simulate: deploy, break, diagnose, fix, roll back. If your runbook works, you pass. If it is missing or vague, you learn fast what 'operational documentation' means."

> "Tonight: finalize artifacts, share with team. Tomorrow we test whether what you built survives contact with reality."

### Post in Teams channel after wrap-up:

- Tomorrow's schedule (Day 22: "Production Drill — Deploy, Break, Fix")
- Reminder: "Deployment artifacts must be shared with your hackathon team by end of today."
- Agent Lifecycle diagram for reference
- Foundation track: "If your component does not containerize yet, post in your role channel."

---

## OFFLINE ASSIGNMENTS (90 min total)

### Block 1: Finalize Deployment Artifacts + Share with Team (30 min)

> Complete your deployment artifact. Fix broken Dockerfiles, finish runbooks, run evals.
> SHARE with hackathon team in the team channel or shared repo.
> AI Tutor: "Review my deployment artifact for completeness: [paste]. What is missing?"

### Block 2: Prep for Tomorrow — Production Drill (30 min)

> Tomorrow is a deployment drill, not a presentation rehearsal.
> Read teammates' deployment artifacts, identify integration gaps, test your rollback.
> AI Tutor: "Simulate a production incident for my component using my runbook."

### Block 3: End-to-End Integration Test (30 min)

> Connect with at least ONE teammate. Test: Can their component call yours?
> Document integration issues found — these become tomorrow's drill scenarios.

---

## VIDEO ASSIGNMENTS FOR DAY 21

| ID | Title | Cat | Length | For whom | Priority |
|----|-------|-----|--------|----------|----------|
| A8 | Hackathon Briefing: Rules, Teams, Mindset | A | 8-10 min | ALL (if not yet watched) | HIGH |
| B8 | CI/CD for AI Projects | B | 10-12 min | AI-SE, FDE | HIGH |
| B10 | Monitoring AI Systems | B | 10-12 min | AI-DA | HIGH |
| B22 | Failure Modes: Why AI Projects Fail | B | 10-12 min | ALL | MEDIUM |

> Pick ~30 min relevant to your role. Priority: B8/B10 for technical roles, A8 for all.

---

## MENTOR ACTIVITY — Day 21

### Before session:
- [ ] Review Day 20 sprint retros — know who is green/yellow/red
- [ ] Have Advanced / Foundation track lists updated from Day 20
- [ ] Know the deployment deliverable spec for your role (above)
- [ ] Test the AI Tutor starting prompt for your role
- [ ] Prepare 2-3 deployment starter hints for Foundation track students
- [ ] Familiarize yourself with new Sections 01-03 (runtime, durable, routing)

### During session:
- [ ] Monitor role chat channel — expect Docker, CI/CD, runbook format questions
- [ ] Run morning office hours (~10:00, 15 min) — focus on unblocking deployment issues
- [ ] Watch for Run Safe: secrets in Dockerfiles, real data in containers
- [ ] At 9:45, post: "Share deployment artifact with hackathon team before wrap-up"

### After session:
- [ ] Review deployment artifacts: Does Dockerfile build? Is runbook followable?
- [ ] Leave specific feedback: "Runbook step 4 is vague" / "Missing health check"
- [ ] Flag to Lecturer: deployment readiness levels, integration risks, Foundation track needs
- [ ] Run afternoon office hours (~14:00, 15 min) — integration questions

### Mentor time: ~2.5 hours total

---

## INSTRUCTOR PREP CHECKLIST

### Before Day 21 (CRITICAL — first deployment day of final week):

- [ ] Agent Lifecycle diagram slide created (6 stages, Week/Day mapping, feedback loop arrow)
- [ ] Deployment Gap table slide (8-row "my machine" vs "production")
- [ ] Key Concepts slide (8 concepts in Layer A DevOps + Layer B Agentic structure)
- [ ] Anti-pattern box posted in Teams channel (7 deployment mistakes + secrets handling)
- [ ] AI Tutor starting prompt tested for all 7 roles — verify deployment-focused output
- [ ] Day 20 aggregate results reviewed — know cohort readiness state
- [ ] Mentors briefed: "Today is about making existing code deployable, NOT adding features. Feature freeze."
- [ ] Shared folder / repo structure ready for Week 6 deployment artifacts
- [ ] Sample runbook available (show briefly or post in Teams for reference)
- [ ] Sample Dockerfile available for reference (Python + FastAPI or similar)
- [ ] Videos B8, B10 available and linked in Teams
- [ ] Hackathon team channels verified — all teams have communication channels set up
- [ ] Foundation track scope adjustments from Day 20 mentor feedback applied
- [ ] New sections 01-03 reviewed — be ready for questions about runtime, durable orchestration, model routing

### Screen shares needed:
1. Agent Lifecycle diagram (6 stages with curriculum mapping)
2. Deployment Gap table (8-row comparison)
3. Key Concepts (8 concepts: Layer A 1-5 + Layer B 6-8)
4. AI Tutor starting prompt (copy-pasteable)
5. Anti-pattern box (7 deployment mistakes)
6. 2 student artifacts for wrap-up showcase

### Timing notes:
- New concepts preview (Sections 01-03) gets 2 min max in plenary — students read details during individual work.
- Agent Lifecycle diagram is the conceptual centerpiece. Budget 3 min. Do NOT rush it.
- Opening MUST end by 9:15. Students need the full 60 min for deployment work.
- At 9:45, post in Teams: "You should have your deployment artifact IN PROGRESS. If you have not started, simplify: write the runbook first, containerize second."
- Wrap-up: prioritize showing one technical deployment artifact and one operational document. Do not show more than 2.
- If a live Docker build is shown, have it pre-cached. Do not wait for downloads on screen.

---

## RUN SAFE REMINDER — DEPLOYMENT EDITION

```
Deployment amplifies Run Safe risks. A secret baked into a Docker image is DEPLOYED bad.

- NO secrets in Dockerfiles (use runtime env vars)
- NO .env files in Docker images (add to .dockerignore)
- NO real client data in container images (volume mounts only)
- NO secrets shared via Slack, Teams, email, or ANY chat channel
  -> Use 1Password, Bitwarden, HashiCorp Vault, or cloud secrets manager
  -> Share vault ACCESS, not the secret itself
  -> If someone posts a secret in chat: delete message, rotate key, educate
- Scan images for vulnerabilities (AI-SEC responsibility)
- .dockerignore: exclude .git, .env, __pycache__, node_modules, test data
- Always commit .env.example (template with var names, no real values)

If a secret is baked into an image: flag -> delete image -> rotate secret -> rebuild.
If a secret is posted in chat: flag -> delete message -> rotate secret -> educate.
```

---

## ADVANCED / FOUNDATION TRACK NOTES

### Advanced track indicators (deployment-ready):
- Component containerized and builds cleanly
- Runbook or operational docs are specific, numbered, and testable
- Eval baseline has real numbers from actual runs (not placeholder values)
- Already coordinating with team on integration points
- Has a health check endpoint or equivalent validation
- Thinking about rollback scenarios and edge cases
- Applied runtime engineering concepts (tool schemas, retries, timeouts)

### Advanced track extension challenge:
> "Your component deploys. Now: add a health check that reports dependency status (not just 200 OK). Write a smoke test that runs post-deployment. Create a blue-green switching script. Test your rollback procedure — deploy a broken version intentionally and recover. Bonus: implement a model router that sends simple queries to a nano model and complex ones to a full model."

### Foundation track indicators (needs support):
- Component does not run reliably yet (still fixing Week 5 bugs)
- No Dockerfile or containerization attempt
- Runbook is empty or says "ask the developer"
- Eval baseline has no numbers (eval never ran successfully)
- Not connected with hackathon team
- Overwhelmed by deployment concepts (Docker, CI/CD are new)

### Foundation track support prompt (share with mentors):

```
I need to make my component deployment-ready but I'm struggling. I'm a [ROLE].
My component currently: [describe state]. Help me with the MINIMUM deployment
package: 1) Simplest way to package so someone else can run it, 2) Basic
operational doc (5-10 steps), 3) Environment variables to extract, 4) One
test to verify deployment. Go step by step.
```

### Foundation track scope reduction:
- **FDE:** Skip Docker. Write a setup.sh script that installs deps and starts the service. Document env vars.
- **AI-SE:** Two-stage pipeline only (build + test). Skip policy-check and deploy stages. Basic runbook.
- **AI-DS:** Baseline report with whatever numbers you have (even partial). Skip drift detection. Simple threshold doc.
- **AI-DA:** Dashboard layout + 3 alert rules. Skip full playbook — write 3 "if X then Y" response cards.
- **AI-PM:** Go-live checklist + rollback criteria only. Skip hour-by-hour timeline.
- **AI-FE:** Production build + 1 error boundary (backend unavailable). Skip other fallback states.
- **AI-SEC:** Dependency scan + 1 policy verification test. Skip full sec-ops guide — write incident escalation list.

> Both tracks produce deployment-useful artifacts. Different depth, same direction.
> Foundation track students should focus on the ONE artifact that helps their team most.
> A simple runbook that works is infinitely better than a complex deployment plan that is empty.

---

## CONNECTION TO WEEK 5 — Build to Deploy

```
Week 5 Build Artifact              ->  Week 6 Deployment Action
----------------------------------------------------------------------
Working RAG pipeline (Day 16-17)   ->  Containerized, health-checked, documented
Dirty data handling (Day 17)       ->  Edge cases covered in runbook
Evaluation results (Day 18-19)     ->  Baseline numbers + re-eval schedule
Monitoring setup (Day 19)          ->  Production dashboard + alert rules
Security validation (Day 18)       ->  Final scan + sec-ops guide
Sprint retro (Day 20)              ->  Deployment plan (what ships, what doesn't)
Team dependency map (Day 20)       ->  Integration test plan (who connects to whom)

New Week 6 Agentic Concepts        ->  Production Readiness
----------------------------------------------------------------------
Runtime Engineering (Sec 01)       ->  Tool schemas, retries, timeouts in deployment
Durable Orchestration (Sec 02)     ->  Checkpoint/resume, idempotency in production
Model Routing (Sec 03)             ->  Cost optimization, latency budgets per step

If a student says "I don't know what to deploy" — the answer is in their
Week 5 artifacts. If their Week 5 artifacts are incomplete, they must
finish building WHILE deploying. That is harder. Start with what works.
```

---

*Document Version: 2.0*
*Updated: March 7, 2026*
*For: AI Academy 2026 — Day 21 Instructor Materials*
*Changes: Added Sections 01-03 (runtime, durable, routing), updated Key Concepts to 8 (Layer A/B), updated deliverable specs with new agentic topics*
