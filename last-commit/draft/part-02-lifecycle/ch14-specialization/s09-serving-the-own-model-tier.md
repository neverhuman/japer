## Serving the Own-Model Tier {#sec-14-9}

Moving a tuned checkpoint from training into serving trades elastic per-token billing for fixed GPU capacity, KV-cache tail latency, and infrastructure faults that masquerade as model mistakes. Standard web services autoscale smoothly around CPU load. Coding agents saturate GPU memory bandwidth across active multi-file transcripts, so every deployment must pin its checkpoint digest, tokenizer, numeric precision, and runtime flags together before you send it work. <!-- index: own-model tier; qualification; B-09 -->

### Qualification Before Traffic {#sec-14-9-1}

Your freshly trained specialist enters live routing only after an isolated qualification run checks the full installed runtime tuple on bounded fixtures. In Admiralty, the reference harness, an example configuration places a tier-0 slot beneath the cheapest hosted tier, and its guide states that "Tier order expresses policy, not a measured price or a claim about provider quality" [@admiralty-models] [DECISION: D-06] [A-18]. <!-- R-AD-08 --> Its repository also holds a qualification record for one installed trusted-local coding loop, separate from native fleet execution and from any canon-tuned training run [@admiralty-opencode-ssh]. <!-- R-AD-09 -->

### Cost, Latency, Capacity {#sec-14-9-2}

Dedicated accelerators cut marginal spend per token and keep proprietary diffs inside your network boundary. Underutilized GPUs erase that gain quickly because fixed monthly instance rent still divides across accepted leaves, while scale-to-zero cold starts punish interactive agent turns with long weight loads. Track queue wait times and tail latency per step alongside throughput so overloaded hosts won't stall downstream merge trains.

### A Slot at the Bottom of the Ladder {#sec-14-9-3}

Assign a qualified specialist exclusively to tier 0 for narrow, low-blast-radius leaves backed by automated receipts, keeping frontier planners untouched above it. <!-- R-AD-08 --> When a morning batch burst saturates two reserved inference GPUs, your router spills overflow leaves smoothly to the cheapest hosted tier and escalates any failing task upward without stalling the queue. <!-- illustrative --> <!-- index: Engine Room; Failure File -->

> **Engine Room.** Own-model tier (Admiralty 0.1.0 source preview, rev. `56e97250b487`, read December 10, 2026, with qualification re-read December 11, 2026). <!-- R-AD-08 R-AD-09 -->
>
> **What it is.** A tier-0 slot below the cheapest hosted tier in the example registry [@admiralty-models], plus a trusted-local qualification record [@admiralty-opencode-ssh]. <!-- R-AD-08 R-AD-09 -->
>
> **Wins.** Configured tier slot expressing routing policy order, alongside one qualified trusted-local loop passing 8 oracle methods and 80 seeded cases. <!-- R-AD-08 R-AD-09 -->
>
> **Gaps.** No training run, dataset, or evaluation exists for a canon-tuned coder. Example registry rows carry placeholder data, and qualification shares an operating-system account instead of qualifying native fleet execution [A-05]. <!-- R-AD-08 R-AD-09 B-09 -->
>
> **Blocker.** B-09 (P1). <!-- B-09 -->
>
> **How it closes.** Run E-4 so a tuned checkpoint beats the named baseline on untouched workplans at matched serving limits. <!-- B-09 E-4 -->

> **Failure File.** Qualification side of an installation observed on October 18, 2026 (attempts undated, told in full in Chapter 9). <!-- R-AD-09 -->
>
> **What happened.** A task helper returned exit status 0 in 97.565 seconds while independent checks returned 1. <!-- R-AD-09 --> After five tool calls, an unborn-HEAD Git error, and a refused external read, the target file stayed an untouched stub. <!-- R-AD-09 --> The record explicitly "qualifies one trusted-local coding loop for this installed tuple" [@admiralty-opencode-ssh]. <!-- R-AD-09 -->
>
> **What it cost.** That blocked setup was logged separately instead of scoring the checkpoint wrong. <!-- R-AD-09 -->
>
> **What changed.** Under corrected conditions (30.039 seconds, baseline commit, visible read-only tests, complete README contract, read-only checkout, single-file edit), all 8 oracle methods and 80 seeded cases passed owner recheck [@admiralty-opencode-ssh]. <!-- R-AD-09 -->
