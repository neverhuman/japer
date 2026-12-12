# Appendix B: Templates {.unnumbered}

Every template in this book is printed in full once here, and individual chapters excerpt the lines they need. Each example column uses the constructed Lab order W-17, so every sample entry is illustrative, uses brace placeholders where no fixed fact sets an identifier or amount, and is not evidence.

## B.1 Contract {.unnumbered}

<!-- index: contract template -->

Table: Table B-1. Contract template (Chapters 2 and 7, see Figure 7-2).

| Field | Guidance / blank entry | Example line (The Lab, constructed: W-17) |
| ------------------------ | --------------------------- | ------------------------------ |
| Contract ID and request | Unique ID and plain request | W-17, three deadline-warning sentences |
| Outcomes | Results and key definitions | Flag missed arrivals. Warn once per `export_attempt_id`, `deadline_revision` (real change only), `subscribed_recipient`. Queue read-only |
| Constraints | Clock, state, retry rules | UTC event times, customer-zone deadline. Reconcile unconfirmed sink deliveries |
| Non-goals | Surfaces left untouched | Leave legacy CSV export bytes unchanged. Do not deploy |
| Stop-and-ask triggers | Halts needing sign-off | Meaning of "once" changes, or scope exceeds grant |
| Oracle reference | Check suite ID and holder | Protected oracle {id}, product owner holds (worker: visible tests) |
| Authority-grant reference | Signed B.2 grant ID | Grant {id}, read-only queue, one notification sink |
| Signer | Accountable role, date UTC | Product owner, {YYYY-MM-DD} UTC |

## B.2 Authority Grant {.unnumbered}

<!-- index: authority grant template -->

Table: Table B-2. Authority grant template, verbatim match to Figure 7-4 (Chapters 7 and 19).

| Field | Guidance / blank entry | Example line (The Lab, constructed: W-17) |
| ------------------------ | --------------------------- | ------------------------------ |
| 1. Authority grant | Grant ID and revision | Grant {id}, revision 1 |
| 2. For contract / Signed by | Contract ID / issuer role | Contract W-17 / Product owner |
| 3. Worker identity / Ends | Credential ID / expiry UTC | {worker ID} / {expiry UTC} |
| 4. Touch, read | Read scopes (no oracle) | Queue (read-only), maps, visible tests |
| 5. Touch, write that can be undone | Reversible write scopes | Work branch, notification ledger |
| 6. Touch, effects that cannot be undone / Who approves each | Own line: effect / approver | One runtime sink, no deploy / Product owner |
| 7. Spend: cap / Unit / Who may raise it | Max / unit / raising role | {cap} (unset) / {unit} / Product owner |
| 8. Decide without asking | Choices inside bounds | Method inside W-17 constraints |
| 9. May not | Credential-enforced bans | Write queue, widen grant, deploy (even by voice) |
| 10. Stop and ask when | Pause triggers | "Once" changes, or needs extra scope |
| 11. Stop control held by | Role able to halt or revoke | Product owner, fleet operator |
| 12. Signature | Signer role, timestamp UTC | Product owner, {timestamp UTC} |

## B.3 Work Order {.unnumbered}

<!-- index: workplan template; work order template -->

Table: Table B-3. Work order template: one outcome, owner, writer per path, and check (Chapters 8 and 10).

| Field | Guidance / blank entry | Example line (The Lab, constructed: W-17) |
| ------------------------ | --------------------------- | ------------------------------ |
| Order / leaf ID | Leaf ID and starting tier | W-17 leaf {n} of seven, cheapest tier |
| Parent contract | B.1 contract and grant ID | Contract W-17, grant {id} |
| Outcome and owner | Single result and role | Predict missed arrivals. Fleet operator |
| Inputs | Pinned starting artifacts | Contract excerpt, maps, {base SHA} |
| Allowed paths / write scope | Exclusive writable paths | `notifier/predictor/` only |
| Check / oracle ref | Visible check, oracle ref | Visible suite {id}. Oracle withheld |
| Retry and spend cap | Max failures, leaf budget | Two objective failures, {leaf cap} |
| Escalation target | Next tier or human role | One tier up, or human if declined |
| Rollback note | Discard incomplete work | Drop unmerged leaf branch |

## B.3b Plan Review Checklist {.unnumbered}

Run this semantic checklist after static plan lint passes and before dispatching workers (Chapter 8, Section 8.8.2). Return defective plans to the planner instead of hand-patching one leaf.

Table: Table B-3b. Plan review checklist template (Chapter 8).

| Check | Question answered before sign-off | Example line (The Lab, constructed: W-17) |
| ------------------------ | ------------------------------------------ | ----------------------------------------- |
| Contract coverage | Does every contract line map to an owned leaf? | All three W-17 obligations and CSV parity covered across seven leaves |
| Cross-leaf units and clocks | Are time zones, units, and formats explicit across edges? | Rejected draft 3 for treating customer deadlines as UTC without zone conversion |
| Hidden shared state | Could parallel leaves collide on a table, queue, or flag? | Queue strictly read-only. Notification ledger owned by one leaf |
| Base-failing checks | Would each declared leaf check fail on unmodified base code? | Confirmed each of seven checks fails on base commit {base SHA} |
| Unchanged surfaces | Are non-goals and protected files excluded from write scopes? | Legacy CSV generator paths blocked by write scope and parity check |
| Tier and escalation clarity | Do non-small leaves state a rationale, and did planner avoid guessing? | Six leaves on small tier, integration leaf on mid tier with written rationale |
| Sign-off and rollback | Who approves dispatch, and where does integration revert? | Fleet operator sign-off, {YYYY-MM-DD} UTC. Drop unmerged integration branch |

## B.4 Context Manifest {.unnumbered}

Table: Table B-4. Context manifest template pinning what one worker run saw (Chapter 9).

| Field | Guidance / blank entry | Example line (The Lab, constructed: W-17) |
| ------------------------ | --------------------------- | ------------------------------ |
| Session / leaf ID | Run ID tied to one leaf | Run {id}, W-17 predictor leaf |
| Repository revision pinned | Exact base commit SHA | {base SHA} (clean worktree) |
| Files loaded | Loaded maps, code, tests | Contract excerpt, owner and test maps, visible tests |
| Files withheld | Oracles, secrets, cuts | Protected oracle, queue write keys |
| Policy / standard version | Canon and harness version | Canon {ver}, harness rules {ver} |
| Tool grants attached | Tools and B.2 grant ID | Read, edit leaf, run tests, grant {id} |
| Token budget cap | Context and turn ceiling | {cap} tokens max (none printed) |
| Manifest digest | Hash of serialized list | sha256:{digest} (never hand-typed) |

## B.4b Handoff Note {.unnumbered}

Save one compact handoff note whenever an attempt stops, crashes, or escalates so a restarted or replacement worker resumes from settled evidence rather than dead transcripts (Chapter 9, Section 9.9.2).

Table: Table B-4b. Handoff note template for restart, escalation, and replacement recovery (Chapter 9).

| Field | Guidance / blank entry | Example line (The Lab, constructed: W-17) |
| ------------------------ | ------------------------------------------ | ----------------------------------------- |
| Leaf and attempt ID | Order/leaf ID, prior and next attempt | W-17 predictor leaf, attempt 1 to attempt 2 |
| Stop reason and grant status | Declared stop or crash, old grant revoked | Host process killed mid-task. Grant {id-1} revoked |
| Last failing command | Exact command that failed or halted | `pytest tests/test_predictor.py -q` |
| Bounded output tail | Last 30 to 80 lines of command output | 42-line assertion tail on customer-zone cutoff check |
| Uncertain external receipts | Unconfirmed side effects and settlement | Notification-ledger draft marked uncertain and reconciled before retry |
| Preserved state | Accepted files or commit kept intact | Clean base {base SHA} plus verified diff on `service/predictor.py` |
| Next worker instruction | Concrete next step and fresh B.2 grant | Read handoff first under fresh grant {id-2}, finish cutoff fix, re-run checks |

## B.5 Verification Receipt {.unnumbered}

Table: Table B-5. Verification receipt template issued by an isolated verifier (Chapter 11).

| Field | Guidance / blank entry | Example line (The Lab, constructed: W-17) |
| ------------------------ | --------------------------- | ------------------------------ |
| Receipt ID | Unique stored record ID | Receipt {id}, on merge witness |
| Candidate revision SHA | Exact tree digest tested | {candidate SHA} (never hand-typed) |
| Base revision SHA | Target parent commit SHA | {base SHA} (must match head) |
| Contract / oracle version | Pinned contract and suite | Contract W-17, oracle {ver} |
| Command / suite executed | Check command and scope | Protected oracle (revised deadlines) |
| Exit verdict | Closed set: pass, fail, error, blocked, skipped | `fail` (no warning on revised deadline) |
| Environment pin | Image, runtime, clock pin | Image sha256:{digest}, UTC clock |
| Issuer identity | Isolated verifier ID | Pinned verifier {id}, not worker |
| Timestamp UTC | Completion time, UTC | {YYYY-MM-DD HH:MM UTC} |

## B.5b Merge Witness {.unnumbered}

Emit one stored merge witness per candidate revision to turn isolated receipts into a single deterministic merge decision under hard caps (Chapter 11, Section 11.5). <!-- index: merge witness template -->

Table: Table B-5b. Merge witness template (Chapter 11, see Figure 11-4).

| Field | Guidance / blank entry | Example line (The Lab, constructed: W-17) |
| ------------------------ | ------------------------------------------ | ----------------------------------------- |
| Witness ID | Unique stored witness record ID | Witness {id} |
| Target head / candidate SHA | Exact base head and candidate revision | Head {base SHA} / candidate {candidate SHA} |
| Receipts evaluated | Pinned B.5 receipt IDs and verdicts | Audit pass, visible suite pass, protected oracle `fail` |
| Posture score (non-gating) | Reported quality posture, never a vote | Static audit 88 of 100 (informational only) |
| Hard caps triggered | Any non-compensable rule breached | Required protected-oracle receipt failed |
| Closed decision | `pass`, `review`, `block`, `ratchet_fail`, or `release_fail` | `block` (routed back to Execution) |
| Authorized issuer and time | Verifier or human role, UTC timestamp | Pinned merge gate {id}, {YYYY-MM-DD HH:MM UTC} |

## B.6 Release Record {.unnumbered}

Table: Table B-6. Release record template joining revision to runtime logs (Chapter 12).

| Field | Guidance / blank entry | Example line (The Lab, constructed: W-17) |
| ------------------------ | --------------------------- | ------------------------------ |
| Release ID | Record ID, release digest | W-17-{n}, digest sha256:{release} |
| Gated merged head SHA | Exact gated merge commit | {merged head SHA} (post-fix head) |
| Linked witness / receipts | Witness, passing receipts | Witness {id}, oracle and tests pass |
| Artifact digest | Build and config digests | Build sha256:{bin}, config sha256:{cfg} |
| Deployer / approver | Human authorizing release | Release operator (human gate) |
| Rollout window | Activation UTC and steps | {start} to {end} UTC, auto-hold |
| Observation window duration | Length before closing | 14 nightly cycles (pending until end) |
| Rehearsed rollback target | Prior digest, drill ref | Prior sha256:{prev}, receipt {id} |

## B.7 Compatibility Matrix {.unnumbered}

Table: Table B-7. Compatibility matrix row template, one row per surface (Chapter 12).

| Field | Guidance / blank entry | Example line (The Lab, constructed: W-17) |
| ------------------------ | --------------------------- | ------------------------------ |
| Surface / contract boundary | Endpoint or contract | Nightly queue read endpoint |
| Pinned provider revision | Server version or SHA | Queue service rev {provider SHA} |
| Tested client version | Pinned consumer release | W-17 service {release digest} |
| Method / behavior status | supported, partial, unsupported, unknown, intentionally different | `supported` (writes: `intentionally different`, refused) |
| Test receipt ref | Stored B.5 receipt ID | Receipt {id} (keep unsupported in count) |
| Last verified date UTC | Date last executed, UTC | {YYYY-MM-DD} UTC |
| Known gap / owner | Open gap and named role | Legacy queue client (Chapter 6). Platform lead |

## B.8 Campaign Card {.unnumbered}

Serves Chapters 15 and 16 in the exact nine-field order established in Section 16.2 (Table 16-1). <!-- index: campaign card template -->

Table: Table B-8. Nine-row campaign card template (Chapters 15 and 16).

| Field | Guidance / blank entry | Example line (The Lab, constructed: W-17) |
| ------------------------ | --------------------------- | ------------------------------ |
| 1. Objective and chooser | Goal, unit, and accountable requester | Product owner: warn once per late-risk tuple before 10:00 UTC, queue read-only |
| 2. Evaluator and tier | Frozen oracle, tier (screen, report, physical), exploit check | Held-out nightly replay (screen tier), post-export leakage check |
| 3. Algorithm and structure | Search loop, starting state, seed pin | Rule search over warning triggers from gated {base SHA}, seeds {id} |
| 4. Budget and compute | Evaluation cap, unit, stopping rule | 40 candidate triggers max, halt on cap or stall |
| 5. Equal-budget control | Unsearched or random baseline at identical budget | Random trigger search capped at 40 candidates |
| 6. Result and interval | Denominator, interval, null or negative outcome rule | Illustrative (not evidence). Blank if uncleared, baseline kept on null |
| 7. Failures and discards | Count and causes of rejected or gaming candidates | 1 candidate read post-export timestamp, discarded and evaluator repaired |
| 8. Status and boundary | Keep, hold, or discard, tier ceiling, scope limits | Screen-qualified hold awaiting release gate, not production tested |
| 9. Rights and provenance | Source licenses, lineage links, open clearances | Internal synthetic telemetry under read-only grant, constructed |

## B.9 Asset and Rights Inventory {.unnumbered}

<!-- COUNSEL -->
<!-- index: asset and rights inventory; regeneration drill dossier -->

*Legal-scope note (Chapter 20).* This template is an engineering governance inventory for tracking provenance, lineage, and permissions across generated assets. It is not legal advice. Every team should have qualified counsel review authorship, training-data, model-terms, confidentiality, and transfer rights across applicable jurisdictions before relying on an inventory for external reuse or distribution.

Table: Table B-9. Asset and rights inventory template (Chapter 20).

| Field | Guidance / blank entry | Example line (The Lab, constructed: W-17) |
| ------------------------ | --------------------------- | ------------------------------ |
| Inventory ID | ID in the asset stack | INV-W17-{n} (on lineage graph) |
| Asset / generator description | Class, version, rebuild role | W-17 generator (contract, oracle, rules, evals) |
| Source inputs, license, provenance | Origin, license, trace ID | Internal maps, third-party data grant {id} |
| Human authorship and contribution | Roles, decisions, review trail (counsel review required) | Product owner wrote contract and "once" |
| Third-party, training-data, and model terms | License, retention, output rights (counsel review required) | Checkpoint data grant pending legal sign-off |
| Confidentiality and trade-secret class | Access tier, secrecy controls (counsel review required) | Restricted internal. Oracle isolated |
| Authority grants to regenerate | B.2 grant IDs for rebuild | Source read, clean build, verifier grants |
| Last regeneration drill date | Date UTC, report, or not run | {date UTC}, deadline changed, grant cut (constructed) |
| Accountable owner | Role answering for rights | Product owner (counsel on legal rows) |
