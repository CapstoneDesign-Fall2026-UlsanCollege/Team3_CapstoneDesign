# API Documentation — SmartServe POS

## Overview

The backend is a FastAPI application. Interactive API documentation is normally available at `http://localhost:8000/docs` when the local service is running. Use the OpenAPI schema from the exact running revision as the authoritative endpoint contract.

## Main documented route groups

The current backend source includes routes and behavior in the following areas. This is a high-level guide, not a complete OpenAPI specification.

| Route / group | Method(s) | Purpose |
|---|---|---|
| `/health` | GET | Service health check |
| `/orders` | GET, POST | List orders and create an order |
| `/orders/{order_id}` | GET | Retrieve an order |
| `/orders/{order_id}/items` | POST | Add lines to an eligible open table bill |
| `/orders/{order_id}/pay` | POST | Process simulated payment |
| `/orders/{order_id}/cancel` | POST | Cancel an unpaid open order |
| `/orders/{order_id}/trash` | POST | Move an eligible cancelled order to Trash |
| `/orders/{order_id}/restore` | POST | Restore a trashed order |
| `/orders/{order_id}` | DELETE | Permanently delete an eligible trashed order |
| `/inventory` | GET | List active inventory |
| `/dashboard/sales` | GET | Retrieve sales totals and recent paid orders for a date |
| `/owner/inventory/{ingredient_id}` | PUT, DELETE | Update or remove an ingredient; owner access applies |

Authentication, onboarding, catalog, appointment, retail, and service routes also exist in the broader application. Inspect the live OpenAPI docs for exact request/response schemas and current authorization requirements.

## Payment behavior

The documented payment endpoint accepts a simulated payment request. Successful payment marks the order paid, records a payment, deducts recipe inventory once, and completes a linked work ticket when present. A duplicate payment is rejected with HTTP 409. Insufficient stock is rejected and should not create a payment or stock movement.

## Common status expectations

| Status | Typical meaning |
|---|---|
| 200 | Request completed |
| 201 | Resource created |
| 401 | Authentication required |
| 404 | Resource not found |
| 409 | State conflict, duplicate processing, or insufficient inventory |
| 422 | Request validation or business-rule validation error |
| 503 | A service dependency is temporarily unavailable; investigate logs/configuration |

## API verification

For every API test, record:
- exact endpoint and HTTP method;
- sanitized request payload;
- status code and response body;
- commit SHA and runtime;
- relevant database before/after state;
- redacted logs.

Do not copy credentials, tokens, or personal customer data into examples.
