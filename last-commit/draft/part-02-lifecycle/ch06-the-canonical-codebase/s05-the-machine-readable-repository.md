## The Machine-Readable Repository {#sec-6-5}

A canon governs an agent only when the repository answers its opening questions in structured, tool-checked files. Prose guides explain history to new hires. Machine-readable control maps tell both the worker and CI who owns a path, which command verifies it, which directories are generated, and how to fix a red check locally.

### Maps, Generated Zones, and Hermetic Lanes {#sec-6-5-1}

Standard reviewer lists diffuse responsibility when production breaks. An *owner map*{.def} assigns one accountable owner role, backed by a real person, to every path in the tree. An unattended worker cannot message chat for an orphaned module. Treat zero owners (`HLT-003-OWNERLESS-PATH`) and conflicting owners as identical CI failures (Figure 6-4) [@jankurai-github]. <!-- index: owner map -->

![Figure 6-4. Constructed owner map, test map, and generated-zone entry highlighting one ownerless path and one path claimed twice.](../figures/ch06/fig-06-4-owner-and-test-maps.svg){#fig-6-4 alt="Four small panels from a constructed repository. A root file points to three maps. An owner map lists three directories: the first has one owner, the second is flagged as having no owner, and the third as claimed by two owners. A test map routes each directory to a fast lane and a full lane. A generated-zone entry names a directory of generated files, its source, and the command that regenerates it, with the note do not edit by hand."}

Alongside ownership, a *test map*{.def} routes every path to its governing checks, and a *verification lane*{.def} (called a proof lane in Jankurai's CLI) sizes that check bundle to risk [@jankurai-github]. <!-- R-JK-03 --> Editing notification delivery runs notification tests, not unrelated frontend builds. Letting a worker pick its own suite wastes compute or invites false greens. Pin check routing inside `agent/test-map.json`, outside worker discretion. <!-- index: test map; proof lane -->

Below are runnable excerpts modeled on Jankurai's `agent/owner-map.json` and `agent/test-map.json` control files [@jankurai-github]:

```json
// agent/owner-map.json
{
  "workspace": "export-service",
  "owners": {
    "AGENTS.md": "platform-lead",
    "agent/": "platform-lead",
    "contracts/": "product-owner",
    "ops/ci/": "release-eng",
    "src/queue/": "data-eng",
    "src/notifier/": "export-owner",
    "generated/contracts/": "platform-lead"
  }
}
```

```json
// agent/test-map.json
{
  "workspace": "export-service",
  "tests": {
    "AGENTS.md": {
      "command": "jankurai audit . --mode advisory",
      "purpose": "verify agent instruction routing remains audit-visible"
    },
    "src/notifier/": {
      "command": "pytest tests/notifier/ tests/test_csv_parity.py",
      "purpose": "verify warn-once idempotency, sink ledger, and CSV byte parity"
    },
    "generated/contracts/": {
      "command": "ops/ci/check-generated-drift.sh",
      "purpose": "verify generated bindings match source schemas with zero hand edits"
    }
  }
}
```

Compiled schemas look like hand-written source to a file-editing tool. A *generated zone*{.def} pairs an output directory with its source schema and regeneration command so CI rejects manual patches (`HLT-002-GENERATED-MUTATION`) [@jankurai-github]. <!-- index: generated zone --> Pair those maps with hermetic single-command lanes (`ops/ci/*.sh`) and strict locality limits. Keep `AGENTS.md` a short map pointer, colocate files that change together, and cap file size so edits do not reload a 1,500-line module on every turn.[^ch06-ctx] <!-- illustrative --> Flaky tests hit fleets far harder than people, because an unattended loop treats every red exit as a real regression and chases noise across clean modules.

### The Twelve-Field Structured Error Contract {#sec-6-5-2}

Mid-run, an error payload is the only colleague beside the worker. A one-line failure message forces guesses about which file matters, whether retry is safe, and which command rechecks the fix. Jankurai's `finding.schema.json` requires 12 fields (plus routing fields `rule_id`, `owner`, and `lane`) so every violation teaches a worker how to self-repair locally [@jankurai-github]:

```json
{
  "severity": "high",
  "category": "architecture",
  "path": "src/notifier/dispatch.py",
  "problem": "Direct database query detected inside notification transport layer",
  "agent_fix": "Move query into src/storage/notify_ledger.py and inject ledger port",
  "evidence": [
    "src/notifier/dispatch.py:48 imports sqlite3 directly",
    "agent/boundaries.toml restricts db access to src/storage/"
  ],
  "check_id": "db-layer-boundary",
  "hardness": "hard",
  "confidence": 0.96,
  "evidence_kind": "ast-import-scan",
  "rerun_command": "jankurai audit . --changed-fast --changed-from origin/main",
  "fingerprint": "sha256:9f3c7e1a44b2",
  "rule_id": "HLT-006-DIRECT-DB-WRONG-LAYER",
  "owner": "export-owner",
  "lane": "db"
}
```

Each field resolves one operational ambiguity. `hardness: "hard"` tells the harness that score polish elsewhere cannot override this block. `agent_fix` states the exact architectural move, and `evidence` pins the offending line and governing rule. `rerun_command` hands the worker the exact local check to verify its patch, while `fingerprint` separates baseline debt from fresh regressions.[^ch06-ch4-err] On W-17, the same payload contract governs runtime sink timeouts by marking retries unsafe until ledger reconciliation completes. <!-- spine -->

### An End-to-End Audit and Self-Repair Walkthrough {#sec-6-5-3}

Closing the loop takes five commands from repository root [@jankurai-github]. First, run the auditor in advisory mode and emit the posture score, Markdown report, and repair queue:

```bash
jankurai audit . \
  --json target/jankurai/repo-score.json \
  --md target/jankurai/repo-score.md \
  --repair-queue-jsonl target/jankurai/repair-queue.jsonl
```

Second, inspect `target/jankurai/repo-score.json` (schema `1.9.0`), checking the posture score against the default 85-point floor, the `HL3` conformance state, and active hard caps [@jankurai-github]. Third, hand the top record in `repair-queue.jsonl` (carrying the 12-field JSON finding above) to a scoped worker allowed to edit `src/notifier/` and `src/storage/` while locked out of `agent/` maps [@jankurai-github]. Fourth, the worker applies the refactor and executes `rerun_command` locally until the finding clears. Fifth, CI runs `jankurai diff-audit --base-ref origin/main`, confirms zero new hard findings, and ratchets the baseline score upward before merge [@jankurai-github].

[^ch06-ch4-err]: Chapter 4 covers stable error codes across sessions, while here the focus is payload actionability inside one run.
[^ch06-ctx]: Chapter 9 examines how repeated file reads consume the execution context budget.
