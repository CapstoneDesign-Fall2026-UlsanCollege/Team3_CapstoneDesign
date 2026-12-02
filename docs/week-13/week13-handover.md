# Week 13 Handover — SmartServe POS

## Handover summary

This folder organizes Week 13 project, QA, and demo documentation. The documentation records known architecture and historical evidence but does not claim new application code changes or fresh test execution.

## Highest-priority carry-forward items

### 1. Resolve and retest owner signup email (Issue #27)

- Recheck required Gmail sender/OAuth settings in the current code.
- Supply values only through a private configuration mechanism.
- Record the exact API image/build and commit SHA.
- Reproduce signup and capture a redacted exception if it fails.
- Verify the email arrives and activation works.
- Obtain an independent peer retest before marking complete.

### 2. Complete independent transaction walkthrough

- Select a non-author tester.
- Verify café checkout, retail checkout, and a service/repair checkout.
- Capture receipt totals, order IDs, inventory before/after, and final ticket status.
- Record browser/OS, environment, timestamp, and tested SHA.

### 3. Refresh automated test evidence

- Run backend tests.
- Run frontend tests.
- Run frontend production build.
- Run browser/API business scenarios on isolated data.
- Link exact output and identify warnings separately from failures.

### 4. Confirm release/demo readiness

- Confirm deployed revision and health.
- Review security configuration and secret handling.
- Verify sales reconciliation and business isolation.
- Complete [final demo checklist](final-demo-checklist.md).

## Files to maintain

| File | Update when |
|---|---|
| [Weekly report](weekly-report.md) | Weekly activities, decisions, and outcomes change |
| [Testing report](testing-and-regression-report.md) | New automated/manual test runs occur |
| [Evidence index](evidence-index.md) | New logs, screenshots, or CI results are captured |
| [Bug register](bug-tracking-and-resolution.md) | Issues are reproduced, fixed, or retested |
| [Peer notes](peer-test-notes.md) | A teammate completes an independent test |
| [Individual receipt](individual-contribution-receipt.md) | Personal work has direct evidence |
| [Risk register](risk-and-issue-register.md) | Risks change or owners/actions are assigned |

## Handover acceptance

- [ ] Next owner has reviewed open issues and evidence.
- [ ] No credentials or private data are included in the handover.
- [ ] Every claimed pass has a direct artifact or link.
- [ ] Pending work has an owner and next action.
