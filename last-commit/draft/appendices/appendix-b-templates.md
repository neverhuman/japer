# Appendix B: Templates {.unnumbered}

Every template in this book is printed in full once here alongside its runnable YAML or JSON schema so teams can copy, validate, and enforce each contract directly. Individual chapters excerpt the fields they need. Each example column and listing uses the constructed Lab order W-17 (`companion/w17-lab/`), so every sample entry is illustrative, uses placeholders where no fixed fact sets an identifier or amount, and is not fleet evidence.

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

**Runnable Contract and Authority Grant YAML (`contract-w17.yaml`).** Copy and adapt this schema as the machine-checked Setpoint and Interlock pair loaded by your planner and harness:

```yaml
contract_id: "W-17"
version: 1
service_date: "2026-07-15"
fixed_clocks:
  event_storage_timezone: "UTC"
  deadline_timezone_rule: "customer_iana_zone"
oracle_ref:
  oracle_id: "protected-oracle-w17"
  path: "tests/sealed/"
  custodian: "product_owner"
  worker_access: "withheld"
groups:
  warn_once_idempotency:
    summary: "Warn once per (export_attempt_id, deadline_revision, subscribed_recipient)."
    verifying_check: "Visible dedup tests + protected revised-deadline oracle."
    check_holder: "product_owner"
  read_only_queue:
    summary: "Export queue is strictly read-only under W-17."
    verifying_check: "Queue snapshot digest invariant + credential refusal."
    check_holder: "product_owner"
stop_and_ask_triggers: ["meaning_of_once_changes", "scope_exceeds_grant"]
observation_window: { required_nights: 14, attribution_threshold: 0.95 }
authority_grant:
  grant_id: "grt-w17-001"
  worker_identity: "svc-w17-notifier-ro"
  expires_utc: "2026-07-16T00:00:00Z"
  touch_read: ["queue:snapshot", "maps:repo", "tests:visible"]
  touch_write_reversible: ["branch:work", "ledger:notifications"]
  touch_irreversible: [{ effect: "sink:notify_once", approver: "product_owner" }]
  spend_cap: { max_units: 50000, unit: "tokens", raised_by: "product_owner" }
  may_not: ["queue:write", "grant:widen", "deploy:release", "oracle:read", "csv:mutate"]
  stop_control_held_by: ["product_owner", "fleet_operator"]
```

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

**Runnable Work Order YAML (`workplan-w17.yaml` leaf schema).** Every leaf linted by `PL001–PL013` declares exclusive write paths, a verbatim contract quote, a tier rationale when above small, and a base-failing acceptance check:

```yaml
workplan_id: "wp-w17-draft-3"
contract_id: "W-17"
grant_id: "grt-w17-001"
budget_cap: { max_tokens: 50000, max_retries_per_leaf: 2 }
forbidden_paths: ["deploy/", "prod/", "tests/sealed/", "contracts/"]
open_blockers: []
required_contract_groups:
  - "read_only_queue"
  - "miss_detection_and_timezone"
  - "warn_once_idempotency"
  - "sink_record_and_reconcile"
  - "non_goals_csv_parity_and_no_deploy"
leaves:
  - id: "W-17-4"
    name: "Warning ledger"
    owner: "fleet_operator"
    outcome: "Enforce warn-once idempotency on the 3-field tuple."
    contract_groups: ["warn_once_idempotency"]
    contract_quote: "Warn once per export_attempt_id, deadline_revision, subscribed_recipient."
    depends_on: []
    owned_write_paths: ["service/notify_ledger.py"]
    read_paths: ["contracts/contract-w17.yaml", "service/models.py"]
    tier: "small"
    context_token_cap: 1500
    is_integration: false
    acceptance_check:
      command: "pytest -q tests/test_service.py -k notify_ledger"
      on_base: "fail"
```

## B.3b Plan Review Checklist {.unnumbered}

Run this semantic checklist after static plan lint passes and before dispatching workers (Chapter 8, Section 8.8). Return defective plans to the planner instead of hand-patching one leaf.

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

Save one compact handoff note whenever an attempt stops, crashes, or escalates so a restarted or replacement worker resumes from settled evidence rather than dead transcripts (Chapter 9, Section 9.9).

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

## B.4c Harness Interlock Hook Spec {.unnumbered}

Deterministic hooks execute outside the model's forward pass at three fixed loop boundaries: before tool dispatch (`pre_tool_use`), after tool execution (`post_tool_use`), and before accepting a worker's completion claim (`pre_stop`, Chapter 9). Every refusal writes a structured event to the execution trace and fails closed on parse error.

```yaml
hook_spec_version: 1
for_grant: "grt-w17-001"
fail_closed_on_error: true
hooks:
  pre_tool_use:
    - id: "enforce-write-scope"
      match_tools: ["file_edit", "file_write", "patch_apply"]
      allow_globs: ["service/notify_ledger.py"]
      deny_globs: ["tests/sealed/**", "contracts/**", "deploy/**"]
      on_violation: "block_and_log"
    - id: "enforce-allowed-commands"
      match_tools: ["run_command"]
      allow_binaries: ["pytest", "git"]
      deny_subcommands: ["git push", "git commit --no-verify"]
      on_violation: "block_and_log"
  post_tool_use:
    - id: "redact-secrets-and-hash-tree"
      match_tools: ["*"]
      redact_patterns: ["AKIA[0-9A-Z]{16}", "Bearer\\s+[A-Za-z0-9._-]+"]
      record_tree_digest: true
      max_output_bytes: 65536
  pre_stop:
    - id: "require-non-empty-diff-and-check"
      require_dirty_or_committed_change: true
      require_independent_check_receipt: true
      allowed_stop_states: ["completed_verified", "blocked", "budget_exhausted", "failed"]
      on_unverified_done: "reject_and_continue_or_escalate"
```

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

**Runnable 4-Field Cryptographically Bound Receipt JSON (`receipt.json`).** The isolated verifier binds `check_digest`, `revision`, `result_hash`, and `runner_signature` (HMAC-SHA256) so dropping or altering any single field fails verification closed (`companion/w17-lab/verification/receipt.py`):

```json
{
  "receipt_version": 1,
  "receipt_id": "rcpt-w17-oracle-0042",
  "check_id": "protected-oracle-w17",
  "check_digest": "sha256:9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08",
  "revision": "c7a4e1092f3b8d6a1e5c4b2f09a8d7e6c5b4a3f2",
  "executed_cases": 18,
  "result": "fail",
  "result_hash": "sha256:4b227777d4dd1fc61c6f884f48641d02b4d121d3fd328cb08b5531fcacdabf8a",
  "verifier_id": "verifier-isolated-prod-01",
  "recorded_at_utc": "2026-07-16T04:12:09Z",
  "runner_signature": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
}
```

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

**Runnable Campaign Card YAML (`campaign-card.yaml`).** Store one card per bounded campaign in the exact nine-field order so nulls, gaming discards, and holds remain inspectable beside wins:

```yaml
campaign_id: "cmp-w17-predictor-001"
objective_and_chooser:
  owner_role: "product_owner"
  goal: "Minimize false late-export alerts while catching 100% of true misses before 10:00 UTC."
  hard_constraints: ["queue_read_only", "csv_bytes_unchanged"]
evaluator_and_tier:
  oracle_ref: "replay-nightly-sealed-v1"
  tier: "screen"
  exploit_guards: ["ban_post_export_timestamps", "sealed_holdout_split"]
algorithm_and_structure:
  method: "bounded_rule_search"
  base_revision: "c7a4e1092f3b8d6a"
  seeds: [20260716, 20260717, 20260718]
budget_and_compute: { max_candidates: 40, unit: "replay_eval", stop_rule: "cap_or_stall" }
equal_budget_control: { method: "random_rule_search", max_candidates: 40 }
result_and_interval: { status: "illustrative_not_evidence", delta_vs_control: "unknown" }
failures_and_discards:
  total_discarded: 39
  gaming_incidents: [{ candidate_id: 19, cause: "read_post_export_timestamp", fix: "locked_clock_cutoff" }]
status_and_boundary: { decision: "hold", ceiling: "screen_only", production_tested: false }
rights_and_provenance: { source_grant: "grant-internal-w17", cleared_for_external: false }
```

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

**Runnable Rights Ledger YAML (`rights-ledger.yaml`).** Tracks all five Dynamic IP generator stack layers using closed action flags `C` (Cleared by written grant), `S` (Scoped/Conditional), and `H` (Hold, fail-closed on missing or withdrawn grants, aligned with `companion/w17-lab/governance/rights_ledger.py`):

```yaml
rights_ledger_version: 1
capability_id: "w17-export-notifier"
legal_notice: "Engineering governance inventory only. Qualified counsel review required."
entries:
  - inventory_id: "INV-W17-01"
    asset_id: "contract_w17"
    layer: "contracts_and_oracles"
    origin: "internal_and_client"
    owner: "product_owner"
    grant_id: "grant-internal-w17"
    grant_status: "active"
    content_digest: "sha256:1111111111111111111111111111111111111111111111111111111111111111"
    actions: { train: "S", retain: "C", transfer: "S", distribute: "H" }
  - inventory_id: "INV-W17-05"
    asset_id: "zone_resolver"
    layer: "traces_weights_and_solvers"
    origin: "third_party_helper"
    owner: "platform_steward"
    grant_id: "grant-tz-helper-v1"
    grant_status: "withdrawn"
    withdrawal_reason: "Simulated grant revocation during clean-room regeneration drill."
    content_digest: "sha256:4141414141414141414141414141414141414141414141414141414141414141"
    actions: { train: "H", retain: "H", transfer: "H", distribute: "H" }
```
