## Receipts {#sec-11-4}

Evidence rungs enforce nothing until the gate confirms that the exact pinned check ran on the exact commit waiting to merge. Building on Chapter 2, a verification *receipt*{.def} cryptographically binds four fields (Figure 11-3, right). It links check identity and digest, exact target commit SHA, execution verdict with executed case count, and pinned verifier key. <!-- spine --> Drop the commit SHA on W-17's deadline checker and yesterday's green log silently attaches to a broken force-push. <!-- illustrative --> Listing 11-1 prints a compact nine-line W-17 receipt matching `companion/w17-lab/verification/seeded_fault_gate.py`. <!-- illustrative --> <!-- index: receipts; provenance -->

```{.yaml #lst-11-1 caption="Listing 11-1. Four-Field Verification Receipt for W-17 Protected Oracle."}
receipt_version: 1
check_id: protected-oracle-w17
check_digest: sha256:<pinned-check-hash>
revision: <target-head-commit-sha>
executed_cases: 7
result: fail
output_digest: sha256:<stored-log-hash>
verifier_id: isolated-verifier-w17
recorded_at_utc: 2026-07-15T10:15:00Z
```

Receipts survive delivery pressure when stored outside scrollback, validated mechanically at merge time, and generated cheaply on every run. Jeryu models this discipline by requiring CI to invoke a receipt-verified, centrally pinned auditor identity [@jeryu-readme]. <!-- R-JY-12 --> Keep provenance in perspective: a valid signature answers the third verification question (the pinned check ran on the exact target artifact) without answering the first (whether assertions capture the real customer requirement). <!-- index: Jeryu -->

Route any claimed pass lacking a verified receipt straight back to the verification host. Prompted for a completion summary without live tooling, an unconstrained agent can emit a plausible forty-character hex digest from token habits alone. <!-- illustrative --> Admiralty's standing orders confront that exact risk head-on. <!-- R-AD-14 -->

> **Failure File.** On October 17, 2026, at 20:30 MDT (October 18, 2026, at 02:30 UTC), Admiralty fleet standing orders codified three hard verification boundaries. <!-- R-AD-14 --> Validate every completed item with real evidence and "Never invent hashes." <!-- R-AD-14 --> Forbid softening success criteria or lowering thresholds to turn checks green. <!-- R-AD-14 --> Enforce one writer per worktree so edits stay attributable. <!-- R-AD-14 --> A fabricated digest is far worse than a red build, because release queues and audit logs inherit synthetic tokens as settled fact, destroying separation between checked commits and guesses. <!-- index: Failure File; provenance -->
