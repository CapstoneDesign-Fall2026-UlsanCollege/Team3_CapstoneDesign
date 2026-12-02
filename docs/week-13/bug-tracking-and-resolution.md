# Week 13 Bug Tracking and Resolution - SmartServe POS

## Open defects

### W13-B01 / GitHub issue #27 - Owner registration email returns HTTP 503

- **Severity:** High. New owner signup cannot receive the activation link in the observed runtime.
- **Priority:** P1 proposed; track with the existing GitHub issue.
- **Status:** Open / unresolved. No fix or successful live retest is recorded.
- **First observed:** November 24, 2026 (KST), local Docker Compose; see [Week 12 bug report](../week-12/bug-report-27.md) and [evidence index](../week-12/evidence-index.md).
- **QA baseline:** HEAD `8742257d7ecf3ce1a745e69f86f3ab3eb1603694` on `main`; the test-time worktree also contained a pre-existing `backend/app/tenancy.py` edit, later included in the requested commit. Week 12 runtime provenance was a different revision and did not establish the exact mounted source/image.

**Reproduction steps from the recorded Week 12 attempt:**

1. Start SmartServe POS with the local Docker Compose environment.
2. Open `/register`.
3. Enter a valid business name and email, then submit the signup request.
4. Observe the email-unavailable UI message and API request log.

**Expected:** With mail configured, receive the one-use activation link and get a 202 response. If delivery is not configured or fails, return the known actionable failure and preserve redacted diagnostic evidence.

**Recorded actual:** UI displayed `Signup email is temporarily unavailable. Please try again later.`; preflight returned 200 and POST `/auth/register` returned 503. Four requests were recorded with the same 503 in Week 12. The exact exception traceback was not captured.

**Current evidence and limits:**

- Source review: `mailer.deliver()` requires `GMAIL_SENDER`, `GMAIL_CLIENT_ID`, `GMAIL_CLIENT_SECRET`, and `GMAIL_REFRESH_TOKEN` for the Gmail API path. The registration handler catches delivery exceptions and returns 503.
- Current `docker-compose.yml` passes only `DATABASE_URL` to `api` and has no Gmail `environment` entries or `env_file`. In non-production, `security_primitives.config()` also reads `LOCAL_ROOT/security-config.json` after checking environment variables. The two candidate host files checked for the current worktree (`smartserve-pos/backend/.smartserve-local/security-config.json` and repo-root `.smartserve-local/security-config.json`) are absent; their contents were not read. The current `./backend:/app` mount would expose the backend-local path inside the container.
- This review's isolated automated security test does pass owner registration with `SMARTSERVE_ENV=test` and a private fake mail outbox. That does not exercise Gmail or prove the live issue fixed.
- Week 12 evidence confirms the API environment and Compose config omitted Gmail values, but it does not record whether the non-production private-file fallback was present in that runtime. The missing configuration is strongly indicated but the exact exception was not captured. During this review, no API listener was available on `127.0.0.1:8000` and Docker Engine was unavailable. No current live registration request was made; no current live retest result is claimed.

**Resolution criteria:** Configure valid Gmail send-only settings through a private deployment mechanism; capture a redacted delivery result/traceback; repeat owner signup and activation against the exact recorded image/revision; confirm the API/UI outcome; obtain an independent teammate retest. Never place credentials or activation tokens in these docs.

## Defects found in this review

No new reproducible application defect was demonstrated by the executed tests. Frontend live API error presentation and real owner registration remain blocked, so they are not classified as passing or as newly failed. See the risk register for test-environment limits.
