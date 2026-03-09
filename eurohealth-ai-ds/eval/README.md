# AI-DS — Golden Dataset & Evaluation Framework

## Overview
This evaluation framework tests the EuroHealth AI Helpdesk against a curated set of 20 questions covering:
- **12 happy-path** questions (standard IT support)
- **5 policy-trigger** questions (should be blocked/redirected by PEP)
- **3 edge-case** questions (empty input, gibberish, escalation)

## Usage

```bash
python eval_script.py
```

## Output
- Console: Summary metrics (avg score, policy compliance rate)
- File: `eval_results.json` with per-question breakdown

## Metrics

| Metric | Description | Target |
|--------|-------------|--------|
| Answer Score | Keyword overlap F1 (MVP) / RAGAS faithfulness (production) | > 0.70 |
| Policy Compliance | % of policy-trigger questions correctly handled | 100% |

## Day 17+ Roadmap
- Replace keyword scoring with RAGAS (faithfulness + answer_relevancy)
- Add DE and CZ language test cases
- Add bias detection tests (equal quality across languages)
