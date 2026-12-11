## The Merge Witness {#sec-11-5}

Single receipts report narrow outcomes from isolated checks. At merge time, your controller needs one binding verdict across every required receipt.

### Score Is Posture, Witness Is Decision {#sec-11-5-1}

Quality dashboards tempt you to gate merges on one composite number. Split posture from decision instead, because weighted averages let formatting hide broken invariants. The Jankurai mission document draws that exact line across conformance pass and fail outcomes [@jankurai-mission]. <!-- R-JK-03 --> That standard puts the rule plainly, writing "Score is posture. Witness is decision." [@jankurai-mission] <!-- R-JK-03 -->

Inside that specification, "proof" denotes repository-local evidence receipts and stops short of formal proof of full program semantics. <!-- R-JK-03 --> A *merge witness*{.def} is the stored decision record for one revision naming the receipts evaluated, the outcome from a closed decision set, any hard cap triggered, and the identity authorized to decide. <!-- spine --> Figure 11-4 routes three illustrative receipts through both tracks to one target head and issuer. <!-- R-JK-03 R-JY-02 illustrative --> <!-- index: merge witness; posture score -->

![Figure 11-4. Merge witness flow routing pinned illustrative receipts through posture reporting and a hard-cap check into a closed five-value decision set.](../figures/ch11/fig-11-4-merge-witness-gate.svg){#fig-11-4 alt="Three-column flow diagram anchored on a bottom bar binding the exact target head revision and witness issuer identity. The left column shows three pinned illustrative receipts: static audit 88 of 100 against floor 85, visible suite pass, and protected oracle fail with an octagon cross mark. The center column splits into a top posture summary box whose dotted arrow ends at a badge reading Not a merge decision, and a bottom hard-cap rule check box reading Any required fail blocks with no averaging. A bold arrow routes the failed oracle to the right column, a container holding the closed five-value decision set pass, review, block, ratchet_fail, and release_fail, with block highlighted as chosen. Below the container, a crossed-out dashed box reads No soft yes."}

<!-- R-JK-03 R-JY-02 illustrative -->

### A Closed Set of Decisions {#sec-11-5-2}

Jankurai rejects soft prose approvals by schema, locking every witness verdict to the closed values `pass`, `review`, `block`, `ratchet_fail`, and `release_fail` [@jankurai-mission]. <!-- R-JK-03 --> Human colleagues reading pull requests negotiate hedged notes promising minor cleanup later. An unattended merge controller can't interpret polite ambiguity, so every branch must map deterministically from a finite enumeration.

In Jeryu's portal design, the default branch advances solely through a gated merge verifying required context at the exact target head on a dedicated gate host holding a warm cache [@jeryu-readme]. <!-- R-JY-02 --> Queue ordering and rebase recovery belong to Integration next. Anchoring closed decisions to exact head commits makes every merge history replayable, as this illustrative witness record shows. <!-- illustrative -->

```json
{
  "witness_id": "wit-w17-001",
  "target_revision": "<target-head-commit-sha>",
  "issuer_id": "gate-host-prod-01",
  "posture_score": 88,
  "decision": "block",
  "hard_cap_triggered": "required_oracle_failed",
  "receipts": [
    {"check_id": "static-audit", "result": "pass", "digest": "sha256:<static-log-hash>"},
    {"check_id": "visible-unit-suite", "result": "pass", "digest": "sha256:<unit-log-hash>"},
    {"check_id": "protected-oracle-w17", "result": "fail", "digest": "sha256:<oracle-log-hash>"}
  ]
}
```
<!-- index: closed decision set -->

### Hard Caps {#sec-11-5-3}

A *hard cap*{.def} is a non-compensable gate rule where a single disqualifying finding or failed receipt forces refusal or caps a posture score regardless of other passing checks. <!-- spine --> Imagine a backup-restore manifest change earning 92 of 100 on structural hygiene while failing one checksum-verification receipt. <!-- illustrative --> Weighted averaging outputs 86 and ships corrupt backups downstream. <!-- illustrative --> Under a hard cap, the merge witness emits `block` immediately and routes work back to Execution. <!-- spine illustrative --> Flaky tests do generate painful queue friction under strict hard caps. I quarantine or repair a flaky check explicitly in policy instead of averaging `block` into a conditional pass. <!-- index: hard cap -->
