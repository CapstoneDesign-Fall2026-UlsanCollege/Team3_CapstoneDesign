# Architecture and area map

Browser → React/Vite interface → FastAPI → SQLAlchemy and PostgreSQL. Render serves the frontend and API from the same origin. Email activation and verification also depend on the configured mail provider.

| Area | Boundary and useful check |
| --- | --- |
| [Frontend](../../smartserve-pos/frontend/) | Sign-in, cashier, and owner views. Start at the Render sign-in page and follow the read-only [setup route](setup.md). |
| [Backend](../../smartserve-pos/backend/) | Account, email, and workspace gates precede access to menu and owner data. Check the signed-out boundary first, then use approved access to verify the assigned workspace. |
| [Persistence and workflows](../../smartserve-pos/backend/app/) | Checkout connects receipts, stock movements, and daily sales within the active workspace. Use the isolated [Week 12 QA evidence](../week-12/weekly-report.md) for transaction checks. |
| [Render configuration](../../render.yaml) | Public health and sign-in can be checked while signed out. Use the Render deploy record for the active SHA and the [security setup](../../smartserve-pos/SECURITY-SETUP.md) for account prerequisites. |

The [AI Use and Code Ownership Audit](../week-12/ai-use-and-code-ownership-audit.md) is the area map for support and verification ownership. If the listed steward is unavailable, send the tested revision, first failing step, and sanitized result to [Issue #22](https://github.com/CapstoneDesign-Fall2026-UlsanCollege/Team3_CapstoneDesign/issues/22) so the team can route the handoff.
