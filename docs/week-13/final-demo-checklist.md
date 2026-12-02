# Final Demo Checklist — SmartServe POS

## Before the demo

- [ ] Confirm the exact branch, commit SHA, and deployed/local build revision.
- [ ] Confirm Docker/services are healthy or confirm the hosted URL is available.
- [ ] Use a designated demo business and test data.
- [ ] Confirm no secrets, customer data, or private tokens are visible.
- [ ] Prepare a concise explanation that payments are simulated.
- [ ] Confirm the demo database can be safely reset or restored if required.

## Suggested walkthrough

1. **Business configuration:** show the supported business profile and operation mode.
2. **Catalog:** show an item and its price; explain prepared, stocked, or service item behavior where relevant.
3. **Cashier:** create and save an order.
4. **Payment:** complete a simulated payment and show the receipt.
5. **Inventory:** show the expected stock movement for a prepared/stocked item.
6. **Duplicate protection:** demonstrate that a second payment attempt is rejected without a second deduction, using safe test data.
7. **Orders:** show order status and historical receipt behavior.
8. **Service workflow:** show an appointment or repair ticket linked to checkout, if configured.
9. **Sales:** select the relevant Korea-time date and reconcile total against paid rows.
10. **Appearance:** demonstrate White, Dark, and Code themes if time allows.

## Evidence to capture

- [ ] Screenshot of successful simulated receipt.
- [ ] Before/after inventory values for the relevant sale.
- [ ] Duplicate payment response and unchanged stock.
- [ ] Service ticket final status.
- [ ] Sales dashboard date, paid-order count, and total.
- [ ] Browser, OS, commit SHA, and KST timestamp.

## Known caveats to disclose

- Payments are simulated, not real card/QR settlement.
- Production payment gateway, tax/refund processing, and other unimplemented capabilities must not be represented as available.
- Signup email issue #27 remains unresolved until a controlled retest proves otherwise.
- Do not claim a peer-tested or production-ready status without the corresponding evidence.
