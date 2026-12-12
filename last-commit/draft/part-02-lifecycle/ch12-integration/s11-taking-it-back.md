## Taking It Back {#sec-12-11}

Recoverability means pulling a faulty release back immediately without waiting on the merge queue or a terminated agent session.

### Rollback as a Rehearsed Path {#sec-12-11-1}

Fast recovery [@forsgren2018] bypasses the merge queue entirely by switching traffic straight back to the prior immutable release digest `D0` (Figure 12-5) [@humble2010, 260]. <!-- L-03 L-82 --> Rehearse that switch before widening traffic and record its timestamped receipt inside the release record. <!-- index: rollback; way back; recovery -->

### Recovery by Another Operator {#sec-12-11-2}

Every release must pass the unfamiliar-operator test. Whoever wakes at 03:00 UTC acts without the vanished agent session and often without the contract author online. <!-- illustrative --> On a Micron fab floor, any shift engineer can revert a tool recipe cold from the control console. A standalone release runbook provides that same capability by naming the prior digest, pre-flight checks, post-switch probes, and escalation contacts.

### Data That Cannot Be Rolled Back {#sec-12-11-3}

`git revert` rewrites source history while leaving database rows and sent messages intact. Table 12-2 distinguishes four recovery actions. During rollout or rollback, older and newer digests overlap inside a *mixed-version window*{.def}, so stage schema changes compatibly by adding new fields first, migrating rows, and dropping old columns only after retiring rollback [@humble2010, 331]. <!-- L-82 --> <!-- index: mixed-version window; irreversible effects -->

Table: Table 12-2. Four recovery actions and when reverting code is not enough.

| Recovery action | What changes | Emitted external effects | Needed before release |
| --------------------------------- | ------------------------------ | ------------------------------ | ----------------------------------- |
| Binary or config rollback | Active release digest (`D1` to `D0`) | Remain emitted | Prior digest kept and rehearsed |
| Roll-forward repair | New change queued past `D1` | Remain emitted | Fast exact-head gate capacity |
| State restore | Stored state from snapshot | May be lost or replayed | Tested backup and recovery order |
| Forward reconciliation / adjustment | New offsetting record written | Explicitly offset, not erased | Idempotent ledger and human approval |

Avoidable irreversibility (dropping prior artifacts or destructive migrations) blocks merge. Inherently final external effects (such as delivered alerts) halt on digest switch and receive explicit offsetting ledger reconciliation under prior human approval. <!-- spine -->

> **The Lab (constructed).** [LAB] Order W-17 leaves Verification with the deadline-revision fix and a passing merge witness. <!-- spine --> The forge admits the candidate, runs exact-head checks, merges with no intervening commit, and binds artifact plus configuration into composite release digest `D1` on human activation approval. <!-- spine --> Rollout shifts a small pilot slice to `D1` while holding remaining exports on `D0`, wired to auto-hold on duplicate warnings or ledger errors while keeping the queue read-only and legacy CSV bytes unchanged. <!-- spine --> The release record holds W-17 `pending` across fourteen nightly cycles until attribution settles. <!-- spine illustrative --> Before widening, a second operator who never touched W-17 rehearses switching straight back to `D0` without a second merge, verifying that committed alerts stay keyed by `export_attempt_id`, `deadline_revision`, and `subscribed_recipient` so `D0` reconciles instead of duplicating or erasing notices. <!-- spine -->
>
> **Artifact:** release record W-17 (`D1`, rollout holds, fourteen-night observation status, and `D0` rollback receipt). <!-- spine --> <!-- index: The Lab -->
