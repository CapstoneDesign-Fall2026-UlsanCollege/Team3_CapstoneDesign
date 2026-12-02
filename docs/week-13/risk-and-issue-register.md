# Risk and Issue Register — Week 13

| ID | Risk / issue | Impact | Likelihood / status | Mitigation / next action | Evidence |
|---|---|---|---|---|---|
| R-01 | Owner signup email delivery remains unverified after HTTP 503 | High: owner onboarding may be blocked | Open; fix/retest not recorded | Supply required configuration privately, verify runtime provenance, reproduce, fix, and retest | [Issue #27](https://github.com/CapstoneDesign-Fall2026-UlsanCollege/Team3_CapstoneDesign/issues/27) |
| R-02 | Independent peer verification is incomplete | High for QA sign-off | Pending | Assign a non-author tester and capture tester-authored evidence | [Week 12 peer notes](../week-12/peer-test-notes.md) |
| R-03 | Historical test results may be mistaken for current results | Medium | Ongoing documentation risk | Record SHA/date/command for every new run; label historical results clearly | [Testing report](testing-and-regression-report.md) |
| R-04 | Secrets may be exposed through Compose/config/log evidence | High | Preventive control required | Redact values; never commit credentials, OAuth tokens, activation links, or private env files | [Deployment notes](deployment-notes.md) |
| R-05 | Simulated payments may be mistaken for real payment integration | High | Product limitation | State clearly in demos and reports that payments are simulated | [Architecture sketch](architecture-sketch.md) |
| R-06 | Shared/demo data may be changed by test purchases | Medium | Environment-dependent | Use isolated test data/workspaces and record before/after state | [Setup guide](setup-guide.md) |
| R-07 | Runtime revision may differ from reviewed source revision | High | Must be verified per test | Capture image/build provenance and deployed SHA | [Deployment notes](deployment-notes.md) |

## Escalation

Any risk that blocks onboarding, payment correctness, data integrity, or a demo should be linked to a GitHub issue with an owner and a reproducible acceptance test. Do not mark a risk resolved solely because documentation was updated.
