# Week 13 owner and sales handoff — Ualson Tamang (@ualsom)

The [Week 13 roadmap](../week-10/final-roadmap.md#week-13--check-accounts-and-owner-reports) calls for owner activation, workspace isolation, and matching paid orders to receipts, inventory, and daily sales. This check uses the repository’s FastAPI routes, separate SQLite workspaces, simulated cash, and a temporary test email outbox.

## December 1 results

**Pass · Local.** Codex-assisted execution at [`00fefe2`](https://github.com/CapstoneDesign-Fall2026-UlsanCollege/Team3_CapstoneDesign/commit/00fefe2e5a76c3bfc9a91c97e64fee99b046a277) with the new runner in the working tree. The run started at 16:11 KST on Windows with Python 3.13.7. Each report showed one paid order for December 1 KST. The report entry matched the saved receipt for the same order and workspace. [Runner](verify_owner_sales.py) · [Terminal output](evidence/ualsom-owner-sales.txt)

| Check | Expected | Observed |
|---|---|---|
| Invited owner and workspace isolation | The invited owner opens Café after 2FA. A switch to Retail is denied, and Retail cannot read the unpaid café order. | 2FA and café access passed. Retail switch returned HTTP 403. Retail’s attempt to read the café order returned HTTP 404. Both café owners saw the same café report. |
| Café | Two Espressos cost KRW 6,000. Beans decrease by 36 g. | Receipt and daily report both showed KRW 6,000. Beans went from 1,000 g to 964 g. |
| Retail | One Cotton T-shirt costs KRW 19,000. Stock decreases by one. | Receipt and daily report both showed KRW 19,000. Stock went from 40 to 39 pieces. |
| Repair | Repair diagnosis costs KRW 15,000. The linked job completes and inventory stays unchanged. | Receipt and daily report both showed KRW 15,000. Ticket #1 reached `completed` with the paid order ID, and inventory was unchanged. |
| Report boundaries | An open order contributes zero paid sales, and each report counts only its own workspace. A separate date-boundary fixture counts a sale on its KST date. | Every report started at zero while its order was open. After all payments, each report still contained only its own receipt. The focused KST date-boundary test passed 1/1. |

The related account, inventory, payment, and date-boundary modules passed **12/12**. The TestClient run emitted a Starlette HTTP-client deprecation warning. [Backend results](evidence/ualsom-backend-regression.txt) · [Focused KST output](../week-12/evidence/ualsom-week13-sales-check.txt)

The November 24 two-latte retry remains Week 12 local evidence at `e89acd3` with the test in the working tree. The corresponding deployed attempt stopped at email 2FA. [Week 12 PR](https://github.com/CapstoneDesign-Fall2026-UlsanCollege/Team3_CapstoneDesign/pull/28) · [Week 12 result](https://github.com/CapstoneDesign-Fall2026-UlsanCollege/Team3_CapstoneDesign/issues/22#issuecomment-7124147327)

## Repeat the local check

From the repository root, using Python 3.12 or later:

```sh
python -m pip install -r smartserve-pos/backend/requirements-dev.txt
python -B docs/week-13/verify_owner_sales.py
```

The runner starts fresh workspaces on every run. It checks owner signup, an admin invitation to a second café owner, rejection when that owner switches to retail, and rejection when the retail owner reads the café order. In each workspace it checks that an open order is excluded from daily sales, then compares the paid receipt with the Korea-time sales report for the same order. It rereads all three reports after all payments.

## Independent follow-up

A teammate who did not author this check can start with one café sale on the authorized demo workspace:

1. Record the environment, KST timestamp, workspace name, GitHub login, and active revision. For a deployed run use the active deploy’s SHA.
2. Sign in as the assigned test owner and complete the normal 2FA flow. Record the recipe stock before creating an order. If sign-in blocks the run, record the last completed step and stop.
3. Create one simulated cash sale. Capture the order ID, receipt lines and total, and stock afterward. Reopen the owner sales report for that KST date and confirm that the same receipt appears and that the report increased by exactly that amount and one paid order. Use a quiet workspace so other sales do not change the totals during the comparison.
4. Record expected and actual values and attach redacted evidence in your own reply. Keep 2FA codes, receipts with personal data, and session details out of the reply. [Issue #22 handoff](https://github.com/CapstoneDesign-Fall2026-UlsanCollege/Team3_CapstoneDesign/issues/22)

**Independent result: Pending.** The local outbox verifies the application flow. Live email delivery and the deployed walkthrough still need verification. Owner-access pause and restore are outside this check.
