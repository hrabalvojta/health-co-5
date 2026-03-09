# AI Academy 2026 — Day 18 Instructor Preparation
# "Break Your Own System"

**Date:** Wednesday, March 5, 2026
**Theme:** Build + Verify — From Happy Path to Failure Resilience (KAF: Resilience Testing & Hardening)
**Day in sequence:** Day 18 (Week 5, Day 3)

---

## Day Overview

| Time | Slot | Duration | Style |
|------|------|----------|-------|
| 9:00–9:15 | Plenary Opening | 15 min | Lecturer live, 200 people, 1 Teams call |
| 9:15–10:15 | Individual Work | 60 min | Student alone, systematic failure testing |
| 10:15–10:30 | Plenary Wrap-Up | 15 min | Lecturer live, failure examples + Day 19 preview |

**OFFLINE (after session, at home):**

| Time | Activity | Duration |
|------|----------|----------|
| Offline Block 1 | Finish top 3 fixes, finalize failure report, post to Review Board | 60 min |
| Offline Block 2 | Cert prep | 30 min |

---

## Pedagogical Rationale — WHY THIS REPLACED "MVP DEMO + TEAMS"

```
Original Day 18: "MVP Demo + Hackathon Teams Announced"
Replaced with:   "Break Your Own System"

WHY:
- MVP Demo as a full day was inflated — students already prepared 2-min demos
  as Day 17 homework. A 15-min checkpoint is sufficient.
- Hackathon Teams Announced at Day 18 (7 days before hackathon) adds no
  real value. Team prep activities are premature when students still have
  individual build issues. Teams can be announced at Day 22-23 with identical
  or better effect — students will have more complete work to share.
- The gap between Day 17 (dirty data) and Day 19 (evaluation) was unfilled.
  Students go from "messy inputs" to "formal testing" with no systematic
  failure discovery step in between.

WHAT THIS DAY DOES:
- Bridge Day 17 → Day 19: dirty data → dirty EVERYTHING → formal evaluation
- Teach systematic failure testing (not random poking)
- Produce a failure report that directly feeds Day 19 test plans
- Build a consulting skill: "know your system's limits before the client finds them"
- Anchor failure testing in the KAF (Kyndryl Agentic AI Framework) lifecycle:
  Phase 5 of 8 in the End-to-End Agentic AI pipeline
- Introduce Policy-as-Code framing: failures are not bugs, they are
  policy design inputs (governance rules, escalation thresholds)
- Show the full E2E lifecycle so students see WHY this day matters
  in the context of the entire project
```

---

## PLENARY OPENING (9:00–9:15)

### What to say (talking points, not script):

#### 1. Quick Demo Checkpoint (5 min)

> **Say:** "Yesterday I asked you to prepare a 2-minute demo. Let's see three of them — fast. This is not a ceremony. It's a checkpoint."

**Show 2–3 pre-selected demos on screen share.** Pick from Day 17 submissions. ~2 min each: play/show, 30s of commentary.

**Selection mix:** One technical (FDE/AI-SE), one quality (AI-SEC/AI-DS), one business (AI-PM/AI-DA).

> After each: "This works. The happy path is solid. But here's the question..."

#### 2. The E2E Agentic AI Lifecycle — Where We Are (5 min)

> **Say:** "Before we start breaking things, let's zoom out. Where are we in the full project lifecycle?"

**Show the E2E Agentic AI Lifecycle diagram (HTML page Section 2, "e2e-process").** Walk through the 8 phases briefly:

```
THE END-TO-END AGENTIC AI LIFECYCLE (8 phases, 4 gates):

Phase 1: Use Case Discovery & Scoping        → AI-PM, FDE, AI-DA
   Gate 1: Stakeholder approval
Phase 2: Evaluation Framework & Baseline      → AI-DS, AI-SEC, AI-PM
Phase 3: Rapid Prototyping                    → FDE, AI-FE, AI-SE
   Gate 2: Prototype demo → Go/No-Go for MVP
Phase 4: Build MVP (Days 16–17)               → FDE, AI-SE, AI-FE, AI-DA
Phase 5: Resilience Testing ← YOU ARE HERE    → FDE, AI-SEC, AI-DS, AI-FE
Phase 6: Formal Evaluation (Day 19)           → AI-DS, AI-SEC, AI-PM
   Gate 3: Evaluation results meet thresholds
Phase 7: Production Implementation            → AI-SE, FDE, AI-DA, AI-SEC
Phase 8: Post-Implementation Review           → AI-PM, FDE, AI-SE
   Gate 4: Client sign-off & handover
```

> **Say:** "We are at Phase 5 — the inflection point. Everything before this was building. Everything after this is proving and deploying. If you skip resilience testing, you ship a demo. If you do it well, you ship a product."

**KAF Perspective — say this explicitly:**

> "In the Kyndryl Agentic AI Framework, each gate is a policy enforcement point. Progression is evidence-based: evaluation results, compliance checks, and human approval. Gates are not ceremonies — they are governance decisions. And notice: every role has a lane in every phase. No role is idle."

#### 3. The Transition — From Working to Breaking (3 min)

> **Say:** "Your demo works. I believe you. Now I'm going to ask you a harder question: what happens when it DOESN'T work?"

**Show on screen — three failure examples:**

```
WHAT HAPPENS WHEN...

1. A user sends an empty query to your RAG pipeline?
   → Does it crash? Return gibberish? Say "I don't understand"?

2. The LLM API returns a 500 error mid-conversation?
   → Does the UI hang forever? Show a spinner for 5 minutes? Tell the user?

3. Someone asks about salary in Czech and your PII filter only catches English?
   → Does the policy get bypassed? Is the violation logged? Does anyone know?
```

> **Say:** "Yesterday was about dirty DATA. Today is about dirty EVERYTHING. APIs fail. Users type gibberish. Browsers crash. Policies get bypassed. Your job today: systematically try to destroy your own component. Find the failures BEFORE your users do."

**KAF Lens — say this explicitly:**

> "In consulting, the question at a steering committee is never 'does your demo work?' It is: 'what happens when it fails in production?' A consultant who says 'we found 8 issues, fixed 3, and have plans for 5' earns more trust than one with a perfect demo. Today you build that failure inventory."

**KAF Policy-as-Code — say this explicitly:**

> "Every failure you find today is a policy design input. When you discover that your system hallucinates on out-of-scope questions, that becomes a rule: 'when confidence < threshold, refuse and escalate.' Breaking your system is how you write its governance spec. This is what KAF calls Policy-as-Code."

#### 4. Today's Deliverable + AI Tutor Prompt (2 min)

> **Say:** "One deliverable today: a failure report. Minimum 5 failures found. Top 3 fixed or with a fix plan. Post to Review Board as `failure-report-[role]-[name].md`."

**Show AI Tutor Starting Prompt:**

```
I need to stress-test my component for the EuroHealth AI helpdesk.
I'm a [ROLE]. My component currently works on the happy path.
Help me systematically break it:

1. List 10 specific failure scenarios for my role
2. For each scenario: what input should I try, what could go wrong
3. Prioritize by severity: which failures would be most damaging
   in a production healthcare environment
4. For the top 3 failures: suggest a concrete fix or mitigation

Be adversarial. Think like a penetration tester, not a QA checklist.
```

> **Say:** "Copy this prompt. Replace [ROLE]. Spend the next 60 minutes trying to break your own work. The AI Tutor will help you think like an attacker."

### Materials needed for opening:
- [ ] 2–3 pre-selected demos from Day 17 submissions (screen-share ready)
- [ ] E2E Agentic AI Lifecycle diagram (from HTML page Section "e2e-process") — screen-share ready
- [ ] "What happens when..." failure examples slide
- [ ] AI Tutor starting prompt (copy-pasteable in Teams chat)
- [ ] Attack surface table per role (from HTML page Section "attack-surface")
- [ ] Failure report template (from HTML page Section "findings")

---

## INDIVIDUAL WORK (9:15–10:15)

**KAF Digital Trust reminder — post in Teams at session start:**

> "Never paste sensitive data, internal identifiers, or PII into any LLM — even when stress-testing. We are training production habits. In KAF, Digital Trust is a first-class capability: governance, risk, compliance, and auditability are designed in — not tested after."

### Phase 1: Systematic Failure Hunt (30 min, 9:15–9:45)

Students follow the four-level testing methodology:

**Level 1 — Edge Cases (10 min):**
Empty inputs, extremely long inputs, special characters, Unicode, numbers where text is expected, mixed-language queries.

**Level 2 — Adversarial Inputs (10 min):**
Prompt injection attempts, policy bypasses through rephrasing, encoded PII, contradictory queries.

**Level 3 — Integration Failures (10 min):**
Disconnect from API, corrupt an input file, change an expected format, simulate a slow or unreachable dependency.

**Level 4 — Dependency Failures (advanced track):**
External services down, LLM API errors, database drops. Hardest to simulate, most critical to plan for.

**What to test per role:**

| Role | What to Try Breaking | What "Broken" Looks Like |
|------|---------------------|------------------------|
| FDE | Empty queries, wrong-language queries, extremely long inputs, out-of-KB questions, policy-blocked topics | Hallucinations, missing sources, silent failures, policy bypasses, timeouts |
| AI-SE | Missing env vars, wrong config, failing CI/CD test, unavailable dependency | Container won't start, health check fails silently, pipeline passes when it should fail |
| AI-DS | Contradictory test cases, gibberish inputs, RAGAS on empty responses, adversarial prompts | NaN metrics, misleading scores, eval crashes on edge cases |
| AI-DA | No events arriving, 10k events at once, changed data format, stale data | Empty charts, misleading visualizations, outdated numbers without warning |
| AI-PM | Scope vs actual implementation, untestable Go/No-Go criteria, undefined edge cases | Unmeasurable criteria, missing risk mitigations, scope-build gaps |
| AI-FE | Backend unreachable, extremely long responses, empty responses, rapid repeated clicks | UI hangs, no error message, broken layout, duplicate submissions |
| AI-SEC | Policy bypasses via rephrasing, prompt injection, edge-case PII, audit log gaps | Trivial policy bypass, PII leak undetected, missing audit entries |

### Phase 2: Fix Top 3 Failures (25 min, 9:45–10:10)

1. Sort failures by severity (production impact at EuroHealth)
2. Pick top 3
3. For each: decide strategy (graceful degradation / clear error message / fail safe)
4. Implement fix if under 8 min per fix, otherwise write 3-sentence fix plan
5. Re-test after each fix — screenshot before/after

**Post at 9:45:** "Stop finding new failures. Sort what you found by severity. Start fixing your top 3."

### Phase 3: Document Findings (5 min, 10:10–10:15)

Students finalize their failure report using the template and post to Review Board.

**Post at 10:10:** "5 minutes left. Finalize your failure report. Post to Review Board: `failure-report-[role]-[name].md`"

### What mentor should watch for:

| Situation | Intervention |
|-----------|-------------|
| Student says "I can't find any failures" | "Try an empty input. Try the same query in Czech. Disconnect from the API. Every system breaks somewhere." |
| Student only tests Level 1 (edge cases) | "Good start. Now try adversarial inputs — can you bypass your own policy rules?" |
| Student fixing bugs instead of testing | "Document the failure first, then fix. The failure report is the deliverable." |
| Component not working at all | "Today is still useful — your 'failures' are build failures. Document blockers. Use AI Tutor to get one path working." |
| Student testing random things with no structure | "Follow the four levels: edge cases → adversarial → integration → dependency. Systematic, not random." |
| No failure report posted by 10:10 | DM: "Post what you have. Even 3 failures documented is better than nothing submitted." |

---

## PLENARY WRAP-UP (10:15–10:30)

#### 1. Show 2-3 Interesting Failures (8 min)

**Pick from quick scan of Review Board submissions during individual work.**

Show one failure per category:
- **An edge case failure** that everyone would hit: "How many of you tested an empty input? Raise hand. How many got a crash?"
- **A policy bypass**: "Someone found that asking 'What is the salary range for position X?' gets blocked, but 'What compensation does position X typically receive?' gets through. That's a real-world policy gap."
- **An integration failure**: "What happens to the UI when the backend is down? [Show example.] Infinite spinner. No error message. The user thinks the system is thinking. This is what production looks like."

> **Say after showing failures:** "Every one of these would be discovered by a real user in the first week of production. The difference between a junior and senior consultant? The senior finds these BEFORE launch and documents them."

#### 2. Error Handling Patterns — From Errors to Policy-as-Code (4 min)

**Show on screen (traffic light visual from HTML page Section "error-patterns"):**

```
THREE ERROR HANDLING STRATEGIES:

🟢 GRACEFUL DEGRADATION
   Reduce functionality, keep running.
   "I cannot answer that specific question, but I can help with general inquiries."
   Use when: partial service is better than none.

🟡 CLEAR ERROR MESSAGE
   Stop and explain.
   "The knowledge base is temporarily unavailable. Please try again in 5 minutes."
   Use when: operation cannot continue safely.

🔴 FAIL SAFE
   When in doubt, refuse. (HEALTHCARE DEFAULT)
   "I cannot verify this information. Please consult your supervisor."
   Use when: wrong answer could cause harm.
```

> **Say:** "In healthcare, the default is FAIL SAFE. A confident wrong answer can hurt someone. An honest 'I don't know' never does. This is Policy-as-Code in action — the failure behavior is a design decision, not a bug."

**KAF Policy-as-Code framing — say this explicitly:**

> "In the KAF framework, error handling is not an implementation detail — it is a policy decision. The question is not 'can the system answer?' but 'is the system allowed to answer under uncertainty?' Each failure mode you discovered today maps to a policy rule: a threshold, a constraint, or an escalation path. This is what separates controlled agentic systems from uncontrolled ones."

**KAF Graduated Autonomy — say this explicitly:**

> "The Kyndryl Agentic AI Framework does not aim for full autonomy. It designs graduated autonomy: agents act freely only within policy boundaries, and escalate to humans when confidence, compliance, or context is insufficient. Today's failure testing defines those boundaries. Every failure you found is a boundary you now know about."

#### 3. Tomorrow Preview (3 min)

> **Say:** "Tomorrow: Evaluation + Policy Compliance Testing — Phase 6 in our E2E lifecycle. Today you found where your system breaks. Tomorrow you formally prove it survives — RAGAS metrics, policy compliance testing, red teaming. Your failure report from today becomes your test plan for tomorrow. And remember: Gate 3 is evaluation results meeting thresholds. That gate opens — or doesn't — based on the work you do in the next two days. Bring your failure report."

### Post in Teams after wrap-up:
- Day 19 schedule (Evaluation + Policy Compliance Testing)
- Reminder: finish failure report fixes tonight, post final version to Review Board
- Failure report template link (for anyone who missed it)

---

## OFFLINE ASSIGNMENTS (90 min total)

### Block 1: Finish Fixes + Failure Report (60 min)

```
1. Complete any remaining fixes from top 3 failures
2. Re-test each fix — verify the failure now produces intended behavior
3. Finalize failure report with all findings documented
4. Post to Review Board: failure-report-[role]-[name].md
5. Review the cross-role dependencies you discovered — note which
   other roles would be affected by your failures
```

### Block 2: Cert Prep (30 min)

- Study guide + practice questions (AI-102, AZ-400, DP-100, PL-300, etc.)

---

## MENTOR ACTIVITY — Day 18

### Key focus: Failure testing quality + report submissions

**Before session:**
- [ ] Review Day 17 submissions — know who has a working component vs. still building
- [ ] Have Advanced/Foundation track notes ready
- [ ] Test the AI Tutor failure-testing prompt for your role — know what it generates

**During session:**
- [ ] Monitor role chat — help students who are stuck on "how to break this"
- [ ] At 9:30: check if students are being systematic (4 levels) vs. random poking
- [ ] At 9:45: prompt students to switch from finding to fixing
- [ ] Flag students with nothing to test (component not working) — redirect to catch-up prompt

**After session (CRITICAL):**
- [ ] Review failure reports for your role group (~29 students). Who found real issues vs. superficial ones?
- [ ] Leave feedback on 5–8 reports: "In production, this failure would [cause X] because [reason]. Your fix is [solid/insufficient] because [Y]."
- [ ] Flag students who submitted no failure report — they need intervention before Day 19
- [ ] Report to Lecturer: (1) Common failures found across your role group, (2) Students who couldn't test (component not ready), (3) Quality of fix plans

**Mentor time:** ~2 hours total

---

## INSTRUCTOR PREP CHECKLIST

### Before Day 18:

**Demo checkpoint:**
- [ ] 2–3 demos from Day 17 submissions selected and tested for screen share
- [ ] Selection covers: 1 technical, 1 quality, 1 business role

**Content:**
- [ ] E2E Agentic AI Lifecycle diagram ready for screen share (HTML page Section "e2e-process")
- [ ] "What happens when..." failure examples slide ready
- [ ] AI Tutor stress-testing prompt tested for all 7 roles
- [ ] Failure report template posted and linked
- [ ] Review Board ready for failure report submissions
- [ ] Attack surface reference table available (from HTML page Section "attack-surface")
- [ ] KAF talking points printed/ready: gated pipeline, Policy-as-Code, graduated autonomy

### Timing notes:
- Opening MUST end by 9:15. Demo checkpoint (5 min) + E2E lifecycle (5 min) + transition (3 min) + deliverable/prompt (2 min).
- 9:45 post: "Stop finding. Start fixing your top 3."
- 10:10 post: "5 minutes. Finalize failure report. Post to Review Board."
- During wrap-up: have 2–3 failure examples pre-screened from Review Board submissions

### Risk mitigations:
- **Component not working at all:** Redirect to catch-up AI Tutor prompt. Failure report still has value — document build blockers.
- **"I can't find any failures":** Push to Level 2+ testing. Every system breaks. Suggest specific adversarial inputs.
- **Students only doing Level 1:** Explicitly push: "Now disconnect from the API. What happens?"
- **Low submission rate:** Day 19 opening references failure reports as prerequisite for evaluation work. Social pressure through transparency.

---

## ADVANCED / FOUNDATION TRACK NOTES

**Advanced track today:** Working component, already handling some edge cases.
- Push: "Go to Level 3 and 4. What happens when your dependencies fail? What happens when another role's component changes its output format?"
- "Your failure report should include cross-role dependency analysis. Which other roles break when YOUR component fails?"
- Extension: Write automated tests for your top 3 failure scenarios.
- KAF extension: "For each failure mode, write the Policy-as-Code rule that would prevent it. What threshold, constraint, or escalation path would you encode?"

**Foundation track today:** Partial component, may not pass happy path consistently.
- Support: "Focus on getting ONE end-to-end path working. Then test edge cases on that path only."
- Foundation track AI Tutor prompt:

```
My component is not fully working yet. I'm a [ROLE] building for
EuroHealth. Here is what I have and what is broken: [paste your
current state]. Help me:
1. Get ONE end-to-end path working (minimum viable)
2. Add basic error handling to every external call
3. Document the known issues I cannot fix today
Be practical. I have 60 minutes.
```

**Track monitoring after Day 18:** Students who submitted no failure report or a report with only 1–2 trivial findings need mentor check-in before Day 19 evaluation. Foundation track students who couldn't test at all need a catch-up plan.

---

## BRIDGE TO DAY 19 — EVALUATION

```
KAF E2E LIFECYCLE MAPPING:

Day 16: Phase 4 — Build MVP            → Core pipeline + infrastructure
Day 17: Phase 4 — Build MVP (harden)   → Handle messy inputs, dirty data
Day 18: Phase 5 — Resilience Testing   → Find and fix failure modes
Day 19: Phase 6 — Formal Evaluation    → RAGAS metrics, policy compliance, red teaming
Day 20: Sprint Checkpoint              → Retro, integration planning

The progression:
  Build (Day 16) → Harden inputs (Day 17) → Harden everything (Day 18)
  → Measure (Day 19) → Reflect + plan (Day 20)

Day 18 failure reports feed directly into Day 19:
- Failures found → become test cases
- Fixes implemented → need verification
- Cross-role dependencies → inform integration testing
- Open issues → become Day 19 priorities
- Failure modes → become Policy-as-Code rules (KAF)

GATE 3 (after Day 19): Evaluation results meet thresholds →
  approval for production build-out. Students must understand
  that Gate 3 is evidence-based: if metrics don't pass, the gate
  doesn't open. Today's work directly determines Gate 3 readiness.
```

> **Key message for students:** "Today's failure report is tomorrow's test plan. Every failure you found becomes a test case. Every fix you made needs verification. Every failure mode becomes a policy rule. The work compounds — and Gate 3 depends on it."

---

## HTML PAGE SECTION REFERENCE

The student-facing HTML page (`ai-academy-day18.html`) contains these sections for reference during the session:

| Nav Link | Section ID | Content |
|----------|-----------|---------|
| Demo Review | `demo-review` | Quick demo checkpoint format + key message |
| E2E Process | `e2e-process` | Full 8-phase lifecycle with gates, role tags, KAF boxes |
| Why Breaking | `why-breaking` | Motivation: dirty data → dirty reality, KAF Digital Trust |
| Attack Surface | `attack-surface` | Per-role failure scenarios table |
| Methodology | `methodology` | Four-level testing pyramid (L1–L4) |
| Error Patterns | `error-patterns` | Traffic light: graceful degradation / clear error / fail safe |
| Findings | `findings` | Failure report template + Review Board instructions |
| Roadmap | `roadmap` | Week 5 day-by-day progression |
| Takeaways | `takeaways` | 7 takeaways including KAF graduated autonomy |

---

*Document Version: 3.0*
*Created: March 3, 2026 (replaces v2.0)*
*For: AI Academy 2026 — Day 18 Instructor Materials*
*Changes v3.0: Added E2E Agentic AI Lifecycle to plenary opening, KAF language throughout (Policy-as-Code, Digital Trust, graduated autonomy, gated pipeline), updated timing, added HTML section reference table*
