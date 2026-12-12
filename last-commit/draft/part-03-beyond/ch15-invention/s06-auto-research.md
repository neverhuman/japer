## Auto Research {#sec-15-6}

Swap single-patch candidates for bounded experiments, and an invention loop becomes automated research. *Auto research*{.def} is an invention loop whose unit of generation, evaluation, selection, and archive logging is a bounded experiment. <!-- spine --> Real software depends on coupled edits across files and flags: pairing an optimizer schedule with gradient clipping, or adjusting linked garbage-collector thresholds together, behaves differently from turning one knob alone. Each trial logs a hypothesis, code diff, trace, keep-or-reset verdict, and output metric. Chapter 13 covers the eval packs and trace logs sustaining that archive. Calling the loop research grants zero exemption from fixed budgets or random controls.

Closed-loop automated experimentation dates back to Robot Scientist Adam in 2009, which ran autonomous yeast-metabolism hypotheses and confirmed winners in manual wet-lab trials [@king2009]. <!-- spine --> In 2026, software surveys and agent blueprints mapped those research stages onto coding harnesses with persistent experiment graphs [@tie2026-autoresearch-survey; @kong2026-autoresearch-roadmap; @xin2026-eurekagent; @farahbakhsh2026-agentdiscover]. <!-- X-08 X-09 X-10 --> The cleanest minimal template arrived in Andrej Karpathy's March 2026 `autoresearch` repository: one editable training file, one fixed prep-and-eval script, one short instruction file, and five minutes of "wall clock training time, excluding startup/compilation" [@karpathy2026; @karpathy2026-autoresearch]. <!-- X-07 --> Better `val_bpb` keeps the commit, equal or worse runs call `git reset` to roll back, and every trial appends to untracked `results.tsv` [@karpathy2026; @karpathy2026-autoresearch]. <!-- X-07 -->

You can adapt Karpathy's four-file loop for overnight software optimization on Monday morning, provided you wrap two external hard locks around it. Prompt instructions cannot stop a shell-equipped agent from editing `prepare.py` or inspecting sibling Git refs, and no random control ships built in. Mount the evaluator read-only inside a network-isolated container, pair an equal-budget random arm, and open a witness-backed pull request by 08:00 without auto-merging [@karpathy2026; @askarbekuly2026]. <!-- X-07 GAP-13 --> Figure 15-5 shows those hardening wrappers around the four-file skeleton, and Listing 15-1 turns them into a runnable nightly loop. <!-- X-07 illustrative -->

![Figure 15-5. The four-file layout of the March 2026 public auto-research repository inside the external evaluator isolation and random-search control wrappers.](../figures/ch15/fig-15-5-honest-research-loop.svg){#fig-15-5 alt="Two-zone architectural diagram. An inner solid white box labeled Public four-file loop shape, March 2026, links an instruction file marked read-only text to a coding agent, an editable training file marked write, a fixed 5-minute clock excluding startup, and a fixed prep and eval file with a dashed gray border marked policy read-only. A decision node asks Metric better, sending Yes to Keep commit and No to Reset to prior commit, with both writing to an untracked run log. An outer dashed accent enclosure labeled Added hardening for an honest loop adds two wrapper boxes below: OS or container read-only mount pointing up to the eval file, and a parallel equal-budget random-search control arm."}

<!-- X-07 --> <!-- index: auto research; Karpathy autoresearch -->

```{#lst-15-1 .yaml caption="Listing 15-1. Nightly Autonomous Innovation Loop Configuration (nightly-innovation.yaml)."}
# nightly-innovation.yaml: bounded overnight software optimization loop
campaign:
  id: cache-eviction-nightly
  owner: staff-storage-oncall
  branch: innovation/cache-eviction-nightly
  mutable_paths:
    - src/cache/eviction_policy.rs

evaluator:
  container_image: eval-cache-pinned:2026-12
  mount_mode: read-only
  network: none
  script_sha256: 9f4c2e1b8a7d0f6e3c5b1a4d8e2f7c9a6b0d3e5f1a8c4b2d7e9f0a3c6b1d4e8a
  held_out_trace: /eval/traces/prod_replay_holdout_v4.zst
  metric: p99_read_latency_ms
  direction: minimize
  hard_gates:
    - zero_corrupted_reads
    - max_rss_mib <= 512
    - unit_and_property_suite == pass

budget:
  wall_clock_minutes: 240
  max_evaluations_per_arm: 60
  max_token_usd: 15.00
  control_arm:
    strategy: equal_budget_random
    grammar: src/cache/policy_grammar.yaml
    matched_evaluations: 60

archive:
  store_discards: true
  record_fields: [diff, seed, metric, hard_gate_receipts, exit_code]
  isolate_worktrees_per_trial: true

promotion:
  require_beats_control_margin: true
  open_pr_by_utc: "08:00"
  attach_artifacts: [campaign_card, discard_summary, merge_witness_receipts]
  auto_merge: false
```
