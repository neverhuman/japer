## Methods {#sec-14-7}

Walk post-training as a controlled ladder. Freeze base weights, tokenizer, chat template, tool schema, and harness before launch so a broken JSON wrapper never masquerades as failed optimization, and charge discarded sweeps into total program spend. <!-- index: supervised fine-tuning; parameter-efficient tuning; QLoRA; reinforcement tuning -->

Start with *supervised fine-tuning*{.def} on curated trajectories, computing loss strictly on model actions while masking prompts, retrieved files, and compiler banners. Watch five behavioral sentinels beside validation loss: tool-format validity, policy compliance, over-editing, build recovery, and general coding competence. Reject any checkpoint whose loss drops while JSON tool calls or error recovery degrade.

Begin with *parameter-efficient tuning*{.def}, freezing base weights and updating compact adapters (including quantized QLoRA [@dettmers2023-qlora]) to cut GPU memory and keep rollback instantaneous. <!-- X-20 --> Escalate to full-weight tuning only once adapters plateau on held-out evals at sustained monthly leaf volume.

Reinforcement tuning explores inside runnable sandboxes beyond recorded demonstrations, carrying steeper compute and stability costs. Golubev and colleagues study long-context software RL on a 72B coding model [@golubev2025-long-context-swe-rl], while Zhu and colleagues document environment-transfer limits on a 32B agentic repair model [@zhu2025-agentic-rl-repair]. <!-- X-14 X-13 --> Gate reinforcement tuning strictly behind strong supervised baselines and faithful sandboxes.
