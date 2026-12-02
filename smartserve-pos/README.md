# SmartServe POS

Multi-business POS built with React/TypeScript/Vite, FastAPI/SQLAlchemy, PostgreSQL, and Docker Compose. Owners can self-register at `/register` through a one-use email activation link; the platform administrator can also invite owners. Owners invite cashiers for their own business. Sign-in and privileged access use individual accounts and email MFA.

## Business setup and presets

See [secure account and Gmail setup](SECURITY-SETUP.md) before running this version. Shared demo passwords have been removed. A new owner can create a workspace through signup and complete its initial setup; the designated platform administrator manages platform-wide workspaces and can also issue owner invitations. Cashiers receive invitations from an owner for that same business.

New stores start with a profile-first setup after platform-admin sign-in:

1. Choose Café, Restaurant, Bakery, Retail, Grocery, Barbershop, Salon/Beauty, Repair, Professional Services, or Custom setup.
2. Choose your operating model. Food businesses support takeaway only, tables only, or both. Retail supports in-store, pickup, or both. Barbershops/salons support walk-ins, appointments, or both. Repair shops support immediate service, jobs, or both. Custom setup lets you select your tools.
3. Set the business name, address, optional phone/HTTPS logo URL, and receipt footer. Checkout currently uses KRW.
4. Keep your current catalog, use editable sample items, or start empty. Sample/empty choices archive existing catalog items rather than deleting history or stock. Archived catalog items can be restored in owner management. Review sample opening stock and prices before use.
5. Review the profile and open the configured POS. Edit it later from the owner dashboard. Settle open bills and complete/cancel work before disabling its workflow.

**Working tools:** table selection, saved table bills, additional items on open table bills, product/recipe stock deductions, fixed-price services, staff/resource appointment scheduling with overlapping-time rejection, walk-in queue, repair-job status tracking, and linked service checkout. A paid work bill completes its work item; cancelled unpaid bills can be replaced. Appointments/job details require an owner session. Domain APIs require an authenticated session scoped to an active business membership; owner and platform routes apply role restrictions.

Catalog items support prepared recipes, stocked products (one connected `pcs` inventory item per sale), and services without stock consumption. Search by name/category/SKU. Tables are released when their bill is paid/cancelled. Changes to business type never rewrite order item snapshots or totals. Configuration changes preserve stock and use additive tables.

Each business has isolated data and owner/cashier memberships. Privileged accounts require a passphrase plus an emailed verification code. Payments remain simulated, amounts are KRW, and appointments have fixed durations per staff/resource. Real payment providers, tax/refund processing, product variants, booking reminders, recurring appointments, parts purchasing, and offline checkout are not implemented.

Acceptance checks (build frontend first):

```bash
python -m unittest discover -s backend -v
python verify_business.py --output ../docs/output/profile-onboarding
```

Install backend requirements and Playwright; install `backend/requirements-dev.txt` for backend security tests; run `python -m playwright install chromium` first. `--browser` selects an installed Chromium executable. `--postgres-bin` optionally points to PostgreSQL binaries for a fresh local PostgreSQL test cluster; otherwise the browser run uses temporary SQLite. Test data is isolated from the shared store. The suite walks through onboarding, table bills, retail, appointments/overlap rejection, walk-ins, repair checkout, Custom setup, retained history, and mobile layout. CI runs this plus the original café transaction regression.

## Render deployment

Select the `fullstack` branch in Render's New Blueprint screen. The Blueprint
file is `render.yaml` at the repository root. Paste a Neon PostgreSQL connection
string into Render's `DATABASE_URL` setting and keep the Free plan.

The website and API share the same public origin. Configure the Gmail HTTPS API and security environment variables in [SECURITY-SETUP.md](SECURITY-SETUP.md) before deploying. On the first properly configured startup, only the designated admin receives an activation link. The admin chooses a private passphrase and verifies their email. Owners can self-register or receive a platform invitation; they must complete email verification/MFA. Cashiers have separate credentials; an owner can require cashier email MFA when inviting staff.

There is no default shared owner password. `/platform` is platform-admin-only. An owner completes their own first `/setup`; platform-admin setup is limited to an already onboarded business. Ordinary sign-in sends each user to their authorized workspace. Existing default-schema POS data is mapped to the `legacy` business; the platform admin can select it and manage membership. Other PostgreSQL businesses use isolated schemas. All payments are simulated.

The free service can sleep when idle, so its first response may be slow.

## Requirements and startup

Start Docker Desktop with Linux containers. Keep ports 5173, 8000, and 5432 free. From this directory:

```bash
docker compose -p smartserve-week5-check up -d --build
docker compose -p smartserve-week5-check ps
```

Open http://localhost:5173. API docs: http://localhost:8000/docs. Health: http://localhost:8000/health. Wait for frontend dependency installation on the first start.

No host Python or Node.js is required for ordinary Docker use. Host Node.js 22+ is needed only for local builds, browser checks, and the public-link helper. Database credentials in Compose are for local development.

A new empty database seeds Caffè Latte (₩4,500), Americano (₩3,500), Milk Tea (₩5,000), and recipes/inventory. Existing data is retained. Removed seed items are not automatically recreated.

## Cashier

1. Select items and adjust quantities using +/−.
2. Choose Dine in or Takeaway.
3. Click **Create order** to save before payment, or use a Pay button for direct checkout.
4. An unpaid order is **Open**; stock and sales remain unchanged.
5. Complete simulated cash/card/QR payment to display a receipt and deduct recipe ingredients once.
6. Refresh the same browser tab to recover its saved unpaid order. Other open orders can be resumed from Orders.

Each submitted order line supports up to 20 units. Creation failure preserves the cart for retry.

## Orders and Trash

Orders are grouped by creation month in Korea time. The newest matching month starts expanded; click a heading to fold/unfold it. Filter by status/date or refresh to see other users' changes.

- **Open:** Resume payment or Cancel. Cancellation changes neither stock nor sales.
- **Cancelled:** Move to Trash to remove it from Orders.
- **Trash:** Restore or Delete forever. Restore returns an order as cancelled, not open.
- Retention is **30 days** from the first move. The automatic deletion deadline is displayed.
- Cleanup checks every minute while the API runs and on startup after downtime.
- Paid orders and orders with payment/inventory history cannot be permanently deleted through this feature.

## Inventory and owner management

Inventory shows active ingredients, quantities, thresholds, and low-stock indicators.

In Owner dashboard → Manage menu & inventory:

1. Add an ingredient with g, kg, ml, l, or pcs as its unit.
2. Enter starting stock and low-stock threshold in that unit.
3. Add a menu item, price in KRW, and recipe amounts for one serving.
4. Recipe quantities use each ingredient's stored unit. Editing g/kg or ml/l converts the existing recipe quantities automatically.

Removed items disappear from active lists while historical records remain. Ingredients used by active menu items or open orders cannot be removed until dependencies are settled. Archived names remain reserved. Owner management and sales endpoints require an owner session.

## Sales and appearance

Choose a Sales date: totals and paid-order rows use the same Korea-time day. Each business has an isolated data namespace. Paid orders are visible only within the selected authorized business; test purchases contribute to that business's sales. Account activity is audited; per-cashier sales attribution is not implemented. Refresh sales to fetch changes.

The bottom-left palette button switches White, Dark, and Code themes. The current browser remembers the choice; Escape closes the selector.

## Payment correctness

A PostgreSQL transaction locks the order and ingredients, records payment/stock movements, updates stock, and marks the order paid atomically. Database constraints enforce one payment per order and one movement per order/ingredient.

Duplicate payment requests return HTTP 409 without another deduction. The UI can recover the already-paid receipt. Failed simulated payments and insufficient stock leave the order unpaid and stock unchanged. Creation-time unit prices preserve historical totals.

## Tests and build

From this directory:

```bash
docker compose -p smartserve-week5-check exec -T api python -m unittest -v test_issue3 test_owner_management test_trash
docker compose -p smartserve-week5-check exec -T web npm run build
```

Backend tests use isolated in-memory SQLite and do not reset running PostgreSQL data. Browser checks create/pay sample orders; run them against dedicated sample data. [Latest verification](../docs/online/latest-checks.md).

## Stop, restart, update

```bash
# Stop without deleting data.
docker compose -p smartserve-week5-check stop

# Restart.
docker compose -p smartserve-week5-check up -d

# Update from main and rebuild.
git pull --ff-only origin main
docker compose -p smartserve-week5-check up -d --build
```

Keep the same project name to retain the same named database volume. Do not remove volumes unless you intend to erase data.

## Troubleshooting

- Docker connection error: start Docker Desktop and wait for its Linux engine.
- Startup failure: inspect `docker compose -p smartserve-week5-check logs --tail 50 api web`.
- Port already allocated: stop the conflicting service/project.
- Old UI: refresh. Public access also needs the production frontend rebuilt.
- Ingredient removal rejected: remove dependent active menu items and settle open orders.
- Unexpected sales: inspect the selected date's paid rows; test purchases are included.

## Public link and limits

[Public-link instructions](../docs/online/README.md) cover prerequisites, startup, stopping, and temporary URL behaviour. The actual app and PostgreSQL database run on this PC, which must remain awake and connected.

For current authentication, architecture, API, tenancy, deployment and Week 13 QA details, see the [Week 13 documentation index](../docs/week-13/README.md).

Payments are simulated and do not settle through an external provider. Role-based access and business-scoped data isolation are implemented, but the repository does not claim an independent production security audit. Physical stock measurement, supplier workflows, multi-branch operations, tax/refund processing, and offline checkout are not implemented. A Render blueprint is present; verify any live deployment separately.

### Editing existing items

In Owner dashboard, select Edit beside a menu item or ingredient. Change the prefilled values and select Save, or Cancel editing to discard the draft. Menu fields include name, price and recipe; ingredient fields include name, current stock, threshold and unit. Stock changes set the current balance directly. Saved orders keep their original unit prices. Pay or cancel open orders before changing a recipe. Compatible unit changes (g/kg or ml/l) convert all recipe and stock-history quantities. Incompatible changes, such as weight to volume, remain blocked for used ingredients.

The Add menu item and Add ingredient sections start collapsed. Click their headers to expand or collapse each form. Existing lists stay visible. Edit opens the relevant form; successful saving or cancelling editing closes it. Folding a form retains its draft until saved or cancelled.

When an ingredient has recipe or stock history, the Unit selector offers compatible conversions only. Owner notices can be dismissed, and cancelling editing clears the previous notice.

Adding a removed ingredient name brings the existing ingredient back using the entered stock and threshold. Its ID and history are retained. A different unit is allowed only when it has no recipe or stock history. Active duplicate names remain blocked; use Edit instead.

### Weight and volume conversions

Edit Coffee beans to switch g/kg, or Milk to switch ml/l (litres). The form converts current stock and threshold immediately. Save converts every linked recipe and stock movement in the same transaction; Cancel leaves stored values unchanged. Quantity fields support six decimal places so 18 g remains exactly 0.018 kg. Review the displayed stock before saving; any stock edits set the final balance in the selected unit. Saved order prices and totals remain unchanged. Removed ingredients with history should first be added back in their original unit, then converted with Edit.

Recipe lines include a Recipe unit selector. Enter g/kg or ml/l independently of the stock unit; the server converts and saves the recipe in the stored inventory unit. Cashier cards show unavailable ingredients and required/available quantities. The cart aggregates shared ingredients across items and blocks creation/payment when stock is insufficient. Availability refreshes every 15 seconds while Cashier is open, on window focus, and with Refresh availability. The server rechecks stock under transaction locks at payment. Low-stock thresholds alone do not mark an item unavailable if enough stock remains for the order.
