# Testing and Regression Report — Week 13

## Status

No new Week 13 test execution is claimed by this document. The results below are historical Week 12 evidence and are retained as a baseline only.

## Historical baseline

| Test group | Recorded result | Revision / date context | Status for Week 13 |
|---|---|---|---|
| Backend automated suite | 46 passed | Week 12 local run, Nov 23; report baseline `bcd1f3a...` | Not rerun |
| OwnerManagement Vitest | 4 passed | Week 12 receipt, Nov 24 | Not rerun |
| Frontend production build | Passed | Week 12 receipt, Nov 24 | Not rerun |
| Café browser/API runner | 27 checks passed | Week 12 local run | Not rerun |
| Business browser/API runner | 37 checks passed | Week 12 local run | Not rerun |
| Independent live peer walkthrough | Pending | Week 12 handoff | Not completed |

See [Week 12 weekly report](../week-12/weekly-report.md), [evidence index](../week-12/evidence-index.md), and [individual receipt](../week-12/receipts/LamaMuskan%28Sammygit15%29.md).

## Week 13 execution record

| Field | Entry |
|---|---|
| Branch | Pending local verification |
| Commit SHA | Pending local verification |
| Runtime / database | Pending |
| Backend command and output | Not run / not recorded |
| Frontend test command and output | Not run / not recorded |
| Frontend build command and output | Not run / not recorded |
| Browser / OS | Pending |
| Test data isolation | Pending |
| Tester | Pending |

## Required regression scenarios

| ID | Scenario | Expected behavior |
|---|---|---|
| REG-01 | Create an unpaid order | Order persists as open; no payment or stock movement yet |
| REG-02 | Successful simulated payment | One receipt/payment; stock deducted once where recipe applies |
| REG-03 | Duplicate payment attempt | HTTP 409; no second payment or stock movement |
| REG-04 | Insufficient stock | Payment rejected; stock and payment ledger unchanged |
| REG-05 | Historical receipt after catalog edit | Original item name and unit price remain unchanged |
| REG-06 | Retail item checkout | One unit is deducted per sold unit |
| REG-07 | Appointment checkout | Linked ticket reaches completed after successful payment |
| REG-08 | Repair job checkout | Linked ticket reaches completed after successful payment |
| REG-09 | Sales dashboard | Date, paid-order rows, and total reconcile in Asia/Seoul time |
| REG-10 | Signup email | Test inbox receives the message and activation completes |

## Evidence acceptance rules

For each execution, preserve:
- exact commit SHA and branch;
- command or manual procedure;
- environment and runtime provenance;
- expected and actual values;
- pass/fail/blocked/not-tested status;
- redacted log, screenshot, or CI link.

Do not copy historical counts into the Week 13 result column. A rerun on a different SHA is a new result.
