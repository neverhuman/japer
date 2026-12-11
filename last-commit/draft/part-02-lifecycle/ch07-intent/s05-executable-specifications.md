## Executable Specifications {#sec-7-5}

Prose intent only binds an unattended loop once every checkable clause compiles down to a runnable command or credential refusal.

### Examples, Properties, and Models {#sec-7-5-1}

Examples check single points, whereas a property asserts an invariant across every input and a reference model provides a small, slow oracle for comparing outputs. As a complete property, W-17's "once" ensures each key heading for a missed deadline triggers one alert, barring duplicates and silence alike. The narrower rule forbidding duplicates passes trivially on a broken service that swallows every alert in silence. Shown fixed examples inside an automated retry loop, a worker can special-case each row without implementing the underlying rule, whereas checking properties against withheld inputs leaves no lookup table to memorize. Below is a compact YAML excerpt shaped like the runnable W-17 contract, pairing outcomes, non-goals, and authority bounds directly with enforcement.

```yaml
contract_id: W-17
outcomes:
  - warn_once_key:
      [export_attempt_id, deadline_revision, subscribed_recipient]
  - lateness_judge: customer_arrival_utc > deadline_utc
non_goals:
  - legacy_csv_bytes: bit_for_bit_unchanged
  - deploy_release: forbidden
authority_grant:
  read: [queue:snapshot, maps:repo, tests:visible]
  write: [branch:work, ledger:notifications]
  may_not: [queue:write, grant:widen, oracle:read, deploy:release]
```

Every block maps straight to a machine check. The `outcomes` lines feed property tests and hidden arrival cases, `non_goals` runs a byte digest against a read-only reference CSV, and `authority_grant` compiles into scoped runtime credentials rather than prompt text. <!-- index: executable specification -->

### What Can Be Executed and What Cannot {#sec-7-5-2}

Clauses a machine can't run fall to a named human judge or go unjudged. Some promises execute as permission blocks, as W-17's queue limit runs through a read-only credential. <!-- spine --> Taste, legal risk, and unwritten customer context defy scripts. Elaine Weyuker called a program "non-testable if either an oracle does not exist" or checking output would take far too long [@weyuker1982]. When a worker emits such output at scale, its named judge may be the sole human reader, leaving work with no oracle open as GAP-03. <!-- GAP-03 --> Mark every line executable or assign a named judge. <!-- index: GAP-03 -->

### Keeping the Specification and the System from Drifting {#sec-7-5-3}

Checks run from memory drift rapidly away from regenerated code. Wire every executable clause into your repository gate alongside a schema version so every submission runs it automatically. When a field gets renamed, a live check referencing the old schema breaks loudly on that commit, while a deleted check leaves silent drift. Record the exact trigger that invalidates each line right beside it.
