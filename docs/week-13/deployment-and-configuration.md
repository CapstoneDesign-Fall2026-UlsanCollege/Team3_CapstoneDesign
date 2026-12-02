# SmartServe POS Deployment and Configuration

## Local Docker Compose

`smartserve-pos/docker-compose.yml` defines three services:

| Service | Role | Ports / persistence |
|---|---|---|
| `db` | PostgreSQL 16 Alpine | Port 5432; named volume `postgres_data`; healthcheck uses `pg_isready` |
| `api` | Builds `backend/Dockerfile`, runs FastAPI/Uvicorn | Port 8000; mounts backend source into `/app`; waits for healthy `db` |
| `web` | Node 22 Alpine, installs frontend dependencies and starts Vite dev server | Port 5173; mounts frontend source into `/app`; depends on `api` |

The Compose API environment contains the database connection only. It does not pass Gmail sender/OAuth variables or an `env_file`. In non-production, `security_primitives.config()` checks environment variables and then `LOCAL_ROOT/security-config.json`; the Week 13 candidate host config files were absent (contents not read). The live app was unavailable, so actual runtime configuration and email delivery were not tested. The Week 12 owner registration POST 503 remains unresolved; see [bug tracking](bug-tracking-and-resolution.md). Do not put local credentials or resolved Compose output into shared docs.

The Dockerfile uses Python 3.13 slim and installs `backend/requirements.txt`. It starts `app.main:app` on port 8000 with reload enabled. The Compose web command runs Vite in development mode; it is not the production static build.

## Render blueprint

The repository-root `render.yaml` defines one Python web service. It installs backend requirements, runs `npm ci` and `npm run build` in the frontend, then starts `uvicorn cloud:app --host 0.0.0.0 --port $PORT` from `backend`. `cloud.py` serves API and the compiled frontend from one origin; `render.yaml` sets `/health` as the platform health-check path.

The blueprint declares Python 3.13 and Node 22, production mode, generated `SMARTSERVE_AUTH_SECRET`, a required PostgreSQL `DATABASE_URL`, a platform-admin email/bootstrap setting, HTTPS public origin, and Gmail HTTPS API configuration names. Values for sender/OAuth and database settings are private deployment inputs and are not recorded here. Confirm the selected branch and service revision in the Render dashboard; a blueprint file alone does not prove a live deployment.

## Required production configuration names

See [SECURITY-SETUP.md](../../smartserve-pos/SECURITY-SETUP.md) for private setup instructions. Production requires:

- `DATABASE_URL`
- `SMARTSERVE_ENV=production`
- `SMARTSERVE_AUTH_SECRET` with at least 32 random characters
- `SMARTSERVE_PLATFORM_ADMIN_EMAIL`
- `SMARTSERVE_BOOTSTRAP_ADMIN`
- `SMARTSERVE_PUBLIC_ORIGIN` using HTTPS
- `MAIL_PROVIDER=gmail_api`
- `GMAIL_SENDER`, `GMAIL_CLIENT_ID`, `GMAIL_CLIENT_SECRET`, and `GMAIL_REFRESH_TOKEN`

The server fails closed at startup if production authentication secret is missing or too short. Keep secrets in the provider's protected environment settings or another private secret store. Do not commit them or paste them into logs.

## Health and tested availability

`GET /health` returns `{"status":"ok"}` from an application handler; it is a process-level response and does not demonstrate successful database, tenant, or email operations. The Week 13 local Compose inspection parsed the Compose file, but Docker Engine was unavailable and no service health could be observed. API port 8000 was not listening. No live Render status is claimed by this document.
