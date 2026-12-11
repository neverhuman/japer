# E-6 Voice Paired-Power & Acoustic Waterfall Drop-In Harness

- **Experiment ID:** `E-6` (`E-6a` paired whole-device power + `E-6b` six-lane causal acoustic waterfall)
- **Status:** `not_run_hardware_blocked` (`[EXPERIMENT NOT RUN]`)
- **Blocking hardware:** This headless execution host has no physical wall-plug/battery power meter and no physical loudspeaker-to-microphone acoustic loopback rig.
- **Unlocks once run on physical hardware:** Thesis `T-08` (Chapter 18), Inputs `A-02` and `A-03`, Blockers `B-11` and `B-12`, Gap `GAP-18`.
- **Governing contracts:** `experiments/PREREGISTRATION.md` (Section 9), `draft/appendices/appendix-c-experiment-protocols.md` (Section C.6), `docs/07-experiments.md` (EX09 & EX10 fieldbook limits).

> **Scope honesty:** Every fixture under `fixtures/` is explicitly tagged `"synthetic_fixture": true` and exercises fail-closed validation and statistical reporting only. Running this harness on synthetic fixtures always emits `"status": "not_run_hardware_blocked"` and closes zero blockers (`B-11`, `B-12`, `GAP-18` remain open).

---

## Modules

### 1. `power_audit.py` (`E-6a` Paired Whole-Device Power Validator)

Validates paired JSONL power logs fail-closed and computes stratified paired percentile bootstrap 95% confidence intervals (5,000 resamples, fixed seed `20261211`) via `experiments/common/stats.py`.

Enforced fieldbook rules (EX09 / C.6 / B-11):
- **Pinned controls per pair:** `device_id`, `pass_mode` (`live` vs. `final`), `candidate_id` / `comparator_id`, `duty_cycle` (`silence`, `sparse_speech`, `dense_speech` with bounded `duty_cycle_speech_fraction`), `thermal_state` (plus optional starting SoC temperature drift check), and equal `elapsed_audio_s`.
- **Strict live vs. final separation:** Rejects pairing `live` with `final` and never pools `live` and `final` passes across strata.
- **Measurement boundary discipline (Figure 18-3):** Rejects equating `process_cpu_energy`, `cpu_core_registers`, or `soc_package` counters (including disguised RAPL / `powermetrics` meter IDs) with whole-device wall-plug or battery-meter power.
- **Unit & dimensional physics check:** Rejects swapping or mixing Joules-per-source-audio-second (`J/audio_s`) with average Watts (`W`), enforcing `energy_j_per_audio_s == avg_power_w * (wall_time_s / elapsed_audio_s)` within tolerance.
- **Pre-set accuracy & latency guardrails:** Checks WER delta, entity-error delta, wake-miss rate, p95 latency, and wake latency BEFORE admitting any energy win.
- **Null & regression parity:** Positive wins, partial savings, nulls, regressions (e.g., dense speech or final pass), and guardrail rejections print in identical schema.

### 2. `six_lane_audit.py` (`E-6b` Six-Lane Causal Record & Acoustic Waterfall Validator)

Validates single-writer, append-only SHA-256 hash-chained six-lane causal logs and computes per-stage and end-to-end latency waterfalls via `experiments/common/stats.py`.

Enforced fieldbook rules (EX10 / C.6 / B-12):
- **Six canonical lanes:** `heard`, `known`, `thought`, `did`, `said`, `meta` with monotonic `seq`, non-decreasing `ts_ms`, and Haber-Stornetta SHA-256 `prev_hash -> entry_hash` chaining from `GENESIS_HASH`.
- **Acoustic evidence honesty (B-12 stop rule):** Rejects any trace offering `software_clock`, `synthetic_pcm`, `simulated_echo`, or `synthetic_fixture: true` as acoustic evidence.
- **Live vs. final ASR pass separation:** Every `heard` entry declares `asr_pass` (`live` or `final`) without conflating fields, and `turn_waterfall.streaming_asr_pass_source` must be `live`.
- **Barge-in hard-cut split:** Interrupted turns MUST split `said` into non-empty `spoken_delivered` and `unspoken_canceled` matching `full_planned_text`, record buffer flush + TTS abort + bounded cutoff time, and keep canceled words out of downstream delivered context.
- **`release_digest` join key:** Validates `release_digest == compute_release_digest(artifact_digest, config_digest)` across `meta` and `did`, rejecting binary-only digests (`release_digest == artifact_digest`).
- **Read-only action correctness:** Verifies `policy_gate_verdict`, `queue_mutated == False` on read-only Lab W-17 turns, and separated `intended_effect` vs. `observed_effect`.
- **Non-additive waterfall quantiles:** Computes p50, IQR, and p95 for all seven Figure 18-2 stages plus direct per-turn `e2e_speech_end_to_first_audio_ms` (and prints `naive_sum_of_stage_p95_ms` separately as a diagnostic so per-stage p95s are never summed as E2E).

---

## Synthetic Fixtures (`fixtures/`)

| Fixture | Purpose | Expected Outcome |
| --- | --- | --- |
| `fixtures/e6a_valid_paired_wall_meter.jsonl` | Valid synthetic paired wall-meter log across `live` (`silence`, `sparse_speech`, `dense_speech`) and `final` (`sparse_speech`, 15x RTF burst) | `valid=true`, `status="not_run_hardware_blocked"`, 4 separated strata |
| `fixtures/e6a_invalid_cpu_as_wall_plug.jsonl` | Malformed log claiming `whole_device` scope on `process_cpu_energy` / disguised `powermetrics` counter | Fail-closed reject (`CPU_AS_WALL_PLUG_MISREPRESENTATION`) |
| `fixtures/e6a_invalid_unit_mix.jsonl` | Malformed log swapping `W` / `J/audio_s` units and copying `0.40 J/audio_s` as `0.40 W` at 10x RTF | Fail-closed reject (`MIXED_ENERGY_POWER_UNITS`, `JOULES_WATTS_DIMENSIONAL_MISMATCH`) |
| `fixtures/e6a_guardrail_breach.jsonl` | Valid schema with ~58% power cut that breaches WER, wake-miss, and p95 latency guardrails | `valid=true`, `energy_win_admitted=false`, `verdict="REJECTED_GUARDRAIL_BREACH"` |
| `fixtures/e6b_valid_barge_in_traces.jsonl` | Valid synthetic hash-chained 4-turn Lab W-17 trace with 2 barge-in hard-cut turns, valid `release_digest`, and separated live/final passes | `valid=true`, `status="not_run_hardware_blocked"`, `hash_chain_valid=true`, 0 queue writes |
| `fixtures/e6b_invalid_software_as_acoustic.jsonl` | Malformed trace offering `software_clock` + `simulated_echo` with `claims_acoustic_evidence=true` | Fail-closed reject (`SOFTWARE_TIMESTAMP_AS_ACOUSTIC_EVIDENCE`, `SIMULATED_ECHO_AS_ACOUSTIC_EVIDENCE`) |
| `fixtures/e6b_invalid_unsplit_barge_in.jsonl` | Malformed interrupted turn missing `spoken_delivered`/`unspoken_canceled` split and using a binary-only `release_digest` | Fail-closed reject (`MISSING_BARGE_IN_SAID_SPLIT`, `BINARY_ONLY_RELEASE_DIGEST`) |

---

## Usage & Verification

Run from the repository root (`last-commit/`):

```bash
# Run the full E-6 test suite
pytest -v experiments/e06_voice_bench/test_e06.py

# Validate a paired E-6a power log
python3 experiments/e06_voice_bench/power_audit.py \
  experiments/e06_voice_bench/fixtures/e6a_valid_paired_wall_meter.jsonl

# Validate an E-6b hash-chained six-lane trace
python3 experiments/e06_voice_bench/six_lane_audit.py \
  experiments/e06_voice_bench/fixtures/e6b_valid_barge_in_traces.jsonl

# Privacy & home-path scan
python3 tools/scan_private.py --check-home-paths --paths experiments/e06_voice_bench
```

## Drop-In Hardware Execution Checklist (Future Physical Rig)

To transition `E-6` from `not_run_hardware_blocked` to an archived hardware run:
1. Capture paired `E-6a` runs on a calibrated external wall-plug or battery power meter (`measurement_boundary: "whole_device_wall_meter"` or `"whole_device_battery_meter"`, `synthetic_fixture: false`) across all three duty cycles (`silence`, `sparse_speech`, `dense_speech`) with `live` and `final` passes logged separately and counterbalanced run order.
2. Capture `E-6b` turns across a physical loudspeaker-to-microphone loopback (`clock_source: "hardware_loopback"`, `echo_mode: "physical_speaker_mic_loopback"`, `claims_acoustic_evidence: true`, `synthetic_fixture: false`) executing the Lab W-17 read-only scenario with overlapping speech and mid-utterance barge-in.
3. Run both `power_audit.py` and `six_lane_audit.py --require-hardware-loopback` on the archived JSONL receipts and verify exit code `0` and `"status": "hardware_log_validated"` / `"hardware_loopback_validated"`.
