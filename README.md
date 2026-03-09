# EuroHealth AI Helpdesk

AI-powered IT helpdesk for EuroHealth Insurance AG — serving 300 employees across 8 EU countries.

## Project Status: Day 16 Complete (First Build Done)

| Phase | Status |
|-------|--------|
| Discovery (Days 11-12) | ✅ Complete |
| Architecture (Day 13) | ✅ Complete |
| Governance (Day 14) | ✅ Complete |
| Go/No-Go (Day 15) | ✅ Approved |
| **Build — Day 16** | ✅ **MVP artifacts committed** |
| Iterate (Day 17+) | ⏳ Next |

## Project Structure After Day 16

```
eurohealth-helpdesk/
├── docs/                        # Pillar 1: Delivery artifacts (Week 4)
│   ├── discovery/
│   └── architecture/
├── governance/                  # Pillar 2: Compliance & policy (Week 4)
│   ├── compliance/
│   ├── policies/                #   ← Code reads rules from HERE
│   ├── operating-model/
│   └── evidence/
├── eurohealth-fde/              # ★ NEW: FDE build artifact
│   ├── src/                     #   pipeline.py, policy.py, logger.py
│   ├── docs/                    #   3 sample KB files
│   └── config/
├── eurohealth-ai-se/            # ★ NEW: AI-SE build artifact
│   ├── Dockerfile
│   └── .github/workflows/
├── eurohealth-ai-ds/            # ★ NEW: AI-DS build artifact
│   └── eval/                    #   golden_dataset.json, eval_script.py
├── eurohealth-ai-da/            # ★ NEW: AI-DA build artifact
│   └── monitoring/              #   log_schema.json, dashboard, SQL
├── eurohealth-ai-pm/            # ★ NEW: AI-PM build artifact
│   └── project/                 #   sprint board, templates
├── eurohealth-ai-fe/            # ★ NEW: AI-FE build artifact
│   └── ui/                      #   index.html, style.css, app.js
├── eurohealth-ai-sec/           # ★ NEW: AI-SEC build artifact
│   └── security/                #   validator.py, pii_detector.py, tests
├── src/                         # Pillar 3 placeholder
├── tests/
├── monitoring/
└── data/confluence/
```

## Day 16 Deliverables by Role

| Role | Artifact | Run Command | Status |
|------|----------|-------------|--------|
| FDE | RAG pipeline skeleton | `python pipeline.py "What is the VPN policy?"` | ✅ |
| AI-SE | Dockerfile + CI | `docker build .` | ✅ |
| AI-DS | Golden dataset + eval | `python eval_script.py` | ✅ |
| AI-DA | Log schema + dashboard | JSON schema valid | ✅ |
| AI-PM | Sprint board + templates | Markdown review | ✅ |
| AI-FE | Chat UI | Open `index.html` in browser | ✅ |
| AI-SEC | Validator + PII detector | `python -m pytest tests/` | ✅ |
