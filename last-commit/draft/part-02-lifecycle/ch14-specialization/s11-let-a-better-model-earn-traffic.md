## Let a Better Model Earn Traffic {#sec-14-11}

Clearing an offline experiment unlocks evaluation on live work, never an immediate cutover. Weight edits interact silently with prompt wording, retrieval rankers, and tool parsers. Promote changes in disciplined increments so regressions surface while blast radius stays negligible. <!-- index: policy bundle; shadow traffic; canary release; model rollback -->

### Shadow, Canary, Promotion {#sec-14-11-1}

Define the *policy bundle*{.def} as the versioned unit promoted and rolled back together, spanning weights, tokenizer, chat template, prompts, retrieval index config, tool schemas, canon version, routing, budgets, and checks. A new checkpoint never inherits the prior bundle's qualification because swapping one file alters system behavior. <!-- R-AD-09 -->

After offline qualification passes, route *shadow traffic*{.def}, eligible live or replayed work orders executed asynchronously by a candidate policy bundle against the same checks without exposing outputs to users or production state. Shadow runs duplicate inference spend with zero immediate throughput, yet they cost far less than shipping a blind regression fleet-wide. Next, apply canary releasing to send a bounded live slice through the candidate bundle, following Humble and Farley's continuous-delivery pattern for staged exposure [@humble2010, 263]. <!-- L-99 --> Figure 14-5 charts the four gated stages, and Table 14-2 maps outcomes to five actions where gathering more evidence counts as a completed decision.

![Figure 14-5. Staged promotion flow from shadow evaluation through bounded canary to production traffic.](../figures/ch14/fig-14-5-shadow-canary-promotion.svg){#fig-14-5 alt="A left-to-right stage-gate diagram spanned by a top bracket labeling the promoted unit as weights, tokenizer, template, prompts, tools, canon, and checks. Four boxes connected by solid arrows through gate markers show stage one, offline qualify on fixture and fault suite, stage two, shaded with an S tag, shadow traffic with zero user impact and a dashed self-loop above labeled hold or gather data, stage three, hatched corner strip with a C tag, bounded canary with a small traffic slice and drift monitor, and stage four, dark fill and heavy border with a P tag, tier-zero production with escalation on failure. Thick dashed arrows descend from stages three and four to a bottom rollback box labeled prior bundle digest D_prev, fast revert and route to hosted tier, annotated that revert stops new runs instead of completed effects."}

Table: Table 14-2. Five-way promotion decision matrix for a candidate policy bundle.

| Decision | Evidence state | Next action | Rollback target |
| -------------------- | ------------------------ | ---------------------- | ---------------------- |
| Promote | Beats rule, clean window | Take tier-0 traffic | Prior bundle |
| Bounded canary | Shadow meets preset rule | Route small slice | Prior bundle |
| Narrow scope | Passes subset only | Restrict routing class | Hosted tier |
| Gather more evidence | Margin missed or uncertain | Keep shadow traffic | None (no live traffic) |
| Reject | Hard check or terms fail | Archive checkpoint | None |

### Drift and Regression {#sec-14-11-2}

Healthy bundles decay whenever surrounding tools shift beneath frozen weights. If a minor CLI upgrade renames one stderr field during canary, your specialist's retry loop stalls even though its checkpoint digest stayed unchanged. Compare acceptance rates, tool-format errors, escalation counts, and latency continuously against the baseline cohort across each task class so drift triggers alerts early.

### Rolling Back a Model {#sec-14-11-3}

Binary rollback restores one executable. Model rollback restores the entire previous policy bundle digest (echoing release-digest rollback) so older weights won't collide with newer tool schemas, while routing excess traffic straight to the hosted tier. Remember one operational limit because reverting a digest halts future runs without undoing side effects already merged or emitted. <!-- index: The Lab; Station 14 -->

> **The Lab (constructed).** Continuing from Station 13, the tuning owner enters a canonical specialist trained on prior approved episodes into shadow evaluation alongside the cheapest hosted tier on 40 held-out leaves shaped like order W-17 [DECISION: D-21]. <!-- illustrative --> Every shadow replay keeps W-17's queue strictly read-only and verifies the contract's `export_attempt_id`, `deadline_revision`, and `subscribed_recipient` fields using the same detached checks run on production traffic. <!-- illustrative --> Before execution begins, the eval owner registers the promotion bar in writing, requiring the candidate to finish within 2 of 40 leaves of the hosted tier with zero critical false accepts. <!-- illustrative --> In this constructed run, the hosted tier passes 34 of 40 leaves at $0.15 per attempt, setting a 32-leaf floor under the two-leaf margin, while the specialist passes 29 of 40 leaves at $0.05 per attempt. <!-- illustrative --> Per-attempt spend drops, yet acceptance trails five leaves below the baseline and three below the preset floor. <!-- illustrative --> Consulting Table 14-2, which holds shadow traffic on a missed quality margin while reserving Reject for hard check or rights failures, the eval owner and fleet operator record Gather more evidence as the formal outcome. Promotion is held, live queue exposure stays at zero, and the specialist remains on shadow traffic while the team diagnoses missed leaves. **Artifact.** An illustrative model card [@mitchell2019] paired with a promotion record naming every policy-bundle component, active canon tag, cleared-rights status, preset rule, held decision, signing owner, and rollback predecessor digest. <!-- L-102 illustrative --> All numbers are illustrative. <!-- illustrative -->
