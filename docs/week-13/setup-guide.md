# Week 13 setup and reader route

## Render reader trial

1. Open a private browser window and visit the [Render sign-in page](https://smartserve-pos-ycbj.onrender.com/login). Expect the sign-in page. If the service is waking, retry once and record the initial response and retry.
2. In that signed-out window, open the [menu endpoint](https://smartserve-pos-ycbj.onrender.com/menu). Expect HTTP 401 with “Sign in and complete two-factor verification.” This is the first protected step. Record the actual response in [Peer Test Notes](peer-test-notes.md).
3. With prior team approval, use only an individual invitation to the designated demo workspace. Complete the required email verification and confirm the assigned workspace opens. Open an existing demo receipt or the daily sales view and record whether it is readable. Stop if the invitation, verification, workspace, or sample data is unavailable. Do not create or pay orders, edit profiles, or change stock during the reader trial. Keep passwords, codes, and private data out of evidence.

The deployed build checked on December 2 KST was [`0966ddce`](https://dashboard.render.com/web/srv-dbc8jbifngtc739d85q0/deploys/dep-dc3t3qs9v7es73d6t2j0). Check the active deploy again before a later trial and record its SHA. Contact @daydevil80 via [Issue #22](https://github.com/CapstoneDesign-Fall2026-UlsanCollege/Team3_CapstoneDesign/issues/22) for access coordination. If approval or an invitation is unavailable, stop after step 2 and record the block.

## Optional local developer startup

Install Git and Docker Desktop, start Docker with Linux containers, and free host ports 5173, 8000, and 5432. From a fresh clone:

```sh
git clone https://github.com/CapstoneDesign-Fall2026-UlsanCollege/Team3_CapstoneDesign.git
cd Team3_CapstoneDesign
git fetch origin 0966ddce7fba1117ce8660f3aa39890e440f5908
git switch --detach 0966ddce7fba1117ce8660f3aa39890e440f5908
cd smartserve-pos
docker compose -p smartserve-week13 up -d --build
docker compose -p smartserve-week13 ps
```

Expect the frontend at http://localhost:5173 and HTTP 200 with `{"status":"ok"}` at http://localhost:8000/health. For signed-in local testing, follow the [secure setup guide](../../smartserve-pos/SECURITY-SETUP.md) with isolated development data. Owner registration returned HTTP 503 in a Week 12 Compose run. If it recurs, capture the first failing step and sanitized output. [Issue #27](https://github.com/CapstoneDesign-Fall2026-UlsanCollege/Team3_CapstoneDesign/issues/27)

## Stop and restart

```powershell
docker compose -p smartserve-week13 stop
docker compose -p smartserve-week13 up -d
```

Use the same project name to retain the same named database volume. Do not use `down -v` unless you intentionally want to delete local database data.

## Local tests

Backend tests (inside the API container):

```powershell
docker compose -p smartserve-week13 exec -T api python -m unittest discover -v
```

Frontend build (inside the web container):

```powershell
docker compose -p smartserve-week13 exec -T web npm run build
```

Frontend tests may be run in the frontend project using `npm.cmd test` on Windows PowerShell if the local Node environment is installed.

Record the exact revision, command, output, and environment for every test run. The commands above are instructions, not evidence that Week 13 tests have been executed.

## Troubleshooting

| Symptom | First checks |
|---|---|
| Docker engine unavailable | Start Docker Desktop and wait for its Linux engine |
| Port already allocated | Identify and stop the process/project using the port |
| API unhealthy | Inspect API logs and resolved Compose configuration |
| Old UI | Refresh browser; rebuild the frontend image if code changed |
| Signup email unavailable | Check private Gmail/API configuration and Issue #27; never publish credentials |
| Database data missing | Confirm the Compose project name and volume; do not delete volumes while investigating |

For full application usage, business configuration, and feature limitations, see [smartserve-pos/README.md](../../smartserve-pos/README.md).
