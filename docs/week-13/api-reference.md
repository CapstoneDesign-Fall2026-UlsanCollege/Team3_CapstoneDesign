# SmartServe POS API Reference

This summary follows route decorators in `backend/app/security.py`, `accounts.py`, `business.py`, `workflows.py`, and `main.py`. The API is not version-prefixed. In local Docker development, FastAPI's interactive schema is served at `/docs`; production disables no route by this reference. Domain routes require a valid, full session scoped to an active business, with role checks as described below.

## Health and authentication

| Method and path | Purpose / access |
|---|---|
| `GET /health` | Lightweight process health response `{"status":"ok"}`. It does not check the database, Gmail, or browser bundle. |
| `GET /auth/session` | Return anonymous state or current session, selected business, memberships and CSRF token. |
| `POST /auth/login` | Verify email/passphrase; privileged accounts receive a verification challenge. |
| `POST /auth/register` | Public owner signup request; creates a one-use activation link and sends it by configured email. Returns 202 on the handled success path; email exceptions return 503. |
| `POST /auth/activate` | Public one-use invitation/signup activation, then full session or email-verification challenge. |
| `POST /auth/mfa/verify` | Verify a one-use email code or recovery code for the current challenge. |
| `POST /auth/mfa/resend` | Resend a challenge code; rate-limited and invalidates the previous code. |
| `POST /auth/reauth` | Verify password and factor for sensitive actions. |
| `GET /auth/security` | Current user's MFA/recovery status. |
| `POST /auth/password` | Change passphrase after reauthentication; revokes prior sessions. |
| `POST /auth/recovery-codes` | Regenerate one-use recovery codes after reauthentication. |
| `GET /auth/sessions` | List active full sessions for current user. |
| `POST /auth/sessions/revoke-others` | Revoke other sessions after recent MFA. |
| `POST /auth/switch-business` | Switch to an active authorized membership; platform admin may select an active business. |
| `POST /auth/logout` | Revoke current session and clear cookie. |

Unsafe requests generally need an `X-CSRF-Token` from `/auth/session`. Login and activation are exempt when creating a session; the middleware also checks Origin when supplied.

## Business, account and workflow routes

| Method and path | Purpose / access |
|---|---|
| `GET /business`, `GET /business/presets` | Selected business profile and available setup presets; requires a full selected-business session through middleware. |
| `PUT /owner/business` | Platform-admin business profile mutation. |
| `POST /owner/business/presets/{preset_id}` | Apply catalog preset for permitted platform administration. |
| `POST /owner/business/setup` | Owner completes or edits their business setup; platform admin cannot complete a business owner's initial setup. |
| `GET /platform/businesses` | Platform administrator list of businesses. |
| `POST /platform/invitations` | Platform administrator invites an owner or cashier to a selected business; sensitive action requires recent MFA. |
| `POST /owner/staff/invitations` | Owner invites cashier to the owner's own business; does not send email, returns a one-use activation URL. |
| `GET /owner/staff`, `PUT /owner/staff/{user_id}/access` | Owner staff listing and cashier activation/deactivation. Access changes revoke that business's sessions. |
| `PUT /owner/settings` | Owner receipt/contact settings after setup. |
| `GET /platform/audit`, `GET /owner/audit` | Platform-wide or selected-business audit records by role. |
| `GET /owner/work`, `POST /owner/work`, `PUT /owner/work/{ticket_id}/status` | Owner-managed appointment, walk-in and job tickets; availability depends on business features. |
| `GET /tables` | Selected-business table board. |

## Catalog, stock and checkout routes

| Method and path | Purpose / access |
|---|---|
| `GET /menu` | Active cashier catalog for selected business. |
| `GET /owner/menu` | Authenticated selected-business catalog details used by checkout; this GET is not the owner-only mutation. |
| `POST /owner/menu`, `PUT /owner/menu/{item_id}`, `DELETE /owner/menu/{item_id}`, `POST /owner/menu/{item_id}/restore` | Owner menu create/edit/archive/restore. |
| `GET /inventory` | Active inventory/availability for authenticated selected-business members. |
| `GET /owner/inventory`, `POST /owner/inventory`, `PUT /owner/inventory/{ingredient_id}`, `DELETE /owner/inventory/{ingredient_id}` | Owner inventory management. |
| `POST /orders` | Create an open order with one or more menu lines. Order types are `dine_in`, `takeaway`, `in_store`, `pickup`, and `service`; business configuration further restricts them. |
| `GET /orders`, `GET /orders/{order_id}` | List/get selected-business orders; `GET /orders?trash=true` lists trashed orders. |
| `POST /orders/{order_id}/items` | Append lines to an eligible open table bill. |
| `POST /orders/{order_id}/cancel` | Cancel an unpaid open order. |
| `POST /orders/{order_id}/pay` | Simulate cash/card/QR success or failure. Success records payment and applies recipe stock once. |
| `POST /orders/{order_id}/trash`, `POST /orders/{order_id}/restore` | Move eligible cancelled unpaid order to Trash or restore it as cancelled. |
| `DELETE /orders/{order_id}` | Permanently delete eligible trashed cancelled order; owner role required. Paid orders and orders with payment/stock history are retained. |
| `GET /dashboard/sales` | Owner daily sales summary for selected business and date. |

## Authorization shorthand and status caveats

- **Public** means no full session is required to start that account flow; codes/activation links remain one-use and short-lived.
- **Authenticated member** means role and tenant checks are applied by middleware and endpoint code. Cashier access is not equivalent to owner access.
- Passwords/session tokens/invitation codes are not API bearer fields; sessions use the HttpOnly cookie and CSRF token.
- The owner-registration route depends on email configuration. Week 12 observed POST `/auth/register` returning 503. The Week 13 security acceptance test uses a private test outbox and does not prove real Gmail delivery; see [bug tracking](bug-tracking-and-resolution.md).
- External card processing, tax/refund settlement and real payment-provider APIs are not implemented.

## Selected request constraints

- `POST /auth/register`: `{ "email": "...", "business_name": "..." }`; the name must be nonblank and at most 120 characters, email at most 254 characters and valid. Responses intentionally avoid confirming whether an email already has an account. A delivery exception returns 503.
- `POST /auth/login`: email and passphrase; password verification does not itself complete MFA for a privileged user.
- `POST /auth/activate`: one-use token, name, and a 14 to 128 character passphrase.
- `POST /orders`: one or more lines; each line has a menu item ID and quantity 1 to 20. Optional table number is 1 to 50 and optional work ticket ID must be positive. The allowed `order_type` values are validated against the business profile at runtime.
- `POST /orders/{order_id}/pay`: method is `cash`, `card`, or `qr`; result is `paid` or `failed` and defaults to `paid`. Both outcomes are simulated.
- `POST /owner/business/setup`: requires a nonblank name, valid business type/mode pairing, optional details and table count 1 to 50, and catalog action `keep`, `samples`, or `empty`. Logo URLs must use HTTPS.
- `POST /owner/menu` and `PUT /owner/menu/{item_id}`: item type is `prepared`, `product`, or `service`; price must be positive and uses whole KRW units. Recipe ingredient quantities must be positive; inventory quantities use decimal precision.
