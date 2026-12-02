# SmartServe POS Architecture Overview

**Source reviewed:** commit `8742257d7ecf3ce1a745e69f86f3ab3eb1603694` plus the local worktree change in `backend/app/tenancy.py`.
**Evidence:** [Week 13 test results](testing-and-regression-report.md) and [evidence index](evidence-index.md).

## Components

```mermaid
flowchart LR
  Browser[React and TypeScript SPA] -->|HTTP JSON, same-origin in production| API[FastAPI application]
  API --> ORM[SQLAlchemy]
  ORM --> Identity[(Control-plane identity tables)]
  ORM --> Legacy[(Legacy/default schema)]
  ORM --> Tenant[(Business schema or local SQLite file)]
  API --> Mail[Gmail HTTPS API]
  Browser -->|Vite dev server in local Compose| Vite[Vite on port 5173]
  Vite -->|API calls to localhost:8000| API
```

The browser app is a React SPA built with TypeScript and Vite. In local Compose, Vite serves the UI and FastAPI serves JSON routes. The Render blueprint builds `frontend/dist` and `backend/cloud.py` serves that build and the API from one web service. SQLAlchemy manages identity records in the configured control database and business POS records through a selected tenant engine.

## Request and authorization flow

1. A browser request carries an opaque session cookie. The cookie is HttpOnly and SameSite Strict; production cookies are Secure and use the `__Host-` prefix.
2. Security middleware resolves the hashed session, checks active membership, applies idle/absolute expiry and required MFA, and sets the selected tenant context.
3. Unsafe requests require an allowed Origin and a matching CSRF token, except login and activation flows that create the session.
4. Role checks restrict platform administration and owner operations. The selected membership namespace determines which business tables the request uses.
5. SQLAlchemy commits the relevant business transaction. Simulated payment records one payment and one stock movement per order/ingredient.

Owners can self-register through a one-use email link or receive a platform invitation. Cashiers are invited by an owner. Owners and platform administrators require email MFA. This matches the current routes and middleware; older text describing the whole app as invite-only or roles as unenforced is outdated.

## Main responsibilities

| Component | Responsibility |
|---|---|
| `frontend/src/main.tsx` | Authenticated workspace, cashier/orders/inventory/owner views, navigation and API calls |
| `frontend/src/AccountAccess.tsx` | Registration, login, account activation, MFA challenge and recovery-code flow |
| `frontend/src/Onboarding.tsx` | Business profile, workflow selection and initial/revised catalog setup |
| `backend/app/security.py` | Session, account, registration, MFA, CSRF, origin, role and tenant context middleware |
| `backend/app/accounts.py` | Platform business list/invites; owner staff/settings/audit |
| `backend/app/business.py` | Business presets, profile and setup |
| `backend/app/workflows.py` | Work tickets and table listing |
| `backend/app/main.py` | Menu, inventory, order, simulated payment, sales, startup migrations and trash cleanup |
| `backend/cloud.py` | Single-origin production SPA fallback and API entry point |

## Scope and limits

Payment processing is simulated; no external gateway settles money. The `/health` handler returns a simple `status: ok` response and does not prove database or email-provider health. Week 13 automated tests passed, but this run did not have a live Docker/API runtime or independent peer walkthrough. See the [risk register](risk-and-issue-register.md).
