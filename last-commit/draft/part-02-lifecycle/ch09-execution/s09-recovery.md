## Recovery {#sec-9-9}

Killing a worker mid-run and restarting inside a dirty checkout strands orphaned processes, active credentials, half-written files, and unconfirmed outbound calls. Recovery decides whether a crash costs minutes or corrupts live state.

### Restart and Resume {#sec-9-9-1}

Define *recovery*{.def} as resuming, reconciling, or rolling back an interrupted task from durable records while preserving accepted state and blocking blind replays of unconfirmed effects. Match action to blast radius: rerun discards a pure local worktree back to baseline, resume continues from durable receipts, and rollback drops unmerged writes while keeping prior accepted commits. Admiralty's offline fault test F5 exercises crash recovery with a fake provider and clock, leaving live restart settlement open under GAP-04 [@admiralty-seeded-manifest]. <!-- R-AD-05 GAP-04 B-03 --> <!-- index: recovery; restart; resume; GAP-04; B-03 -->

### The Handoff Note {#sec-9-9-2}

A *handoff note*{.def} is the compact per-task record passed across attempts so replacement or escalated workers resume from evidence rather than dead transcripts. Admiralty's playbook requires a per-lane changelog, a handoff note holding the last failing command with a 30 to 80 line output tail, and a one-line-per-attempt usage log, stating directly, "Escalated models read first" [@admiralty-playbook]. <!-- R-AD-16 --> <!-- index: handoff note -->

### Effects Whose Outcome Is Unknown {#sec-9-9-3}

Crashing between dispatching an external write and logging its receipt creates an unknown outcome. Saltzer, Reed, and Clark observed in 1984 that a remote crash cannot be told apart from a lost acknowledgment, noting that "the retried request is now a duplicate, which only the application can discover" [@saltzer1984, p. 283]. <!-- L-70 --> Because a fresh worker has zero memory of prior calls, blind retries duplicate external harm. Pair mutating calls with intent logs, idempotency keys (such as `order-42-attempt-1`), and mandatory reconciliation before retry or owner review (Figure 9-4). <!-- illustrative --> <!-- index: unknown outcomes; idempotency; end-to-end arguments; Saltzer, J. H.; Reed, D. P.; Clark, D. D.; reconciliation; Figure 9-4 -->

![Figure 9-4. Single-worker execution states, routing interrupted runs through receipt reconciliation before any new attempt.](../figures/ch09/fig-09-4-recovery-state-machine.svg){#fig-9-4 alt="State machine routing interrupted runs through grant revocation and receipt reconciliation before any queued retry or owner-review block, disallowing blind retries."}

### Recovery by a Different Worker {#sec-9-9-4}

True recovery passes the replacement test when a fresh worker finishes safely with zero memory of the dead process. Revoke the dead attempt's grant first to block late writes, issue a fresh grant bound to the new attempt ID, attach the pinned manifest, and hand over the handoff note and reconciled receipts. <!-- B-03 GAP-04 -->

> **The Lab (constructed).** [LAB] Station 9 runs the sink notifier leaf (`W-17-5`) from Station 8's workplan under Station 7's four-axis grant. <!-- spine --> The harness pins four context inputs into a manifest: contract excerpt, owner map, test map, and baseline commit. <!-- spine -->
>
> At minute nine, the worker reports done with green unit tests on a stubbed sink client. <!-- spine illustrative --> Checking Chapter 4's sealed failure matrix flags premature "done" whenever a worker stops on checks it controls, holding the exit unaccepted. <!-- spine --> On attempt two, the host kills the worker right after an outbound sink call before the ledger confirms delivery. <!-- spine -->
>
> Under W-17's reconciliation rule, the harness logs the delivery uncertain instead of retrying blindly. <!-- spine --> A replacement worker boots with the pinned manifest, a fresh grant, and the handoff note carrying the failing command tail, reconciling sink state before completing the leaf. <!-- spine --> Running `make test` in `companion/w17-lab/` exercises this manifest, recovery state machine, and redacting trace locally. <!-- lab -->
>
> **Artifact:** the trace, the context manifest, and the handoff note for the sink notifier leaf. <!-- spine --> <!-- index: The Lab (constructed); order W-17 -->
