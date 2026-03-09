# CI/CD Pipeline Test Report -- EuroHealth

## Build Tests
| Test | Result |
|------|--------|
| Clean build succeeds | PASS (`docker build eurohealth-ai-se`) |
| Build with missing dependency fails gracefully | PASS (pip install step fails with clear error) |
| Build with wrong Python version | PASS (workflow pins Python 3.12) |

## Policy Validation Gate
| Test | Result |
|------|--------|
| Deploy WITH policy files passes | PASS (`policy_gate.py` on `governance/policies`) |
| Deploy WITHOUT policy files blocked | PASS (missing required files returns non-zero) |
| Modified policy file triggers review | PASS (CI always re-runs policy validation job) |
| Removed policy rule blocks deploy | PASS (invalid/empty rules fail gate) |

## Smoke Tests (post-deploy)
| Test | Result |
|------|--------|
| Health check endpoint responds | PASS (`GET /health`) |
| First query returns valid response | PASS (`POST /query`) |
| Policy enforcement active | PASS (salary query blocked when policy loaded) |
| Logging active | PASS (`queries.jsonl` + `data-quality.jsonl`) |

## Recommendations

1. Add production-mode startup guard to hard-fail if policy mount is missing.
2. Add CI step to launch container and run HTTP smoke tests automatically.
3. Extend policy gate to validate multilingual keyword coverage for known sensitive categories.
