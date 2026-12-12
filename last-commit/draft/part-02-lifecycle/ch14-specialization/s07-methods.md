## Methods {#sec-14-7}

Walk post-training as a controlled ladder. Freeze base weights, tokenizer, chat template, tool schema, and harness before run one so a broken JSON schema never masquerades as failed optimization, and charge discarded trials into program spend. <!-- index: supervised fine-tuning; parameter-efficient tuning; QLoRA; reinforcement tuning -->

### Supervised Tuning on Trajectories {#sec-14-7-1}

Start with *supervised fine-tuning*{.def} on curated trajectories, computing loss strictly on model actions while masking prompts, retrieved code, and compiler banners. Track five behavioral sentinels beside loss: tool-format validity, policy compliance, over-editing, recovery, and general coding skill. Reject any checkpoint whose loss drops while JSON tool calls or recovery slide.

### Parameter-Efficient Methods {#sec-14-7-2}

Begin with *parameter-efficient tuning*{.def}, freezing base weights and updating compact adapters (including quantized QLoRA [@dettmers2023-qlora]) to cut GPU memory and speed rollback. <!-- X-20 --> Escalate to full-weight tuning only when adapters plateau on held-out evals at high monthly volume.

### Reinforcement Tuning {#sec-14-7-3}

Reinforcement tuning explores inside runnable sandboxes past recorded demos, at steeper compute and stability cost (as Golubev et al. study on a 72B coder [@golubev2025-long-context-swe-rl], while Zhu et al. document environment-transfer limits on a 32B repair coder [@zhu2025-agentic-rl-repair]). <!-- X-14 X-13 --> Gate RL strictly behind strong supervised baselines and matched sandboxes.
