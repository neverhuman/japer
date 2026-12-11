---
id: B-03
name: B-03 Authority, interruption, and recovery
claim_class: Project-reported
chapters: []
source: `tips/07-evidence-ledger.md` section 8, 10 December 2026. Rank: P0.
---

# B-03 Authority, interruption, and recovery

What the ledger says it is: Native execution is unqualified. Isolation is trusted-local. Forge identity is one shared account. Evidence named on the row: R-AD-10, R-AD-22, R-JY-09.

## Inspected wins

The blocker is ranked and the closure test is written.

## Inspected gaps

Native execution is unqualified. Isolation is trusted-local. Forge identity is one shared account.

## What would close the gap

A stopped worker cannot start new effects. A resumed run reconciles uncertain receipts. Rollback preserves accepted state. Promotion stops when: A missing digest link, a lost receipt, or an unknown active grant.

Not established: That the closure test has been met. It has not.
