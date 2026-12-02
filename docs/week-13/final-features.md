# Frozen final-demo features

Scope follows the [final roadmap](../week-10/final-roadmap.md#p1--final-demo-mvp). Render served [`0966ddce`](https://dashboard.render.com/web/srv-dbc8jbifngtc739d85q0/deploys/dep-dc3t3qs9v7es73d6t2j0) on December 2 KST. Protected feature status refers to this deployment. Supporting local or historical evidence is linked separately.

| Promised path | Status and expected demo result |
| --- | --- |
| Public sign-in | **Ready to view.** Signed-out `/login` returned HTTP 200. [Peer Test Notes](peer-test-notes.md) |
| Workspace setup and owner access | **Limited by access.** Admin configures the workspace and invites the owner, who verifies email and opens the assigned workspace. Protected access remains unverified on this revision. [Local Week 13 evidence](https://github.com/CapstoneDesign-Fall2026-UlsanCollege/Team3_CapstoneDesign/pull/33) |
| Café | **Not yet verified on this deploy.** Two lattes total ₩9,000. Failed simulated payment leaves stock unchanged. A successful retry deducts 500 ml of milk and 36 g of beans once. [Week 12 QA](../week-12/weekly-report.md) |
| Retail | **Not yet verified on this deploy.** A paid sale shows the correct receipt price and reduces stock by the number sold. [Local Week 13 evidence](https://github.com/CapstoneDesign-Fall2026-UlsanCollege/Team3_CapstoneDesign/pull/33) |
| Service | **Not yet verified on this deploy.** A paid barber appointment or repair job reaches Completed and has a receipt. [Local repair evidence](https://github.com/CapstoneDesign-Fall2026-UlsanCollege/Team3_CapstoneDesign/pull/33) |
| Owner review | **Not yet verified on this deploy.** Match each paid receipt to its daily sales total and check workspace isolation using two approved accounts. [Local Week 13 evidence](https://github.com/CapstoneDesign-Fall2026-UlsanCollege/Team3_CapstoneDesign/pull/33) |

Payments remain simulated. Additional preset walkthroughs and optional controls in the roadmap are outside the required path. If protected access is unavailable, show the public sign-in page and explain the linked local results. A signed-in live fallback has yet to be verified.
