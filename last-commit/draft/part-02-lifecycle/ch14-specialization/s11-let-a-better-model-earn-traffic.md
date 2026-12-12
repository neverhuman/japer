## Let a Better Model Earn Traffic {#sec-14-11}

Clearing offline checks unlocks live shadow trials, never an instant cutover. Models earn traffic incrementally through receipts and clean bundle rollback. <!-- index: policy bundle; shadow traffic; canary release; model rollback -->

### Shadow, Canary, Promotion {#sec-14-11-1}

Define the *policy bundle*{.def} as the atomic unit promoted and rolled back together: weights, tokenizer, chat template, prompts, retrieval config, tool schemas, canon tag, routing rules, budgets, and checks. A fresh checkpoint never inherits prior qualification, so pin the full bundle beside rollback target `D_prev`: <!-- R-AD-09 -->

```yaml
bundle_id: pb-w17-specialist-20260730
base_weights_digest: sha256:<base-40b-weights-hash>
adapter_digest: sha256:<canon-lora-adapter-hash>
tokenizer_digest: sha256:<pinned-tokenizer-hash>
chat_template_digest: sha256:<template-hash>
tool_schema_version: v2.4.0
canon_tag: canon-py-2026-q3
routing_tier: tier-0-shadow
eval_split_id: sealed-family-2026-07
approved_by: ml-platform-lead
rollback_bundle_digest: sha256:<d-prev-bundle-hash>
```

Start with *shadow traffic*{.def}, replaying eligible live work orders asynchronously against identical checks with zero user exposure, then advance through a bounded canary [@humble2010, 263] (Figure 14-6). <!-- L-99 --> Table 14-2 maps five explicit promotion verdicts where gathering more evidence is a first-class outcome.

![Figure 14-6. Staged promotion flow from shadow evaluation through bounded canary to production traffic.](../figures/ch14/fig-14-5-shadow-canary-promotion.svg){#fig-14-6 alt="Four-stage gate diagram from offline qualification through shadow traffic and bounded canary to tier-zero production, with rollback arrows to prior bundle digest D_prev."}

Table: Table 14-2. Five-way promotion decision matrix for a candidate policy bundle.

| Decision | Evidence state | Next action | Rollback target |
| -------------------- | ------------------------ | ---------------------- | ---------------------- |
| Promote | Beats rule, clean window | Take tier-0 traffic | Prior bundle |
| Bounded canary | Shadow meets preset rule | Route small slice | Prior bundle |
| Narrow scope | Passes subset only | Restrict routing class | Hosted tier |
| Gather more evidence | Margin missed or uncertain | Keep shadow traffic | None (no live traffic) |
| Reject | Hard check or terms fail | Archive checkpoint | None |

### Drift and Regression {#sec-14-11-2}

Healthy bundles decay whenever tools or libraries move beneath frozen weights, mirroring how a tuned Micron etch recipe drifts out of spec the instant upstream wafer chemistry shifts. Monitor acceptance rate, tool-format errors, escalation share, and latency sliced by canon tag and SDK version so distribution drift trips canary holds early.

### Rolling Back a Model {#sec-14-11-3}

Model rollback restores the entire prior policy-bundle digest (`D_prev`) so older weights never clash with newer tool schemas, spilling overflow straight to the hosted tier while remembering that rollback halts future runs without erasing prior merged side effects. <!-- index: The Lab; Station 14 -->

> **The Lab (constructed).** [LAB] Continuing from Station 13, the tuning owner enters a canonical specialist into shadow replay beside the cheapest hosted tier across 40 held-out W-17 leaves, keeping the queue read-only and checking `export_attempt_id`, `deadline_revision`, and `subscribed_recipient` under detached checks. <!-- illustrative --> The pre-registered bar requires staying within 2 of 40 leaves of the hosted tier with zero critical false accepts. <!-- illustrative --> The hosted tier passes 34 of 40 leaves at $0.15 per attempt (32-leaf floor), while the specialist passes 29 of 40 at $0.05 per attempt. <!-- illustrative --> Unit cost drops, yet acceptance misses the floor by 3 leaves. <!-- illustrative --> Applying Table 14-2, the team logs Gather more evidence and holds live traffic at zero. Across Stations 13 and 14, W-17 cleared Verification, Integration, and fourteen nightly cycles, yet neither candidate cleared its preset bar. <!-- lab --> That double-HOLD closes Part II on the habit keeping fast fleets honest: trust a gate most when it declines a cheaper model. <!-- lab -->
>
> **Artifact.** A model card [@mitchell2019] and held promotion record naming bundle digests, canon tag, cleared rights, preset bar, owner, and rollback digest. <!-- L-102 illustrative -->
