## Executable Specifications {#sec-7-5}

Prose intent binds an unattended worker only after every checkable clause compiles into a runnable check or a credential refusal. Fixed examples test single points, properties enforce invariants across input spaces, and reference models supply a small, slow oracle for cross-checking outputs. On W-17, banning duplicate alerts passes trivially on a broken service that swallows every alert. The complete property therefore requires one timely warning per late tuple while bounding missed catches and false alerts alike.

Compare a typical vague prompt against the runnable YAML contract in `companion/w17-lab/contracts/contract-w17.yaml`. <!-- illustrative --> The vague prompt leaves time zones, look-ahead leakage, deduplication resets, sink reconciliation, and credential scope entirely to worker guesswork:

```text
# BAD: Vague Prompt (worker guesses every operational boundary)
"Add late-export warnings for W-17. Warn operators once before
 exports miss the 06:00 deadline. Don't mess with the queue or
 break the existing CSV export."
```

Now read Listing 7-1, drawn directly from `companion/w17-lab/contracts/contract-w17.yaml`, locking fixed clocks, the sealed oracle reference, all five obligation groups, stop triggers, the 14-night observation window, and the signed authority grant into machine-checked YAML: <!-- illustrative -->

```{#lst-7-1 .yaml caption="Listing 7-1. Executable Contract (contract-w17.yaml)."}
# GOOD: Executable Contract (companion/w17-lab/contracts/contract-w17.yaml)
contract_id: W-17
version: 1
title: "Six O'Clock Customer Export Service"
service_date: "2026-07-15"

fixed_clocks:
  event_storage_timezone: UTC
  deadline_timezone_rule: customer_iana_zone
  opening_example:
    customer_tz: "America/New_York"
    deadline_local: "06:00"
    deadline_utc: "2026-07-15T10:00:00Z"
    warning_decision_utc: "2026-07-15T09:40:00Z"
    job_green_utc: "2026-07-15T09:58:00Z"
    customer_arrival_utc: "2026-07-15T10:07:00Z"

oracle_ref:
  oracle_id: "protected-oracle-w17"
  path: "tests/sealed/"
  custodian: "product_owner"
  worker_access: "withheld"

groups:
  read_only_queue:
    summary: "Queue is strictly read-only; refuse any mutation or pause."
    verifying_check: "Queue snapshot digest invariant + credential refusal."
  miss_detection_and_timezone:
    summary: "Judge lateness by predicted customer arrival in customer IANA zone."
    verifying_check: "Cross-zone unit suites + protected oracle hidden cases."
  warn_once_idempotency:
    summary: "Warn once per (export_attempt_id, deadline_revision, subscribed_recipient)."
    verifying_check: "Deduplication and non-reset tests + revised-deadline oracle."
  sink_record_and_reconcile:
    summary: "Single sink; log pending before send and reconcile unknown_outcome."
    verifying_check: "Sink reconciliation tests + unconfirmed-delivery oracle."
  non_goals_csv_parity_and_no_deploy:
    summary: "Legacy CSV bytes bit-for-bit identical; refuse deploy actions."
    verifying_check: "Immutable CSV byte comparison + deploy credential refusal."

stop_and_ask_triggers:
  - "Any request altering the meaning of 'once' or the deduplication tuple."
  - "Any task requiring scope, credentials, or deploy authority outside grant."

observation_window: { required_nights: 14, attribution_completeness_threshold: 0.95 }
signer: { role: "product_owner", signed_at_utc: "2026-07-15T00:00:00Z" }

authority_grant:
  grant_id: "grt-w17-001"
  worker_identity: "svc-w17-notifier-ro"
  expires_utc: "2026-07-16T00:00:00Z"
  touch_read: ["queue:snapshot", "maps:repo", "tests:visible"]
  touch_write_reversible: ["branch:work", "ledger:notifications"]
  touch_irreversible: [{ effect: "sink:notify_once", approver: "product_owner" }]
  spend_cap: { max_units: 50000, unit: "tokens", raised_by: "product_owner" }
  may_not: ["queue:write", "queue:pause", "grant:widen", "deploy:release",
            "oracle:read", "oracle:write", "csv:mutate", "voice:escalate_grant"]
  stop_control_held_by: ["product_owner", "fleet_operator"]
```

Every section compiles straight into runtime enforcement: `oracle_ref` points CI to the withheld suite, `groups` drives workplan coverage in Chapter 8, and `authority_grant` compiles into scoped runtime credentials rather than prompt prose. <!-- index: executable specification -->

Clauses no machine can check go to a named human judge or remain explicitly unjudged. Elaine Weyuker defined a program as "non-testable if either an oracle does not exist" or checking output is impractical [@weyuker1982]. Taste, legal exposure, and novel product tradeoffs stay human, and every clause must either compile to a check or name its human judge. <!-- GAP-03 --> <!-- index: GAP-03 --> Finally, checks held outside the gate drift fast from regenerated code. Wire every executable clause into CI with its schema version and invalidation trigger so schema shifts fail loudly rather than passing obsolete assumptions.
