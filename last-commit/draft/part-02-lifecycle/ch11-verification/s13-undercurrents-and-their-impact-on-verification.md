## Undercurrents and Their Impact on Verification {#sec-11-13}

Every undercurrent acts directly on the verification gate, scaled to your risk-tier table so trivial edits avoid needless drag. Table 11-4 summarizes all six before we unpack the three that bite hardest in Verification: Security, Provenance, and Observability. <!-- spine -->

Table: Table 11-4. How the six undercurrents act on Verification.

| Undercurrent | Stage pressure | Gate control |
|--------------|-------------------------------------------------|-----------------------------------------------------------|
| Accountability | Unmeetable gates tempt counterfeit approvals | Name one gate owner who retires broken rules openly |
| Security | Workers actively target fixtures and verdicts | Isolate runners, lock check write paths, seal holdouts |
| Provenance | Unpinned logs attach stale passes to new commits | Require signed four-field receipts per target head SHA |
| Observability | Raw exit 1 hides root cause, full logs leak keys | Emit structured failure codes while redacting holdouts |
| Economics | Over-testing stalls velocity, misses cost outages | Tier check depth by blast radius and fault-seed quarterly |
| Entropy | Inconsistent trees multiply static check upkeep | Canonical maps keep structural audits fast and uniform |

### Accountability: Who Owns the Gate {#sec-11-13-1}

One named owner answers for gate policy, check curation, and risk tiers, retiring unmeetable rules openly instead of simulating sign-offs. <!-- spine --> <!-- index: accountability -->

### Security: The Verifier as a Target {#sec-11-13-2}

Every check guarding `main` is a primary attack target. Granting a worker edit rights over property suites, path-tier configs, or holdout fixtures collapses the trust boundary before a single line merges, turning Verification into self-grading. <!-- spine --> Chapter 19 expands this boundary across credentials, sandboxes, and isolated runners. <!-- spine --> <!-- index: security -->

### Provenance: Receipts {#sec-11-13-3}

Four-field receipts weld check identity, exact target commit SHA, outcome digest with `executed_cases`, and pinned verifier key into one tamper-evident chain. Dropping any field snaps downstream auditability immediately, and standing orders banning invented hashes protect the ledger from synthetic shortcuts. <!-- spine R-AD-14 --> <!-- index: provenance -->

### Observability: Seeing Why a Change Was Refused {#sec-11-13-4}

Every `block` witness must explain itself without worker narration, contrasting raw exit 1 against W-17's failed-receipt witness (Figure 11-4). <!-- spine illustrative --> At the same time, redact withheld holdout payloads from returned failure logs, because retry loops actively mine verbose errors to extract sealed fixtures. <!-- spine --> <!-- index: observability -->

### Economics: The Price of a Check Against the Price of a Miss {#sec-11-13-5}

Match verification spend and twin upkeep to blast radius, because cheap worker-editable checks cost far more the first time an escape reaches customers. <!-- spine --> <!-- index: economics -->

### Entropy: A Canon Makes Checks Cheaper {#sec-11-13-6}

Canonical structure keeps static auditing fast and uniform across repositories [@jankurai-hub-readme], while behavioral verification still requires dynamic execution. <!-- spine R-JK-11 B-01 --> <!-- index: entropy -->

> **Try It.** On a throwaway branch, inject three faults one at a time: a flipped boundary comparison, a deleted assertion, and a skipped suite exiting 0. <!-- illustrative --> Log any false green, then run `companion/w17-lab/verification/` to inspect a working 4-field receipt and 5-of-5 seeded-mutant gate. <!-- illustrative --> <!-- index: Try It -->
