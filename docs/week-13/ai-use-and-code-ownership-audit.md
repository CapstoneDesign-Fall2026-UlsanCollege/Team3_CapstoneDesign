# Week 13 AI Use and Code Ownership Audit - SmartServe POS

**Review date:** December 2, 2026 (Asia/Katmandu, UTC+05:45)
**Reviewed HEAD:** `8742257d7ecf3ce1a745e69f86f3ab3eb1603694` (`main`)

This audit records who requested, executed, and authored the work visible in this collaboration. AI-generated documentation and AI-executed checks are not student implementation or independent peer verification.

## AI use record

| Work item | AI involvement | Human/user contribution | Evidence and limits |
|---|---|---|---|
| Implementation review | Codex inspected FastAPI routes, SQLAlchemy models, tenancy/authentication, frontend components, Compose and Render configuration, and prior Week 12 evidence. | User requested an implementation-based QA/documentation audit. | Current repository source and Week 12 artifacts; no external runtime was available. |
| Automated QA | Codex ran configured backend unittest discovery (46 passed), frontend Vitest (4 passed), production build (passed), and local Vite HTTP route fallback checks (four 200 responses). | User authorized this QA work; no evidence says the user independently ran these commands. | [Backend log](evidence/backend/unittest-week13.log), [frontend logs](evidence/frontend/), [route log](evidence/runtime/frontend-route-smoke.txt). |
| Week 13 docs | Codex drafted technical references, weekly report, bug/risk/demo docs, evidence index, and contribution/audit records. | User specified required documentation and evidence integrity constraints. | Documentation changes are AI-assisted and require contributor review. |
| Week 12 registration failure | Codex carried forward the original Week 12 report and interpreted source/config evidence; did not make or verify a live fix. | The Week 12 receipt attributes the prior browser/Docker reproduction and issue report to Sammygit15. | Preserve the older receipt/evidence; Week 13 runtime was unavailable. |

## Code ownership and attribution

- Codex made no SmartServe application-code changes in this Week 13 documentation review. It made documentation corrections to the root README and `smartserve-pos/README.md` where wording contradicted current authorization and onboarding code.
- The `smartserve-pos/backend/app/tenancy.py` change was present before this QA work and was not edited by Codex. It was included in the requested commit; its author cannot be confirmed from the Git diff and is not attributed to a named contributor.
- User-provided task requirements are evidence of QA direction, not evidence that the user personally executed the test commands or wrote AI-authored documents.
- The individual receipt carries forward the identity `Sammygit15` from Week 12 but explicitly asks the student to confirm it before submission.
- No independent peer ran or witnessed the Week 13 checks. Peer verification remains pending.

## Verified outcomes and limitations

- Backend: 46 unittest tests passed on the dirty worktree.
- Frontend: 4 Vitest tests passed; production build passed.
- Vite served the SPA shell for `/`, `/login`, `/register`, and `/activate` with HTTP 200. This was not an interactive browser test.
- Docker Engine/API were unavailable. Compose health, live email delivery, current owner registration, and production status were not tested.
- Week 12 owner registration 503 remains unresolved. The Week 13 automated registration scenario uses a test-only outbox, not Gmail.
- Real payment-provider integration is not implemented; automated payment tests cover simulated payments only.

## Required student review

Before using these docs for assessment, the named contributor should verify the identity, understand the code paths and limitations, and correct any personal attribution that does not match their actual work. Do not claim authorship of code, live testing, email delivery, production deployment, or peer testing without direct evidence.
