# Week 13 Risk and Issue Register - SmartServe POS

**Reviewed:** December 2, 2026 (Asia/Katmandu, UTC+05:45)
**HEAD:** `8742257d7ecf3ce1a745e69f86f3ab3eb1603694` (`main`)

| ID | Risk / issue | Likelihood / impact | Status | Evidence and mitigation |
|---|---|---|---|---|
| R13-01 | Owner registration email delivery returned 503 in the recorded Compose environment. Gmail values were absent from environment/Compose evidence; the older run did not establish whether the private-file fallback existed. New owner onboarding was blocked for that attempt. | High / High | Open; Week 12 live failure remains unresolved. | [Bug tracking](bug-tracking-and-resolution.md) and [Week 12 evidence](../week-12/evidence-index.md). Configure valid private Gmail settings and complete a real signup/activation retest before relying on self-service registration. |
| R13-02 | Docker Engine and API runtime are unavailable in this QA environment, so service health, current live owner registration, and API-backed UI workflows could not be exercised. | Certain for this run / High | Blocked | `docker compose ps --all` cannot connect to the Docker Engine named pipe; port 8000 is not listening. Restore a known test runtime, then record exact service image/revision and health results. |
| R13-03 | Independent peer verification is not yet performed. | Unknown / Medium | Pending | Automated tests are not peer evidence. Assign a teammate independent of implementation/reporting to run the checklist and attach genuine output. |
| R13-04 | At QA time, the worktree included a tenancy change that changes host `LOCAL_ROOT` from repository-root `.smartserve-local` to `smartserve-pos/backend/.smartserve-local`, which maps to `/app/.smartserve-local` in Compose. The current tests passed with it present, but acceptance tests override `SMARTSERVE_LOCAL_DATA`; they did not test this path or a clean Docker image import. | Medium / Medium | Needs targeted runtime verification | Verify the committed change intended data/config path in a container and clean checkout before relying on it. Full suite output: [unittest log](evidence/backend/unittest-week13.log). |
| R13-05 | Frontend build emits a Vite warning about ESM syntax in `vite.config.ts` loaded as CommonJS. | Medium / Low | Warning only | Frontend tests and build pass; warning is non-blocking. Review config before the relevant Vite loader default changes. See [build log](evidence/frontend/build-week13.log). |
| R13-06 | Browser-based client-rendered navigation/error UI was not verified. Vite direct-route fallback returned 200 for four paths, but that is not an interactive browser test. | Medium / Medium | Blocked | [HTTP route smoke](evidence/runtime/frontend-route-smoke.txt). Repeat in a controllable browser with a test API and verify visible success/error states; do not submit real user data. |
| R13-07 | Real payment provider is absent; current payment endpoint is explicitly simulated. | Certain / High if real settlement is expected | Not implemented | Keep demo language explicit that payments are simulated. Do not treat this capstone flow as a real payment terminal. |

## Environment notes

- Docker Compose CLI is installed, but the engine pipe is not. Compose `config --quiet` succeeds with a Docker user-config access warning; no service was started.
- Browser automation stopped because the Windows browser URL could not be determined with sufficient confidence. No screenshot was taken.
- Current test run used Node.js v26.13.0, npm 11.20.0, Vitest 4.1.12, Vite 8.3.6, Windows PowerShell 5.1.26100.9818, and project Python 3.13 via the venv launcher.
- Existing local changes and backup directories were preserved. The test SHA identifies committed HEAD; the report also calls out the uncommitted tenancy edit.
