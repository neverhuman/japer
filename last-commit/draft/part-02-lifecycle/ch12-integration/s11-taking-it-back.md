## Taking It Back {#sec-12-11}

Recoverability counts when you pull a faulty release back without waiting on the merge queue or a terminated agent session.

### Rollback as a Rehearsed Path {#sec-12-11-1}

An untested rollback script is optimism disguised as engineering. Fast recovery [@forsgren2018] bypasses the merge queue completely, because a broken release may stall queue runners or wait behind long gate runs. Switch traffic straight back to the prior immutable release digest, as Figure 12-5 shows [@humble2010, 260]. <!-- L-03 L-82 --> Rehearse that switch and verify readiness before widening exposure, saving the timestamped receipt inside the release record. <!-- index: rollback; way back; recovery -->

### Recovery by Another Operator {#sec-12-11-2}

Pass the unfamiliar-operator test on every release. Whoever wakes at 03:00 UTC acts without the agent, whose session closed at merge, and often without the contract author online. <!-- illustrative --> A complete runbook removes tribal memory by naming one target digest, pre-flight checks, expected impact, post-switch readiness probes, and escalation contacts. Rotating drills onto teammates who never touched the diff catches hidden variables, expired secrets, and undocumented flags early. Hand the latest release record to an unfamiliar peer for a cold dry run. Every hesitation reveals an undocumented command, credential lookup, or flag worth fixing before live traffic sees that artifact. Because ephemeral agents disappear after merge, cold recovery serves as the baseline standard for every automated release.

### Data That Cannot Be Rolled Back {#sec-12-11-3}

Running `git revert` edits source history while leaving database tables and sent messages intact. Table 12-2 separates four recovery actions. During rollout or rollback, older and newer digests overlap inside a *mixed-version window*{.def}, the interval when both versions read or write shared persistent state concurrently. Stage schema changes across compatible releases by adding the new structure first, migrating and verifying rows, and dropping the old structure only after retiring rollback [@humble2010, 331]. <!-- L-82 --> Record snapshot data-loss and lock-contention limits in the release record. <!-- index: mixed-version window; irreversible effects -->

Table: Table 12-2. Four recovery actions and when reverting code is not enough.

| Recovery action | What changes | Emitted external effects | Needed before release |
| -------- | -------- | -------- | -------- |
| Binary or config rollback | Active release digest (`D1` to `D0`) | Remain emitted | Prior digest kept and rehearsed |
| Roll-forward repair | New change queued past `D1` | Remain emitted | Fast exact-head gate capacity |
| State restore | Stored state from snapshot | May be lost or replayed | Tested backup and recovery order |
| Forward reconciliation / adjustment | New offsetting record written | Explicitly offset, not erased | Idempotent ledger and human approval |

This split reconciles Chapter 2's twin rules on irreversibility across avoidable engineering choices and inherently final actions. <!-- spine --> Avoidable irreversibility, like deleting prior artifacts or destructive in-place drops, remains an Integration failure blocking merge. Inherently irreversible external effects work differently. If an automated receipt-email sender breaks after adding a nullable field, switching digests halts future emails, while already-sent messages stay sent and receive one offsetting adjustment on an idempotency ledger under prior human approval. Your observation window still governs.

> **The Lab (constructed).** Order W-17 leaves Verification with the deadline-revision defect repaired and a passing merge witness [DECISION: D-21]. <!-- spine --> The forge admits the candidate under contract W-17, runs required checks against the exact current main-branch head, and merges that tested revision with no intervening commit. <!-- spine --> Release builds the service artifact, and a release operator approves deployment activation, binding artifact and live configuration into composite release digest `D1` that joins W-17's engineering timeline to operations. <!-- spine --> Rollout activates `D1` for a small share of scheduled exports first, leaving remaining customers on prior digest `D0`, with an automatic hold if duplicate warnings or ledger write errors appear. <!-- spine --> The queue stays read-only, and legacy CSV export bytes stay unchanged. <!-- spine --> The release record holds W-17 pending across an observation window of fourteen nightly cycles until incident attribution for all fourteen nights settles. <!-- spine illustrative --> Before rollout widens, a second operator who did not build W-17 rehearses switching scheduling straight back from `D1` to `D0` without a second merge, verifying that warnings already written to the append-only notification ledger stay keyed by the tuple (`export_attempt_id`, `deadline_revision`, `subscribed_recipient`) with delivery receipts so `D0` reconciles against committed rows on restart instead of re-sending or erasing customer notices. <!-- spine --> **Artifact:** the release record: release digest `D1`, rollout plan and stop rules, fourteen-night observation status, and `D0` rollback rehearsal receipt. <!-- spine --> <!-- index: The Lab -->
