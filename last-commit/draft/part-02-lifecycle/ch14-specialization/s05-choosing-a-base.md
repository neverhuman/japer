## Choosing a Base {#sec-14-5}

Picking an open-weight base locks memory footprint, per-token compute, effective context reach, and license duties together. Multi-turn coding agents saturate KV-cache memory across parallel worktrees long before single-turn chat benchmarks notice. Treat the 30 to 100 billion total parameter range strictly as an experimental bracket rather than a universal floor. <!-- T-06 --> Smaller checkpoints qualify the moment they clear held-out receipts at lower amortized cost per validated outcome, and larger checkpoints fail promotion the moment receipts slip. Record exact architecture class, quantization, and weight digest before freezing experimental arms. <!-- X-24 --> <!-- index: base model; mixture-of-experts; active parameters; weight memory -->

Dense architectures evaluate every parameter per token, whereas sparse mixture-of-experts models route tokens through selected subnetworks. Shazeer and colleagues introduced sparsely gated mixture-of-experts in 2017 via "Conditional computation, where parts of the network are active on a per-example basis" [@shazeer2017]. <!-- L-96 --> Modern model cards separate total weights from *active parameters*{.def}, the slice evaluated per token while full weights still reside in memory: Flint stores 39.8B total parameters while activating 2.5B per token [@recursive2026-flint]. <!-- X-16 --> Table 14-1 lists decimal weight-memory floors before KV cache and serving overhead. <!-- illustrative -->

Table: Table 14-1. [MODEL] Weight-memory floor by total parameters, excluding KV cache, activations, and runtime overhead. <!-- illustrative -->

| Total params (B) | Active params (B) | 16-bit weights (GB) | Idealized 4-bit (GB) |
| ---------------- | ----------------: | ------------------: | -------------------: |
| 32 (dense) | 32 | 64 | 16 |
| 40 (sparse MoE) | 2.5 | 80 | 20 |
| 70 (dense) | 70 | 140 | 35 |
| 100 (dense) | 100 | 200 | 50 |

In binary units, those 16-bit floors equal roughly 59.6, 74.5, 130.4, and 186.3 GiB before loading a single transcript token. <!-- illustrative --> Verify license and acceptable-use clauses before downloading (Apache 2.0 permits internal tuning and serving with attribution [@recursive2026-flint]). <!-- X-02 X-16 --> Measure effective multi-file context empirically rather than trusting nominal limits, and size serving GPUs for concurrent worktree transcripts plus KV cache.
