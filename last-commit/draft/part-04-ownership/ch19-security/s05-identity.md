## Identity {#sec-19-5}

Downstream controls rely on knowing which machine acted, so start by giving each worker its own distinct name.

### One Identity per Agent {#sec-19-5-1}

Assign every non-human worker a dedicated, revocable principal distinct from your personal login, because audit trails, scoped grants, and revocation join on actor identity. <!-- spine --> Figure 19-3 contrasts one collapsed shared account with separated identity, authority, and accountability. Issuing separate short-lived tokens for triage and release-notes agents protects maintainer logins while adding broker and rotation upkeep. <!-- illustrative -->

![Figure 19-3. Comparison between a collapsed shared-account pattern and a separated design linking distinct agent identity, bounded authority, and one accountable human.](../figures/ch19/fig-19-3-identity-authority-accountability.svg){#fig-19-3 alt="Two stacked horizontal comparison panels. The top shaded panel, tagged X for collapsed pattern, shows Session A, Session B, and another service feeding into one hatched box labeled shared service account plus one standing token plus self-reachable scope, pointing to three failure cards: log cannot tell actors apart, revoking halts all work, and name on change is nominal. The bottom white panel, tagged OK for separated pattern, shows three solid linked boxes from left to right. Box 1, Identity, holds a unique per-agent or per-session principal with requested model and served model logged separately. Box 2, Authority, holds a scoped action list, hard expiry, independent stop, and a rule that a worker never submits approval. Box 3, Accountable human, highlighted with a dark accent header, names one person per change and lists knowledge, power, and time. A bottom bracket joins all three boxes as linked in the accountability ledger for every accepted change."}

<!-- spine -->

### Why a Shared Account Defeats Everything After It {#sec-19-5-2}

Reusing one credential collapses attribution, receipt trust, and selective revocation, because logs record the shared bucket instead of the caller (GAP-06, B-03). <!-- GAP-06 B-03 --> Chapter 12 describes the reference forge's architecture, where identity separation remains incomplete. In Jeryu's phase 0 document, coding-agent sessions and `Jarvi` share one dedicated service account and token [@jeryu-agent-forge] [A-18]. <!-- R-JY-09 R-OT-01 --> Because that file doesn't define `Jarvi`, treat it as an unspecified sharer. <!-- R-OT-01 --> Organization-owned bots remain a stated target in design notes, yet the shared account still trades later audit clarity for faster day-one setup. <!-- R-JY-09 -->

### Requested Model and Served Model {#sec-19-5-3}

Record requested model and observed served model separately, because proxy failover and silent endpoint updates keep a single label from confirming what executed. As Admiralty's release status states, "requested names are not observations" [@admiralty-release-status]. <!-- R-AD-22 --> Its `Agent-Model` trailer holds one string per commit, with zero swap counts recorded here [@admiralty-harness]. <!-- R-AD-03 R-AD-22 --> Audits flag unknown served values whenever proxies strip version headers, while strict pinning disables automatic failover during outages. <!-- illustrative --> <!-- index: agent identity; shared service account; requested model; served model; GAP-06; Engine Room; B-03 -->

> **Engine Room.** Jeryu (deploy rev `e86e44fbef08`, portal rev `ddad62bee9e3`) and Admiralty 0.1.0 (rev `56e97250b487`), read December 10 to 11, 2026 [@jeryu-agent-forge] [@admiralty-harness] [A-18]. <!-- R-JY-08 R-JY-09 R-JY-16 R-AD-03 R-AD-22 -->
>
> **What it is.** Jeryu serves as the reference forge and Admiralty as the opt-in harness, scoped with equal space for wins and gaps beside the general teaching track [DECISION: D-06]. <!-- R-JY-08 R-AD-03 -->
>
> **Wins.** Jeryu bars agents from submitting approvals and pins its published-release installer to zero-default checksum and `cosign` signature verification against one release-tag signer [@jeryu-readme]. <!-- R-JY-09 R-JY-16 --> Admiralty isolates each task inside its own Git worktree, adds commit trailers, runs a detached verification lane, revokes per-run worker tools on exit, and keeps requested names distinct from observed models [@admiralty-release-status]. <!-- R-AD-03 R-AD-22 -->
>
> **Gaps.** Identity is the central gap: Jeryu phase 0 shares one service account and one token across coding-agent sessions and `Jarvi`, leaving organization-owned bots unclosed [@jeryu-agent-forge]. <!-- R-JY-09 R-OT-01 --> Three workcell sandbox descriptions remain unreconciled, and host production releases stay marked unsigned [@jeryu-workcell] [@jeryu-release-scripts]. <!-- R-JY-08 R-JY-16 --> Admiralty's `trusted_local` excludes a hostile host from its boundary, and general native coding stays unqualified. <!-- R-AD-03 R-AD-22 -->
>
> **Blocker.** B-03 (priority P0: authority, interruption, and recovery). <!-- B-03 -->
>
> **How it closes.** Proposals pending execution: retire the shared account and publish its revocation, qualify an isolated runner, and pass B-03's stop, reconcile, and rollback test. <!-- B-03 -->
