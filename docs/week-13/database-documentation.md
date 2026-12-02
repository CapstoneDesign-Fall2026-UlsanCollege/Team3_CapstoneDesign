# Database Documentation — SmartServe POS

## Overview

The application uses SQLAlchemy ORM models and PostgreSQL for persistent storage. Local development runs the database through Docker Compose. The exact active schema can vary with the checked-out branch and migration/bootstrap path; verify it against the running revision before making schema changes.

## Core ORM entities

The current [models.py](../../smartserve-pos/backend/app/models.py) defines these main records:

| Entity | Purpose | Important relationships / fields |
|---|---|---|
| Ingredient | Stocked ingredient or inventory unit | Name, unit, stock quantity, reorder level, active flag |
| MenuItem | Sellable catalog item | Name, price, active flag |
| CatalogDetails | Catalog metadata | Category, item type, SKU, starter key |
| BusinessProfile | Business identity/type | Name and business type |
| BusinessConfiguration | Operating setup | Mode, features, address, phone, receipt footer, table count |
| WorkTicket | Appointment, job, or other service work | Kind, title, customer, resource, schedule, status |
| OrderContext | Links order to table or work ticket | Order ID, optional table number, optional ticket ID |
| RecipeItem | Ingredient recipe for a menu item | Menu item, ingredient, quantity; unique menu/ingredient pair |
| Order | Checkout lifecycle | Type, status, total, created/paid/trashed timestamps |
| OrderItem | Order line snapshot | Item ID, stored item name, quantity, unit price |
| Payment | Simulated payment record | Unique order ID, method, amount, simulated reference |
| InventoryMovement | Stock ledger entry | Ingredient, order, quantity change, reason; unique order/ingredient pair |

## Transaction integrity

The API payment flow uses a database transaction and row-level locking for the order and required ingredients. Successful payment updates order status, payment record, stock, and inventory movement together. The schema has uniqueness constraints intended to prevent more than one payment per order and duplicate stock movement for an order/ingredient pair.

## Data lifecycle and safety

- Order line names and prices are stored as snapshots for historical receipt consistency.
- Cancelled unpaid orders can be moved to Trash; paid orders and orders with payment/inventory history are retained by the documented workflow.
- Test purchases affect sales and inventory; use isolated test data.
- Never delete a persistent Docker volume as a troubleshooting shortcut.
- Back up data before schema or migration changes.

## Schema change checklist

- [ ] Identify the current branch and commit.
- [ ] Inspect the model and migration/bootstrap strategy.
- [ ] Define backward-compatible behavior for existing records.
- [ ] Add tests for constraints, data migration, and rollback behavior.
- [ ] Test against an isolated PostgreSQL database as well as SQLite where relevant.
- [ ] Document deployment ordering and recovery steps.
