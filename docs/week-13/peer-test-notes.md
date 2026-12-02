# Week 13 Peer Test Notes

## December 2 baseline

**Result:** Blocked at protected access. Codex-assisted signed-out HTTP check for @daydevil80, approximately 16:27 KST. An independent reader has yet to report a run.

**Starting point:** [Render sign-in](https://smartserve-pos-ycbj.onrender.com/login). **Build:** [deploy record for `0966ddce7fba1117ce8660f3aa39890e440f5908`](https://dashboard.render.com/web/srv-dbc8jbifngtc739d85q0/deploys/dep-dc3t3qs9v7es73d6t2j0). **Access:** Public GET requests, with no approved demo session or verification code available for this check.

| Step | Observed result |
| --- | --- |
| GET `/health` | First request timed out at 45 seconds. A later GET returned HTTP 200 with `{"status":"ok"}`. |
| GET `/login` | HTTP 200. |
| GET `/menu` | HTTP 401 with `{"detail":"Sign in and complete two-factor verification"}`. Stopped here. |

No signed-in views, workspace isolation, or checkout were exercised. The requests changed no project data. The README previously foregrounded Week 5 setup and described owner access as unenforced. The revised route puts approved access and the stopping point first. Non-author retest of that wording remains pending.

## Non-author trial

Preferred reader: a student from another team if access permits, otherwise @Shuzita or another teammate who did not write the guide. Follow the [written route](setup-guide.md) without coaching. Record the result in [Issue #22](https://github.com/CapstoneDesign-Fall2026-UlsanCollege/Team3_CapstoneDesign/issues/22) and link it from the shared report.

Record your GitHub login, time in KST, deployment SHA and instructions revision, starting point, access available, steps attempted, expected and actual results, first confusing or blocked step, and Pass/Fail/Blocked. Include a sanitized screenshot or response if useful. Follow the read-only boundary.
