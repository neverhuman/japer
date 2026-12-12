## How Security, Provenance, and Observability Hold the Gate {#sec-11-13}

Every undercurrent acts directly on the verification gate, scaled to your risk-tier table so trivial edits avoid needless drag. Table 11-4 summarizes all six controls before turning to the three undercurrents that bite hardest in Verification: Security, Provenance, and Observability. <!-- spine -->

Table: Table 11-4. How the six undercurrents act on Verification.

| Undercurrent | Stage pressure | Gate control |
|--------------|-------------------------------------------------|-----------------------------------------------------------|
| Accountability | Unmeetable gates tempt counterfeit approvals | Name one gate owner who retires broken rules openly |
| Security | Workers actively target fixtures and verdicts | Isolate runners, lock check write paths, seal holdouts |
| Provenance | Unpinned logs attach stale passes to new commits | Require signed four-field receipts per target head SHA |
| Observability | Raw exit 1 hides root cause, full logs leak keys | Emit structured failure codes while redacting holdouts |
| Economics | Over-testing stalls velocity, misses cost outages | Tier check depth by blast radius and fault-seed quarterly |
| Entropy | Inconsistent trees multiply static check upkeep | Canonical maps keep structural audits fast and uniform |

**Security** treats the verifier itself as a primary attack target. Granting a worker edit rights over property suites, path-tier configs, or holdout fixtures collapses the trust boundary before a single line merges, turning Verification into self-grading. <!-- spine --> Chapter 19 expands this boundary across credentials, sandboxes, and isolated runners. <!-- spine --> <!-- index: security -->

**Provenance** welds every verdict to verifiable receipts. Four-field receipts bind check identity, exact target commit SHA, outcome digest with `executed_cases`, and pinned verifier key into one tamper-evident chain. Dropping any field snaps downstream auditability immediately, and standing orders banning invented hashes protect the ledger from synthetic shortcuts. <!-- spine R-AD-14 --> <!-- index: provenance -->

**Observability** makes every `block` witness explain itself without worker narration, contrasting raw exit 1 against W-17's failed-receipt witness (Figure 11-4). <!-- spine illustrative --> At the same time, redact withheld holdout payloads from returned failure logs, because retry loops actively mine verbose errors to extract sealed fixtures. <!-- spine --> <!-- index: observability -->

> **Try It.** On a throwaway branch, inject three faults one at a time: a flipped boundary comparison, a deleted assertion, and a skipped suite exiting 0. <!-- illustrative --> Log any false green, then run `(cd companion/w17-lab && make conformance)` and `verification/seeded_fault_gate.py` to inspect a working four-field receipt, the 5-of-5 seeded-mutant gate, and all eight `F1`–`F8` harness fault drills. <!-- illustrative R-AD-05 --> <!-- index: Try It -->
