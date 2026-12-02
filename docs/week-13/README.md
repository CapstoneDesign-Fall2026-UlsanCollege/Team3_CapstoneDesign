# Week 13 SmartServe POS Documentation

This folder records repository-backed technical documentation, test evidence, open issues, and demo readiness as reviewed on December 2, 2026. The reviewed commit is `8742257d7ecf3ce1a745e69f86f3ab3eb1603694` on `main`; the worktree was dirty because `smartserve-pos/backend/app/tenancy.py` was modified.

## Technical reference

- [Architecture overview](architecture-overview.md)
- [API reference](api-reference.md)
- [Database and tenancy](database-and-tenancy.md)
- [Deployment and configuration](deployment-and-configuration.md)
- [Setup and user guide](setup-and-user-guide.md)
- [UI workflows](ui-workflows.md)

## QA and ownership

- [Week 13 weekly report](weekly-report.md)
- [Testing and regression report](testing-and-regression-report.md)
- [Peer test notes](peer-test-notes.md) - independent verification remains pending
- [Bug tracking and resolution](bug-tracking-and-resolution.md)
- [Risk and issue register](risk-and-issue-register.md)
- [Final demo checklist](final-demo-checklist.md)
- [Individual contribution receipt](receipts/LamaMuskan%28Sammygit15%29.md)
- [AI use and code ownership audit](ai-use-and-code-ownership-audit.md)
- [Evidence index](evidence-index.md)

## Evidence status

The backend unittest suite passed 46 tests; Vitest passed 4 tests; the frontend production build succeeded. Direct Vite route fallback checks returned 200 for four paths. Docker Engine was unavailable, so no live API, Compose health, or Gmail delivery retest was performed. Week 12 owner-registration issue #27 remains unresolved. No screenshots were captured in this review, and no independent teammate test is claimed.
