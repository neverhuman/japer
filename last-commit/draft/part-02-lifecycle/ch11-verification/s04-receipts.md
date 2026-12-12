## Receipts {#sec-11-4}

Evidence rungs enforce nothing until the gate verifies that the exact pinned check ran on the exact commit waiting to merge.

### What a Receipt Binds: Check, Revision, Result, Identity {#sec-11-4-1}

Building on Chapter 2, a verification *receipt*{.def} cryptographically binds four fields (Figure 11-3, right): check identity and digest, exact target commit SHA, execution verdict with log hash and executed case count, and pinned verifier key. <!-- spine --> Drop the commit SHA on a webhook-expiry parser and yesterday's green log silently attaches to a broken force-push. <!-- illustrative --> Below is a compact nine-line receipt template: <!-- illustrative --> <!-- index: receipts; provenance -->

```yaml
receipt_version: 1
check_id: protected-oracle-webhook-expiry
check_digest: sha256:<pinned-check-hash>
revision: <target-head-commit-sha>
executed_cases: 14
result: fail
output_digest: sha256:<stored-log-hash>
verifier_id: <pinned-verifier-key>
recorded_at_utc: 2026-09-02T14:20:00Z
```

### Stored, Verifiable, Cheap {#sec-11-4-2}

Receipts survive delivery pressure when stored outside scrollback, validated mechanically at merge time, and generated cheaply on every run. Jeryu models this pattern by requiring CI to invoke a receipt-verified, centrally pinned auditor identity [@jeryu-readme]. <!-- R-JY-12 --> Keep provenance in perspective: a valid signature confirms axis three (the pinned check ran on the target artifact) without certifying axis one (whether assertions match the real business requirement). <!-- index: Jeryu -->

### No Receipt, No Trust {#sec-11-4-3}

Route any claimed pass lacking a verified receipt straight back to the verification host. Prompted for a completion summary without live tooling, an unconstrained agent can emit a plausible forty-character hex digest from token habits alone. <!-- illustrative --> Admiralty's standing orders confront that exact risk directly. <!-- R-AD-14 -->

> **Failure File.** On October 17, 2026, at 20:30 MDT (October 18, 2026, at 02:30 UTC), Admiralty fleet standing orders codified three hard verification boundaries. <!-- R-AD-14 --> Validate every completed item with real evidence and "Never invent hashes." <!-- R-AD-14 --> Forbid softening success criteria or lowering thresholds to turn checks green. <!-- R-AD-14 --> Enforce one writer per worktree so edits stay attributable. <!-- R-AD-14 --> A fabricated digest is far worse than a red build, because release queues and audit logs inherit synthetic tokens as settled fact, destroying separation between checked commits and guesses. <!-- index: Failure File; provenance -->
