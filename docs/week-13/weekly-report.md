# Week 13 Weekly Report — SmartServe POS

**Team:** 3  
**Period:** November 26–December 2, 2026 (KST)  
**Documentation baseline:** `main`, reviewed December 2, 2026  
**Report status:** Documentation prepared; Week 13 implementation and fresh test results are not yet evidenced by this report.

## 1. Project overview

SmartServe POS is a multi-business point-of-sale application built with React, TypeScript, Vite, FastAPI, SQLAlchemy, PostgreSQL, and Docker Compose. It supports configurable business workflows including café/restaurant checkout, retail, appointments, walk-ins, and repair jobs. Payments are simulated and checkout amounts are in KRW.

## 2. Week 13 objectives

- Maintain clear, reproducible setup and deployment instructions.
- Carry forward unresolved QA items from Week 12.
- Keep test results tied to the exact commit and runtime that produced them.
- Record individual contributions and peer verification without claiming work that has not been evidenced.
- Prepare a concise handover for the next development stage.

## 3. Verified baseline carried forward

The Week 12 report records the following historical results. They are **not new Week 13 test runs**:

| Area | Historical result | Evidence |
|---|---|---|
| Backend automated suite | 46 tests passed on the Week 12 reviewed baseline | [Week 12 report](../week-12/weekly-report.md) |
| Frontend OwnerManagement tests | 4 tests passed | [Week 12 individual receipt](../week-12/receipts/LamaMuskan%28Sammygit15%29.md) |
| Frontend production build | Passed | [Week 12 evidence index](../week-12/evidence-index.md) |
| Café transaction runner | 27 checks reported passed | [Week 12 report](../week-12/weekly-report.md) |
| Business workflow runner | 37 checks reported passed | [Week 12 report](../week-12/weekly-report.md) |

The report identifies the Week 12 baseline as commit `bcd1f3a12c8891d3a669fdd9f4e96251f500d3de` for the listed local transaction checks. Do not attribute those outcomes to a later revision without rerunning them.

## 4. Open issues carried forward

1. **Issue #27 — owner registration email:** a local Docker Compose registration attempt displayed an email-unavailable message; OPTIONS returned 200 and POST returned 503. Inspection found required Gmail sender/OAuth settings absent from the inspected API container and absent from the resolved Compose service configuration. The exact request traceback, controlled fix, and post-fix retest were not captured in Week 12.
2. **Independent verification:** Week 12 peer notes contain no independent tester result for the signup flow.
3. **Runtime provenance:** the precise API image/build revision and whether the local tenancy edit was mounted were not established in the Week 12 receipt.
4. **Live deployment checks:** the Week 12 report records that an independent Render walkthrough remained pending.

## 5. Week 13 activity log

| Date (KST) | Activity | Result / evidence |
|---|---|---|
| Nov 26–Dec 2 | Week 13 documentation structure prepared from the current repository documentation and Week 12 handoff | This folder |
| Nov 26–Dec 2 | New feature implementation / fresh test run | Not evidenced in this report; update only after completion |

## 6. Quality and release decision

**Current decision: Not signed off by this document.** Historical local tests are useful baseline evidence, but this report does not claim fresh Week 13 tests, independent peer approval, successful signup email delivery, production payment processing, or production readiness.

Before a release/demo sign-off, record the tested SHA, environment, exact commands, actual output, screenshots or logs, and an independent tester's result where required.

## 7. Next-week handoff

Use [week13-handover.md](week13-handover.md), [risk-and-issue-register.md](risk-and-issue-register.md), and [final-demo-checklist.md](final-demo-checklist.md) to track remaining work.
