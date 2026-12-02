# SmartServe POS Architecture Sketch

## System context

SmartServe is a browser-based POS application. The browser communicates with a FastAPI service; the API uses SQLAlchemy to access the configured database. Docker Compose provides the local development services.

```mermaid
flowchart TD
  U[Owner / Cashier / Demo User] --> B[React + TypeScript + Vite]
  B -->|HTTP API requests| A[FastAPI]
  A --> S[SQLAlchemy data layer]
  S --> D[(PostgreSQL)]
  A --> M[Business workflows]
  M --> O[Orders and payments]
  M --> I[Inventory and recipes]
  M --> W[Appointments / Jobs / Tickets]
```

## Main technologies

| Layer | Technology | Responsibility |
|---|---|---|
| Web UI | React, TypeScript, Vite | POS screens, forms, navigation, client-side state |
| API | FastAPI, Python | HTTP endpoints, validation, workflow rules |
| Persistence | SQLAlchemy | ORM models and database access |
| Database | PostgreSQL | Persistent application records |
| Local runtime | Docker Compose | API, web, and database services |
| Frontend tests | Vitest and Testing Library | Component-level verification |
| Backend tests | Python unittest / pytest | API and business-rule verification |

## Main domain flow

1. A user selects a business workflow and creates an order or service ticket.
2. The API validates the request and stores an open order and its line-item snapshots.
3. A simulated payment request is submitted.
4. The API checks the order state and inventory requirements.
5. A successful transaction records payment, inventory movements, order status, and linked work-ticket completion together.
6. The UI displays the resulting receipt and updated order state.

## Persistence concepts

The current ORM model includes business profiles/configuration, catalog items, ingredients, recipes, work tickets, order context, orders, order items, payments, and inventory movements. See [models.py](../../smartserve-pos/backend/app/models.py).

## Important correctness controls

- Payment is simulated; no real payment provider is connected.
- The API locks the order and relevant ingredients during payment.
- A unique payment per order and unique inventory movement per order/ingredient prevent duplicate processing.
- Order item names and unit prices are stored as snapshots so later catalog edits do not rewrite historical receipts.
- Service checkout links a work ticket to its order and marks the ticket completed after successful payment.
- Business isolation and authorization behavior must be checked against the active branch/deployment; do not infer production security from a local demo.

## Boundaries and known limitations

The product documentation states that real payment gateways, tax/refund processing, booking reminders, recurring appointments, offline checkout, and other production workflows are not implemented. Payments remain simulated and the current currency is KRW. Consult the current [application guide](../../smartserve-pos/README.md) and [security setup](../../smartserve-pos/SECURITY-SETUP.md) before deployment.

## Week 13 checks and support

Browser → React/Vite interface → FastAPI → SQLAlchemy and PostgreSQL. Render serves the frontend and API from the same origin. Email activation and verification also depend on the configured mail provider.

| Area | Boundary and useful check |
| --- | --- |
| [Frontend](../../smartserve-pos/frontend/) | Sign-in, cashier, and owner views. Start at the Render sign-in page and follow the read-only [setup route](setup-guide.md). |
| [Backend](../../smartserve-pos/backend/) | Account, email, and workspace gates precede access to menu and owner data. Check the signed-out boundary first, then use approved access to verify the assigned workspace. |
| [Persistence and workflows](../../smartserve-pos/backend/app/) | Checkout connects receipts, stock movements, and daily sales within the active workspace. Use the isolated [Week 12 QA evidence](../week-12/weekly-report.md) for transaction checks. |
| [Render configuration](../../render.yaml) | Public health and sign-in can be checked while signed out. Use the Render deploy record for the active SHA and the [security setup](../../smartserve-pos/SECURITY-SETUP.md) for account prerequisites. |

The [AI Use and Code Ownership Audit](../week-12/ai-use-and-code-ownership-audit.md) is the area map for support and verification ownership. If the listed steward is unavailable, send the tested revision, first failing step, and sanitized result to [Issue #22](https://github.com/CapstoneDesign-Fall2026-UlsanCollege/Team3_CapstoneDesign/issues/22) so the team can route the handoff.
