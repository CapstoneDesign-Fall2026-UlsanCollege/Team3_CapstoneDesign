# Week 13 Evidence Index

## Evidence rules

- Link evidence to the exact commit, environment, date/time (KST), and tester.
- Distinguish Week 13 evidence from historical Week 12 material.
- Keep logs and screenshots redacted; never store passwords, tokens, OAuth secrets, or customer personal data.
- A link to a test script is not proof that the script was run.
- A planned test is not a passing test.

## Week 13 evidence

| ID | Evidence | Date / SHA | Status |
|---|---|---|---|
| W13-DOC-01 | Week 13 documentation set | Dec 2, 2026; docs commit to be recorded after publication | Created |
| W13-TEST-01 | Fresh backend test output | Pending | Not run / not recorded |
| W13-TEST-02 | Fresh frontend test output | Pending | Not run / not recorded |
| W13-BUILD-01 | Fresh frontend production build output | Pending | Not run / not recorded |
| W13-PEER-01 | Independent peer walkthrough | Pending | Not tested |
| W13-27-01 | Controlled signup email retest | Pending | Not tested |

## Historical Week 12 evidence

| ID | Evidence | What it supports | Limitation |
|---|---|---|---|
| W12-01 | [Week 12 weekly report](../week-12/weekly-report.md) | Historical local transaction/regression results and handoff | Not a Week 13 run |
| W12-02 | [Week 12 evidence index](../week-12/evidence-index.md) | Index of captured logs/screenshots and historical test records | Preserve original revision context |
| W12-03 | [Week 12 peer notes](../week-12/peer-test-notes.md) | Signup peer-test procedure and pending status | No independent pass recorded |
| W12-04 | [Week 12 individual receipt](../week-12/receipts/LamaMuskan%28Sammygit15%29.md) | Signup reproduction, environment inspection, tests, and build work claimed by the receipt | Exact request traceback and fix retest absent |

## Evidence file naming

Suggested names:
- `w13-backend-tests.txt`
- `w13-frontend-vitest.txt`
- `w13-frontend-build.txt`
- `w13-compose-config-redacted.txt`
- `w13-signup-retest-redacted.txt`
- `w13-peer-cafe-check.png`
- `w13-peer-retail-check.png`
- `w13-peer-service-check.png`

Store files under `docs/week-13/evidence/` in suitable subfolders after they exist. Do not create placeholder evidence files that could be mistaken for actual output.
