# Bug Tracking and Resolution — Week 13

## Defect recording standard

Each defect entry should include an ID, title, severity, affected revision, environment, reproduction steps, expected behavior, actual behavior, evidence, owner, fix reference, and retest outcome.

## Known carry-forward defect

### BUG-27 — Owner registration email delivery returns HTTP 503

| Field | Record |
|---|---|
| Tracking issue | [GitHub Issue #27](https://github.com/CapstoneDesign-Fall2026-UlsanCollege/Team3_CapstoneDesign/issues/27) |
| First recorded | November 24, 2026 (Week 12) |
| Environment | Local Docker Compose |
| Observed UI | “Signup email is temporarily unavailable. Please try again later.” |
| Observed API | OPTIONS `/auth/register` returned 200; POST `/auth/register` returned 503 |
| Configuration inspection | Required Gmail sender/OAuth environment values were absent from the inspected API container; resolved Compose config showed only `DATABASE_URL` for API environment |
| Likely investigation point | Gmail mailer configuration and delivery exception handling |
| Exact request traceback | Not captured |
| Confirmed fix | Not recorded |
| Controlled post-fix retest | Not recorded |
| Independent peer retest | Pending |

The Week 12 receipt says the API's runtime provenance was incomplete and a local tenancy edit existed in the working tree. Do not infer which image was running or whether that edit was mounted.

## Week 13 defect log

| ID | Summary | Severity | Status | Evidence |
|---|---|---|---|---|
| BUG-27 | Owner signup email HTTP 503 | High / release-impacting until resolved | Open / retest pending | Issue #27 and Week 12 QA records |
| New Week 13 defects | None recorded in this document | — | Not assessed | Add entries after testing |

## Resolution workflow

1. Reproduce on a known revision and isolated test environment.
2. Capture redacted evidence and create/update the GitHub issue.
3. Identify the smallest responsible code/configuration area.
4. Implement a reviewed fix and link its commit/PR.
5. Add or update a regression test.
6. Rebuild/restart from the intended revision.
7. Repeat the original reproduction and related regression checks.
8. Obtain peer verification where required.
9. Close the issue only after evidence supports closure.
