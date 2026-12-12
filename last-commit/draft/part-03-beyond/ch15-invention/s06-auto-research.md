## Auto Research {#sec-15-6}

Swap single-patch candidates for bounded experiments, and an invention loop becomes automated research.

Suppose a weekend traffic trace suggests that the cache is evicting hot entries too soon. Give the overnight search one decision to prepare for the morning reviewer. This illustrative work order fits beside the code under test.

```yaml
target: cache_eviction_policy
objective: fewer_backend_reads
constraints: [same_memory_cap, preserve_responses]
compare: [current_policy, equal_budget_random_search]
budget: {candidates_per_search: 64}
selection: development_trace
final_judge: sealed_replay_on_later_trace
on_win: open_review_with_costs_and_witness
on_loss: archive_card_and_keep_current_policy
```

At 08:00 the reviewer should be able to see a loss as easily as a win. <!-- illustrative --> If the later trace is opened to tune a candidate, retire it as a final judge and obtain fresh held-out traffic before making the claim.

### From Invention Loops to Research Loops {#sec-15-6-1}

*Auto research*{.def} is an invention loop whose unit of generation, evaluation, selection, and archive logging is a bounded experiment. <!-- spine --> Real systems depend on coupled changes across components. Pairing an optimizer schedule with gradient clipping, or adjusting linked garbage-collector flags together, behaves differently from turning one knob alone. Each trial logs a hypothesis, code diff, trace, keep-or-reset verdict, and output metric. Chapter 13 covers the eval packs and trace logs sustaining that archive. Calling the loop research grants zero exemption from fixed budgets or random controls.

### A Short, Dated Lineage {#sec-15-6-2}

Closed-loop automated research predates coding agents by decades. In April 2009, building on a 2004 test, King and colleagues published *Science* results for Robot Scientist Adam [@king2009]. <!-- spine --> Inside a narrow formal model of yeast metabolism (*Saccharomyces cerevisiae*), Adam framed hypotheses, ran robotic lab trials, analyzed data, and iterated, with manual wet-lab experiments confirming key results at Tier 3 [@king2009]. <!-- spine --> Two 2026 surveys mapped software-loop architectures across epistemological phases and stages, while separate preprints studied environment setup in EurekAgent and graph memory in AgentDiscover [@tie2026-autoresearch-survey; @kong2026-autoresearch-roadmap; @xin2026-eurekagent; @farahbakhsh2026-agentdiscover]. <!-- X-08 X-09 X-10 -->

### The Smallest Honest Loop {#sec-15-6-3}

A March 2026 MIT-licensed public repository demonstrated a minimal auto-research skeleton: one editable training file, one fixed prep-and-eval script, one short instruction file, and five minutes of "wall clock training time, excluding startup/compilation" [@karpathy2026-autoresearch]. <!-- X-07 --> Better `val_bpb` keeps the commit. Equal or worse runs call `git reset` to roll back, and every trial logs to untracked `results.tsv` [@karpathy2026-autoresearch]. <!-- X-07 --> You can adapt that four-file skeleton for nightly batch-size or query-plan tuning, provided you add two external wrappers. Prompt rules alone cannot stop a shell-equipped agent from modifying `prepare.py`, and no random baseline ships built in. Mount the evaluator read-only inside a container, and run equal-budget random search beside it [@karpathy2026-autoresearch]. <!-- X-07 --> Figure 15-5 contrasts the public four-file loop with those wrappers. <!-- X-07 -->

![Figure 15-5. The four-file layout of the March 2026 public auto-research repository inside the external evaluator isolation and random-search control wrappers.](../figures/ch15/fig-15-5-honest-research-loop.svg){#fig-15-5 alt="Two-zone architectural diagram. An inner solid white box labeled Public four-file loop shape, March 2026, links an instruction file marked read-only text to a coding agent, an editable training file marked write, a fixed 5-minute clock excluding startup, and a fixed prep and eval file with a dashed gray border marked policy read-only. A decision node asks Metric better, sending Yes to Keep commit and No to Reset to prior commit, with both writing to an untracked run log. An outer dashed accent enclosure labeled Added hardening for an honest loop adds two wrapper boxes below: OS or container read-only mount pointing up to the eval file, and a parallel equal-budget random-search control arm."}

<!-- X-07 --> <!-- index: auto research -->
