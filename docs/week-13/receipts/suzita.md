# Week 13 contribution receipt — Shuzita Majhi (@Shuzita)

**Team 3 · SmartServe POS · December 2, 2026 (KST)**

**Deliverable:** Read-only demo handoff, evidence package, and shared-report entry. Prepared for Shuzita’s review and submission.

| Work delivered | Evidence and outcome |
| --- | --- |
| Documented the reader route | The [walkthrough](../peer-test-notes.md) links the team’s setup and shows how to reach the first protected step, find the actual HTTP status in Chrome or Edge, and continue read-only with approved access. |
| Captured the exact Render stopping point | On deploy `0966ddce`, the public sign-in page rendered with HTTP 200. The menu returned HTTP 401 and explicitly requested sign-in and two-factor verification. [Browser log](../evidence/evidence_sujita_tester/render-browser.txt) · [Sign-in screenshot](../evidence/evidence_sujita_tester/01-render-sign-in.png) · [Access message](../evidence/evidence_sujita_tester/02-render-menu-access-boundary.png) |
| Collected regression evidence for the same source revision | The local regression runs passed 46 backend tests, 4 frontend tests, and 39 browser/API checks. The production frontend build passed. [Results, commands, and logs](../test-results-done-by-sujita.md) |
| Fixed a gap in the reader instructions | The browser displays the error text without showing the status code on the page. The walkthrough now tells readers exactly where to find it in the Network panel. [Updated steps](../peer-test-notes.md) |
| Prepared the shared-report entry | [Shared Week 13 report](../weekly-report.md) and [Issue #22](https://github.com/CapstoneDesign-Fall2026-UlsanCollege/Team3_CapstoneDesign/issues/22). |

The Render evidence covers the public page and the signed-out access boundary. The local checks used isolated synthetic data and simulated payments. The [Peer Test Notes](../peer-test-notes.md) identify the operator and the scope of the independent reader requirement.
