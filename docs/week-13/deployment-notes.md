# Deployment Notes — Week 13

## Deployment model

The repository documents a Docker Compose local environment and a Render deployment path. The application README states that the Render Blueprint is in the repository root as `render.yaml` and instructs the operator to select the `fullstack` branch when creating the Blueprint. Confirm the current branch and deployment configuration before making changes.

## Local Docker Compose

From the repository root:

```powershell
cd smartserve-pos
docker compose -p smartserve-week5-check up -d --build
docker compose -p smartserve-week5-check ps
```

Expected local addresses:
- Web UI: http://localhost:5173
- API docs: http://localhost:8000/docs
- Health endpoint: http://localhost:8000/health
- PostgreSQL: localhost:5432 (local development)

Wait until the API health endpoint returns a healthy response. Use the same Compose project name when restarting so the same named database volume is reused.

## Render deployment notes

The application README describes:
1. Select the `fullstack` branch in Render's New Blueprint screen.
2. Use the root `render.yaml`.
3. Configure a PostgreSQL connection string as `DATABASE_URL`.
4. Configure Gmail HTTPS API and security settings using the private procedure in [SECURITY-SETUP.md](../../smartserve-pos/SECURITY-SETUP.md).
5. Verify the deployed revision and health endpoint after deployment.

This document does not claim that a new Week 13 deployment occurred or that the live deployment was tested.

## Configuration and secrets

- Never commit database passwords, OAuth secrets, refresh tokens, activation links, or private environment files.
- Use the hosting provider's secret/environment settings or a private local environment file excluded from Git.
- Confirm required settings against the current security setup guide and runtime code.
- Capture only redacted environment names/presence in evidence, never secret values.

## Useful diagnostics

```powershell
docker compose -p smartserve-week5-check ps
docker compose -p smartserve-week5-check logs --tail 100 api
docker compose -p smartserve-week5-check logs --tail 100 web
docker compose -p smartserve-week5-check config
```

The resolved Compose configuration can expose interpolated secrets. Do not publish raw output; redact values before saving evidence.

## Rollback and data safety

- Record the deployed commit SHA before rollout.
- Prefer a known-good revision and a documented deployment rollback procedure.
- Do not remove Docker volumes as a routine troubleshooting step.
- Test database backup/restore procedures before relying on them for production recovery.
- Do not run destructive test data operations against a shared or production database.
