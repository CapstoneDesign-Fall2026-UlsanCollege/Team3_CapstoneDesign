# Week 13 Peer Test Notes - SmartServe POS

**Review date:** December 2, 2026 (Asia/Katmandu, UTC+05:45)
**Repository HEAD:** `8742257d7ecf3ce1a745e69f86f3ab3eb1603694` (`main`)
**Tester:** Automated QA run and implementation review by the project assistant.
**Independent peer:** Pending. No teammate performed or witnessed this run; the automated checks below are not peer verification.

## Test scope and conditions

Reviewed the live implementation in `backend/app/security.py`, `accounts.py`, `business.py`, `main.py`, `workflows.py`, and the frontend account, onboarding, owner-management, navigation, and API modules before running tests. Backend tests ran through the README-configured unittest discovery command using the project venv. Backend acceptance scenarios use isolated SQLite databases and a test-only mail outbox. Frontend tests use Vitest with jsdom. A local Vite server served direct route smoke requests. No owner signup, payment, or other business-changing form was submitted through the UI. No screenshots were captured.

The test run used a dirty working tree: `backend/app/tenancy.py` was modified and the Week 10/12 backup directories were untracked. The tenancy change adjusts the default `LOCAL_ROOT`; tests passed with that change present, but the isolated security tests set `SMARTSERVE_LOCAL_DATA` to temporary directories, so they do not validate the changed default path.

## Workflow results

| Workflow | Status | Exact steps performed | Expected | Actual |
|---|---|---|---|---|
| Login and authentication | PASS (automated isolated API tests) | `test_security.SecurityAcceptanceTests.test_private_automatic_admin_bootstrap` and `test_account_mfa_permissions_and_cross_business_isolation`: bootstrap a test admin; activate and complete MFA; sign up/activate two synthetic owners; log in; check anonymous denial, MFA-only session denial, expired/wrong/replayed codes, recovery-code replay, logout cookie replay, idle expiry, rate limits, and CSRF. | Successful test credentials and valid second factor produce an authenticated session; anonymous, incomplete, expired, replayed, or unauthorized sessions are rejected. | Both security tests passed. The acceptance subprocess reported more than 50 assertions passed. |
| Owner registration using test mail outbox | PASS (test-only path) | In the isolated security harness, POST `/auth/register` for two synthetic `.test` addresses; retrieve the activation link from the temporary outbox; POST `/auth/activate`; verify the email code. | Test registration returns 202 and one-use activation allows owner account creation and MFA. | Acceptance assertion `owner signup sends an activation link` and activation/MFA checks passed. This uses a fake outbox, not Gmail. |
| Owner registration using configured Gmail | BLOCKED (live runtime) | Checked the current Compose service configuration and attempted `docker compose ... ps --all`; API port 8000 is not listening and Docker Engine is unavailable. No live signup request was sent. | Valid configured sender/OAuth delivers the activation link; delivery failure is actionable and logged safely. | Cannot run against the app runtime. Week 12 recorded POST `/auth/register` returning 503; Compose supplies no Gmail variables, and source code maps delivery exceptions to 503. No fix is demonstrated. |
| Owner management | PASS (automated backend and component tests) | Backend: `OwnerManagementTests.test_add_menu_with_recipe_pay_and_archive_without_losing_history`, `test_cannot_archive_ingredient_used_by_active_menu_or_open_order`, and edit/unit/history guard cases. Frontend: `OwnerManagement.test.tsx` loaded menu/stock, added stock, added a recipe menu item, and cancelled removal confirmation. | Owner changes save with correct payloads; guarded or cancelled changes do not mutate data; history is retained. | Backend owner-management cases and all 4 frontend component tests passed. |
| Cafe and business management | PASS (automated backend tests) | `BusinessTests.test_all_presets_coexist_and_unknown_preset_has_no_effect`, `test_preset_is_repeatable_without_restocking_or_overwriting`; `WorkflowTests.test_configuration_validation_and_disabled_workflow`, `test_setup_keeps_history_and_reactivates_samples_without_restock`, `test_setup_cannot_orphan_open_bills_or_active_work`. | Presets and setup follow business type/mode rules, preserve sales/stock history, and reject invalid transitions. | All named business and workflow tests passed. |
| Menu and product management | PASS (automated backend and component tests) | `OwnerManagementTests` added prepared/service items and recipes; edited and renamed items; tested duplicate/inactive ingredients, unit conversion, incompatible unit rejection, and archive guards. Frontend component tests exercised add item and add stock forms. | Valid catalog changes persist, invalid input is rejected, and prior receipts retain historical item name/price. | Corresponding tests passed, including `test_rename_keeps_old_receipt_name_and_price_but_new_order_uses_edit`. |
| Order creation and status | PASS (automated backend tests) | `WorkflowTests.test_table_bill_occupancy_append_and_release_after_payment`, `test_job_bill_status_checkout_and_cancelled_bill_retry`, `test_takeaway_only_rejects_table_sales_and_tables_only_requires_table`, and setup guard tests. | Valid orders start open; invalid order type/table/ticket or duplicate bill is rejected; payment/completion releases the relevant table or job. | All named workflow tests passed. |
| Payment workflow | PASS (simulated payment only) | `InventoryPaymentTests.test_failed_payment_then_retry`, `test_two_latte_order_deducts_recipe_once_after_cash_retry`, `test_paid_order_cannot_be_cancelled`; business tests checked service payment without inventory movement and duplicate rejection. Security harness checked authorized payment and zero sales in the other tenant. | Failed attempts leave stock unchanged; success records payment and applies required stock once; replay cannot double-charge or deduct stock. | Corresponding payment, inventory, business, and security tests passed. External payment-provider behavior is NOT IMPLEMENTED. |
| Trash and restore | PASS (automated backend tests) | Cancelled an unpaid order, moved it to Trash, listed Trash, restored it, re-trashed it, and permanently deleted it; separately tried trashing open/paid orders and paying a trashed order; checked expiry purge. | Only eligible cancelled unpaid orders can be trashed/restored; paid/open orders are retained; expired trash is purged. | All 3 `OrderTrashTests` passed. |
| Role-based access and tenant isolation | PASS (automated isolated API tests) | The security harness created two owner workspaces and one cashier, attempted cross-store switching/reads/writes, tested cashier restrictions, disabled a cashier, and replayed old sessions. It also tested CSRF and anonymous access. | Owners/cashiers remain scoped to permitted roles and stores; disabled/revoked sessions lose access. | `test_account_mfa_permissions_and_cross_business_isolation` passed; its subprocess asserted more than 50 security outcomes, all passing. |
| Frontend direct-route fallback | PASS (local HTTP smoke only) | Started Vite on `127.0.0.1:5173`; sent GET requests to `/`, `/login`, `/register`, and `/activate`; checked HTTP status, content type, and SPA root marker. | Each direct path serves the SPA shell. | All four returned HTTP 200, `text/html`, and an SPA root marker. This does not prove the React-rendered screen or interactive navigation. |
| Frontend navigation and API error presentation | BLOCKED (browser/API integration) | Inspected `main.tsx`, `navigation.ts`, `AccountAccess.tsx`, `api.ts`, and frontend tests. Confirmed API port 8000 is unavailable. Browser automation did not run because the browser access host could not determine the current Windows browser URL. No form was submitted. | Client navigation renders the intended route; API errors appear as actionable alerts without losing the form. | The route fallback passed, but client-rendered navigation and live error presentation were not observed. No screenshot exists. |
| External payment processing | NOT IMPLEMENTED | Reviewed README and payment route implementation. | Real payment gateway authorization/settlement. | Current implementation explicitly uses simulated cash/card/QR flows; no external provider is implemented. |

## Captured evidence

- [Backend unittest output](evidence/backend/unittest-week13.log)
- [Frontend Vitest output](evidence/frontend/vitest-week13.log)
- [Frontend production build output](evidence/frontend/build-week13.log)
- [Direct route smoke output](evidence/runtime/frontend-route-smoke.txt)
- [Compose service availability output](evidence/runtime/compose-services.log)
- [Week 12 issue #27 and original evidence](../week-12/bug-report-27.md) and [Week 12 evidence index](../week-12/evidence-index.md)

No screenshots were captured. The browser UI check stopped before navigation because Computer Use could not determine the existing Chrome URL with sufficient confidence. The Vite route smoke is HTTP-only evidence.

## Independent verification

Pending. A teammate who did not author the code or this QA record should repeat the demo-critical owner registration/email, owner setup, cashier access, cafe checkout/payment, and restore checks on a known test environment and record their name, exact revision, date, steps, expected/actual results, and genuine artifacts.

## December 2 Render handoff

## December 2 baseline

**Result:** Blocked at protected access. Codex-assisted signed-out HTTP check for @daydevil80, approximately 16:27 KST. An independent reader has yet to report a run.

**Starting point:** [Render sign-in](https://smartserve-pos-ycbj.onrender.com/login). **Build:** [deploy record for `0966ddce7fba1117ce8660f3aa39890e440f5908`](https://dashboard.render.com/web/srv-dbc8jbifngtc739d85q0/deploys/dep-dc3t3qs9v7es73d6t2j0). **Access:** Public GET requests, with no approved demo session or verification code available for this check.

| Step | Observed result |
| --- | --- |
| GET `/health` | First request timed out at 45 seconds. A later GET returned HTTP 200 with `{"status":"ok"}`. |
| GET `/login` | HTTP 200. |
| GET `/menu` | HTTP 401 with `{"detail":"Sign in and complete two-factor verification"}`. Stopped here. |

No signed-in views, workspace isolation, or checkout were exercised. The requests changed no project data. The README previously foregrounded Week 5 setup and described owner access as unenforced. The revised route puts approved access and the stopping point first. Non-author retest of that wording remains pending.

## Non-author trial

Preferred reader: a student from another team if access permits, otherwise @Shuzita or another teammate who did not write the guide. Follow the [written route](setup-guide.md) without coaching. Record the result in [Issue #22](https://github.com/CapstoneDesign-Fall2026-UlsanCollege/Team3_CapstoneDesign/issues/22) and link it from the shared report.

Record your GitHub login, time in KST, deployment SHA and instructions revision, starting point, access available, steps attempted, expected and actual results, first confusing or blocked step, and Pass/Fail/Blocked. Include a sanitized screenshot or response if useful. Follow the read-only boundary.
