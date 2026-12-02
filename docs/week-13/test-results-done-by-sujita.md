# Week 13 supporting QA results

**Operator:** Codex-assisted QA for the handoff package.
**Date:** December 2, 2026 (KST).
**Source:** Detached local checkout of `0966ddce7fba1117ce8660f3aa39890e440f5908`, the revision Render listed as live at the time.
**Environments:** Signed-out Chrome on Render for the public reader route. Isolated local test fixtures, SQLite, synthetic data, and simulated payments for regression testing.

| Check | Observed result | Evidence |
| --- | --- | --- |
| Render public sign-in and health | Sign-in rendered and returned HTTP 200. Health returned HTTP 200 with `{"status":"ok"}`. | [Browser log](evidence/render-browser.txt), [sign-in screenshot](evidence/01-render-sign-in.png) |
| Render protected menu | HTTP 401 with “Sign in and complete two-factor verification.” The signed-out check stopped here. | [Access screenshot](evidence/02-render-menu-access-boundary.png), [peer notes](peer-test-notes.md) |
| Backend regression suite | **46/46 passed**, including the two-latte inventory and retry tests, receipt history, and order workflows. | [Unittest output](evidence/local-backend.txt) |
| Frontend tests and production build | **4/4 passed** and the TypeScript/Vite build succeeded. Vite emitted a config compatibility warning. | [Install, test, and build output](evidence/local-frontend.txt) |
| Local business browser and API suite | **39/39 passed**, including three-step setup, table release after payment, retail stock falling from 40 to 39, overlapping appointment rejection, appointment and repair completion after payment, and mobile layout checks. | [Runner output](evidence/local-business-browser.txt), [expected and actual values](evidence/local-business-results.json) |
| Signed-in Render checks | Unrun. An approved authenticated demo session was unavailable. Live receipt and sales views and real verification email delivery remain unverified in this package. | [Peer notes](peer-test-notes.md) |

## Local workflow screenshots

These screenshots use synthetic fixtures. See the browser/API results for the actual assertions.

- [Café tables view](evidence/local-05-table-bills.png)
- [Retail simulated receipt](evidence/local-06-retail-checkout.png)
- [Repair job before checkout](evidence/local-08-repair-jobs.png). The completed state was verified in the runner output.

## Documentation follow-up

The frozen feature list describes platform-admin creation of a workspace. On the tested source revision, the local browser suite found no platform creation button and the creation endpoint returned HTTP 405. The signed-out Render page displayed a **Create your own business** link. Keep the Week 13 reader route on an existing approved demo account. The team should reconcile who provisions the workspace before relying on the setup step in the final demo. See [local browser results](evidence/local-business-results.json) and the [live sign-in screenshot](evidence/01-render-sign-in.png).
