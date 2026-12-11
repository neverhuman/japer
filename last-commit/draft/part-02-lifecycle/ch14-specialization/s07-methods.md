## Methods {#sec-14-7}

Walk post-training as a controlled ladder instead of hunting for one permanent recipe. Freeze your base checkpoint, tokenizer, chat template, tool schema, and harness before the cheapest run, so you don't mistake a JSON schema flaw for weak optimization. Isolating one variable per trial keeps optimization gains distinct from prompt or schema drift. Bill every discarded trial straight into program cost. <!-- index: supervised fine-tuning; parameter-efficient tuning; QLoRA; reinforcement tuning -->

### Supervised Tuning on Trajectories {#sec-14-7-1}

Open with *supervised fine-tuning*{.def}, post-training a base model on curated prompt-to-action trajectories so weights imitate accepted edits, tool calls, and truthful stops. Compute loss only on model actions while masking prompts, retrieved code, and deterministic compiler banners. After a failed command, mask the faulty step and train the corrected follow-up. Track five behavioral sentinels beside loss, covering tool-format validity, policy compliance, over-editing, recovery, and general coding skill. Reject any run whose loss drops while JSON tool calls break or held-out recovery slides.

### Parameter-Efficient Methods {#sec-14-7-2}

Full-weight tuning consumes heavy accelerator memory and slows cluster rollback. Begin with *parameter-efficient tuning*{.def}, freezing base weights while updating small attached adapter parameters to save memory and speed rollback. Quantized adapter tuning such as QLoRA backpropagates through a quantized frozen base to cut memory further [@dettmers2023-qlora] [VERIFY]. <!-- X-20 --> Compare two or three adapter capacities against your baseline instead of sprawling sweeps. Move to full-weight updates only when adapters saturate on held-out evals under high volume.

### Reinforcement Tuning {#sec-14-7-3}

Reinforcement tuning explores inside runnable sandboxes beyond recorded history. Unlike prose chat tuning, coding RL runs in "a stateful environment that responds to each action with a non-trivial observation" [@golubev2025-long-context-swe-rl] [VERIFY]. <!-- X-14 --> That October 10, 2025 preprint (v2) lifts a general 72B instruct coder at steeper sandbox and stability cost [VERIFY]. <!-- X-14 --> Transfer stays fragile, however. Studying a 32B open coder on roughly 1,000 repair issues, Zhu and colleagues warn that "Both SFT and RL models failed to generalize across environments" [@zhu2025-agentic-rl-repair] [VERIFY]. <!-- X-13 --> Gate RL behind strong supervised baselines and matched sandboxes.
