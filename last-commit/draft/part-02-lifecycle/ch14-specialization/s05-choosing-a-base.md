## Choosing a Base {#sec-14-5}

Picking an open-weight base locks in memory footprint, per-token compute, effective context reach, and legal duties together. Single-turn chat benchmarks chase raw decoding speed, whereas multi-turn coding agents saturate KV-cache memory across parallel worktrees and stumble over restrictive licenses during rollout. <!-- index: base model; mixture-of-experts; active parameters; weight memory -->

### The 30 to 100 Billion Range {#sec-14-5-1}

Treat 30 to 100 billion total parameters as a working bracket instead of a prescription. <!-- T-06 --> Below that floor, multi-file tool edits break down across module edges. Above it, training memory and serving racks climb toward frontier budgets. In planned test slots, candidate dense and sparse checkpoints stay unpinned by vendor until arms freeze [VERIFY]. <!-- X-24 --> Always record exact architecture class and revision digest alongside your configuration.

### Dense and Mixture-of-Experts: Total and Active Parameters {#sec-14-5-2}

Dense transformers evaluate every stored weight per token, while sparse mixture-of-experts models route each token through selected subnetworks. Shazeer and colleagues introduced the sparsely gated mixture-of-experts layer in 2017, building on earlier theory of "Conditional computation, where parts of the network are active on a per-example basis" [@shazeer2017]. <!-- L-96 --> Their paper compares parameter counts against operations per timestep, keeping compute sublinear as capacity scales. <!-- L-96 -->

Current model cards call that routed slice *active parameters*{.def}, the subset of a sparse mixture-of-experts model's stored parameters evaluated for a single token, smaller than total parameter count while all weights still occupy memory. Flint, documented in Recursive's October 18, 2026 note, stores 40B weights overall while routing 2.5B per token [@recursive2026-flint] [VERIFY]. <!-- X-16 --> Table 14-1 compares projected decimal weight-memory floors (`parameters × bits / 8`), omitting KV cache, activations, and runtime overhead. <!-- illustrative -->

Table: Table 14-1. Projected weight-memory floor by total parameters, excluding KV cache, activations, and runtime overhead. <!-- illustrative -->

| Total params (B) | Active params (B) | 16-bit weights (GB) | Idealized 4-bit (GB) |
| ---------------- | ----------------: | ------------------: | -------------------: |
| 32 (dense) | 32 | 64 | 16 |
| 40 (sparse MoE) | 2.5 | 80 | 20 |
| 70 (dense) | 70 | 140 | 35 |
| 100 (dense) | 100 | 200 | 50 |

In binary units, those 16-bit floors equal roughly 59.6, 74.5, 130.4, and 186.3 GiB before loading any prompt token. <!-- illustrative --> Long transcripts and parallel sessions push live memory far past those floors once KV cache enters the budget.

### License, Context Length, Hardware {#sec-14-5-3}

Read the base license and any acceptable-use clause before downloading. Apache 2.0 permits internal modification and hosting with attribution. <!-- X-02 --> Check effective context instead of advertised ceilings because Flint's 40B-class spec lists 512k maximum and 256k recommended context, yet quality still slips when transcripts bloat [@recursive2026-flint] [VERIFY]. <!-- X-16 --> Size GPUs for concurrent transcripts plus 16-bit training or quantized serving headroom. <!-- illustrative -->
