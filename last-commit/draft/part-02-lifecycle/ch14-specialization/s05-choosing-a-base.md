## Choosing a Base {#sec-14-5}

Picking an open-weight base pins memory footprint, per-token compute, effective context, and license obligations together. Multi-turn coding agents saturate KV-cache memory across parallel worktrees long before single-turn chat benchmarks notice. <!-- index: base model; mixture-of-experts; active parameters; weight memory -->

### The 30 to 100 Billion Range {#sec-14-5-1}

Treat 30 to 100 billion total parameters strictly as an experimental bracket for current trials, never as a universal capability floor. <!-- T-06 --> Smaller checkpoints qualify the instant they clear your held-out task receipts at lower amortized cost per validated outcome, and larger checkpoints fail promotion the instant receipts slip. Record exact architecture class, quantization, and revision digest before freezing experimental arms. <!-- X-24 -->

### Dense and Mixture-of-Experts: Total and Active Parameters {#sec-14-5-2}

Dense models evaluate every parameter per token, while sparse mixture-of-experts models route tokens through selected subnetworks. Shazeer and colleagues introduced sparsely gated mixture-of-experts in 2017 via "Conditional computation, where parts of the network are active on a per-example basis" [@shazeer2017]. <!-- L-96 --> Current cards track *active parameters*{.def}, the slice evaluated per token while total weights still sit in memory: Flint stores 39.8B total weights while activating 2.5B per token [@recursive2026-flint]. <!-- X-16 --> Table 14-1 shows decimal weight-memory floors before KV cache and runtime overhead. <!-- illustrative -->

Table: Table 14-1. [MODEL] Weight-memory floor by total parameters, excluding KV cache, activations, and runtime overhead. <!-- illustrative -->

| Total params (B) | Active params (B) | 16-bit weights (GB) | Idealized 4-bit (GB) |
| ---------------- | ----------------: | ------------------: | -------------------: |
| 32 (dense) | 32 | 64 | 16 |
| 40 (sparse MoE) | 2.5 | 80 | 20 |
| 70 (dense) | 70 | 140 | 35 |
| 100 (dense) | 100 | 200 | 50 |

In binary units, those 16-bit floors equal roughly 59.6, 74.5, 130.4, and 186.3 GiB before loading a single transcript token. <!-- illustrative -->

### License, Context Length, Hardware {#sec-14-5-3}

Verify license and acceptable-use clauses before downloading (Apache 2.0 permits internal tuning and hosting with attribution [@recursive2026-flint]). <!-- X-02 X-16 --> Measure effective multi-file context empirically rather than trusting nominal token limits, and size GPUs for concurrent transcripts plus KV cache.
