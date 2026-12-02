# Week 13 Testing and Regression Report - SmartServe POS

**Run date:** December 2, 2026 (Asia/Katmandu, UTC+05:45)
**Repository:** `Team3_CapstoneDesign`
**Branch / HEAD:** `main` / `8742257d7ecf3ce1a745e69f86f3ab3eb1603694`
**HEAD summary:** `Add shrey776 Week 3 reproduction check receipt`

## Result summary

| Area | Status | Result |
|---|---|---|
| Backend unit tests | **Passed** | README-configured `python -m unittest discover -s backend -v` run through `backend/.venv/Scripts/python.exe`: 46 tests passed. Initial attempts were blocked by PowerShell/PATH access; the project venv command subsequently ran successfully. |
| Frontend tests | **Passed** | `npm.cmd test`; 1 test file and 4 tests passed (Vitest 4.1.12). |
| Frontend production build | **Passed** | `npm.cmd run build`; TypeScript check and Vite 8.3.6 production bundle completed; 25 modules transformed. |
| Compose configuration | **Passed** | `docker compose -f smartserve-pos/docker-compose.yml config --quiet` returned exit code 0. Docker printed a warning that its user config file was inaccessible. |
| Compose service health | **Blocked** | `docker compose ... ps --all` could not connect to the Docker Engine named pipe; service state and health checks could not be inspected. Services were not started. |
| Assertion failures | **None observed** | All 46 backend tests and all 4 frontend tests passed. This is automated isolated coverage, not a live service or independent peer result. |
| Skipped tests | **None** | No test cases were intentionally skipped. Runtime health checks were blocked by the unavailable engine. |

## Commands and outputs

The backend command is documented in `smartserve-pos/README.md` under Acceptance checks. The tests use `unittest`; no backend pytest configuration file was found in the prior configuration inspection. The frontend scripts in `smartserve-pos/frontend/package.json` define `test` as `vitest run` and `build` as `tsc -b && vite build`.

Commands actually attempted:

```powershell
# From smartserve-pos/
python -m unittest discover -s backend -v
.\backend\.venv\Scripts\python.exe -m unittest discover -s backend -v

# From smartserve-pos/frontend/
npm.cmd test
npm.cmd run build

# From repository root
docker compose -f smartserve-pos/docker-compose.yml config --quiet
docker compose -f smartserve-pos/docker-compose.yml ps --all
```

Initial system-Python and venv-launch attempts exited 1 and 103, respectively; the configured base Python path initially returned Access denied. The suite was later run successfully with the project venv executable. It completed 46 tests in 6.397 seconds with `OK`; full output is in [unittest-week13.log](evidence/backend/unittest-week13.log). The suite ran against the dirty worktree described below, not a clean checkout of HEAD.

Vitest passed all 4 tests. The run emitted a non-fatal Vite config-loader warning about ESM syntax in `vite.config.ts` being loaded as CommonJS. The build also completed successfully with that warning. Full captured output is linked in the [frontend evidence index](evidence-index.md).

Compose configuration parsed successfully. The service listing could not reach `npipe:////./pipe/docker_engine` and reported that the system could not find the file. Port 8000 was also unavailable. Thus no service health or live HTTP/API regression claim is made. Compose command output is in [runtime evidence](evidence/runtime/compose-services.log) and [config validation output](evidence/runtime/compose-config.log). During a local Vite smoke check, GET requests to `/`, `/login`, `/register`, and `/activate` all returned HTTP 200 with the SPA root marker; this validates the dev-server fallback only, not client-rendered navigation. See [route smoke output](evidence/runtime/frontend-route-smoke.txt).

## Environment and repository risks

- Environment details and provenance are recorded in [environment.txt](evidence/runtime/environment.txt).
- At test time, `smartserve-pos/backend/app/tenancy.py` had a pre-existing local modification changing the default `LOCAL_ROOT`; the untracked `docs/week-10-local-backup/` and `docs/week-12/evidence-local-backup/` directories were also present. They were preserved. Tests passed with the edit present. However, security acceptance tests override `SMARTSERVE_LOCAL_DATA` to a temporary path, so the changed default path itself was not specifically exercised. HEAD SHA alone does not identify that dirty worktree.
- The repository's `.pytest_cache` directory produced a permission warning in Git status; no cache contents were changed.
- No unrelated application code was changed during this QA run. No credentials or secrets were copied into evidence.

## Follow-up

The backend suite is complete for this run. Remaining follow-up is to review the local `LOCAL_ROOT` path change with a targeted test, restore Docker/API availability before live runtime checks, retest issue #27 with private mail settings, and obtain independent peer verification. Preserve and identify the dirty tenancy change when comparing results to the recorded HEAD SHA.
