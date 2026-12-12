## Identity {#sec-19-5}

Every downstream control depends on knowing which machine acted, so give each worker its own revocable identity.

### One Identity per Agent {#sec-19-5-1}

Assign every non-human worker a dedicated principal separate from your personal login because audit trails, scoped grants, and selective revocation join on actor identity. <!-- spine --> Figure 19-3 contrasts a collapsed shared account against separated identity, authority, and accountability. Short-lived per-role tokens protect maintainer logins while adding broker rotation upkeep. <!-- illustrative -->

![Figure 19-3. Comparison between a collapsed shared-account pattern and a separated design linking distinct agent identity, bounded authority, and one accountable human.](../figures/ch19/fig-19-3-identity-authority-accountability.svg){#fig-19-3 alt="Two stacked horizontal comparison panels. The top shaded panel, tagged X for collapsed pattern, shows Session A, Session B, and another service feeding into one hatched box labeled shared service account plus one standing token plus self-reachable scope, pointing to three failure cards: log cannot tell actors apart, revoking halts all work, and name on change is nominal. The bottom white panel, tagged OK for separated pattern, shows three solid linked boxes from left to right. Box 1, Identity, holds a unique per-agent or per-session principal with requested model and served model logged separately. Box 2, Authority, holds a scoped action list, hard expiry, independent stop, and a rule that a worker never submits approval. Box 3, Accountable human, highlighted with a dark accent header, names one person per change and lists knowledge, power, and time. A bottom bracket joins all three boxes as linked in the accountability ledger for every accepted change."}

<!-- spine -->

### Why a Shared Account Defeats Everything After It {#sec-19-5-2}

Reusing one credential collapses attribution and selective revocation because logs record the shared bucket instead of the caller (GAP-06). <!-- GAP-06 B-03 --> In Chapter 12's reference forge, Jeryu's phase 0 setup still shares one service account and token across coding-agent sessions and an unspecified sharer `Jarvi`, leaving per-agent bots open [@jeryu-agent-forge]. <!-- R-JY-09 R-OT-01 -->

### Requested Model and Served Model {#sec-19-5-3}

Log requested model and observed served model separately because proxy failover and silent endpoint updates decouple the two. As Admiralty's release record puts it, "requested names are not observations" [@admiralty-release-status]. <!-- R-AD-22 --> Flagging unknown served fields catches silent routing swaps, while strict pinning trades away automatic failover. <!-- illustrative --> <!-- index: agent identity; shared service account; requested model; served model; GAP-06; Engine Room; B-03 -->

> **Engine Room.** **Field reference:** Separated worker execution and human-only merge approval (Jeryu and Admiralty records, read December 2026) [@jeryu-agent-forge] [@admiralty-harness]. <!-- R-JY-08 R-JY-09 R-AD-03 --> **What it is.** A forge-and-harness architecture isolating each task in its own Git worktree with commit trailers, detached verification, exit-time tool revocation, and human-only merge approvals [@admiralty-release-status] [@jeryu-readme]. <!-- R-JY-09 R-AD-03 --> **Wins.** Workers cannot submit approvals or switch identity, release installers enforce zero-default `cosign` checks, and requested versus served models stay distinct [@jeryu-readme] [@admiralty-release-status]. <!-- R-JY-09 R-JY-16 R-AD-22 --> **Gaps.** Open Edge: Jeryu phase 0 still shares one service account across sessions and host releases remain unsigned, while Admiralty's `trusted_local` profile excludes hostile hosts [@jeryu-agent-forge] [@admiralty-release-status]. <!-- R-JY-09 R-JY-16 R-AD-03 --> **Blocker.** Retiring the shared service account and passing mid-run stop, reconciliation, and rollback tests remain open. <!-- B-03 --> **How it closes.** Issuing per-worker principals, qualifying VM isolation, and clearing live stop-and-reconcile tests closes the gate. <!-- B-03 -->
