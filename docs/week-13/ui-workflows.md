# SmartServe POS UI Workflows

The frontend entry is `frontend/src/main.tsx`. `navigation.ts` uses History API `pushState`/`replaceState` and listens for `popstate`. The public home is rendered at `/`; all other paths enter `AccountAccess`, then render a role- and business-scoped workspace after session resolution.

## Public and account pages

| Path | UI behavior |
|---|---|
| `/` | Public product page with a small interactive feature preview and links to sign in/register. This preview uses sample content and is not the live POS. |
| `/login` | Email/passphrase sign-in. Owner/platform-admin authentication requires an email code or one-use recovery code. |
| `/register` | Self-service owner signup form. It requests an activation email; the UI shows a message on 202 or an alert on API failure. |
| `/activate` | Reads the one-use activation token from the URL fragment, removes it from browser history, then requests name/passphrase and email verification. |
| `/platform` | Platform administrator console. Other roles see an administrator-access message. |
| `/setup` | Owner first-time business setup or permitted later reconfiguration; platform administrator can select a business for management but cannot complete an owner's initial setup. |

## Workspace navigation

The workspace tabs map to these client paths:

| View | Path | Visibility |
|---|---|---|
| Owner dashboard | `/pos/dashboard` | Owner or platform admin with selected business |
| Cashier checkout | `/pos/checkout` | Active signed-in business member |
| Orders | `/pos/orders` | Active signed-in business member |
| Inventory | `/pos/inventory` | Shown when inventory is enabled; read view is separate from owner inventory management |
| Tables | `/pos/tables` | Shown when tables are enabled |
| Appointments and jobs | `/pos/appointments-jobs` | Shown when appointments, walk-ins or jobs are enabled |
| Order Trash | `/pos/orders/trash` | Orders view folder; eligible cancelled unpaid orders can be restored/deleted under server rules |

Owner dashboard includes sales, business profile/setup and catalog/stock management. The platform console is separately role-gated. The business selector appears for accounts with more than one active membership.

## User tasks

1. Sign in and complete MFA if required. Pick only a business membership the account is authorized to use.
2. An owner completes business setup, selects catalog behavior, adds items and stock, and invites cashiers. A cashier sees only authorized workspace views.
3. In Checkout, choose available items, quantity and enabled fulfillment. Save an open order or pay with a simulated method.
4. In Orders, resume or cancel open orders, view paid receipts, or move eligible cancelled orders to Trash. Restore returns a cancelled order; payment history is retained.
5. Use Inventory, Tables, or Appointments and jobs only when the business has enabled that feature.

## Error and loading behavior

Account UI uses `role=alert` for session check, sign-in, activation and registration errors; success/status text uses `role=status`. `apiFetch` obtains a CSRF token for unsafe requests when a session exists and emits a session-expired event on a protected 401. Workspace load failures set visible messages for business profile, menu/stock and sales requests. The page also protects order state/retry flows. This describes source behavior, not an end-to-end verified result.

## Verification boundary

Week 13 tested the static server fallback by GET requests to `/`, `/login`, `/register`, and `/activate`; all returned the SPA HTML shell. Vitest exercised the isolated owner management component. Computer Use could not safely bind the existing Chrome window, the backend was unavailable, and no signup/auth form was submitted. Client-rendered navigation, actual email errors and live authenticated UI states remain unverified. See [peer test notes](peer-test-notes.md) and [route smoke log](evidence/runtime/frontend-route-smoke.txt).
