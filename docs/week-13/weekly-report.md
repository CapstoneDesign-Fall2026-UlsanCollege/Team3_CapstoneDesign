# Week 13 Weekly Report - SmartServe POS

**Reporting date:** December 2, 2026 (Asia/Katmandu, UTC+05:45)
**Repository HEAD:** `8742257d7ecf3ce1a745e69f86f3ab3eb1603694` (`main`)
**Worktree:** Dirty at review. `smartserve-pos/backend/app/tenancy.py` was modified; `docs/week-10-local-backup/` and `docs/week-12/evidence-local-backup/` were untracked. These were preserved.

## Verified Week 13 work

| Check | Result | Evidence |
|---|---|---|
| Backend regression | 46 unittest cases passed; process exit 0 | [Unittest output](evidence/backend/unittest-week13.log) |
| Frontend unit tests | 1 file, 4 tests passed; Vitest 4.1.12 | [Vitest output](evidence/frontend/vitest-week13.log) |
| Production frontend build | TypeScript check and Vite 8.3.6 build succeeded; 25 modules transformed | [Build output](evidence/frontend/build-week13.log) |
| Local route smoke | GET `/`, `/login`, `/register`, `/activate`: all HTTP 200 and SPA root marker present | [Route output](evidence/runtime/frontend-route-smoke.txt) |
| Compose configuration | Compose file parsed with `config --quiet` exit 0 | [Config output](evidence/runtime/compose-config.log) |
| Compose/API health | Blocked: Docker Engine unavailable; API port 8000 not listening | [Runtime output](evidence/runtime/compose-services.log) |

Backend tests cover simulated payment retry/idempotency, inventory movements, catalog/recipe rules, business configuration, table and service workflows, Trash lifecycle, authentication/MFA and cross-business authorization. The login/registration security acceptance uses temporary SQLite data and a test-only email outbox. It is not proof of real Gmail delivery.

## Owner registration issue #27

Week 12 recorded `/auth/register` returning 503 after the registration UI showed an email-unavailable message. The current Compose file does not pass Gmail variables; the app's non-production configuration helper can also read a private file under `LOCAL_ROOT`. Both current candidate host files were checked for presence only and were absent. The Week 12 evidence does not establish whether its runtime fallback file existed or capture the exact exception. During Week 13 the engine/API were unavailable, so no live request or successful Gmail retest was made. Issue #27 is **open and unresolved**. Do not present it as fixed.

## Limitations and ownership

- Independent teammate verification is **pending**; no peer test is claimed.
- Browser-level client navigation/error rendering and live API operations were not verified. Static Vite route fallback was tested only.
- Real external payment processing is not implemented; the payment API is simulated.
- The successful backend run included the dirty `tenancy.py` change. That edit alters the default local data directory from repo-root `.smartserve-local` (committed host version) to `smartserve-pos/backend/.smartserve-local` (worktree host version), which Compose mounts to `/app/.smartserve-local`. Test acceptance sets a temporary `SMARTSERVE_LOCAL_DATA` path, so neither default nor container import path was exercised. The edit's author was not verified.
- AI assistance was used to inspect code, execute the authorized checks, capture outputs, and prepare this documentation. See the [AI-use/code-ownership audit](ai-use-and-code-ownership-audit.md) and [individual receipt](receipts/LamaMuskan%28Sammygit15%29.md).

See the [evidence index](evidence-index.md), [risk register](risk-and-issue-register.md), and [final demo checklist](final-demo-checklist.md) for current status and follow-up.
