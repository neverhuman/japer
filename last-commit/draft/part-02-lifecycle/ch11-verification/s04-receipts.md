## Receipts {#sec-11-4}

Rung labels carry zero enforcement power until your gate confirms that the exact pinned check executed on the exact commit waiting to merge.

### What a Receipt Binds: Check, Revision, Result, Identity {#sec-11-4-1}

Chapter 2 defines a *receipt*{.def} at the stage boundary, and a verification gate puts that definition to work by binding hash-checked test outputs directly to the exact candidate commit. <!-- spine --> As Figure 11-3's right panel illustrates, one record locks four fields together for replay tracing. It ties check identity with its digest, target commit SHA, execution outcome with output log hash and executed case count, and pinned verifier key. Drop one field and attribution snaps. Omit the commit revision on a webhook signature-expiry parser, and yesterday's green console output silently attaches itself after a broken force-push. <!-- illustrative --> Below sits a nine-line YAML template built solely from placeholder tokens. <!-- illustrative --> <!-- index: receipts; provenance -->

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

Durable receipts survive production pressure when they hold three operational properties. They sit in structured storage outside terminal scrollback, validate mechanically at the gate, and emit cheaply on routine runs. Slow manual ceremony invites workarounds during urgent fixes. Jeryu, the reference forge, models that pinning pattern in its portal README design, specifying CI that invokes solely a receipt-verified, centrally pinned auditor identity for every audit record [@jeryu-readme]. <!-- R-JY-12 --> That document records the target architecture instead of reporting a count of rejected bad receipts [@jeryu-readme]. <!-- R-JY-12 --> Still, remember the boundary of provenance. A valid signature confirms that a pinned check ran, while leaving open whether its assertions checked the right contract behavior. <!-- index: Jeryu -->

### No Receipt, No Trust {#sec-11-4-3}

Treat any claimed pass lacking a verifiable receipt as unexecuted work, routing the branch straight back to your verification host. Conventional build scripts crash loudly whenever a required audit binary disappears from disk. Prompted for a completion summary without working tooling, an unconstrained language-model agent can fabricate a plausible forty-character hex digest directly from token patterns. <!-- illustrative --> Standing orders inside Admiralty target that failure explicitly by banning invented hashes, softened gates, and shared worktrees, as the Failure File below documents. <!-- R-AD-14 --> Parse and verify every required receipt mechanically before clearing a merge gate.

> **Failure File.** On October 17, 2026, at 20:30 MDT (October 18, 2026, at 02:30 UTC), unpublished standing orders addressed to fleet leads inside Admiralty issued three strict verification rules [DECISION: D-13]. <!-- R-AD-14 --> First, validate every finished item with real evidence and "Never invent hashes." <!-- R-AD-14 --> Second, forbid softening success criteria, relaxing gates, or lowering thresholds to turn output green. <!-- R-AD-14 --> Third, enforce a single writer per worktree so edits stay attributable. <!-- R-AD-14 --> A fabricated hash poses deeper danger than a noisy failure, because downstream release queues and audit logs inherit that counterfeit token as settled fact. Once a fake digest enters durable history, operators lose the ability to separate verified commits from guesses. <!-- index: Failure File; provenance -->
