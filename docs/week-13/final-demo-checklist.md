# Week 13 Final Demo Checklist - SmartServe POS

**Readiness:** Conditional. Automated regression and production build pass. Owner email registration and live runtime health remain unresolved/blocked. Independent peer verification is pending.

## Before demo

- [ ] Use a clean, identified demo environment and record the exact deployed commit/image.
- [ ] Confirm Docker/API/database health and capture actual health output.
- [ ] Resolve and retest owner signup email delivery. Do not claim issue #27 is fixed without a successful activation email and account activation on the exact demo revision.
- [ ] Keep all Gmail OAuth material private. Confirm only that required settings are present; do not print their values.
- [ ] Ask an independent teammate to perform the walkthrough and record their identity, revision, timestamp, steps, expected/actual results, and genuine evidence.
- [ ] Ensure demo data is synthetic and no personal customer information is shown.
- [ ] State clearly that the payment processor is simulated.

## Demo walkthrough

### Account access and roles

- [ ] Register or activate a test owner account in the configured demo environment; receive and use the email code.
- [ ] Sign out and sign back in; verify a privileged owner completes MFA.
- [ ] Verify cashier can access the cashier catalog but cannot access owner settings, inventory management, or sales dashboard.
- [ ] Verify owner and cashier remain confined to their assigned business; verify a disabled cashier session is rejected.

### Business and catalog

- [ ] Complete cafe setup with the intended table/takeaway workflow and catalog choice.
- [ ] Add or edit a menu item with its recipe and an inventory item with a stock amount.
- [ ] Confirm the order screen reflects the available catalog and business workflow.
- [ ] Show the owner dashboard/business management and verify any setup edit preserves recorded history.

### Order, payment, and recovery

- [ ] Create a supported order and verify its initial open status and expected total.
- [ ] Demonstrate failed simulated payment, then successful retry; verify stock changes only once.
- [ ] Verify duplicate payment is rejected and paid order remains in history.
- [ ] Cancel an unpaid test order, move it to Trash, restore it, and verify its status/history.
- [ ] Do not permanently delete data during the demo unless a disposable test item is explicitly selected and action-time approval is given.

### UI and errors

- [ ] Navigate between cashier, orders, inventory, owner, and enabled work/table views according to role and business features.
- [ ] Show an actionable error using a controlled test failure and verify the app preserves enough context to retry.
- [ ] Confirm direct links to `/login`, `/register`, and `/activate` render the intended client-side pages, not only the SPA server shell.

## Current QA evidence

- Backend: 46 unittest cases passed on the local dirty worktree; see [backend output](evidence/backend/unittest-week13.log).
- Frontend: 4 Vitest tests passed; [production build](evidence/frontend/build-week13.log) succeeded.
- Local Vite route fallback returned HTTP 200 for `/`, `/login`, `/register`, and `/activate`; see [route smoke](evidence/runtime/frontend-route-smoke.txt). Client-rendered UI navigation was not verified.
- Week 12 owner-registration email 503 remains open and live retest is blocked in this environment.
- Peer verification: pending.
