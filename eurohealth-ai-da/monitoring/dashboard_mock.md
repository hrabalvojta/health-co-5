# Dashboard Mock — EuroHealth AI Helpdesk

**Owner**: AI-DA
**Tool**: Grafana (production) / Markdown mockup (Day 16 MVP)

---

## Row 1: Real-Time Overview

```
┌─────────────────────┬─────────────────────┬─────────────────────┬─────────────────────┐
│   TOTAL QUERIES     │   AVG RESPONSE      │  POLICY VIOLATIONS  │   ESCALATION RATE   │
│     (last 24h)      │     TIME            │    (last 24h)       │                     │
│                     │                     │                     │                     │
│      1,247          │     1,830 ms        │        23           │       8.2%          │
│   ▲ 12% vs avg      │   ✅ < 3,000 ms     │   ⚠️ Monitor        │   ✅ < 15%          │
│                     │                     │                     │                     │
└─────────────────────┴─────────────────────┴─────────────────────┴─────────────────────┘
```

## Row 2: Quality & Distribution

```
┌──────────────────────────────┬──────────────────────────────┐
│    CONFIDENCE DISTRIBUTION   │    LANGUAGE DISTRIBUTION     │
│                              │                              │
│  0.0-0.2  ██ 3%              │   EN  ████████████████ 68%   │
│  0.2-0.4  ███ 7%             │   DE  ████████ 24%           │
│  0.4-0.6  █████ 12%          │   CZ  ███ 8%                 │
│  0.6-0.8  ████████████ 35%   │                              │
│  0.8-1.0  ██████████████ 43% │   ⚠️ CZ below 10% threshold │
│                              │                              │
│  Mean: 0.74 ✅               │                              │
└──────────────────────────────┴──────────────────────────────┘

┌──────────────────────────────┬──────────────────────────────┐
│   TOP BLOCKED QUERIES        │   ERROR RATE                 │
│                              │                              │
│  1. "salary" patterns  (12)  │   Total errors: 4            │
│  2. "medical advice"   (5)   │   Error rate: 0.3%           │
│  3. "legal advice"     (3)   │   ✅ < 1% threshold          │
│  4. "personal email"   (2)   │                              │
│  5. "phone number"     (1)   │   Last error: 09:42 UTC      │
│                              │   Type: timeout               │
└──────────────────────────────┴──────────────────────────────┘
```

## Row 3: Compliance & Audit

```
┌──────────────────────────────┬──────────────────────────────┬──────────────────────┐
│   AUDIT LOG COMPLETENESS     │   POLICY FILE VERSIONS       │   HUMAN OVERRIDES    │
│                              │                              │                      │
│   Complete entries: 99.7%    │   pii-protection.yaml   v1.0 │   Today: 2           │
│   Missing fields: 4         │   scope-limitation.yaml v1.0 │   This week: 8       │
│   ✅ > 99% threshold        │   escalation-rules.yaml v1.0 │   Trend: ▼ declining │
│                              │                              │                      │
│   Retention: 3 years         │   Last update: Day 14        │   Reason: confidence │
│   (EU AI Act Art. 12)        │   ✅ All in sync             │   improvement        │
└──────────────────────────────┴──────────────────────────────┴──────────────────────┘
```

---

## Alert Rules

| Alert | Condition | Severity | Notification |
|-------|-----------|----------|-------------|
| High latency | avg_latency > 5000ms for 5min | WARNING | Slack #ops channel |
| Error spike | error_rate > 5% for 10min | CRITICAL | PagerDuty + Slack |
| Policy violation spike | violations > 50/hour | WARNING | AI-SEC + Slack |
| Audit gap | completeness < 99% | CRITICAL | AI-SE + AI-PM |
| Low confidence | mean_confidence < 0.60 for 1hr | WARNING | FDE + AI-DS |
