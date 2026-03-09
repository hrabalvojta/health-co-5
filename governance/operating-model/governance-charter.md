# Governance Charter — EuroHealth AI Helpdesk

**Date**: Week 4, Day 14
**Owner**: AI-PM + FDE
**Status**: APPROVED (Go/No-Go Day 15)

---

## 1. Decision Rights Matrix

| Decision | Owner | Approver | Consulted |
|----------|-------|----------|-----------|
| Add new policy rule | AI-SEC | FDE | AI-PM |
| Change LLM model | FDE | AI-PM | AI-DS, AI-SEC |
| Modify escalation threshold | FDE + AI-SEC | AI-PM | AI-DA |
| Deploy to production | AI-SE | AI-PM | All roles |
| Expand knowledge base | AI-PM | CIO (Hans) | FDE, AI-DS |
| Change PII detection rules | AI-SEC | Legal | AI-PM |

---

## 2. Policy Change Process

1. **Propose**: Author creates PR with updated YAML in `governance/policies/`
2. **Review**: AI-SEC reviews policy logic, FDE reviews technical impact
3. **Test**: AI-DS runs eval suite against new policy
4. **Approve**: AI-PM signs off, AI-SE merges
5. **Deploy**: CI pipeline validates YAML syntax and deploys
6. **Audit**: Change logged with author, timestamp, and reason

---

## 3. Incident Response Protocol

| Severity | Example | Response Time | Escalation |
|----------|---------|---------------|------------|
| P1 — Critical | PII leak detected | 15 minutes | CIO + Legal |
| P2 — High | Policy bypass found | 1 hour | AI-SEC + FDE |
| P3 — Medium | Incorrect answer pattern | 4 hours | AI-DS + FDE |
| P4 — Low | Slow response time | 24 hours | AI-DA + AI-SE |

---

## 4. Compliance Checkpoints

- **Weekly**: AI-DA reviews monitoring dashboard KPIs
- **Bi-weekly**: AI-DS runs full eval suite, shares results
- **Monthly**: AI-SEC audits policy enforcement logs
- **Quarterly**: AI-PM prepares stakeholder compliance report for Hans Muller (CIO)
