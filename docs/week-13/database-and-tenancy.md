# SmartServe POS Database and Tenancy

## Database connections

`backend/app/database.py` creates a SQLAlchemy engine from `DATABASE_URL` (and normalizes standard PostgreSQL URL prefixes to use psycopg). PostgreSQL is the Compose/Render target. The service's local database uses the default schema for the legacy store and a separate schema for each newly provisioned PostgreSQL business. Local non-PostgreSQL tenant storage uses one SQLite file per tenant namespace.

The identity/control-plane tables are created on the base engine. `Store` records the tenant namespace; the request middleware resolves the membership and sets a context variable. `get_db()` refuses to provide a POS session when no authorized tenant namespace is selected. The legacy namespace uses the base engine. PostgreSQL tenant access uses SQLAlchemy's `schema_translate_map`; SQLite constructs a file path from the namespace.

## Data groups

Control-plane tables, defined in `identity_models.py`:

`security_stores`, `security_users`, `security_memberships`, `security_sessions`, `security_invitations`, `security_owner_signups`, `security_email_challenges`, `security_throttles`, and `security_audit`.

Per-business POS tables, defined in `models.py`:

`ingredients`, `menu_items`, `business_profile`, `catalog_details`, `business_configuration`, `work_tickets`, `order_context`, `recipe_items`, `orders`, `order_items`, `payments`, and `inventory_movements`.

Orders retain an item-name snapshot and unit price. Payments have a unique order constraint; inventory movements have a unique order/ingredient constraint. Quantities and stock use decimal-capable numeric columns. A service item may have no recipe; prepared items and products can deduct linked ingredient/stock units on simulated payment.

## Startup schema behavior

The application creates control and legacy tables at startup and runs inline additive compatibility changes for the default engine, including order trash timestamp, order-item name, and ingredient activity fields. It also adjusts PostgreSQL numeric types in the default schema. New store provisioning creates the tenant schema/tables. There is no Alembic migration configuration in this project. Existing tenant schemas must be considered separately when changing POS schema: do not assume a change applied to the default/legacy schema automatically updates every tenant schema.

## Local data directory discrepancy

The committed file at HEAD `8742257` computes `LOCAL_ROOT` from `Path(__file__).resolve().parents[3]`, which resolves to repository-root `.smartserve-local` on the host checkout. The current dirty worktree changes that expression to `parents[1]`, which resolves to `smartserve-pos/backend/.smartserve-local` on the host. Compose mounts `smartserve-pos/backend` at `/app`, so the worktree path maps to `/app/.smartserve-local` in the container. At QA time, the edit was uncommitted and had no verified author attribution; it is included in the requested commit without assigning authorship. The successful Week 13 tests ran with the edited worktree; security acceptance supplied `SMARTSERVE_LOCAL_DATA` pointing at temporary test directories, so they did not verify either fallback path or container import behavior. The committed `parents[3]` expression should be checked against the Docker image's `/app/app/tenancy.py` location before using a clean checkout; no clean-image test was possible. Keep private auth configuration and generated development keys outside Git; confirm the intended default before demo/deployment.

## Persistence and security limits

Compose declares a named PostgreSQL volume. Do not remove it as a cleanup step unless the data is intentionally disposable. Schema separation is application-level namespace isolation on one database connection/role; it is not a substitute for restricted database credentials, backups, patching, monitoring or a security audit. No credentials or database URL values are included here.
