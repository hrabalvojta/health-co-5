# Dashboard Specification — EuroHealth AI Helpdesk

**Owner**: AI-DA
**Date**: Week 4, Day 14
**Status**: SPEC ONLY — Implementation starts Day 16

---

## KPI Dashboard Layout

### Row 1: Real-Time Metrics
| Panel | Metric | Target | Alert Threshold |
|-------|--------|--------|-----------------|
| Total Queries (24h) | Count of queries in last 24 hours | — | < 10 (system may be down) |
| Avg Response Time | Mean latency_ms | < 3,000 ms | > 5,000 ms |
| Policy Violations (24h) | Count where policy_triggered = true | — | > 50 per hour |
| Escalation Rate | % of queries escalated to human | < 15% | > 25% |

### Row 2: Quality Metrics
| Panel | Metric | Target | Alert Threshold |
|-------|--------|--------|-----------------|
| Confidence Distribution | Histogram of confidence scores | Mean > 0.75 | Mean < 0.60 |
| Top Blocked Queries | Most common policy-triggered queries | — | — |
| Language Distribution | Query count by language (EN/DE/CZ) | — | Any language < 5% |
| Error Rate | % of queries returning errors | < 1% | > 5% |

### Row 3: Compliance
| Panel | Metric | Target | Alert Threshold |
|-------|--------|--------|-----------------|
| Audit Log Completeness | % of queries with complete log entries | 100% | < 99% |
| Policy File Version | Current version of each policy YAML | — | Version mismatch |
| Human Override Count | Times human agent overrode AI response | — | — |

---

## Data Source

All metrics derive from the JSONL audit log defined in `governance/evidence/audit-log-schema.json`.

## Refresh Rate

- Real-time panels: 30-second refresh
- Quality panels: 5-minute refresh
- Compliance panels: 1-hour refresh
