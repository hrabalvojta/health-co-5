# EU AI Act Classification — EuroHealth AI Helpdesk

**Date**: Week 4, Day 14 (Sprint 1)
**Classification**: HIGH-RISK
**Decision**: Team consensus

---

## Risk Determination

### Why HIGH-RISK?

EuroHealth's AI helpdesk operates in the **insurance sector** (Annex III, point 5(b)) and processes employee queries that may involve:
- Personal health insurance data (GDPR special category)
- Employment-related information
- Cross-border data processing (8 EU countries)

The system makes recommendations that could influence employee decisions about insurance coverage, benefits, and IT access — meeting the threshold for high-risk classification under Article 6(2).

### Applicable Articles

| Article | Requirement | Responsible Role | Evidence Location |
|---------|-------------|------------------|-------------------|
| Art. 9 | Risk Management System | AI-PM + FDE | `docs/project-plan/risk-register.md` |
| Art. 10 | Data Governance | AI-DS | `eval/golden_dataset.json` |
| Art. 11 | Technical Documentation | AI-PM | `docs/` (all) |
| Art. 12 | Record-Keeping | AI-SE + AI-DA | `governance/evidence/audit-log-schema.json` |
| Art. 13 | Transparency | AI-FE | Chat UI: AI disclosure label |
| Art. 14 | Human Oversight | AI-FE + FDE | Escalation button + confidence threshold |
| Art. 15 | Accuracy, Robustness, Security | AI-DS + AI-SEC | Eval framework + security tests |

---

## Gap Analysis

| Gap | Severity | Mitigation Plan |
|-----|----------|-----------------|
| No bias testing for CZ language | HIGH | AI-DS to add CZ test cases in Day 17 |
| Audit log retention not defined | MEDIUM | AI-SE to configure 3-year retention (Art. 12) |
| Human override protocol not tested | MEDIUM | AI-FE to add escalation button in Day 16 |
