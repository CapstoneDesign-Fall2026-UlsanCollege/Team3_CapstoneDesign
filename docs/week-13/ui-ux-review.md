# UI / UX Review — Week 13

## Review scope

This review checklist is intended for the React/TypeScript POS interface. It does not claim that a new visual audit or usability test was completed during Week 13.

## Areas to inspect

| Area | Review questions |
|---|---|
| Navigation | Can a first-time user identify Cashier, Orders, Inventory, Sales, and Owner tools? |
| Business setup | Are business type, operating mode, and enabled features explained clearly? |
| Cashier | Are item search, quantity controls, order type, and total visible? |
| Payment | Is it clear that payments are simulated? Are success/failure states unambiguous? |
| Inventory | Are units, current stock, thresholds, and low-stock indicators understandable? |
| Orders | Can users distinguish open, paid, cancelled, and trashed orders? |
| Service work | Are appointment/job status and linked checkout visible? |
| Sales | Do date selection, totals, and rows reconcile in Korea time? |
| Responsive layout | Are critical controls usable on a narrow mobile viewport? |
| Accessibility | Are controls keyboard accessible, labeled, and sufficiently contrasted? |
| Error handling | Do messages explain what happened and the next safe action? |

## Known design behavior from the project guide

The application documents White, Dark, and Code themes selected through a palette control. The browser remembers the theme choice. Orders are grouped by creation month in Korea time, and the sales dashboard uses Asia/Seoul day boundaries.

## Findings log

| ID | Screen / flow | Finding | Severity | Evidence | Status |
|---|---|---|---|---|---|
| UX-01 | General UI | Fresh Week 13 usability review not recorded | — | Pending | Not reviewed |

## Review procedure

1. Test the current revision in a browser at desktop and narrow/mobile widths.
2. Use a clean test business/workspace where possible.
3. Record steps, expected behavior, actual behavior, screenshot, and browser/viewport.
4. Include keyboard-only navigation and visible focus checks.
5. Create issues for reproducible defects and link them in this document.
