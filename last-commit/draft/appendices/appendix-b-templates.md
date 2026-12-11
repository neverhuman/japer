<!-- Provisional Wave 5 draft (agy / Gemini, based on docs/12-front-back.md at 40a534e); introduces no new argument; regenerate/verify after all 21 chapters freeze. -->

# Appendix B: Templates {.unnumbered}

Every template in this book is printed in full once here, and individual chapters excerpt the lines they need. Each example column uses the constructed Lab order W-17, so every sample entry is illustrative, uses brace placeholders where no fixed fact sets an identifier or amount, and is not evidence.

## B.1 Contract {.unnumbered}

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

Serves Chapters 15 to 16 (provisional pending Ch 16 freeze, when row order reconciles with Section 16.2). Exactly nine data rows.

Table: Table B-8. Nine-row campaign card template (Chapters 15 to 16).

| Field | Guidance / blank entry | Example line (The Lab, constructed: W-17) |
| ------------------------ | --------------------------- | ------------------------------ |
| Campaign name, date, owner | ID, date UTC, owner role | W-17 rule search, {date UTC}, platform lead |
| Objective and fixed metric | Target, unit, frozen metric | Warning accuracy (unchanged tuple rule) |
| Fixed evaluator, game-check | Oracle, tier (screen, report, physical), exploit check | Protected replay (screen), revision check |
| Equal-budget control | Unsearched baseline, same cap | Baseline W-17 rule, equal budget |
| Search budget, stopping rule | Max evals, unit, halt rule | {N} evals (unset), stop at cap or stall |
| Starting state / seed pin | Base SHA, method, seed pin | Gated rule {base SHA}, seeds {id} |
| Result versus control | Denominator, interval, null or negative outcome rule | Illustrative (not evidence). Blank if uncleared |
| Independent confirmation and artifacts | Replay receipt, provenance, artifact links | Search record {id}, replay pending |
| Disposition, failures, limits | Keep, hold, or discard, failures, limits | Hold. One candidate gamed evaluator, discarded |

## B.9 Asset and Rights Inventory [COUNSEL] {.unnumbered}

Serves Chapter 20. Legal rows require review by qualified counsel across relevant jurisdictions [COUNSEL].

Table: Table B-9. Asset and rights inventory template [COUNSEL] (Chapter 20).

| Field | Guidance / blank entry | Example line (The Lab, constructed: W-17) |
| ------------------------ | --------------------------- | ------------------------------ |
| Inventory ID | ID in the asset stack | INV-W17-{n} (on lineage graph) |
| Asset / generator description | Class, version, rebuild role | W-17 generator (contract, oracle, rules, evals) |
| Source inputs, license, provenance | Origin, license, trace ID | Internal maps, third-party data grant {id} |
| Human authorship and contribution [COUNSEL] | Roles, decisions, review trail | Product owner wrote contract and "once" [COUNSEL] |
| Third-party / training-data / model terms [COUNSEL] | License, retention, output rights | Checkpoint data grant pending check [COUNSEL] |
| Confidentiality / trade-secret class [COUNSEL] | Access tier, secrecy controls | Restricted internal. Oracle isolated [COUNSEL] |
| Authority grants to regenerate | B.2 grant IDs for rebuild | Source read, clean build, verifier grants |
| Last regeneration drill date | Date UTC, report, or not run | {date UTC}, deadline changed, grant cut (constructed) |
| Accountable owner | Role answering for rights | Product owner (counsel on flagged rows) |
