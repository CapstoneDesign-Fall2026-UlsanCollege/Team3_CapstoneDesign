# Week 13 Peer Test Notes

## Purpose

Capture a genuinely independent walkthrough of SmartServe. A peer result must be entered by the person who performed the test.

## Current status

**Pending / not evidenced for Week 13.** Week 12 notes record that an independent owner-signup retest was not completed. No Week 13 peer result is asserted in this file.

## Tester record

| Field | Entry |
|---|---|
| Tester GitHub login | Pending |
| Relationship to the implementation | Pending |
| Date and time (KST) | Pending |
| Tested branch and commit SHA | Pending |
| Deployment / local runtime | Pending |
| Browser and OS | Pending |
| Test workspace / business type | Safe test workspace only |
| Result | Not tested |
| Evidence links | Pending |

## Suggested independent test scope

| Check | Expected result | Actual result | Status |
|---|---|---|---|
| Clean setup | Follow setup guide without undocumented intervention | Pending | Not tested |
| Create and save order | Open order is visible after refresh | Pending | Not tested |
| Successful simulated payment | Receipt is shown; order becomes paid | Pending | Not tested |
| Duplicate payment | HTTP 409; no second payment or stock deduction | Pending | Not tested |
| Insufficient inventory | Payment rejected; stock and payment ledger unchanged | Pending | Not tested |
| Retail checkout | Receipt matches item/quantity/price; stock decrements once | Pending | Not tested |
| Appointment / repair checkout | Receipt is created and linked ticket reaches completed | Pending | Not tested |
| Sales dashboard | Date, paid-order rows, and total reconcile | Pending | Not tested |
| Signup email flow (Issue #27) | Test email is delivered and activation completes | Pending | Not tested |

## Evidence procedure

1. Record the exact SHA and confirm the running service was built from it.
2. Record runtime type, browser, OS, and KST timestamp.
3. Use designated test data and a test inbox; do not use real customer data.
4. For transactions, capture receipt, order identifier, payment status, and relevant before/after stock.
5. For failures, capture status code and redacted error output.
6. Record PASS, FAIL, BLOCKED, or NOT TESTED. Explain blockers precisely.
7. The tester posts their result under their own GitHub account and links it here.

## Week 12 carry-forward

The [Week 12 peer notes](../week-12/peer-test-notes.md) record the signup email flow as pending, with the original observed POST returning HTTP 503. Do not convert that historical failure into a Week 13 pass without a controlled retest.
