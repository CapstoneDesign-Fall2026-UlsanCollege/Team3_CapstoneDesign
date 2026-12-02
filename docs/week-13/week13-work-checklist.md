# Week 13 Work Checklist

Use this checklist as a live record. Do not check an item merely because it appears in the plan.

## Documentation and planning

- [x] Create the Week 13 documentation structure.
- [x] Record the current documented architecture and setup.
- [x] Carry forward Week 12 unresolved issues and historical test evidence with clear labels.
- [ ] Review all Week 13 documents with the project team.
- [ ] Add links to actual Week 13 commits, issue comments, and evidence as work is completed.

## Application verification

- [ ] Record current `main` SHA and working-tree state from the local checkout.
- [ ] Run backend automated tests on the recorded SHA.
- [ ] Run frontend unit/component tests on the recorded SHA.
- [ ] Run frontend production build on the recorded SHA.
- [ ] Run a fresh browser/API regression using isolated test data.
- [ ] Record duplicate-payment and insufficient-stock outcomes.
- [ ] Verify retail checkout and inventory movement.
- [ ] Verify appointment and repair ticket completion.
- [ ] Reconcile dashboard sales total against paid-order rows.

## Issue #27 — owner registration email

- [ ] Confirm current required Gmail configuration names from the current code.
- [ ] Supply configuration privately; do not commit credentials.
- [ ] Rebuild/restart the API and record image/revision provenance.
- [ ] Capture a redacted request result and exception if it fails.
- [ ] Complete a controlled registration and activation test.
- [ ] Obtain an independent peer retest.
- [ ] Update the issue and evidence index.

## Release and handover

- [ ] Complete peer testing with tester-authored evidence.
- [ ] Review security setup and ensure no secrets are committed.
- [ ] Confirm demo environment and test data are isolated.
- [ ] Complete final demo checklist.
- [ ] Record remaining blockers and owners in the handover.
