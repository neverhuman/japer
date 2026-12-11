# Experiment E-4: Canon-Tuned 30–100B Coder Drop-In Harness

- **Experiment ID:** `E-4` (Appendix C.4; Chapters 4 and 14; Figures 14-3, 14-4, 14-6)
- **Status:** `status: not_run_gpu_blocked`
- **Result:** `Result: Not run (single 24 GB RTX 3090 insufficient for 30-100B training; corpus & allocation open)` `[EXPERIMENT NOT RUN]`
- **Unlocks:** Theses `T-01`, `T-06`; Inputs `A-05`; Blocker `B-09`; Gap `GAP-11`
- **Authoring-host blocker:** Authoring host carries a single GeForce RTX 3090 (24,576 MiB VRAM) and ~27 GiB free disk — insufficient to store, post-train, checkpoint, or serve a 30–100B open-weight coder; a licensed canonical corpus, chosen base checkpoint, and multi-GPU cluster allocation remain open.

This directory ships the reproducible, unit-tested drop-in harness required to run E-4 once GPU capacity is attached, without fabricating any training run, checkpoint, or empirical result:

| File | Responsibility |
| --- | --- |
| `curriculum.py` | Fail-closed license/rights allowlist filter, exact SHA-256 + token-shingle near-duplicate removal, and strict repository-family + temporal cutoff split validator (with read-only eval hash barrier and quarantine logging). |
| `factorial_eval.py` | 2×2 factorial evaluator (`base`/`tuned` × `canon`/`legacy`) consuming append-only JSONL task outcomes, computing per-cell Wilson 95% CIs, Newcombe method-10 paired differences (`D - B`, `D - C`, `D - A`), exact two-sided McNemar p-values, and B-09 stop-rule checks (`eval_leakage`, `unauditable_license`, `retrieval_explained_gain`). |
| `amortized_cost.py` | Exact amortized cost-per-validated-outcome and monthly break-even volume calculator matching Chapter 14 Section 14.10.3 and Figure 14-6 (`fixed_tune_eval_cost`, `monthly_hosting_cost`, `model_lifetime_months`, `variable_cost_per_leaf`, `hosted_baseline_per_leaf`). |
| `status.json` | Machine-readable `not_run_gpu_blocked` protocol manifest. |
| `test_e04.py` | `pytest` verification suite covering license rejection, family/time/content leakage alarms, 2×2 statistics and stop-rule triggers, and exact Figure 14-6 break-even arithmetic. |

---

## GPU Hardware, VRAM, and Storage Requirements

Weight-memory floors below match Chapter 14 Table 14-1 (`parameters * bits / 8`, excluding KV cache, activations, optimizer states, and runtime overhead), paired with practical cluster sizing for multi-file coding trajectories (32k–128k context):

| Model Class | Active Params | 16-bit Weight Floor | Idealized 4-bit Floor | Practical QLoRA SFT GPU Floor | Practical Full bf16 SFT GPU Floor | Serving Floor (bf16 / 4-bit) |
| --- | ---: | ---: | ---: | --- | --- | --- |
| 32B dense | 32B | 64 GB (59.6 GiB) | 16 GB | 1× 80 GB (or 2× 48 GB) | 4–8× 80 GB (FSDP / ZeRO-3) | 2× 48 GB or 1–2× 80 GB / 1× 48 GB |
| 40B sparse MoE | 2.5B | 80 GB (74.5 GiB) | 20 GB | 1–2× 80 GB (or 2× 48 GB) | 8× 80 GB | 2× 80 GB / 1× 48 GB |
| 70B dense | 70B | 140 GB (130.4 GiB) | 35 GB | 2× 80 GB | 8–16× 80 GB | 2–4× 80 GB / 1–2× 48 GB |
| 100B dense | 100B | 200 GB (186.3 GiB) | 50 GB | 2–4× 80 GB | 16× 80 GB | 4× 80 GB / 2× 48 GB |

Additional host prerequisites for an actual E-4 execution:
- **Accelerator class:** NVIDIA H100 / A100 80 GB (or equivalent bf16/FP8-capable data-center GPUs with NVLink/fast interconnect for multi-GPU FSDP/TP).
- **Local NVMe scratch:** `>= 500 GB` for 32–40B runs (`>= 1 TB` for 70–100B runs) to hold base weights, versioned curriculum shards, adapter/full checkpoints, and isolated sealed-evaluation sandboxes.
- **System RAM:** `>= 128 GB` (32–40B) to `>= 256 GB` (70–100B) for weight loading and checkpoint serialization.
- **License & custody check:** Verify open-weight base license terms (e.g., Apache-2.0) and internal training grants before downloading weights or ingesting trajectories.

---

## Step-by-Step Launch Commands

Run all commands from the repository root (`last-commit/`).

### 1. Verify the Drop-In Harness (CPU-Only, Works on Authoring Host)

```bash
pytest -v experiments/e04_canon_coder/test_e04.py
python3 experiments/e04_canon_coder/factorial_eval.py --status
```

### 2. Freeze Pre-Registered Arms Before Training

Before touching weights, pin and record in a signed run manifest:
- Base open-weight checkpoint digest, tokenizer, chat template, and tool-schema version.
- Fixed planner tier and named hosted baseline comparator.
- Sealed held-out repository families and strict UTC temporal split cutoff (`cutoff_utc`).
- Minimum required paired effect (`min_effect`), rights ledger reference, and trial cost budget (including failed sweeps).

### 3. Build and Seal the Curriculum Mix (Gates 1–3)

Filter candidate canonical repositories and accepted trajectories through the fail-closed license allowlist, exact SHA-256 + token-shingle deduplicator, and strict family + temporal cutoff barrier against the sealed held-out eval pool:

```bash
python3 experiments/e04_canon_coder/curriculum.py \
  --train-jsonl data/e04_candidate_train.jsonl \
  --eval-jsonl data/e04_sealed_eval.jsonl \
  --cutoff-utc 2026-10-01T00:00:00Z \
  --jaccard-threshold 0.80 \
  --shingle-size 5
```

To audit an already-split dataset strictly without automatic quarantining (exits non-zero on any family, timestamp, or content leak):

```bash
python3 experiments/e04_canon_coder/curriculum.py \
  --train-jsonl data/e04_train_split.jsonl \
  --eval-jsonl data/e04_sealed_eval.jsonl \
  --cutoff-utc 2026-10-01T00:00:00Z \
  --strict-no-quarantine
```

### 4. Post-Train on GPU Hardware (Action-Loss Masked SFT / QLoRA)

Run parameter-efficient SFT (QLoRA/LoRA) first on the versioned training mix from Step 3:
- Mask prompts, retrieved files, tool output, and failing tracebacks (`loss = 0`); compute loss only on next model edit/action/stop tokens (`loss = 1`), matching Figure 14-3 Gate 4 and Section 14.7.1.
- Record **every** training and evaluation job (including discarded hyperparameter sweeps) into `fixed_tune_eval_cost` for Step 6.

### 5. Execute Sealed 2×2 + Retrieval Comparator Evaluation

Evaluate the frozen post-cutoff, held-out-family task roster across all four factorial cells plus the retrieval-augmented base comparator on canonical code:

| Cell | `model_arm` | `code_arm` | Role |
| --- | --- | --- | --- |
| `A` | `base` | `legacy` | Control baseline on older layout |
| `B` | `tuned` | `legacy` | Tuning alone (tests general transfer vs. canon fit) |
| `C` | `base` | `canon` | Canon alone (isolates standard effect; pairs with E-3) |
| `D` | `tuned` | `canon` | Target interaction (must beat A, B, C, and hosted cost) |
| `C_ret` | `base_retrieval` | `canon` | Optional retrieval comparator for B-09 stop rule |

Write append-only JSONL rows (`task_id`, `model_arm`, `code_arm`, `passed`, `valid_output`, `fault_check_passed`, `repo_family`, `created_at`, `cost_usd`, `tokens_used`, `checkpoint_digest`). Keep every invalid output, timeout, and fault failure in the denominator (`passed=false` or `valid_output=false`).

Then run the 2×2 statistical evaluator and B-09 stop-rule checker:

```bash
python3 experiments/e04_canon_coder/factorial_eval.py \
  --outcomes-jsonl runs/e04_outcomes.jsonl \
  --min-effect 0.05 \
  --require-ci-above-zero \
  --retrieval-threshold 0.80 \
  --amortized-cost-d 0.135 \
  --hosted-baseline 0.18
```

Exit code `2` signals a triggered B-09 stop rule (`STOP`: eval leakage, unauditable license, or retrieval-explained gain).

### 6. Compute Amortized Cost per Validated Outcome and Break-Even Volume

Reproduce the Chapter 14 Figure 14-6 illustrative sensitivity curves (3.0-month life = 15,000 leaves/mo; 1.5-month life = 25,000 leaves/mo) or plug in measured GPU billing:

```bash
# Illustrative Figure 14-6 (3.0-month lifetime -> 15,000 leaves/mo break-even)
python3 experiments/e04_canon_coder/amortized_cost.py \
  --fixed-tune-eval-cost 3600 \
  --monthly-hosting-cost 600 \
  --model-lifetime-months 3.0 \
  --variable-cost-per-leaf 0.06 \
  --hosted-baseline-per-leaf 0.18

# Illustrative Figure 14-6 (1.5-month lifetime -> 25,000 leaves/mo break-even)
python3 experiments/e04_canon_coder/amortized_cost.py \
  --fixed-tune-eval-cost 3600 \
  --monthly-hosting-cost 600 \
  --model-lifetime-months 1.5 \
  --variable-cost-per-leaf 0.06 \
  --hosted-baseline-per-leaf 0.18
```

### 7. Promotion Discipline (Figure 14-5)

Even if `factorial_eval.py` returns `QUALIFY_FOR_SHADOW` and amortized unit cost beats the hosted baseline, the checkpoint does **not** inherit any previous policy's qualification. Promote the complete pinned bundle digest (`weights + tokenizer + template + prompts + tools + canon + checks`) strictly through offline qualification -> shadow traffic -> bounded canary -> tier-0 production with atomic rollback to `D_prev`.

---

## Current Result

**Result: Not run (single 24 GB RTX 3090 insufficient for 30-100B training; corpus & allocation open)** (`status: not_run_gpu_blocked`). No checkpoint has been trained, no empirical E-4 outcome exists, and blockers `A-05` / `B-09` / `GAP-11` remain open until a multi-GPU cluster run with a licensed corpus completes and is archived.
