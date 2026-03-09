# AI Academy 2026 — Day 20 Instructor Preparation
# "Mission Control — Where Are We Really?"

**Date:** Friday, March 6, 2026
**Theme:** Agentic Operability Gate — Honest Assessment + Sprint Retrospective
**Day in sequence:** Day 20 (Week 5, Day 5 — End of Build Phase)
**KAF Gate:** This session is the **Agentic Operability Gate** — final checkpoint before deployment, integration, and hackathon execution.

---

## Day Overview

| Time | Slot | Duration | Style |
|------|------|----------|-------|
| 0:00–0:20 | Plenary Opening (Phases 1–3) | 20 min | Lecturer live, 200 people, 1 Teams call |
| 0:20–0:58 | Mission Station Team Work (Phase 4) | 38 min | Teams work on Mission Station app |
| 0:58–1:30 | Plenary Wrap-Up (Phases 5–11) | 32 min | Debris, Crew, Next Orbit, Debrief |

**Session meta (shown in HTML):** 90 min total — 15' Plenary, 60' Team Work, 15' Debrief

**WEEKEND ASSIGNMENT:**
- Capstone 4 Assessment (due Monday March 9, 09:00 CET)

---

## Operating Model — 10 / 70 / 15 / 5

```
Instructor:  10%  — Framing, rubric, poll, debrief
AI Tutor:    70%  — Sprint retro, gap analysis, status docs
Peers:       15%  — Team sync, dependency mapping, reviews
Mentor:       5%  — Escalation for blocked teams only
```

---

## KAF Framework Alignment

Day 20 sits at the **Agentic Operability Gate** in the KAF lifecycle:

```
Design Gate       ✓  Week 4 (Discovery, Architecture, Governance)
Build Gate        ✓  Days 16–17 (Scaffold, Dirty Data)
Break & Prove     ✓  Days 18–19 (Failure testing, RAGAS + Red Team)
Operability Gate  ► Day 20 — Mission Control (TODAY)
Continuous Improvement → Week 6
```

---

## Pre-Flight Check — Bring Your Day 19 Outputs

Today's checkpoint builds on what students produced yesterday. They should have:

- **evaluation-[role].md** — RAGAS evaluation results (faithfulness, relevancy, precision, recall)
- **Red Team Run Safe Evidence** — 10-attack sprint results (PASS/FAIL)
- **failure-report-[role].md** — From Day 18: documented failures + top 3 fixes
- **Working component** — Built Days 16–17, tested Day 18, evaluated Day 19

**Missing any?** Flag it as RED in the sprint retro. That is exactly what this checkpoint surfaces.

---

## INSTRUCTOR PACING GUIDE (200 students, MS Teams Live)

| Time | Activity | Format | Tips |
|------|----------|--------|------|
| 0:00–0:03 | Welcome + Day 19 Recap | Plenary | Show orbit timeline. Ask: "Who ran RAGAS yesterday?" |
| 0:03–0:10 | Phase 1: Systems Check | Plenary + quiz | Use Teams Reactions for pulse. |
| 0:10–0:18 | Phase 2: Telemetry (Rubric) | Plenary | Show gauge SVGs. Let sink in. |
| 0:18–0:20 | Phase 3: Comms (Poll) | MS Forms | Launch link in chat. 90 sec max. |
| 0:20–0:22 | "Open your Mission Station" | Link in chat | Share /teams/team.html link. Students pick team if first time. |
| 0:22–0:36 | Role Status Cards (14 min) | Mission Station | Each member fills their card. Monitor via /teams/mission-control.html |
| 0:36–0:41 | Dependency Map (5 min) | Mission Station | Fill 7x7 grid cells. Watch counter climb. |
| 0:41–0:46 | AI-PM: Team Summary (5 min) | Mission Station | Generate, edit, confirm. Others verify. |
| 0:46–0:48 | Milestone Check (2 min) | Mission Station | "How many milestones did your team unlock?" |
| 0:48–0:58 | Cross-Team Review (10 min) | Transmission Log | Read assigned team's data, submit peer review form. |
| 0:72–0:78 | Phase 5+6: Debris + Crew | Plenary | Quick walkthrough. Details async. |
| 0:78–0:85 | Phase 9: Next Orbit | Plenary | "Monday is the LAST build day." |
| 0:85–0:90 | Poll Results + Debrief | Plenary | Show aggregated results. Assign weekend. |

---

## PLENARY OPENING (0:00–0:20)

### Phase 1: Systems Check — Honest Assessment (0:00–0:10)

**Show on screen:** The page hero section with orbit timeline (Day 16→20) and radar SVG.

> **Say:** "Every mission has a moment where someone says: 'We are not where we said we would be.' That moment is now. Teams that face it recover. Teams that hide it implode during delivery."

> "'Behind' is data, not judgment. The PM who reports yellow early saves the project. Green-until-red gets fired. In consulting, clients forgive delays. They don't forgive surprises."

**Instructor Note:** Day 20 has the highest emotional load. Honestly assessing your work, admitting gaps, writing "yellow" when you want "green" — that takes discipline. Normalize "yellow" and "red" as professional. Share your own experience of reporting bad news to a client.

**Before/After panel (shown in HTML):**
- Start of Week 5: Only documents. Discovery reports, architecture diagrams, governance frameworks. Everything on paper. Nothing ran.
- End of Week 5: Working artifacts. RAG pipeline code, evaluation scores, policy-as-code YAML, dashboard mockups, and a demo (even if imperfect).

**Knowledge Check (on-screen quiz in HTML):**
- "Your teammate reports 'green' but when asked to run it live, says 'it works on my machine.' What status is this?"
  - A) Green — they said it works, trust them
  - B) Yellow — exists but not demonstrably running
  - C) Red — if you can't demo it, it doesn't exist
  - D) Depends on how close they are to finishing
  - **Answer: B or C.** If code exists but needs setup = Yellow. If never tested E2E = Red. Key rule: if you can't demo it to the team right now, it is not Green.

**2026 Industry Stats (shown in HTML):**
- 40% of enterprise apps will include AI agents by end of 2026 (Gartner) — up from <5% in 2025
- Only 21% of enterprises meet AI agent readiness criteria (IDC)
- 40%+ of agentic AI projects will fail by 2027 without governance (IDC)
- 25% of Kyndryl signings now include AI content
- EU AI Act full enforcement: August 2, 2026 — five months away

**Run Safe reminder (shown in HTML):** Never paste sensitive data, internal IDs, or PII into any LLM. Production habits. KAF Digital Trust / Run Safe.

### Phase 2: Telemetry — Hackathon Scoring Rubric (0:10–0:18)

**Show on screen:** 6 animated SVG telemetry gauges (in the HTML page).

| Criterion | Weight | What Judges Look For |
|-----------|--------|---------------------|
| Business Value | 20% | Solves the real problem. ROI is realistic. Ties to EuroHealth pain points. |
| Technical Excellence | 20% | Sound architecture, appropriate tech, code quality, working demo. |
| Policy & Governance | 20% | Policy-as-Code implemented. EU AI Act mapped. Guardrails enforced. |
| Innovation | 15% | Creative solutions for EuroHealth's constraints. Innovation within limits. |
| Presentation | 15% | Clear business story, compelling demo, honest about limitations. |
| Feasibility | 10% | Could this be built in 6 months with EUR 180K? Realistic scope. |

> **Say:** "Technical is only 20%. Policy is ALSO 20%. The AI-SEC who wrote solid policy rules contributes as much as the FDE who built the pipeline. Business Value is the top criterion — that's the AI-PM's territory. Allocate your final week by gauge weight."

**Quick Tip (shown in HTML):** If Business Value is 20% and your team hasn't mapped ROI yet, that's a bigger gap than a missing feature. Spend time where the points are.

**Knowledge Check #2 (in HTML):**
- "Your team has a technically excellent RAG pipeline but no governance docs and a weak business case. What to prioritize for Week 6?"
  - A) Keep improving the pipeline — Technical matters most
  - B) Write governance docs + business case — those total 40%
  - C) Focus on presentation — storytelling wins
  - D) Add innovative features to stand out
  - **Answer: B.** Policy (20%) + Business Value (20%) = 40% of total score. Technical is already strong.

### Phase 3: Comms — Self-Assessment Poll (0:18–0:20)

**Launch MS Forms poll (link in Teams chat):**

```
Q1: How ready is your component? (1 = nothing works — 5 = production-ready)
Q2: How well does it integrate with other roles? (1 = no idea — 5 = tested together)
Q3: How confident for the hackathon? (1 = terrified — 5 = bring it on)
Q4: Your #1 blocker? (free text — be specific)
```

**How to transmit (shown in HTML):**
- **Option A (Recommended):** Instructor posts MS Forms link in Teams chat. Click. Answer. Submit. 60 seconds.
- **Option B:** If no Forms, use Teams Poll in meeting chat. React to each of 4 polls.
- **Results:** Aggregated in debrief (last 5 minutes). No individual answers shared.

> **Say:** "Fill this out now. 90 seconds max. I'll show results in the debrief."

### Materials needed for opening:
- [ ] MS Forms poll with 4 questions (pre-created)
- [ ] Day 20 HTML page loaded and screen-shared
- [ ] Mission Station link ready to paste in chat: `https://www.kyndrylai.online/teams/team.html`
- [ ] Instructor Mission Control open in separate tab: `https://www.kyndrylai.online/teams/mission-control.html`

---

## MISSION STATION TEAM WORK (0:20–0:58)

### NO BREAKOUT ROOMS. Students use the Mission Station app.

**At 0:20 — paste this in Teams chat:**

```
Open your Mission Station: https://www.kyndrylai.online/teams/team.html
Pick your team (Alpha / Bravo / Charlie / Delta) and role.
```

**AI Tutor Starting Prompt (shown in HTML for students to copy):**

```
I'm preparing my Day 20 Mission Control checkpoint for EuroHealth.
My role: [ROLE]

Inputs:
- Day 18 failures + fixes: [paste summary]
- Day 19 evaluation: [RAGAS + policy/compliance status]
- Current build reality: [what works / partial / broken]

Act as my AI Tutor and produce:
1. A sprint retro with honest G/Y/R per feature (max 180 words)
2. Top 3 priorities for Monday (owner + deadline)
3. Cross-role dependencies (what I need, from whom, by when)
4. A minimum shippable Monday plan if we are behind

Rules:
- Be specific, no generic advice
- Flag risks that can hurt hackathon scoring
- If my input is vague, ask 3 clarifying questions first
```

**AI Tutor Widget Usage:** Students select their role in the top role filter, open the widget (bottom-right), paste the prompt with Day 18 + Day 19 inputs, iterate until retro is concrete and honest.

### Timing (38 minutes total):

| Time | Activity | Where | What to monitor |
|------|----------|-------|-----------------|
| 0:20–0:22 | Students open Mission Station, pick team + role | Link in chat | Watch team_members table fill on mission-control.html |
| 0:22–0:36 | Each member fills their Role Status Card | Mission Station | Monitor role_status on instructor dashboard — LEDs should light up |
| 0:36–0:41 | Dependency Map — fill 7x7 grid cells | Mission Station | Counter should climb ("X / 42 dependencies mapped") |
| 0:41–0:46 | AI-PM: Generate Summary, edit, confirm | Mission Station | Watch for "Mission Brief Filed" milestone |
| 0:46–0:48 | Milestone check — "How many did you unlock?" | Mission Station | Fuel gauges should show progress |
| 0:48–0:58 | Cross-Team Review via Transmission Log | Mission Station | Watch "Peer Reviewed" milestone unlock |

### Exercise B: Team Dependency Mapping + Status Sync (30 min)

Students do this on the Mission Station:
1. Open Mission Station, pick team + role (if first time)
2. Fill Role Status Card — G/Y/R, what you HAVE, what you NEED, RAGAS score, top blocker. **2 min per person, realtime for all.**
3. Open Dependency Map — click cells for roles you need something from (<=140 chars). **5 min.**
4. AI-PM: hit "Generate Summary", edit the template, confirm. Others verify. **6 min.**
5. Check Mission Fuel Gauge — how many milestones unlocked?

### Exercise C: KAF Layer Gap Analysis (10 min)

Students walk through the **KAF Layer Readiness Check (Agentic Operability Gate)** checklist in the HTML page:

```
KAF COMPONENT CHECK:

AGENTIC CORE:   [ ] Agent logic exists  [ ] One query E2E
                (Owners: FDE, AI-DS)

INGESTION:      [ ] Sources connected  [ ] Data flowing  [ ] Chunking
                (Owners: FDE, AI-DS)

POLICY:         [ ] Rules in YAML/code  [ ] One rule enforced  [ ] EU AI Act mapped
                (Owners: AI-SEC, AI-PM)

MONITORING:     [ ] Metrics defined  [ ] One metric captured  [ ] Alerting designed
                (Owners: AI-DA, AI-SE)

ORCHESTRATION:  [ ] E2E flow documented  [ ] Handoffs defined  [ ] Error handling
                (Owners: AI-SE, FDE)

USER INTERFACE: [ ] One screen designed  [ ] Accessibility  [ ] Multi-lang planned
                (Owners: AI-FE)

ZERO checkmarks in any layer = your team's #1 risk.
Zero checkmarks in any layer means the system does NOT pass
the KAF Operability Gate.
```

- Any layer with ZERO = team's #1 risk. Assign owner + Monday deadline for at least one box.
- Any layer with ALL = team's strength. That owner helps others in Week 6.

### Mission Scenario — The Triage Decision (in HTML)

**Situation:** Sprint retro reveals: (1) RAGAS faithfulness at 0.52 (below 0.7 threshold). (2) 15% of ingested docs have broken formatting. (3) Demo crashed on multi-language query.

**Constraint:** 5 days left. Day 21 is last build day. Day 23 is code freeze. You cannot fix all three.

**Recommended:** Fix #2 first (data quality) — broken input poisons everything. Fix #1 second (eval scores) — clean data improves faithfulness. Accept #3 (multi-lang crash) — scope out, document as known limitation. Judges reward self-awareness.

### Cross-Team Status Exchange (10 min)

Students open the **Transmission Log** tab on their Mission Station:
- Alpha reviews Bravo, Bravo reviews Charlie, Charlie reviews Delta, Delta reviews Alpha
- Read-only view of assigned team's dashboard
- Fill the Peer Review form (3 questions):
  1. Are their GREEN statuses honest? (Yes/No + comment)
  2. Missing cross-role dependencies?
  3. What should they do FIRST Monday?

"Looks good" is not feedback. Be direct, specific, constructive.

### Critical: AI-PM is the single point of failure today

The Team Status Summary determines whether the team enters Week 6 with a plan or chaos. If AI-PM can't synthesize 7 dependency maps into one coherent status, name specific blockers, or assign honest G/Y/R — the team loses visibility. **Mentors: check AI-PM output first.**

### What to monitor on Instructor Dashboard (`/teams/mission-control.html`):

| Situation | Intervention |
|-----------|-------------|
| Team has 0 role statuses after 10 min | Ping in Teams: "Team [X], open your Mission Station now." |
| All statuses GREEN but low RAGAS scores | "Show me the output. If it doesn't run, it's not green." |
| No dependencies mapped | "Your component doesn't exist alone. What input do you need?" |
| AI-PM hasn't confirmed summary | DM: "You own this. Hit Generate Summary, edit, confirm." |
| Fuel gauge stuck at 0% | Team isn't participating — reach out to AI-PM |

---

## PLENARY WRAP-UP (0:58–1:30)

### Phase 5: Space Debris — Anti-Patterns (2 min)

A bad retro is worse than no retro. Quick walkthrough of 5 bad retro patterns (shown in HTML):

1. **All green when nothing runs.** If you can't demo it, it's not green. "Show me the output."
2. **Blaming the AI Tutor.** "ChatGPT gave bad results" is not an explanation. You own the prompt, iteration, result.
3. **No cross-role dependencies.** "I don't need anyone" means you haven't thought about integration.
4. **"I'll finish it over the weekend"** without specifying WHAT, HOW MANY hours, and the risk if you don't.
5. **Copy-pasting AI Tutor's retro unedited.** The retro must reflect YOUR understanding.

**Quick Tip (in HTML):** "What happens if I remove my component from the team's demo?" If "nothing changes" — your work isn't integrated. If "demo breaks" — you have real dependencies. Neither is bad, but the first requires immediate action.

### Phase 6: Crew Status — Three Categories (3 min)

```
AHEAD (4-5):   POLISH + HELP OTHERS — Component works, tested. Refine edge cases,
               help stuck teammates, focus on presentation narrative.
               Your ceiling is the story, not the code.

ON TRACK (3):  FINISH + INTEGRATE — Core in progress. Complete what you started,
               test integrations, do NOT add features. Feature creep is the enemy.

BEHIND (1-2):  STRIP TO MVP — One feature that works beats three that don't.
               Behind with a plan is professional. Behind without a plan is a problem.
               Get ONE thing E2E.
```

> **Say:** "Behind is not failure. Behind with a plan is professional. Behind without a plan is a problem."

**Behind schedule? Scope down guidance (collapsible in HTML):**

Say "work SMALLER", not "work harder":
- FDE: One working RAG query path (not full pipeline)
- AI-SE: One Dockerfile that runs (not full CI/CD)
- AI-DS: One evaluation metric with results (not full eval suite)
- AI-DA: One dashboard page with 3 metrics (not full monitoring)
- AI-PM: One scope document + budget table (not full project plan)
- AI-FE: One working screen with chat interface (not full UI)
- AI-SEC: One policy YAML file enforced (not full governance framework)

**Catch-Up Support Prompt (in HTML for students):**

```
I'm behind on my EuroHealth component. I'm a [ROLE].
I have [X days] until hackathon. Help me define MINIMUM VIABLE:
1) ONE feature I must have working
2) What to cut and still score well
3) Day-by-day plan for 5 days
4) What to ask teammates for RIGHT NOW

One thing that works beats three that don't.
```

### Phase 7: Mission Log — Week 5 Summary (3 min)

Show the Week 5 pipeline flow (in HTML page):

| Day | Focus | KAF Layer | Subtitle |
|-----|-------|-----------|----------|
| 16 | Scaffold | Agentic Core | Initial code |
| 17 | Dirty Data | Ingestion + Digital Trust | Enterprise chaos |
| 18 | Break It | All layers under stress | Resilience test |
| 19 | Prove It | Run Smart + Run Safe | RAGAS + Red Team |
| 20 | Status Check | Operability Gate | Retro + sync |

**End-of-Week-5 Artifact Checklist (shown in HTML):**
- Week 4 (Finalized): Discovery + Architecture + Governance (discovery-[role].md | architecture-[role].md | governance-[role].md | go-no-go slides)
- Week 5 (This Week): Working Component + Evaluation (Working code | Evaluation results | sprint-retro-[role].md | team-dependency-[role].md)
- Peer Engagement: Reviews + Alignment (4+ peer reviews given | 2+ teammate reviews)

### Phase 8: Crew Credentials — Certification Reality (2 min)

AI certs exploded from a dozen in 2023 to hundreds in 2026. The HTML shows the **Anchor + Entry Gate + Portfolio** model:

**Tier 1 — Your Anchor (Stable, 3–5 year validity):**
Cloud infra (Azure, AWS, GCP), security, data engineering. AZ-400, SC-200, PL-300. Don't change every quarter.

**Tier 2 — Entry Gate (Platform, 12–18 month validity):**
AI-900, AWS AI Practitioner, CompTIA AI+ (40% new agentic content). Do fast. Hygiene minimum.

**Tier 3 — Portfolio, Not Paper (Cutting Edge):**
Agentic AI, MCP v2, A2A, RAG evaluation, EU AI Act. Exception: IAPP AIGP for governance. Otherwise: build proof.

> **Key message:** "A certificate opens the door. Your portfolio is why they let you stay."

**2026 Certification Landscape (in HTML):**
- **IAPP AIGP** — AI Governance Professional. Emerging standard for compliance roles. Maps to EU AI Act.
- **CompTIA AI+** — 2025 update: 40% new content on agentic AI + continuous purple teaming.
- **AWS Certified AI Practitioner** — new since Aug 2024. Practical AI services.
- **IBM GenAI Engineering Professional** — foundation models, fine-tuning, AI agents.

**Certification Learning Paths (linked in HTML):**
- /Certifications/cert-fde.html (FDE)
- /Certifications/cert-ai-se.html (AI-SE)
- /Certifications/cert-ai-ds.html (AI-DS)
- /Certifications/cert-ai-da.html (AI-DA)
- /Certifications/cert-ai-pm.html (AI-PM)
- /Certifications/cert-ai-fe.html (AI-FE)
- /Certifications/cert-ai-sec.html (AI-SEC)
- /Certifications/cert-ai-dx.html (AI-DX)

### Phase 9: Next Orbit — Week 6 Preview (5 min)

```
WEEK 6 — THE FINAL WEEK:
  Day 21 (Mon):  Deploy + Integration    <- LAST build day
  Day 22 (Tue):  Rehearsal + Polish      <- presentation prep
  Day 23 (Wed):  Code Freeze             <- final review
  Day 24 (Thu):  Hackathon Prep          <- new brief revealed
  Day 25 (Fri):  HACKATHON DAY           <- 8 hours, 28 teams
```

> **Say:** "Monday is the LAST build day. What you have Monday morning is what you work with. Not what you plan to have."

> "Planning is over. Building is almost over. This week is about making it work TOGETHER. If your component works alone but doesn't connect to your team — it is not done."

**Urgency Check (in HTML):** Day 21 is the last build day. After Monday, no new features. Tuesday rehearsal. Wednesday code freeze. Thursday brief. Friday hackathon. Five days. That is all.

**Agentic AI Landscape deep-dive** (collapsible in HTML):
- **MCP v2** — Streamable HTTP + OAuth 2.1. Under Linux Foundation. De facto standard for AI tool integration.
- **A2A Protocol v0.3** — Agent-to-agent interop. Under Linux Foundation. 50+ partners.
- **Microsoft Agent Framework** — replaced AutoGen (maintenance mode).
- **VS Code 1.109** — "home for multi-agent development." Copilot CLI GA.
- **Kyndryl + AWS** — AI-enabled modernization in half the time.
- **Multi-agent adoption** +67% by 2027 (Salesforce).
- **For hackathon:** Reference MCP, A2A, KAF in architecture = speaking 2026. "We used an LLM" = speaking 2024.

### Phase 10: Mission Arc — Build Phase Recap (2 min)

Show the 4-card build arc (Day 17→18→19→20) — visual in HTML:

| Day | Title | Description | Transition |
|-----|-------|-------------|------------|
| 17 | Dirty Data | Nested HTML, stale KB, duplicates, mixed languages, PII. KAF Ingestion meets Digital Trust. | Clean lab → Enterprise chaos |
| 18 | Break It | API timeouts, adversarial inputs, policy bypass, integration drift. Systematic failure hunting across four levels. | Happy path → Real-world chaos |
| 19 | Prove It | RAGAS metrics + Red Team execution. Two pillars: Run Smart (evaluation) + Run Safe (compliance). | It works → Correctly & safely |
| 20 | Reality Check | Honest assessment. Sprint retro. Team dependencies. Week 6 plan with real data, not optimism. | It works → We know what's left |

### Phase 11: Mission Debrief — Takeaways (5 min)

6 key takeaways (shown in HTML):
1. **"Behind" is data, not judgment.** Honest assessment is the foundation of Week 6 planning.
2. **You know the scoring rubric.** Business Value (20%), Technical (20%), Policy (20%), Innovation (15%), Presentation (15%), Feasibility (10%). Plan accordingly.
3. **Dependencies are the #1 risk.** Your dependency map is the most important artifact this week.
4. **Five days remain.** Monday is the last build day. What you have Monday morning is what you work with.
5. **One working feature beats three broken ones.** If behind, scope down. Work smaller, not harder.
6. **Sprint retros are a professional skill.** You'll write these at Kyndryl. They are billable work.

**Closing statement:** "Day 20 is not about finishing code. It is about proving that your agentic system can be responsibly operated, governed, and integrated — exactly as required by the Kyndryl Agentic AI Framework."

### Capstone 4 Assessment — Weekend Assignment

**Due: Monday March 9, 09:00 CET**

Capstone 4 is a **unified assessment for all roles** — 18 open-ended questions via Microsoft Forms covering everything from the Build & Verify phase (Days 16–20). This is not role-specific; everyone answers the same questions.

**Format & Rules:** 18 questions | 100 points total | Passing: 70/100 | Estimated time: 45–60 minutes | Answer in your own words — AI-generated answers without personal interpretation receive reduced scores.

**The assessment covers these key areas from Week 5:**
- Plan → Code transition — challenges of moving from architecture to working code
- KAF Role Mapping — which roles build which layers, cross-role dependencies
- Specification Engineering — the shift from ad-hoc prompting to formal spec contracts
- Policy Enforcement Points — how PEPs protect end users from non-compliant responses
- Dirty Data & Chunking — real-world data quality problems and their user-facing impact
- Failure Testing & Red Teaming — the 4 levels (L1–L4), breaking your own system
- RAGAS Evaluation & Golden Datasets — measuring AI quality with enterprise metrics
- OWASP ASI:2026 — agentic AI security risks and defenses
- KAF Operability Gate & Commercial Framing — readiness assessment and translating metrics for business stakeholders
- EU AI Act compliance — connecting Week 5 artifacts to Articles 9, 12, 15

**KAF-weighted questions (34 pts):** 5 questions focus specifically on KAF pillars (Role Mapping, Policy Enforcement, Agentic Ingestion & Data Trust, Operability Gate, Commercial Framing) and are weighted at 6–7 pts each.

The Microsoft Forms link will be shared separately. Students should use their deliverables from Days 16–20 (dirty data fixes, failure reports, RAGAS evaluations, sprint retro, red team evidence) as reference material when answering.

**This is the last validation checkpoint before hackathon week.**

**KAF Artifacts Produced:** Sprint Retro, Dependency Map, Policy-as-Code rules, Evaluation Report, Red Team Evidence, Risk Register inputs. These form the minimum evidence set for KAF-compliant delivery.

### Post in Teams chat after wrap-up:
- Capstone 4 Assessment instructions + due date (Monday March 9, 09:00)
- Week 6 schedule
- AI-PMs: ensure Team Status Summary is confirmed on Mission Station by end of day

---

## MENTOR ACTIVITY — Day 20

### Before session:
- [ ] Review your role group's submissions from Days 16–19
- [ ] Know who is ahead, on track, or behind in your role group

### During session:
- [ ] Monitor Mission Station instructor dashboard (`/teams/mission-control.html`)
- [ ] Watch for teams with 0 activity — ping AI-PMs directly
- [ ] During cross-team review: verify feedback is substantive ("Looks good" is not feedback)

### After session — CRITICAL (end of Build phase):
- [ ] Review Role Status Cards on Mission Station. Does self-assessment match reality?
- [ ] Identify at-risk students. DM them: "What's your plan? How can I help?"
- [ ] Send Week 5 summary to Lecturer: readiness levels, blockers, intervention needs
- [ ] Verify Capstone 4 instructions are clear to all students

### Mentor time: ~2.5 hours total

---

## INSTRUCTOR PREP CHECKLIST

### Before Day 20:
- [ ] MS Forms poll created (4 questions: readiness, integration, confidence, blocker)
- [ ] Day 20 HTML page tested (dark + light mode, all sections load)
- [ ] Mission Station tested: open `/teams/team.html`, join a team, fill a card, verify realtime
- [ ] Instructor dashboard tested: open `/teams/mission-control.html`, verify it shows data
- [ ] Capstone 4 Assessment Microsoft Forms prepared (18 questions, 100 points)
- [ ] Mentors briefed: "Today is about honest assessment, not fixing everything"

### Screen shares needed:
1. Day 20 HTML page — hero + radar SVG + orbit timeline
2. Before/After panel (Start vs End of Week 5)
3. Telemetry gauges (hackathon scoring rubric) + scoring table
4. Self-assessment poll (MS Forms link)
5. Mission Station link (`/teams/team.html`) — paste in chat
6. Instructor dashboard (`/teams/mission-control.html`) — monitor live
7. Three categories (Ahead / On Track / Behind)
8. Week 6 schedule (Day 21–25 pipeline flow)
9. Capstone 4 Assessment details

### Timing notes:
- Opening MUST end by 0:20. Poll = 90 seconds max.
- At 0:20, paste Mission Station link in Teams chat.
- Monitor instructor dashboard — if a team has 0 statuses after 10 min, ping them.
- At 0:48, announce: "Open Transmission Log now. Review your assigned team."
- At 0:58, bring everyone back to plenary for debrief.

### Commercial Framing Notes:

```
1. Sprint retros are billable work — weekly status reports go to the client.
   Hiding problems costs the firm money and trust.
2. Dependency mapping reveals integration work — the #1 underestimated effort
   in AI projects. Cross-role deps = scope creep = budget risk = Kyndryl opportunity.
3. "Behind schedule" is a data point, not a moral judgment.
   The PM who reports yellow early saves the project. Green-until-red gets fired.
4. KAF Operability Gate is not academic — it maps directly to Kyndryl's
   delivery methodology for agentic AI systems.
```

---

## ADVANCED / FOUNDATION TRACK NOTES

**Advanced track indicators:** Nuanced G/Y/R (not all green), specific KAF mapping, named cross-role dependencies ("I need FDE's API spec in JSON"), already coordinating with team, component runs and produces output, RAGAS scores entered.

**Foundation track indicators:** Vague retro ("mostly done"), no working artifact, generic dependencies ("I need stuff from FDE"), hasn't connected with team, KAF checklist blank.

**Foundation track scoping guidance:** Do NOT say "work harder." Say "work SMALLER."
- FDE: One working RAG query path (not full pipeline)
- AI-SE: One Dockerfile that runs (not full CI/CD)
- AI-DS: One evaluation metric with results (not full eval suite)
- AI-DA: One dashboard page with 3 metrics (not full monitoring)
- AI-PM: One scope document + budget table (not full project plan)
- AI-FE: One working screen with chat interface (not full UI)
- AI-SEC: One policy YAML file enforced (not full governance framework)

---

## TRANSITION NOTES FOR WEEK 6

> **For Lecturer — collect from mentors by end of Friday:**
> Readiness per role group, Advanced/Foundation track adjustments, at-risk students, team-level readiness (visible on Mission Station instructor dashboard)

> **Key message for Monday (Day 21):**
> "The planning is over. The building is almost over. This week is about making it work TOGETHER and telling the story. If your component works alone but doesn't connect to your team — it's not done."

---

*Document Version: 3.0*
*Updated: March 6, 2026*
*Changes: Aligned with Day 20 HTML content — updated timing to match pacing guide, replaced Phase 1 quiz with HTML version, expanded industry stats to 5, added "What Judges Look For" to scoring rubric with Phase 2 quiz, replaced role-specific Capstone 4 table with unified 18-question assessment, updated certification section to Anchor + Entry Gate + Portfolio model with learning path links, added Pre-Flight Check section, AI Tutor Starting Prompt, Mission Scenario, Cross-Team Review details, expanded Agentic AI Landscape, added hackathon team count (28 teams)*
*For: AI Academy 2026 — Day 20 Instructor Materials*
