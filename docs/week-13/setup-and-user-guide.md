# SmartServe POS Setup and User Guide

This guide describes the current repository behavior. Keep secrets out of Git and use a dedicated disposable database for manual checkout tests.

## Local setup

1. Install Docker Desktop with Linux containers and start its engine. Keep ports 5432, 8000 and 5173 available.
2. From the repository root, run:

   ```powershell
   docker compose -f smartserve-pos/docker-compose.yml up -d --build
   ```

3. Open `http://localhost:5173`; API docs are at `http://localhost:8000/docs` and the lightweight health endpoint is `http://localhost:8000/health`.
4. Configure Gmail HTTPS API settings privately if you need real account emails. The checked-in Compose file does not supply them, so self-service owner registration and MFA email delivery cannot be expected to work there without additional private configuration.
5. Create a workspace using `/register` and its one-use activation link, or have the platform admin send an invitation. Owners choose a passphrase, verify email/MFA, and complete `/setup`. Owners can invite cashiers to their own business.

The repository's [security setup guide](../../smartserve-pos/SECURITY-SETUP.md) covers Gmail authorization and private administrator bootstrap. Never place Gmail OAuth values, activation links, MFA codes, recovery codes or passwords in evidence.

## Business setup

The setup flow chooses business type, supported operating mode, contact/receipt details, table count where relevant, and catalog action (`keep`, `samples`, or `empty`). Current mode mapping:

| Business type | Operating modes |
|---|---|
| Cafe, restaurant, bakery | Takeaway, tables, both |
| Retail, grocery | In-store, pickup, both |
| Barbershop, beauty | Walk-ins, appointments, both |
| Repair | Immediate service, jobs, both |
| Professional services | Immediate service, appointments, both |
| Custom | Select supported feature flags |

Setup preserves prior orders/history and does not reset stock. Changing catalog archives active items; `samples` adds/reactivates starter items without restocking existing ingredients. Open orders must be paid or cancelled before reconfiguration; unfinished work must be completed or cancelled before its feature is disabled.

## Checkout and records

- Select an enabled order type and active catalog item. Food businesses can use recipes; products can use a one-unit stock recipe; services can have no inventory recipe.
- Save an open order or pay directly. Payment is simulated cash/card/QR. A failed simulation leaves the order open and stock unchanged; success records a simulated reference and deducts required stock once.
- Open orders can be resumed or cancelled. Cancelled unpaid orders can be moved to Trash and restored as cancelled. Trash retention is 30 days; expiry cleanup runs while the API is running. Paid orders and records with payment/stock history cannot be deleted through Trash.
- Sales are scoped to the selected business and displayed by Korea date. Test payments affect that business's totals and stock.

## Owner operations and roles

Owners manage business setup, catalog, stock, sales, staff access and available workflows. Cashiers can use the authorized cashier catalog, orders and checkout but do not have owner settings/inventory management/sales dashboard permissions. The platform admin manages cross-business administration and may select businesses. Role and tenant gates are enforced by server middleware and endpoint checks.

## Verified local checks

On December 2, 2026, the backend unittest suite passed 46 tests, Vitest passed 4 tests, and the production frontend build succeeded. Direct Vite deep-link fallback returned 200 for `/`, `/login`, `/register`, and `/activate`. No interactive browser check or live Compose runtime was available; this does not establish live email delivery. See [evidence index](evidence-index.md).
