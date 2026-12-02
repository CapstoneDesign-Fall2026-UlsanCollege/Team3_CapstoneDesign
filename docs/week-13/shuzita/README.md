# Week 13 reader handoff — Shuzita Majhi (@Shuzita)

**Team 3 · SmartServe POS · December 2, 2026 (KST)**

This handoff gives a new reader a short route from the public sign-in page to the first protected step. It also explains how a reader with approved access can continue without changing demo data. Shuzita’s independent trial is pending.

## Where to start

Open the [Week 13 setup guide](https://github.com/CapstoneDesign-Fall2026-UlsanCollege/Team3_CapstoneDesign/blob/codex/week-13-handoff/docs/week-13/setup-guide.md) and follow it in a private browser window.

| Step | Where to go | Expected result |
| --- | --- | --- |
| 1. Open SmartServe | [Render sign-in](https://smartserve-pos-ycbj.onrender.com/login) | The sign-in page loads. If the first request times out, record it and retry once. |
| 2. Find the access boundary | [Protected menu](https://smartserve-pos-ycbj.onrender.com/menu) while signed out | HTTP 401 with “Sign in and complete two-factor verification.” Stop here if approved demo access is unavailable. |
| 3. Continue with approved access | Use an individual invitation to the designated demo workspace and complete any required email verification. | The assigned workspace opens. View an existing demo receipt or the daily sales page. Stop if the invitation, verification, or sample data is unavailable. |

Keep the trial read-only. Leave orders, payments, profiles, and stock untouched. Keep credentials, verification codes, and customer data out of screenshots and notes.

## Evidence available to the reader

The team’s December 2 Codex-assisted preflight reached the sign-in page (HTTP 200) and stopped at the signed-out menu (HTTP 401). Render listed build `0966ddce7fba1117ce8660f3aa39890e440f5908` as live at the time. The protected workflow remains unverified by that preflight. [Peer Test Notes](https://github.com/CapstoneDesign-Fall2026-UlsanCollege/Team3_CapstoneDesign/blob/codex/week-13-handoff/docs/week-13/peer-test-notes.md) · [Render deploy record](https://dashboard.render.com/web/srv-dbc8jbifngtc739d85q0/deploys/dep-dc3t3qs9v7es73d6t2j0)

For an independent attempt, record the active deploy SHA, KST time, available access, steps reached, and the exact response or blocker. Post the observation under the tester’s own login in [Issue #22](https://github.com/CapstoneDesign-Fall2026-UlsanCollege/Team3_CapstoneDesign/issues/22).

## Shared report entry

Week 13 reader handoff prepared for @Shuzita. It documents the public starting point, the expected sign-in boundary, and a read-only continuation for approved demo accounts. Independent trial pending. [Reader handoff](shuzita/README.md)

Drafted with Codex assistance for Shuzita’s review.
