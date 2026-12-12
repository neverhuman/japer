## Serving the Own-Model Tier {#sec-14-9}

Moving a specialist from training into live serving trades elastic per-token billing for fixed GPU rent, KV-cache tail latency, and infrastructure faults that mimic model bugs. Pin checkpoint digest, tokenizer, quantization, and runtime flags as one bundle before routing live traffic. <!-- index: own-model tier; qualification; B-09 -->

A freshly trained specialist enters routing only after passing isolated qualification on bounded fixtures (Chapter 9 shows how wrapper defects masquerade as model failure during local qualification [@admiralty-opencode-ssh]). <!-- R-AD-09 --> Admiralty's model registry places a tier-0 own-model slot below the cheapest hosted tier while stating that "Tier order expresses policy, not a measured price or a claim about provider quality" [@admiralty-models]. <!-- R-AD-08 -->

Dedicated GPUs lower marginal token cost and keep source diffs inside your network boundary. Yet idle racks erase savings because fixed rent divides strictly across accepted leaves, while scale-to-zero cold starts stall multi-turn loops. Track inference queue wait and tail step latency alongside throughput so saturated hosts never stall merge queues. Assign a qualified specialist strictly to tier 0 for narrow, check-backed leaves while leaving frontier planners untouched above it. <!-- R-AD-08 --> When morning bursts fill reserved GPUs, spill overflow leaves straight to the cheapest hosted tier and escalate failing runs cleanly. <!-- illustrative --> <!-- index: Engine Room; Failure File -->

> **Engine Room.** Field Reference: Own-Model Tier Slot and Qualification Pattern (Admiralty 0.1.0, reviewed December 2026) [@admiralty-models; @admiralty-opencode-ssh]. <!-- R-AD-08 R-AD-09 -->
>
> **What it is.** A routing pattern reserving tier 0 below the cheapest hosted tier for a self-hosted specialist behind an isolated pre-traffic qualification gate. <!-- R-AD-08 R-AD-09 -->
>
> **Wins.** Separates routing policy from vendor price claims and validates one installed local loop offline across 8 oracle methods and 80 seeded cases before taking work [@admiralty-models; @admiralty-opencode-ssh]. <!-- R-AD-08 R-AD-09 -->
>
> **Gaps.** Open Edge: no internal training run, canonical corpus, or tuned checkpoint evaluation exists yet in the reference tree, and own-model registry rows remain placeholders [@admiralty-models]. <!-- R-AD-08 R-AD-09 B-09 -->
>
> **Blocker.** Controlled factorial proof that a canon-tuned checkpoint beats a named hosted baseline on unseen workplans awaits multi-GPU execution under E-4. <!-- B-09 -->
>
> **How it closes.** Run E-4 on unseen repository families at matched serving budgets, verify amortized unit-cost gains, and publish pinned receipts in the companion repository. <!-- B-09 E-4 -->

> **Failure File.** [MODEL] Distribution drift after fine-tuning. **What happened.** A compact canonical specialist tuned on Q1 internal SDK trajectories cleared offline evals and entered tier-0 canary traffic. <!-- illustrative --> Three weeks later, an internal library upgrade renamed a pagination parameter and retired a legacy retry helper. <!-- illustrative --> Hosted models read the updated repository docs and adapted on turn one, whereas the specialist's frozen weight prior kept emitting Q1's stale signature until the contract gate blocked the canary on runtime type mismatch. <!-- illustrative -->
>
> **What it cost.** Nine canary leaves failed integration before operators halted tier-0 routing on that module. <!-- illustrative -->
>
> **What changed.** The team rolled back the full policy bundle (`D_prev`) to the hosted tier, tied major SDK upgrades directly to automatic specialist demotion, and added a post-upgrade drift sentinel to canary monitoring. <!-- illustrative -->
