## The Merge Witness {#sec-11-5}

Single receipts score narrow properties. At merge time, your controller needs one deterministic verdict combining every required check across all six verification questions. Composite scores tempt teams to average hygiene against correctness. Jankurai draws the line sharply [@jankurai-mission]: "Score is posture. Witness is decision." <!-- R-JK-03 --> A *merge witness*{.def} is the stored decision record for one revision (Figure 11-4). It lists all evaluated receipts, the closed-set verdict, any triggered hard cap, and the issuing gate identity. <!-- spine R-JK-03 R-JY-02 illustrative --> <!-- index: merge witness; posture score -->

![Figure 11-4. Merge witness flow routing pinned illustrative receipts through posture reporting and a hard-cap check into a closed five-value decision set.](../figures/ch11/fig-11-4-merge-witness-gate.svg){#fig-11-4 alt="Three-column flow diagram routing pinned receipts into a non-blocking posture summary and a hard-cap merge decision from the closed set pass, review, block, ratchet_fail, and release_fail."}

<!-- R-JK-03 R-JY-02 illustrative -->

Jankurai removes prose approvals by locking every witness verdict to five closed states: `pass`, `review`, `block`, `ratchet_fail`, and `release_fail` [@jankurai-mission]. <!-- R-JK-03 --> An automated merge controller cannot parse "approved with minor nits," so every receipt bundle maps deterministically onto one finite state. Jeryu's forge design advances `main` strictly through a gated merge verifying required receipts at the exact target head on a dedicated gate host [@jeryu-readme]. <!-- R-JY-02 --> Listing 11-2 shows a compact W-17 witness payload blocking a failed oracle receipt despite a 95 posture score. <!-- illustrative -->

```{.json #lst-11-2 caption="Listing 11-2. Closed-Set Merge Witness Blocking a High-Posture Oracle Failure."}
{
  "witness_id": "wit-w17-001",
  "target_revision": "<target-head-commit-sha>",
  "issuer_id": "merge-controller-w17",
  "posture_score": 95,
  "decision": "block",
  "hard_cap_triggered": "required_oracle_failed",
  "receipts": [
    {"check": "static-audit", "status": "pass", "sha256": "<h1..>"},
    {"check": "visible-property-suite", "status": "pass", "sha256": "<h2..>"},
    {"check": "protected-oracle-w17", "status": "fail", "sha256": "<h3..>"}
  ]
}
```
<!-- index: closed decision set -->

A *hard cap*{.def} is a non-compensable rule where one disqualifying finding or failed behavioral receipt forces `block` regardless of a high posture score. <!-- spine --> If a backup-restore patch scores 92 of 100 on hygiene while failing one checksum receipt, weighted averaging ships corrupt backups, whereas a hard cap halts immediately and returns the diff to Execution. <!-- spine illustrative --> When flaky tests create friction, quarantine or repair the flake explicitly instead of averaging `block` into a conditional pass. <!-- index: hard cap -->
