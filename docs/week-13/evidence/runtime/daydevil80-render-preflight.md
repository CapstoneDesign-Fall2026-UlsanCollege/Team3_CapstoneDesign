# Render handoff preflight — daydevil80

**Date:** December 2, 2026, approximately 16:27 KST.
**Operator:** Codex-assisted PowerShell and curl requests for Sherap Hyolmo (@daydevil80).
**Environment:** Render service `smartserve-pos-ycbj.onrender.com`, signed out, using public GET requests.
**Active build:** `0966ddce7fba1117ce8660f3aa39890e440f5908`. Render listed deploy `dep-dc3t3qs9v7es73d6t2j0` as live. [Render deploy record](https://dashboard.render.com/web/srv-dbc8jbifngtc739d85q0/deploys/dep-dc3t3qs9v7es73d6t2j0)

| Request | Observed response |
| --- | --- |
| GET `/health` | Initial request timed out at 45 seconds. A later curl request returned HTTP 200 and `{"status":"ok"}`. |
| GET `/login` | HTTP 200. |
| GET `/menu` | HTTP 401 and `{"detail":"Sign in and complete two-factor verification"}`. |

The preflight stopped at the protected step without an authenticated demo session. Signed-in views and checkout remained untested. The requests changed no project data. See the [setup guide](../../setup-guide.md) and [Peer Test Notes](../../peer-test-notes.md) for the read-only non-author route.
