# AI Academy 2026 — Day 17 Instructor Preparation
# "Data Is Always Dirty"

**Date:** Tuesday, March 3, 2026
**Theme:** Week 5 "Build + Verify" — Day 2
**Day in sequence:** Day 17 (Week 5, Day 2)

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
| Offline Block 1 | Address data quality issues identified during session | 30 min |
| Offline Block 2 | Complete Demo Guide + prepare 2-minute MVP demo script | 30 min |
| Offline Block 3 | Cert prep (study guide + practice questions) | 30 min |

---

## Operating Model Reminder

```
Week 5 operating model (same as Week 4):

Lecturer sets direction        -> 10% of time (plenary)
AI Tutor teaches               -> 70% of time (individual work)
Individual audit simulation    -> 15% of time (role-specific quality review)
Mentor catches mistakes        -> 5% of time (chat + office hours)

Students work INDIVIDUALLY. They are NOT in group calls during work time.
Day 18 is MVP demo day. Whatever they have tomorrow, they show it.
Today is the LAST full build day before demo pressure hits.
```

---

## PLENARY OPENING (9:00–9:15)

### What to say (talking points, not script):

#### 1. Yesterday Recap + Today's Shift (2 min)

> **Say:** "Yesterday you scaffolded your component with AI. Your pipeline works on clean sample data. Many of you got a working prototype in 60 minutes. That felt good."

> "Today I'm going to break it."

> "Clean sample data is a lie. No enterprise has clean data. EuroHealth certainly doesn't. Today we face reality."

#### 2. "Breaking Your Pipeline" — 6 Real-World Data Problems (10 min)

> **Say:** "I'm going to show you 6 data problems that exist in EVERY enterprise knowledge base. Not hypothetical. Not edge cases. These are in EuroHealth's Confluence right now, and they're in every Confluence, SharePoint, and ServiceNow instance you'll ever work with."

**Show on screen — Problem 1: HTML Tables That Break the Parser**

```
PROBLEM 1: CONFLUENCE PAGE WITH HTML TABLES

<table class="confluenceTable"><tr><td class="confluenceTd">
  <div class="tablesorter-header-inner"><p>Password Reset Procedure</p>
    <table><tr><td>Step 1: Open AD Console</td></tr>
      <tr><td><table><tr><td>Sub-step: If MFA enabled...</td>
      </tr></table></td></tr></table>
  </div></td></tr></table>

Result: Your chunking creates 4 fragments from 1 procedure.
RAG returns step 3 without steps 1 and 2. Useless answer.
```

> **Say:** "Nested means a table inside another table. Confluence loves them. Your parser hates them. If you chunk by paragraph, this procedure becomes garbage."

**Show on screen — Problem 2: Outdated Content**

```
PROBLEM 2: "CONTACT JOHN FOR VPN ISSUES"

Last updated: January 2024. Author: Maria Weber (also left).
"For VPN issues, contact John Smith at ext. 4421."
John left 2 years ago. Email bounces. Ext. 4421 = coffee machine room.
Your AI just told a frustrated employee to call a coffee machine.
```

> **Say:** "30% outdated at EuroHealth means 600 pages of lies. Your AI doesn't know John left. It will recommend calling him with absolute certainty."

**Show on screen — Problem 3: Duplicate Content**

```
PROBLEM 3: SAME PROCEDURE, 3 DIFFERENT PAGES

Page A (IT Ops wiki):     "1. Open ADUC  2. Right-click  3. Reset password"
Page B (Helpdesk runbook): "1. Verify identity  2. Open AD  3. Find user  4. Reset"
Page C (Onboarding):       "Your password will be set by IT. Call ext. 5000."

Three versions. Slightly different. Your RAG returns fragments from all
three. User gets a Frankenstein answer mixing partial truths.
```

> **Say:** "Deduplication is not optional. Chunks from all three pages compete for relevance. The answer becomes a mosaic."

**Show on screen — Problem 4: Mixed Languages**

```
PROBLEM 4: GERMAN PAGE WITH ENGLISH SECTION HEADERS

## Schritt 1: Netzwerkverbindung pruefen
Oeffnen Sie die Eingabeaufforderung... "ipconfig /all"
## Step 2: Check DNS Resolution
Falls die IP-Adresse korrekt ist, pruefen Sie die DNS-Aufloesung...
## Schritt 3: Firewall-Regeln
Contact the network team if ports 443 and 8080 are blocked.

Three languages in one page. Embedding model confused. Retrieval broken.
```

> **Say:** "EuroHealth's Confluence is a language salad. Headers in English, body in German, comments in Czech. Your embedding model wasn't designed for this."

**Show on screen — Problem 5: Screenshot of a Procedure**

```
PROBLEM 5: PAGE WITH SCREENSHOT — NO TEXT

Title: "How to Submit a Travel Expense Report"
Content: [One PNG image, 1200x3400 pixels — SAP form with red arrows]
No alt text. No text description. No OCR.
Your AI says: "I don't have information about travel expenses."
But the information EXISTS — locked in a picture.
```

> **Say:** "The procedure is correct, up to date, and your pipeline can't see it. No text means no indexing means no answer."

**Show on screen — Problem 6: PII / GDPR Exposure**

```
PROBLEM 6: PERSONAL DATA SCATTERED ACROSS KB

Employee directory page: full names, phone numbers, email addresses.
ServiceNow ticket: "Jan Novák reported a VPN issue at 10:15."
Screenshot: employee badge with photo, name, department visible.
Confluence comment: "Maria's extension is 4421, call her directly."

Your AI indexes all of this. User asks: "Who handles VPN issues?"
AI responds with personal data. GDPR violation. August 2026 deadline.
```

> **Say:** "PII is everywhere in enterprise KBs. Employee names, phone numbers, health data in tickets. If your pipeline indexes it without classification, you have a compliance problem. EU AI Act Art. 10 — data governance mandate. This is not optional."

**Pause. Look at the camera.**

> **Say:** "Every enterprise knowledge base has ALL of these. Not some. ALL. Your job today is not to solve all of them. Your job is to handle them — detect them, mitigate them, or at minimum degrade gracefully when they appear."

> **NEW — explain the team responsibility:** "And this is not a one-person job. In KAF, we split it: AI-SE and AI-DS **detect** problems with automated checks and golden datasets. FDE and AI-SEC **mitigate** them with remediation code and data classification. AI-FE, AI-DA, and AI-PM handle **graceful degradation** — UI that admits uncertainty, dashboards that make problems visible, and risk registers that track everything. Check the 'Who Does What' section on the Day 17 page — it maps your role to specific actions."

#### 3. Choose Your Demo Path (3 min)

> **Say:** "Now you know the 6 problems. The first 30 minutes today, EVERYONE practices on EuroHealth — our shared virtual customer. You'll apply dirty data handling to your Day 16 component. This is the learning part."

> "But for tomorrow's DEMO, you have two paths. You choose."

**Show on screen — Two Demo Paths:**

```
PATH A — Personal AI Training Agent (recommended for everyone)
─────────────────────────────────────────────────────────────
Pick any technical topic YOU want to learn.
Design an AI agent that collects data, cleans it (same 6 problems!),
and creates a personalized training plan.
Demo: Show your pipeline design. Code is NOT required.
A clear plan with sources, problems, and cleaning strategy = strong demo.

PATH B — EuroHealth Component (for advanced builders)
─────────────────────────────────────────────────────
Continue your Day 16 component. Apply dirty data handling.
Demo: Show a working component that survives 2+ dirty data scenarios.
Code IS expected. Live demo with before/after comparison.
```

> **Say:** "Path A is for everyone. You take the skills from today and apply them to something personal — YOUR learning topic. Path B is for those who have a solid working component from yesterday and want to push it further on the EuroHealth case."

> "Both paths are equally valid. Both use the same 6 data quality techniques. The difference: Path A produces a design, Path B produces working code."

#### 4. First 30 Minutes — Shared EuroHealth Exercise (2 min)

> **Say:** "First 30 minutes: everyone works on EuroHealth together. Copy this prompt and practice dirty data handling on your component."

**Show on screen — AI Tutor Starting Prompt (shared exercise):**

```
I'm building [MY COMPONENT] for EuroHealth's AI helpdesk. The knowledge
base has real-world quality issues: outdated content, duplicates, mixed
languages, embedded images without alt text, broken HTML, PII exposure.
Help me:

- FDE: Implement robust chunking that handles messy Confluence pages,
  add metadata extraction, implement deduplication logic
- AI-SE: Add data validation step to ingestion pipeline, error handling
  for malformed input, retry logic
- AI-DS: Create data quality metrics, design test cases for edge cases,
  expand golden dataset with "tricky" questions
- AI-DA: Design data quality dashboard, define freshness metrics,
  create alerting for outdated content detection
- AI-PM: Update scope doc with data quality findings, adjust timeline
  if needed, document data risks
- AI-FE: Handle edge cases in UI — long responses, empty responses,
  error messages, "I don't know" responses, source citations
- AI-SEC: Check for PII in knowledge base content, verify data
  classification, test policy enforcement with messy inputs
```

> **Say:** "Copy this prompt. Replace [MY COMPONENT] with what you built yesterday. After 30 minutes, switch to your chosen demo path. Tomorrow you demo — whatever you have, you show it."

### Materials needed for opening:

- [ ] 6 data problem slides pre-loaded (copy-pasteable code blocks in Teams chat)
- [ ] "Two Demo Paths" slide pre-loaded (Path A vs Path B comparison)
- [ ] AI Tutor starting prompt (EuroHealth, shared exercise) posted in Teams channel
- [ ] AI Tutor prompt for Path A (Training Agent, Section 7) posted in Teams channel
- [ ] Link to B5 (Scaffolding with AI) for students who missed it yesterday
- [ ] Demo Guide page linked in Teams channel (`demo-guide.html`) — students complete it offline tonight

---

> ### KAF LENS — Day 17
>
> Day 17 = Agentic Ingestion reality check. Data quality is where Ingestion meets Digital Trust. If ingestion is dirty, everything downstream fails: retrieval is wrong, generation hallucinates, policy enforcement has nothing valid to enforce. "Garbage in, confident garbage out."
>
> **KAF 6 pillars mapping (visible on page, NOT collapsible — key for Kyndryl employees):**
> - **Agentic Core** — Must know when retrieval quality is low and ask for clarification
> - **Agentic Ingestion** — Today's focus. Chunking, metadata, freshness, deduplication, language, images
> - **Policy-as-Code** — Freshness thresholds, PII rules, language routing as enforceable policies
> - **Digital Trust** — Audit trail: why was page X excluded? What PII was detected?
> - **Human-in-the-Loop** — Ambiguous pages route to human reviewer, not silently included/excluded
> - **Interoperability** — Each data connector needs its own validation layer

---

> ### ANTI-PATTERN BOX: What Happens When You Skip Data Quality
>
> 1. **Wrong answers from stale KB:** AI tells user to "contact John at ext. 4421." John left 2 years ago. User trust destroyed permanently.
> 2. **Adoption collapse in week one:** 10 bad answers out of 50 = helpdesk team tells everyone "the AI doesn't work." You never recover from a bad launch.
> 3. **EU AI Act compliance failure:** Article 9 requires data quality for high-risk systems. "The data was dirty" is not a defence — it's negligence. Fines: up to 3% of global turnover.

---

> ### COMMERCIAL FRAMING: Data Quality as Billable Engagement
>
> **Pre-Assessment — Knowledge Base Remediation.** Clients always underestimate data work.
> - Data quality audit: 2-3 weeks, separate RFS, EUR 15-25K
> - Deliverable: quality report + remediation plan + freshness scoring
> - Benefit: main project starts with clean data, reducing rework by 40-60%
> - "If you skip the Pre-Assessment, you discover problems in Week 3 of a 12-week build. Scope creeps. Timeline slips. Do the audit first."

---

> ### SECTION 7: Build Your Own — AI Training Agent (PATH A PRIMARY DEMO TASK)
>
> **Purpose:** This is the primary demo task for Path A students. Instead of continuing the EuroHealth virtual customer (Path B), Path A students design a personal AI Training Agent — applying the same 6 data quality techniques to a topic they personally care about. This makes data quality skills tangible and personal, not abstract.
>
> **Who does this:** All Path A students (their main demo deliverable). Path B students may explore it during offline time.
>
> **Talking points (referenced in Plenary Opening under "Choose Your Demo Path"):**
>
> 1. "External certifications cost €1,500–3,000. They teach generic content. An AI agent that scrapes current docs and builds a personalized plan costs 2 hours — and uses exactly the skills you learned today."
>
> 2. "The pipeline you practiced on EuroHealth in Phase 1? Same pipeline, different data. Now the data is for YOU."
>
> 3. **4-step pipeline** (visible on page as SVG diagram):
>    - **Collect** — web docs, vendor APIs, Kyndryl internal KB, GitHub repos, community forums
>    - **Clean** — same 6 problems: stale tutorials, duplicates, mixed languages, broken HTML, images, PII
>    - **Structure** — organize into modules, map prerequisites, assign difficulty levels
>    - **Personalize** — adapt to student's role, experience level, time budget, learning goals
>
> 4. **Concrete example on page:** "Kubernetes Security in 2 Weeks" — agent collects 40+ documents, cleans them down to 18 verified sources (12 stale removed, 8 duplicates merged, 2 non-EN translated), outputs a 10-day personalized plan with daily goals, hands-on labs, and quiz questions.
>
> 5. **Data collection sources** (detailed on page):
>    - Vendor docs (Microsoft Learn, AWS docs, kubernetes.io) — well-structured but version-sensitive
>    - Kyndryl Internal KB (runbooks, architecture decisions, post-mortems) — gold mine but stale/PII-laden
>    - GitHub & Open Source (READMEs, examples, discussions) — wildly inconsistent quality
>    - Community (Stack Overflow, Reddit, Dev.to, conference talks) — mixed languages, duplicate answers
>
> 6. **Cost comparison** (visual on page): €1,500–3,000 external cert (generic, fixed, may be outdated) vs. 2 hours of your time (personalized, always current, reusable, uses YOUR company's real data).
>
> **Connection to Day 20:** This section foreshadows the "Three-Tier Certification Model" where we argue that product certifications (Tier 1) are commoditized. What differentiates you is the ability to learn anything fast, on demand, using AI.
>
> **Instructor note:** Do NOT say "certifications are useless." Say "you can do much more than just certify." Acknowledge students who already invested cert prep effort. Ask the room: "What topic would YOU want a personalized training plan for? Something your job needs but no course covers exactly?" Collect 3-4 examples — show each faces the same data quality problems.
>
> **AI Tutor prompt** (copy-pasteable, on page): Path A students use this prompt in Phase 2 (9:45–10:15) as their primary working tool.

---

> ### ENTERPRISE REALITY: "30% Outdated = 600 Pages of Lies"
>
> EuroHealth: 2,000 Confluence pages, 30% outdated = 600 pages with incorrect procedures, departed contacts, dead links. 270K ServiceNow tickets reference those pages. Employee directory with PII that cannot leak. Make it visceral: "600 pages of lies, served with confidence, to employees who trust the AI because their employer told them to use it."

---

## INDIVIDUAL WORK (9:15–10:15)

### Two-phase structure:

**Phase 1 (9:15–9:45) — Shared EuroHealth Exercise (30 min, everyone):**
1. **Review yesterday's component** — confirm it works on clean data (5 min)
2. **Work with AI Tutor** — apply the EuroHealth starting prompt for your role (15 min)
3. **Test with at least 2 "dirty data" scenarios** from the 6 shown (10 min)

**Phase 2 (9:45–10:15) — Demo Path (30 min, student's choice):**

**Path A students (Personal AI Training Agent):**
1. **Choose a topic** — pick any technical subject they want to learn (5 min)
2. **Design the pipeline** — use Section 7 AI Tutor prompt: collect → clean → structure → personalize (20 min)
3. **Sketch demo output** — what does the personalized learning plan look like? (5 min)

**Path B students (EuroHealth Component):**
1. **Continue dirty data hardening** — apply 2+ more scenarios to their component (20 min)
2. **Quality Audit Simulation** — review the pre-made EuroHealth KB quality report, find gaps from their role's perspective (10 min)

### Quality Audit Simulation (Path B only, replaces former Peer Activity):

> **Note:** This is for Path B (EuroHealth) students only. Path A students spend this time on their personal training agent pipeline design. With 200 online students, pairing is logistically impractical. Instead, Path B students individually review the same intentionally flawed quality report and identify gaps from their role's perspective.

The HTML page includes a pre-made "EuroHealth KB Quality Report (DRAFT)" with intentional errors:
- Staleness: no action specified for 612 stale pages
- Duplicates: "keep all versions for now" (wrong approach)
- Language: "Probably mostly English" (not checked)
- PII: "will handle after launch" (GDPR violation)
- Screenshots: "skip them for now" (13.5% of data lost)

Each role has a specific question:
- **AI-SE:** Which automated checks are missing?
- **FDE:** Why is "keep all versions" wrong? What about screenshots?
- **AI-SEC:** What EU AI Act articles does "PII after launch" violate?
- **AI-DA:** What dashboard metrics would you build from this?
- **AI-PM:** Top 3 risks, risk scores, Pre-Assessment recommendation?
- **AI-FE:** What UI safeguards for 30% stale data?
- **AI-DS:** What golden dataset would you build from these findings?

Students write findings in their deliverable document.

### Deliverable specification:

**Path A — Personal AI Training Agent (all roles):**

| Deliverable | Key Requirements |
|-------------|-----------------|
| `my-training-agent.md` (or any format) | Chosen topic, 3+ data sources identified, 2+ dirty data problems mapped to sources, cleaning approach for each problem, output sketch (learning plan structure). Code is optional but welcome. |

**Path B — EuroHealth Component (per role):**

| Role | File | Key Requirements |
|------|------|-----------------|
| FDE | `data-quality-handling.md` + code | Robust chunking for nested HTML, metadata extraction (last_modified, author, language), deduplication logic |
| AI-SE | `pipeline-validation.md` + code | Input validation layer, error handling for malformed Confluence, retry logic, data quality logging |
| AI-DS | `data-quality-tests.md` + golden dataset | 5+ dirty data test cases, expanded golden dataset with tricky questions, freshness/duplication/language metrics |
| AI-DA | `data-quality-dashboard.md` | Dashboard wireframe (freshness heatmap, duplication alerts, language distribution), alerting rules |
| AI-PM | `data-quality-risk-register.md` | 5 data quality risks with impact/mitigation, updated timeline, client communication draft, Pre-Assessment budget |
| AI-FE | `edge-case-ui.md` + mockup | "I don't know" response pattern, source citations with freshness, error states, long response truncation |
| AI-SEC | `data-classification-audit.md` | PII scan on KB content, data classification tags, policy tests with messy inputs, Run Safe checklist |

### Implementation guides available on Day 17 page:

> **NEW:** The HTML page now includes expandable "How To Do It" implementation guides for each role. If a student asks "how do I actually build a golden dataset?" — point them to the guide on the page. Each guide has concrete steps, code patterns, and expected outputs. Topics covered:
>
> - **AI-SE:** Pipeline Validation (staleness scan, duplicate hash, language detection, PII regex)
> - **AI-DS:** Quality Testing (golden dataset structure, labels.json, recall measurement)
> - **FDE:** Data Handling Logic (BeautifulSoup for HTML, deduplication, language routing, PII stripping)
> - **AI-SEC:** Data Classification (PUBLIC/INTERNAL/RESTRICTED schema, NER scanning, redaction rules, audit trail)
> - **AI-FE:** Edge Case UI (confidence badges, source date warnings, escalation button, no-answer state)
> - **AI-DA:** Quality Dashboard (freshness heatmap, duplication counter, language chart, alerting thresholds)
> - **AI-PM:** Risk Register (risk table structure, impact scoring 1-5, client communication format, Pre-Assessment trigger)

### What mentor should watch for during work time:

| Situation | Intervention |
|-----------|-------------|
| Student says "my code works fine, no issues" | "Try feeding it the nested HTML table from the demo. Does it still work?" |
| Student is only fixing one problem | "Pick at least 2 of the 6 scenarios. In production, they all hit at once." |
| Student rewrites everything from scratch | "You have 60 min and a demo tomorrow. Iterate on what you have, don't rebuild." |
| Student ignores their role's specific angle | "You're an AI-DA — you don't fix the parser. You build the dashboard that DETECTS the parser failed." |
| Student finished fast, sitting idle | "Open the Demo Guide page and start preparing your 2-minute demo script for tomorrow." |
| Student stuck on HTML parsing details | "Check the 'How To Do It' guide on the page — it has BeautifulSoup patterns. Don't hand-code a parser." |
| Student has no working component from yesterday | "Good news — go Path A. Pick a topic you care about, design the training agent pipeline. That's your demo." |
| Student doesn't know how to do their role's task | "Open the implementation guide for your role on the Day 17 page. It has step-by-step instructions." |
| Path A student doesn't know what topic to pick | "What certification or skill does your manager keep asking about? Start there. If nothing — pick what you'd Google tonight anyway." |
| Path A student tries to build full product | "Stop. Tomorrow's demo is 2 minutes. Show the pipeline design, not a working product. Sources → problems → cleaning plan → output sketch." |
| Student unsure which path to choose | "Do you have working code from yesterday? Yes → Path B. No, or you want something personal → Path A. Both are equally valid." |

### Mentor Office Hours (~10:00, 15 min, voluntary):

Expect questions like: "How do I detect outdated content without last-modified dates?" / "Should I handle all 6 or just my role's?" / "Strip all HTML first or parse selectively?" Answer from practice experience: "At a client, we discovered 40% of their KB was copy-pasted from vendor docs..."

---

> ### RUN SAFE: PII in Source Data
>
> Day 17 shifts PII focus from responses to SOURCE data: employee names/phones/emails in KB pages, visible PII in screenshots, personal data in ServiceNow ticket descriptions. Under GDPR, processing PII in retrieval data requires legal basis. Data classification must happen BEFORE ingestion, not after. AI-SEC students should flag this. All roles should be aware.

---

## PLENARY WRAP-UP (10:15–10:30)

### Structure:

#### 1. Before/After Demo (7 min)

> **Say:** "Let me show you what dirty data does to a real query — and what happens when you handle it."

**Show on screen — split screen, BEFORE vs AFTER:**

```
BEFORE (no data quality handling):           AFTER (with data quality handling):

Query: "How do I reset my VPN password?"     Query: "How do I reset my VPN password?"

Retrieved:                                   Pre-processing:
1. "Contact John at ext. 4421" (outdated)    - Freshness filter: John's page flagged
2. "Schritt 1: Oeffnen Sie..." (German)      - Language: English prioritized
3. [Empty — screenshot page]                 - Duplicates: canonical page selected

AI Response: "Contact John Smith at          AI Response: "1. Open Settings > VPN
extension 4421..."                           2. Click Reset Credentials 3. Enter
                                             your AD username..."
WRONG. Outdated. Mixed language.             Source: IT KB (updated Jan 2026)
Missing steps.                               CORRECT. Fresh. Actionable.
```

> **Say:** "Same question. Same knowledge base. Different result. The only difference is what you built today — data quality handling."

#### 2. Patterns Observed (5 min)

> **Say:** "From what I see in chat and submissions, here are the patterns:"

Typical patterns to call out (pick 3-4, adjust based on what you actually see):
- "FDEs — good HTML parsing work. But metadata extraction matters too. Knowing WHEN a page was updated is as valuable as the content."
- "AI-SEs — don't catch errors silently. Log everything. A page that fails ingestion silently is worse than one that fails loudly."
- "AI-DSs — your golden dataset with tricky questions is insurance for the entire project lifecycle."
- "AI-DAs — freshness is not binary. 3 months stale vs 2 years stale need different handling."
- "AI-PMs — a risk register for data quality at this stage? That's more than most real projects have."
- "AI-FEs — 'I don't know' is a FEATURE. An AI that admits uncertainty is more trustworthy than one that guesses."
- "AI-SECs — PII in source data is what scares clients most. If you flagged it, good instinct."

#### 3. Tomorrow Preview (3 min)

> **Say:** "Tomorrow is MVP demo day. Whatever you have, you show it. Two minutes per person. No slides. Screen share."

> "Path A — you show your training agent pipeline design: what topic, what sources, what dirty data problems, how you'd clean them, what the output looks like. A clear document or wireframe is a strong demo."

> "Path B — you show your EuroHealth component handling dirty data. Before vs. after. Live if possible, screenshots if not."

> "Structure: 30s what it does, 60s live demo, 30s what's next. Open the Demo Guide page tonight — it has a practice timer and shows you exactly what good vs. bad looks like."

### Post in Teams channel after wrap-up:
- Tomorrow's schedule (Day 18 — MVP Demo Day)
- Link to Demo Guide page (`demo-guide.html`) — "Complete it tonight, takes 10-15 minutes"
- "Show what you have. Honesty beats polish."

---

## OFFLINE ASSIGNMENTS (90 min total)

### Block 1: Fix Data Quality Issues (30 min)

> Continue from session: address 1+ more dirty data scenario, test edge cases, document what you handle and what still breaks.

### Block 2: Complete Demo Guide + Prepare MVP Demo (30 min)

> Open the **Demo Guide** page (`demo-guide.html`). It contains:
> - Bad vs. Good demo simulation (animated terminal comparison)
> - Decision guide: live demo vs. screen recording vs. screenshots
> - Fillable demo script template (saves to browser)
> - 2-minute practice timer with phase indicators (30s/60s/30s)
> - AI Demo Coach prompts for personalized help
>
> Fill in your demo script, rehearse once with the timer. Tip: record yourself on your phone, watch it, fix the bad parts.

### Block 3: Cert Prep (30 min)

> Study guide + practice questions for your role's target certification.

---

## VIDEO / RESOURCE ASSIGNMENTS FOR DAY 17

### Available for offline study:

| ID | Title | Cat | Length | For whom | Priority |
|----|-------|-----|--------|----------|----------|
| Demo Guide | MVP Demo: Interactive Demo Prep (HTML page) | — | 10-15 min | ALL | CRITICAL (complete tonight) |
| B5 | Scaffolding with AI — Claude Code / Codex | B | 12-15 min | FDE+SE+FE | High (if missed Day 16) |
| B4 | AI Sprint ≠ Classic Sprint | B | 10 min | ALL (PM) | High (if missed Day 16) |
| B22 | Failure Modes: When to Kill an AI Project | B | 8-10 min | ALL | Medium |
| B18 | Human in the Loop — 3 Patterns | B | 8-10 min | ALL | Medium (revisit) |
| A9 | What to Demand from the Client | A | 15-18 min | ALL | Medium (revisit for data quality angle) |

> **Note:** The Demo Guide page replaces the B15 video. It is interactive (simulated bad/good demo, fillable script, practice timer) and more effective than a passive video. Students who complete it tonight will demo significantly better tomorrow.

**Recommended by role:** All roles: Demo Guide (10-15 min). FDE/AI-SE/AI-FE: + B5 if missed (~25 min). AI-DS: + B22 (~20 min). AI-DA: + B4 if missed (~20 min). AI-PM: + B4 + A9 (~35 min). AI-SEC: + B18 (~20 min).

---

## MENTOR ACTIVITY — Day 17 (~2 hours total)

**Before:** Review 6 data problems, check who has working components from Day 16, join role channel.

**During:** Monitor chat (parsing/validation questions). Office hours ~10:00 (15 min). Key question: "What happens to your component when the data is wrong?" Point students to implementation guides on the page if they're stuck on HOW.

**After:** Review 5-8 deliverables (role-specific angle?). Flag students with NO working component to Lecturer (Foundation track for tomorrow). Afternoon office hours ~14:00 (demo prep help — point to Demo Guide page). Send 1 status message: readiness for MVP demo.

---

## INSTRUCTOR PREP CHECKLIST

### Before Day 17:

- [ ] 6 data quality demo slides prepared (HTML table, outdated, duplicates, mixed language, screenshot, PII/GDPR)
- [ ] "Two Demo Paths" slide prepared (Path A = Personal Training Agent, Path B = EuroHealth Component)
- [ ] Before/after query comparison ready for wrap-up
- [ ] AI Tutor prompts tested for all 7 roles with dirty data (EuroHealth shared exercise)
- [ ] AI Tutor prompt for Path A (Training Agent) tested
- [ ] Demo Guide page (`demo-guide.html`) tested and accessible
- [ ] Day 18 demo format prepared (2 min per student, signup or rotation order — both paths accepted)
- [ ] Teams channel updated with Day 17 materials (both prompts posted)

### Screen shares needed:
1. Six data quality problem slides (code blocks, readable font size)
2. AI Tutor starting prompt (copy-pasteable in Teams chat)
3. Before/after query comparison for wrap-up
4. Tomorrow's demo format

### Timing notes:
- 6 data problems = ~2 minutes each. Don't explain solutions; students discover them in individual work.
- Opening MUST end by 9:15. The demo is engaging but don't let Q&A extend it.
- Wrap-up before/after is the emotional peak — rehearse so the contrast is stark.
- Students with nothing to demo: mentors must flag by 14:00. Tonight is their last chance.

---

## PATH A / PATH B TRACK NOTES

> By Day 17, students choose their demo path. Path A (Personal AI Training Agent) is designed to be accessible for everyone. Path B (EuroHealth Component) is for students with a solid working component from Day 16.

**Path B (EuroHealth — Advanced):** Working component handles 2+ dirty data scenarios, already using the Demo Guide to write script, asking specific edge-case questions.

**Path A (Personal Training Agent — Recommended for most):** Students who have no working component from Day 16, or who want a more personal and creative demo, or who can't connect their role to EuroHealth data quality ("I'm AI-FE, this isn't my problem"). Path A gives them a fresh start on something they care about.

**Path A demo format:**
- 30s: "My topic is X because Y" (personal motivation)
- 60s: "Here are my sources, here are the dirty data problems I found, here is my cleaning plan" (pipeline design)
- 30s: "Next I would build Z" (honest roadmap)

**Path A AI Tutor prompt (from Section 7 on the page):**

```
I want to design an AI Training Agent that creates personalized
learning plans. My topic: [MY TOPIC]

Help me design a data pipeline:
1. COLLECT: What sources should I gather? (vendor docs, internal KB,
   GitHub, community forums, video transcripts)
2. CLEAN: Which of the 6 dirty data problems apply to my sources?
   - Freshness (outdated tutorials, deprecated APIs)
   - Duplicates (same concept explained 10 ways)
   - Mixed languages (EN docs with DE/CZ community content)
   - Broken HTML/formatting (copy-pasted content)
   - Images without text (diagrams, screenshots)
   - PII (author names, internal contacts)
3. STRUCTURE: How to organize into learning modules with prerequisites
4. PERSONALIZE: Adapt to my level and time budget

My role: [ROLE]
My current level: [beginner/intermediate/advanced]
Available time: [X hours per week for Y weeks]
```

**Path B fallback — if component breaks, switch to Path A.** Better to demo a strong training agent pipeline design than a broken Jupyter notebook. Mentors should suggest the switch before it's too late.

---

*Document Version: 4.0*
*Updated: March 3, 2026*
*For: AI Academy 2026 — Day 17 Instructor Materials*
*Changes v4.0: Two-track demo structure (Path A = Personal AI Training Agent for everyone, Path B = EuroHealth Component for advanced). Individual Work split into Phase 1 (30 min shared EuroHealth) + Phase 2 (30 min chosen path). Section 7 reframed from bonus to Path A primary task. Foundation/Advanced tracks replaced with Path A/Path B. Mentor guidance updated for both paths.*
*Changes v3.0: Added "Build Your Own: AI Training Agent" section (Section 7) — personal value of data cleaning skills, 4-step pipeline, data collection sources, concrete K8s Security example, connection to Day 20 Three-Tier Certification Model*
*Changes v2.0: 6 problems (added PII/GDPR), SOW→RFS, Phase 0.5→Pre-Assessment, B15→Demo Guide page, Peer Activity→Quality Audit Simulation, added implementation guides reference, added "Who Does What in KAF Team" talking points, removed Hackathon Teams*
