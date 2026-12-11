## When Tuning Wins {#sec-14-3}

A product team reaches for weight tuning too early when fine-tuning looks decisive on a quarterly roadmap, yet you'll save months by exhausting cheaper edits first. Weight updates freeze one historical snapshot of your canon, retrieval shape, and tool schemas. Because codebases evolve continuously, that frozen snapshot brings upkeep that editable prompts and harness rules sidestep entirely. <!-- index: context vs harness vs weights; tune half-life -->

### Context First, Harness Second, Weights Third {#sec-14-3-1}

Walk the escalation ladder in strict order because each rung drives reversal cost sharply upward. When a worker misses a repository rule, naming habit, or payload field, update context through terse documentation, pinned reference files, and sharper retrieval manifests. That change ships and reverts in minutes. When failures trace back to malformed tool arguments, noisy linters, or missing stop conditions, harden the harness next so every model tier benefits at once. Reach for weight tuning only after both context and harness revisions stop lifting held-out pass rates. Figure 14-2 maps those four decision gates from observed symptom to controlled trial.

![Figure 14-2. Decision tree choosing among context updates, harness changes, and open-weight model tuning.](../figures/ch14/fig-14-2-context-harness-weights.svg){#fig-14-2 alt="A left-to-right decision tree with four gates. Gate one asks whether a repository fact or rule is missing. A solid yes arrow leads to leaf one, fix context, and a dashed no arrow advances to gate two. Gate two asks whether a tool contract, check, or stop rule is flawed. Yes leads to leaf two, fix harness, and no advances to gate three. Gate three asks whether enough rights-cleared traces and an eval split exist. A dashed no arrow leads to a dashed hold box labeled collect traces and clear rights, and yes advances to gate four. Gate four asks whether high volume, a stable canon, or a privacy need justifies upkeep. No leads to leaf three, stay on hosted tier, and yes leads to a dark, heavily outlined terminal box labeled leaf four, trial weight tuning and run E-4."}

### Volume, Stability, and Privacy as Reasons {#sec-14-3-2}

Repeating bulky style instructions across every leaf call burns input tokens continuously, even when prompt caching softens part of the bill. Tuning counters that recurring prefix tax once sustained volume spreads fixed GPU and training spend beneath hosted per-leaf rates. Heavy routine traffic, durable repository conventions, and residency mandates blocking outside APIs form the three credible drivers for a trial. Air-gapped embedded firmware groups trigger the privacy driver at modest volume because external endpoints remain off limits. Fast-shifting web interfaces rarely clear the stability bar before adapters fall behind.

### The Half-Life of a Tune {#sec-14-3-3}

Repository edits age a trained checkpoint silently in the background. A developer adapts immediately after code review cites a revised policy, whereas tuned weights keep emitting retired error payloads until you retrain and requalify them. Weekly tax-calculation schema churn outpaces an adapter faster than a prompt fragment drifts, and I avoid tuning any interface whose contract changes monthly [AUTHOR: approve]. Treat weights strictly as behavioral priors so your live repository contract and permission gate always outrank parameter habits. <!-- index: policy override; Questions to Ask -->

> **Questions to Ask.** Before tuning any model:
>
> - Have context updates and harness repairs stalled on your held-out eval suite?
> - Do you hold enough accepted, rights-cleared trajectories for training?
> - Is a family-disjoint, later-time eval split sealed from the pool?
> - Do total weight memory, KV cache, and license fit your infrastructure?
> - Did you write the promotion rule before launching training?
> - Will monthly volume repay tuning before canon or base churn hits?
