# Week 13 Evidence Index - SmartServe POS

**Run date:** December 2, 2026 (Asia/Katmandu, UTC+05:45)
**Repository HEAD:** `8742257d7ecf3ce1a745e69f86f3ab3eb1603694` (`main`)

This index links captured output from the Week 13 runs. The initial Python launch attempts were blocked; a later run through the project venv passed all 46 backend tests. No output or screenshot has been fabricated.

| ID | Evidence | Result supported | Location |
|---|---|---|---|
| E13-01 | Backend README test command, attempted through system Python | Blocked: `python` is not recognized; no test cases ran | [unittest-discovery.log](evidence/backend/unittest-discovery.log) |
| E13-02 | Backend command attempted through project venv | Blocked: configured Python 3.13 target returned Access is denied; no test cases ran | [venv-interpreter.log](evidence/backend/venv-interpreter.log) |
| E13-03 | Frontend Vitest suite | Passed: 1 test file, 4 tests | [npm-test.log](evidence/frontend/npm-test.log) |
| E13-04 | Frontend production build | Passed: TypeScript check and Vite build, 25 modules transformed | [npm-build.log](evidence/frontend/npm-build.log) |
| E13-05 | Compose file validation | Passed: `config --quiet` exit code 0; Docker user-config access warning recorded | [compose-config.log](evidence/runtime/compose-config.log) |
| E13-06 | Compose service listing / health availability | Blocked: Docker Engine named pipe unavailable; no services started and no health checks observed | [compose-services.log](evidence/runtime/compose-services.log) |
| E13-07 | Run provenance and environment | Date/time zone, branch/SHA, platform, tool versions, worktree caveat, and secret handling | [environment.txt](evidence/runtime/environment.txt) |
| E13-08 | Backend unittest discovery (successful re-run) | 46 tests passed; `OK`; run used the dirty worktree with the tenancy change present | [unittest-week13.log](evidence/backend/unittest-week13.log) |
| E13-09 | Frontend Vitest (current review run) | 1 test file, 4 tests passed; Vite config warning recorded | [vitest-week13.log](evidence/frontend/vitest-week13.log) |
| E13-10 | Frontend production build (current review run) | TypeScript check and Vite build succeeded; 25 modules transformed | [build-week13.log](evidence/frontend/build-week13.log) |
| E13-11 | Vite direct-route HTTP smoke | GET `/`, `/login`, `/register`, `/activate` each returned 200 and SPA root marker; this is not client-rendered browser verification | [frontend-route-smoke.txt](evidence/runtime/frontend-route-smoke.txt) |

## Implementation documentation

- [Architecture overview](architecture-overview.md)
- [API reference](api-reference.md)
- [Database and tenancy](database-and-tenancy.md)
- [Deployment and configuration](deployment-and-configuration.md)
- [Setup and user guide](setup-and-user-guide.md)
- [UI workflows](ui-workflows.md)
- [Weekly report](weekly-report.md)
- [Individual contribution receipt](receipts/LamaMuskan%28Sammygit15%29.md)
- [AI use and code ownership audit](ai-use-and-code-ownership-audit.md)

See the [testing and regression report](testing-and-regression-report.md) for status classification, command context, warnings, limitations, and follow-up.

## daydevil80 Render handoff evidence

- [December 2 Render preflight](evidence/runtime/daydevil80-render-preflight.md) — live deploy SHA, signed-out HTTP responses, and the first protected step.
- [Contribution receipt](receipts/daydevil80.md)
