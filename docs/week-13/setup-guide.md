# SmartServe POS Setup Guide

## Prerequisites

- Git
- Docker Desktop with Linux containers enabled
- Ports 5173, 8000, and 5432 available
- A machine with sufficient memory/disk for Docker images and database volume

The project README states that ordinary Docker startup does not require host Python or Node.js.

## Clone and start

```powershell
git clone https://github.com/CapstoneDesign-Fall2026-UlsanCollege/Team3_CapstoneDesign.git
cd Team3_CapstoneDesign
cd smartserve-pos
docker compose -p smartserve-week5-check up -d --build
docker compose -p smartserve-week5-check ps
```

Open:
- POS: http://localhost:5173
- FastAPI docs: http://localhost:8000/docs
- Health: http://localhost:8000/health

Wait for the health endpoint to return `{"status":"ok"}`. The first start may take longer while dependencies are installed and images are built.

## Stop and restart

```powershell
docker compose -p smartserve-week5-check stop
docker compose -p smartserve-week5-check up -d
```

Use the same project name to retain the same named database volume. Do not use `down -v` unless you intentionally want to delete local database data.

## Local tests

Backend tests (inside the API container):

```powershell
docker compose -p smartserve-week5-check exec -T api python -m unittest discover -v
```

Frontend build (inside the web container):

```powershell
docker compose -p smartserve-week5-check exec -T web npm run build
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
