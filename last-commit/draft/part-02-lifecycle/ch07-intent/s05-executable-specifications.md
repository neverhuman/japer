## Executable Specifications {#sec-7-5}

Prose intent binds an unattended worker only after every checkable clause compiles into a runnable check or a credential refusal.

### Examples, Properties, and Models {#sec-7-5-1}

Fixed examples test single points, properties enforce invariants across wide input spaces, and reference models supply a small, slow oracle for cross-checking outputs. On W-17, forbidding duplicate alerts passes trivially on a broken service that swallows every warning, so the complete property requires one timely warning per late tuple while penalizing missed catches and false alerts alike.

Compare a typical vague prompt against an executable YAML contract for W-17. The prompt leaves lead time, look-ahead leakage, alert noise, key resets, and credential scope entirely to worker guesswork:

```text
# BAD: Vague Prompt (worker guesses every operational boundary)
"Add late-export warnings for W-17. Warn operators once before
 exports miss the 06:00 deadline. Don't mess with the queue or
 break the existing CSV export."
```

Now read the executable contract that locks all five forecasting bounds, the deduplication tuple, byte parity, and runtime authority into machine-enforced checks:

```yaml
# GOOD: Executable YAML Contract (machine-checked & credential-enforced)
contract_id: W-17
forecast_contract:
  min_lead_time_minutes: 30        # actionable window before 06:00 cutoff
  inputs_allowed: [queue_depth_t, prior_durations_t, dep_health_t]
  lookahead_forbidden: true        # strictly observable at prediction time
  scoring: { utility: timely_catch_rate, max_false_alert_rate: 0.05 }
  evaluation_split: temporal_forward_replay
outcomes:
  - lateness_judge: customer_arrival_utc > deadline_utc
  - warn_once_key: [export_attempt_id, deadline_revision, subscribed_recipient]
non_goals:
  - legacy_csv_bytes: bit_for_bit_unchanged
authority_grant:
  read: [queue:snapshot_redacted, maps:repo, tests:visible]
  write: [branch:work, ledger:notifications]
  external_effects: { sink: alert_once_with_reconciliation }
  forbidden: [queue:write, pii:raw_export, grant:widen, deploy:release]
```

Every line compiles straight to enforcement. Forecast clauses feed temporal replay tests that verify causal prediction-time inputs and false-alert budgets, `non_goals` runs a byte digest against a protected CSV reference, and `authority_grant` compiles into scoped runtime credentials rather than prompt prose. <!-- index: executable specification -->

### What Can Be Executed and What Cannot {#sec-7-5-2}

Clauses no machine can check go to a named human judge or remain unjudged. Elaine Weyuker defined a program as "non-testable if either an oracle does not exist" or checking output is impractical [@weyuker1982]. Taste, legal exposure, and novel product tradeoffs stay human, leaving oracle-free classes tracked as GAP-03. <!-- GAP-03 --> Mark every clause executable or assign a named judge. <!-- index: GAP-03 -->

### Keeping the Specification and the System from Drifting {#sec-7-5-3}

Checks held outside the gate drift fast from regenerated code. Wire every executable clause into CI with its schema version and invalidation trigger so schema changes fail loudly instead of silently passing obsolete assumptions.
