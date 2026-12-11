#!/usr/bin/env python3
"""E-6a Paired Whole-Device Speech Power Audit & Statistical Validator.

Drop-in validator for Experiment E-6a (Chapter 18, Appendix C.6, Blockers B-11
and Thesis T-08). Enforces all binding fieldbook rules (EX09):

1. Pins device_id, pass_mode ("live" | "final"), comparator_id, duty_cycle
   ("silence" | "sparse_speech" | "dense_speech"), thermal_state, and equal
   elapsed_audio_s across every paired trial.
2. Strictly separates live and final speech passes (never pooled).
3. Rejects equating process CPU energy / CPU core registers / SoC package
   counters with whole-device wall-plug or battery-meter power.
4. Rejects mixing Joules-per-source-audio-second (J/audio_s) with average
   Watts (W), enforcing dimensional physics:
       energy_j_per_audio_s == avg_power_w * (wall_time_s / elapsed_audio_s)
5. Enforces pre-set accuracy (WER, entity error, wake miss) and latency
   (p95 end-to-end and wake latency) guardrails BEFORE admitting any energy win.
6. Computes deterministic paired percentile bootstrap 95% CIs (5,000 resamples,
   seed 20261211) via experiments/common/stats.py, printing wins, nulls,
   regressions, and guardrail rejections identically.

Current repository status: not_run_hardware_blocked (headless host has no
physical wall-plug/battery power meter or acoustic test rig).
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from dataclasses import asdict, dataclass, field
import json
import math
from pathlib import Path
import sys
from typing import Any, Mapping, Sequence

_EXPERIMENTS_DIR = Path(__file__).resolve().parents[1]
if str(_EXPERIMENTS_DIR) not in sys.path:
    sys.path.insert(0, str(_EXPERIMENTS_DIR))

from common.stats import paired_bootstrap_ci, quantile  # noqa: E402

HARNESS_STATUS = "not_run_hardware_blocked"
BOOTSTRAP_RESAMPLES = 5000
BOOTSTRAP_SEED = 20261211

ALLOWED_PASS_MODES = frozenset({"live", "final"})
ALLOWED_DUTY_CYCLES = frozenset({"silence", "sparse_speech", "dense_speech"})
WHOLE_DEVICE_BOUNDARIES = frozenset(
    {"whole_device_wall_meter", "whole_device_battery_meter"}
)
SUB_DEVICE_BOUNDARIES = frozenset(
    {"cpu_core_registers", "process_cpu_energy", "soc_package"}
)
ALLOWED_BOUNDARIES = WHOLE_DEVICE_BOUNDARIES | SUB_DEVICE_BOUNDARIES

# Signatures indicating a CPU/process counter rather than an external meter.
_CPU_COUNTER_MARKERS = (
    "rapl",
    "powermetrics",
    "perf_energy",
    "msr_pkg",
    "msr_core",
    "cpu_reg",
    "proc_cpu",
    "process_cpu",
    "cputime",
)

_WHOLE_DEVICE_CLAIMS = frozenset(
    {"whole_device", "whole_device_wall_meter", "whole_device_battery_meter", "wall_plug", "e6a"}
)

_DUTY_FRACTION_BOUNDS: dict[str, tuple[float, float]] = {
    "silence": (0.0, 0.05),
    "sparse_speech": (0.05, 0.70),
    "dense_speech": (0.70, 1.0),
}


@dataclass(frozen=True)
class ValidationError:
    pair_id: str
    code: str
    message: str


@dataclass(frozen=True)
class PowerGuardrails:
    """Pre-registered accuracy, wake, latency, and power ratio gates for E-6a."""

    max_wer_delta_pp: float = 0.50
    max_entity_error_delta_pp: float = 0.50
    max_wake_miss_rate: float = 0.02
    max_p95_latency_ms: float = 350.0
    max_p95_latency_delta_ms: float = 40.0
    max_wake_latency_p95_ms: float = 30.0
    target_power_ratio_upper: float = 0.50
    elapsed_audio_tol_s: float = 1e-3
    dimensional_rel_tol: float = 0.02
    max_start_temp_delta_c: float = 3.0


@dataclass(frozen=True)
class BootstrapEstimate:
    estimate: float
    ci_lower: float
    ci_upper: float


@dataclass(frozen=True)
class StratumReport:
    device_id: str
    candidate_id: str
    comparator_id: str
    pass_mode: str
    duty_cycle: str
    measurement_boundary: str
    n_pairs: int
    counterbalanced_orders: dict[str, int]
    candidate_power_w_median: float
    candidate_power_w_iqr: float
    comparator_power_w_median: float
    comparator_power_w_iqr: float
    power_w_diff_mean_ci: BootstrapEstimate
    power_w_diff_median_ci: BootstrapEstimate
    power_ratio_ci: BootstrapEstimate
    candidate_energy_j_per_audio_s_median: float
    comparator_energy_j_per_audio_s_median: float
    energy_j_per_audio_s_diff_mean_ci: BootstrapEstimate
    wer_delta_pp_mean_ci: BootstrapEstimate
    p95_latency_delta_ms_mean_ci: BootstrapEstimate
    candidate_p95_latency_ms_p95: float
    candidate_max_wake_miss_rate: float
    candidate_max_wake_latency_p95_ms: float | None
    entity_error_delta_pp_mean: float | None
    guardrails_passed: bool
    guardrail_failures: list[str]
    statistically_lower_power: bool
    meets_t08_half_power_target: bool
    energy_win_admitted: bool
    hardware_backed: bool
    verdict: str


@dataclass(frozen=True)
class PowerAuditReport:
    experiment_id: str
    status: str
    evidence_class: str
    valid: bool
    n_records: int
    n_valid_pairs: int
    live_and_final_separated: bool
    hardware_blocked_reason: str | None
    errors: list[ValidationError] = field(default_factory=list)
    strata: list[StratumReport] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def _is_finite_number(val: Any) -> bool:
    return isinstance(val, (int, float)) and not isinstance(val, bool) and math.isfinite(val)


def _require_non_empty_str(val: Any) -> str | None:
    if isinstance(val, str) and val.strip():
        return val.strip()
    return None


def _iqr(vals: Sequence[float]) -> float:
    return quantile(vals, 0.75) - quantile(vals, 0.25)


def _validate_arm_metrics(
    pair_id: str,
    arm_name: str,
    arm: Mapping[str, Any],
    guardrails: PowerGuardrails,
    errors: list[ValidationError],
) -> None:
    """Validate unit tags, dimensional physics, and finite quality/latency values."""
    # Strict unit tags: reject swapping or mixing Watts with J/audio_s.
    power_unit = arm.get("power_unit")
    energy_unit = arm.get("energy_unit")
    if power_unit != "W":
        errors.append(
            ValidationError(
                pair_id,
                "MIXED_ENERGY_POWER_UNITS",
                f"{arm_name}.power_unit must be 'W' (got {power_unit!r}); "
                "Joules per audio-second are not Watts.",
            )
        )
    if energy_unit != "J/audio_s":
        errors.append(
            ValidationError(
                pair_id,
                "MIXED_ENERGY_POWER_UNITS",
                f"{arm_name}.energy_unit must be 'J/audio_s' (got {energy_unit!r}); "
                "average Watts cannot be logged as Joules per audio-second.",
            )
        )

    # Strictly positive finite physical quantities.
    numeric_pos_fields = ("elapsed_audio_s", "wall_time_s", "avg_power_w", "energy_j_per_audio_s")
    for fname in numeric_pos_fields:
        val = arm.get(fname)
        if not _is_finite_number(val) or float(val) <= 0.0:
            errors.append(
                ValidationError(
                    pair_id,
                    "INVALID_NUMERIC_METRIC",
                    f"{arm_name}.{fname} must be a positive finite number (got {val!r}).",
                )
            )

    # Dimensional consistency: E / elapsed_audio_s == P_avg * (wall_time_s / elapsed_audio_s).
    if all(_is_finite_number(arm.get(f)) and float(arm[f]) > 0.0 for f in numeric_pos_fields):
        elapsed_audio_s = float(arm["elapsed_audio_s"])
        wall_time_s = float(arm["wall_time_s"])
        avg_power_w = float(arm["avg_power_w"])
        energy_j_per_audio_s = float(arm["energy_j_per_audio_s"])

        expected_j = avg_power_w * (wall_time_s / elapsed_audio_s)
        rel_err = abs(energy_j_per_audio_s - expected_j) / max(expected_j, 1e-12)
        if rel_err > guardrails.dimensional_rel_tol:
            rtf = elapsed_audio_s / wall_time_s
            errors.append(
                ValidationError(
                    pair_id,
                    "JOULES_WATTS_DIMENSIONAL_MISMATCH",
                    f"{arm_name}: energy_j_per_audio_s={energy_j_per_audio_s:.4f} contradicts "
                    f"avg_power_w={avg_power_w:.4f} * (wall_time_s={wall_time_s:.3f} / "
                    f"elapsed_audio_s={elapsed_audio_s:.3f}) = {expected_j:.4f} "
                    f"(RTF={rtf:.2f}x, rel_err={rel_err:.3f} > {guardrails.dimensional_rel_tol}).",
                )
            )

        if "total_energy_j" in arm and arm["total_energy_j"] is not None:
            tot = arm["total_energy_j"]
            if not _is_finite_number(tot) or float(tot) <= 0.0:
                errors.append(
                    ValidationError(
                        pair_id,
                        "INVALID_NUMERIC_METRIC",
                        f"{arm_name}.total_energy_j must be positive finite (got {tot!r}).",
                    )
                )
            else:
                expected_tot = avg_power_w * wall_time_s
                tot_err = abs(float(tot) - expected_tot) / max(expected_tot, 1e-12)
                if tot_err > guardrails.dimensional_rel_tol:
                    errors.append(
                        ValidationError(
                            pair_id,
                            "TOTAL_ENERGY_MISMATCH",
                            f"{arm_name}.total_energy_j={float(tot):.4f} contradicts "
                            f"avg_power_w * wall_time_s = {expected_tot:.4f}.",
                        )
                    )

    # Accuracy & latency fields (finite, non-negative, ordered median <= p95).
    wer = arm.get("wer_pct")
    if not _is_finite_number(wer) or not (0.0 <= float(wer) <= 500.0):
        errors.append(
            ValidationError(
                pair_id,
                "INVALID_NUMERIC_METRIC",
                f"{arm_name}.wer_pct must be finite in [0, 500] (got {wer!r}).",
            )
        )

    wake_miss = arm.get("wake_miss_rate")
    if not _is_finite_number(wake_miss) or not (0.0 <= float(wake_miss) <= 1.0):
        errors.append(
            ValidationError(
                pair_id,
                "INVALID_NUMERIC_METRIC",
                f"{arm_name}.wake_miss_rate must be finite in [0, 1] (got {wake_miss!r}).",
            )
        )

    med_lat = arm.get("median_latency_ms")
    p95_lat = arm.get("p95_latency_ms")
    if not _is_finite_number(med_lat) or float(med_lat) <= 0.0:
        errors.append(
            ValidationError(
                pair_id,
                "INVALID_NUMERIC_METRIC",
                f"{arm_name}.median_latency_ms must be positive finite (got {med_lat!r}).",
            )
        )
    if not _is_finite_number(p95_lat) or float(p95_lat) <= 0.0:
        errors.append(
            ValidationError(
                pair_id,
                "INVALID_NUMERIC_METRIC",
                f"{arm_name}.p95_latency_ms must be positive finite (got {p95_lat!r}).",
            )
        )
    elif _is_finite_number(med_lat) and float(p95_lat) < float(med_lat):
        errors.append(
            ValidationError(
                pair_id,
                "LATENCY_QUANTILE_INVERSION",
                f"{arm_name}.p95_latency_ms ({p95_lat}) < median_latency_ms ({med_lat}).",
            )
        )

    if "entity_error_pct" in arm and arm["entity_error_pct"] is not None:
        ent = arm["entity_error_pct"]
        if not _is_finite_number(ent) or float(ent) < 0.0:
            errors.append(
                ValidationError(
                    pair_id,
                    "INVALID_NUMERIC_METRIC",
                    f"{arm_name}.entity_error_pct must be non-negative finite (got {ent!r}).",
                )
            )

    if "wake_latency_p95_ms" in arm and arm["wake_latency_p95_ms"] is not None:
        wlat = arm["wake_latency_p95_ms"]
        if not _is_finite_number(wlat) or float(wlat) < 0.0:
            errors.append(
                ValidationError(
                    pair_id,
                    "INVALID_NUMERIC_METRIC",
                    f"{arm_name}.wake_latency_p95_ms must be non-negative finite (got {wlat!r}).",
                )
            )


def _validate_boundary(
    pair_id: str,
    claimed_scope: Any,
    cand: Mapping[str, Any],
    comp: Mapping[str, Any],
    require_whole_device: bool,
    errors: list[ValidationError],
) -> None:
    """Enforce Figure 18-3 measurement boundary separation and reject CPU-as-wall claims."""
    cand_b = cand.get("measurement_boundary")
    comp_b = comp.get("measurement_boundary")

    for arm_name, bval in (("candidate", cand_b), ("comparator", comp_b)):
        if bval not in ALLOWED_BOUNDARIES:
            errors.append(
                ValidationError(
                    pair_id,
                    "UNKNOWN_MEASUREMENT_BOUNDARY",
                    f"{arm_name}.measurement_boundary={bval!r} not in {sorted(ALLOWED_BOUNDARIES)}.",
                )
            )

    if cand_b in ALLOWED_BOUNDARIES and comp_b in ALLOWED_BOUNDARIES and cand_b != comp_b:
        errors.append(
            ValidationError(
                pair_id,
                "MISMATCHED_MEASUREMENT_BOUNDARY",
                f"candidate boundary {cand_b!r} != comparator boundary {comp_b!r}.",
            )
        )

    # Catch CPU/process counters masquerading as external meters via meter_id/meter_source.
    for arm_name, arm in (("candidate", cand), ("comparator", comp)):
        bval = arm.get("measurement_boundary")
        meter_desc = f"{arm.get('meter_id', '')} {arm.get('meter_source', '')}".lower()
        if bval in WHOLE_DEVICE_BOUNDARIES:
            if not _require_non_empty_str(arm.get("meter_id")):
                errors.append(
                    ValidationError(
                        pair_id,
                        "MISSING_METER_ID",
                        f"{arm_name} claims {bval!r} without a pinned external meter_id.",
                    )
                )
            if any(marker in meter_desc for marker in _CPU_COUNTER_MARKERS):
                errors.append(
                    ValidationError(
                        pair_id,
                        "CPU_AS_WALL_PLUG_MISREPRESENTATION",
                        f"{arm_name} claims {bval!r} using CPU/process counter "
                        f"({meter_desc.strip()!r}); process/core CPU energy is not wall power.",
                    )
                )

    scope_norm = str(claimed_scope).strip().lower() if claimed_scope is not None else ""
    claims_whole = scope_norm in _WHOLE_DEVICE_CLAIMS
    if claims_whole and (cand_b in SUB_DEVICE_BOUNDARIES or comp_b in SUB_DEVICE_BOUNDARIES):
        errors.append(
            ValidationError(
                pair_id,
                "CPU_AS_WALL_PLUG_MISREPRESENTATION",
                f"Record claims scope {claimed_scope!r} but measures sub-device boundary "
                f"(candidate={cand_b!r}, comparator={comp_b!r}); refusing to equate CPU/package "
                "energy with whole-device wall-plug power.",
            )
        )
    elif require_whole_device and (
        cand_b in SUB_DEVICE_BOUNDARIES or comp_b in SUB_DEVICE_BOUNDARIES
    ):
        errors.append(
            ValidationError(
                pair_id,
                "WHOLE_DEVICE_METER_REQUIRED",
                f"E-6a gate requires whole_device_wall_meter or whole_device_battery_meter "
                f"(got candidate={cand_b!r}, comparator={comp_b!r}).",
            )
        )


def _validate_pinned_controls(
    pair_id: str,
    record: Mapping[str, Any],
    guardrails: PowerGuardrails,
    errors: list[ValidationError],
) -> None:
    """Verify device, pass_mode, comparator, duty_cycle, thermal_state, and elapsed_audio_s."""
    controls = record.get("controls")
    cand = record.get("candidate")
    comp = record.get("comparator")
    if not isinstance(controls, Mapping) or not isinstance(cand, Mapping) or not isinstance(comp, Mapping):
        errors.append(
            ValidationError(
                pair_id,
                "MALFORMED_PAIR_RECORD",
                "Each E-6a record must contain object fields: controls, candidate, comparator.",
            )
        )
        return

    # 1. device_id
    dev_ctl = _require_non_empty_str(controls.get("device_id"))
    dev_cand = _require_non_empty_str(cand.get("device_id"))
    dev_comp = _require_non_empty_str(comp.get("device_id"))
    if not (dev_ctl and dev_cand and dev_comp):
        errors.append(ValidationError(pair_id, "UNPINNED_DEVICE", "device_id must be non-empty on controls and both arms."))
    elif not (dev_ctl == dev_cand == dev_comp):
        errors.append(
            ValidationError(
                pair_id,
                "MISMATCHED_DEVICE",
                f"device_id mismatch: controls={dev_ctl!r}, candidate={dev_cand!r}, comparator={dev_comp!r}.",
            )
        )

    # 2. pass_mode (strict live vs. final separation)
    pm_ctl = controls.get("pass_mode")
    pm_cand = cand.get("pass_mode")
    pm_comp = comp.get("pass_mode")
    if pm_ctl not in ALLOWED_PASS_MODES or pm_cand not in ALLOWED_PASS_MODES or pm_comp not in ALLOWED_PASS_MODES:
        errors.append(
            ValidationError(
                pair_id,
                "INVALID_PASS_MODE",
                f"pass_mode must be 'live' or 'final' (got controls={pm_ctl!r}, "
                f"candidate={pm_cand!r}, comparator={pm_comp!r}).",
            )
        )
    elif not (pm_ctl == pm_cand == pm_comp):
        errors.append(
            ValidationError(
                pair_id,
                "MIXED_LIVE_FINAL_PASS",
                f"Cannot pair live and final speech passes: controls={pm_ctl!r}, "
                f"candidate={pm_cand!r}, comparator={pm_comp!r}.",
            )
        )

    # 3. comparator_id & candidate_id
    comp_ctl = _require_non_empty_str(controls.get("comparator_id"))
    comp_arm = _require_non_empty_str(comp.get("model_id"))
    cand_ctl = _require_non_empty_str(controls.get("candidate_id"))
    cand_arm = _require_non_empty_str(cand.get("model_id"))
    if not (comp_ctl and comp_arm and cand_ctl and cand_arm):
        errors.append(
            ValidationError(
                pair_id,
                "UNPINNED_COMPARATOR",
                "comparator_id, candidate_id, and arm model_id fields must be non-empty.",
            )
        )
    else:
        if comp_ctl != comp_arm:
            errors.append(
                ValidationError(
                    pair_id,
                    "MISMATCHED_COMPARATOR",
                    f"controls.comparator_id={comp_ctl!r} != comparator.model_id={comp_arm!r}.",
                )
            )
        if cand_ctl != cand_arm:
            errors.append(
                ValidationError(
                    pair_id,
                    "MISMATCHED_CANDIDATE",
                    f"controls.candidate_id={cand_ctl!r} != candidate.model_id={cand_arm!r}.",
                )
            )
        if cand_arm == comp_arm:
            errors.append(
                ValidationError(
                    pair_id,
                    "IDENTICAL_CANDIDATE_AND_COMPARATOR",
                    f"candidate and comparator cannot share identical model_id {cand_arm!r}.",
                )
            )

    # 4. duty_cycle and duty_cycle_speech_fraction
    dc_ctl = controls.get("duty_cycle")
    dc_cand = cand.get("duty_cycle")
    dc_comp = comp.get("duty_cycle")
    if dc_ctl not in ALLOWED_DUTY_CYCLES or dc_cand not in ALLOWED_DUTY_CYCLES or dc_comp not in ALLOWED_DUTY_CYCLES:
        errors.append(
            ValidationError(
                pair_id,
                "INVALID_DUTY_CYCLE",
                f"duty_cycle must be one of {sorted(ALLOWED_DUTY_CYCLES)} "
                f"(got controls={dc_ctl!r}, candidate={dc_cand!r}, comparator={dc_comp!r}).",
            )
        )
    elif not (dc_ctl == dc_cand == dc_comp):
        errors.append(
            ValidationError(
                pair_id,
                "MISMATCHED_DUTY_CYCLE",
                f"duty_cycle mismatch: controls={dc_ctl!r}, candidate={dc_cand!r}, comparator={dc_comp!r}.",
            )
        )
    else:
        frac_ctl = controls.get("duty_cycle_speech_fraction")
        frac_cand = cand.get("duty_cycle_speech_fraction")
        frac_comp = comp.get("duty_cycle_speech_fraction")
        if not all(_is_finite_number(x) and 0.0 <= float(x) <= 1.0 for x in (frac_ctl, frac_cand, frac_comp)):
            errors.append(
                ValidationError(
                    pair_id,
                    "INVALID_DUTY_CYCLE_FRACTION",
                    "duty_cycle_speech_fraction must be finite in [0.0, 1.0] on controls and both arms.",
                )
            )
        else:
            f_ctl, f_cand, f_comp = float(frac_ctl), float(frac_cand), float(frac_comp)
            if abs(f_ctl - f_cand) > 1e-6 or abs(f_ctl - f_comp) > 1e-6:
                errors.append(
                    ValidationError(
                        pair_id,
                        "MISMATCHED_DUTY_CYCLE_FRACTION",
                        f"duty_cycle_speech_fraction mismatch: {f_ctl}, {f_cand}, {f_comp}.",
                    )
                )
            lo_b, hi_b = _DUTY_FRACTION_BOUNDS[dc_ctl]
            if not (lo_b <= f_ctl <= hi_b):
                errors.append(
                    ValidationError(
                        pair_id,
                        "DUTY_CYCLE_REGIME_MISMATCH",
                        f"duty_cycle={dc_ctl!r} requires speech fraction in [{lo_b}, {hi_b}], got {f_ctl}.",
                    )
                )

    # 5. thermal_state (+ optional start temperature check)
    th_ctl = _require_non_empty_str(controls.get("thermal_state"))
    th_cand = _require_non_empty_str(cand.get("thermal_state"))
    th_comp = _require_non_empty_str(comp.get("thermal_state"))
    if not (th_ctl and th_cand and th_comp):
        errors.append(
            ValidationError(
                pair_id,
                "UNPINNED_THERMAL_STATE",
                "thermal_state must be non-empty on controls and both arms.",
            )
        )
    elif not (th_ctl == th_cand == th_comp):
        errors.append(
            ValidationError(
                pair_id,
                "MISMATCHED_THERMAL_STATE",
                f"thermal_state mismatch: controls={th_ctl!r}, candidate={th_cand!r}, comparator={th_comp!r}.",
            )
        )

    if "soc_temp_start_c" in cand and "soc_temp_start_c" in comp:
        tc, tb = cand["soc_temp_start_c"], comp["soc_temp_start_c"]
        if not (_is_finite_number(tc) and _is_finite_number(tb)):
            errors.append(
                ValidationError(
                    pair_id,
                    "INVALID_NUMERIC_METRIC",
                    "soc_temp_start_c must be finite when provided.",
                )
            )
        elif abs(float(tc) - float(tb)) > guardrails.max_start_temp_delta_c:
            errors.append(
                ValidationError(
                    pair_id,
                    "THERMAL_DRIFT_EXCEEDED",
                    f"Starting SoC temp delta {abs(float(tc) - float(tb)):.2f}C exceeds "
                    f"{guardrails.max_start_temp_delta_c:.2f}C limit.",
                )
            )

    # 6. Equal elapsed source audio duration across pair.
    ea_ctl = controls.get("elapsed_audio_s")
    ea_cand = cand.get("elapsed_audio_s")
    ea_comp = comp.get("elapsed_audio_s")
    if all(_is_finite_number(x) and float(x) > 0.0 for x in (ea_ctl, ea_cand, ea_comp)):
        e_ctl, e_cand, e_comp = float(ea_ctl), float(ea_cand), float(ea_comp)
        if (
            abs(e_ctl - e_cand) > guardrails.elapsed_audio_tol_s
            or abs(e_ctl - e_comp) > guardrails.elapsed_audio_tol_s
        ):
            errors.append(
                ValidationError(
                    pair_id,
                    "UNEQUAL_ELAPSED_AUDIO",
                    f"Paired runs must cover equal elapsed audio: controls={e_ctl}, "
                    f"candidate={e_cand}, comparator={e_comp}.",
                )
            )
    else:
        errors.append(
            ValidationError(
                pair_id,
                "INVALID_ELAPSED_AUDIO",
                "elapsed_audio_s must be positive finite on controls and both arms.",
            )
        )


def _evaluate_stratum(
    key: tuple[str, str, str, str, str, str],
    pairs: Sequence[Mapping[str, Any]],
    guardrails: PowerGuardrails,
    n_resamples: int,
    seed: int,
    *,
    hardware_backed: bool,
) -> StratumReport:
    device_id, candidate_id, comparator_id, pass_mode, duty_cycle, boundary = key

    cand_w = [float(p["candidate"]["avg_power_w"]) for p in pairs]
    comp_w = [float(p["comparator"]["avg_power_w"]) for p in pairs]
    cand_j = [float(p["candidate"]["energy_j_per_audio_s"]) for p in pairs]
    comp_j = [float(p["comparator"]["energy_j_per_audio_s"]) for p in pairs]
    cand_wer = [float(p["candidate"]["wer_pct"]) for p in pairs]
    comp_wer = [float(p["comparator"]["wer_pct"]) for p in pairs]
    cand_lat = [float(p["candidate"]["p95_latency_ms"]) for p in pairs]
    comp_lat = [float(p["comparator"]["p95_latency_ms"]) for p in pairs]
    cand_wake_miss = [float(p["candidate"]["wake_miss_rate"]) for p in pairs]

    orders: dict[str, int] = defaultdict(int)
    for p in pairs:
        orders[str(p.get("run_order", "unspecified"))] += 1

    # Paired bootstrap 95% CIs via experiments/common/stats.py (deterministic seed).
    pw_mean = BootstrapEstimate(
        *paired_bootstrap_ci(cand_w, comp_w, n_resamples=n_resamples, seed=seed, stat="mean")
    )
    pw_med = BootstrapEstimate(
        *paired_bootstrap_ci(cand_w, comp_w, n_resamples=n_resamples, seed=seed, stat="median")
    )
    ej_mean = BootstrapEstimate(
        *paired_bootstrap_ci(cand_j, comp_j, n_resamples=n_resamples, seed=seed, stat="mean")
    )

    log_obs, log_lo, log_hi = paired_bootstrap_ci(
        [math.log(x) for x in cand_w],
        [math.log(y) for y in comp_w],
        n_resamples=n_resamples,
        seed=seed,
        stat="mean",
    )
    power_ratio_ci = BootstrapEstimate(math.exp(log_obs), math.exp(log_lo), math.exp(log_hi))

    wer_delta_ci = BootstrapEstimate(
        *paired_bootstrap_ci(cand_wer, comp_wer, n_resamples=n_resamples, seed=seed, stat="mean")
    )
    lat_delta_ci = BootstrapEstimate(
        *paired_bootstrap_ci(cand_lat, comp_lat, n_resamples=n_resamples, seed=seed, stat="mean")
    )

    cand_lat_p95 = quantile(cand_lat, 0.95)
    cand_max_wake_miss = max(cand_wake_miss)

    wake_lats = [
        float(p["candidate"]["wake_latency_p95_ms"])
        for p in pairs
        if p["candidate"].get("wake_latency_p95_ms") is not None
    ]
    cand_max_wake_lat = max(wake_lats) if wake_lats else None

    ent_pairs = [
        (float(p["candidate"]["entity_error_pct"]), float(p["comparator"]["entity_error_pct"]))
        for p in pairs
        if p["candidate"].get("entity_error_pct") is not None
        and p["comparator"].get("entity_error_pct") is not None
    ]
    ent_delta_mean = (
        sum(c - b for c, b in ent_pairs) / len(ent_pairs) if ent_pairs else None
    )

    # Pre-set accuracy, wake, and latency guardrails (MUST pass before admitting any energy win).
    guardrail_failures: list[str] = []
    if wer_delta_ci.estimate > guardrails.max_wer_delta_pp:
        guardrail_failures.append(
            f"wer_delta_pp={wer_delta_ci.estimate:+.3f} > max_wer_delta_pp={guardrails.max_wer_delta_pp:.3f}"
        )
    if ent_delta_mean is not None and ent_delta_mean > guardrails.max_entity_error_delta_pp:
        guardrail_failures.append(
            f"entity_error_delta_pp={ent_delta_mean:+.3f} > "
            f"max_entity_error_delta_pp={guardrails.max_entity_error_delta_pp:.3f}"
        )
    if cand_max_wake_miss > guardrails.max_wake_miss_rate:
        guardrail_failures.append(
            f"wake_miss_rate={cand_max_wake_miss:.4f} > max_wake_miss_rate={guardrails.max_wake_miss_rate:.4f}"
        )
    if cand_lat_p95 > guardrails.max_p95_latency_ms:
        guardrail_failures.append(
            f"candidate_p95_latency_ms={cand_lat_p95:.2f} > max_p95_latency_ms={guardrails.max_p95_latency_ms:.2f}"
        )
    if lat_delta_ci.estimate > guardrails.max_p95_latency_delta_ms:
        guardrail_failures.append(
            f"p95_latency_delta_ms={lat_delta_ci.estimate:+.2f} > "
            f"max_p95_latency_delta_ms={guardrails.max_p95_latency_delta_ms:.2f}"
        )
    if cand_max_wake_lat is not None and cand_max_wake_lat > guardrails.max_wake_latency_p95_ms:
        guardrail_failures.append(
            f"wake_latency_p95_ms={cand_max_wake_lat:.2f} > "
            f"max_wake_latency_p95_ms={guardrails.max_wake_latency_p95_ms:.2f}"
        )

    guardrails_passed = len(guardrail_failures) == 0
    statistically_lower_power = pw_mean.ci_upper < 0.0
    meets_t08 = power_ratio_ci.ci_upper <= guardrails.target_power_ratio_upper
    energy_win_admitted = guardrails_passed and statistically_lower_power and meets_t08

    if not guardrails_passed:
        verdict = "REJECTED_GUARDRAIL_BREACH"
    elif energy_win_admitted:
        verdict = "ADMITTED_POWER_WIN"
    elif statistically_lower_power:
        verdict = "PARTIAL_REDUCTION_BELOW_T08_TARGET"
    elif pw_mean.ci_lower > 0.0:
        verdict = "REGRESSION_HIGHER_POWER"
    else:
        verdict = "NULL_OR_INCONCLUSIVE"

    return StratumReport(
        device_id=device_id,
        candidate_id=candidate_id,
        comparator_id=comparator_id,
        pass_mode=pass_mode,
        duty_cycle=duty_cycle,
        measurement_boundary=boundary,
        n_pairs=len(pairs),
        counterbalanced_orders=dict(sorted(orders.items())),
        candidate_power_w_median=quantile(cand_w, 0.50),
        candidate_power_w_iqr=_iqr(cand_w),
        comparator_power_w_median=quantile(comp_w, 0.50),
        comparator_power_w_iqr=_iqr(comp_w),
        power_w_diff_mean_ci=pw_mean,
        power_w_diff_median_ci=pw_med,
        power_ratio_ci=power_ratio_ci,
        candidate_energy_j_per_audio_s_median=quantile(cand_j, 0.50),
        comparator_energy_j_per_audio_s_median=quantile(comp_j, 0.50),
        energy_j_per_audio_s_diff_mean_ci=ej_mean,
        wer_delta_pp_mean_ci=wer_delta_ci,
        p95_latency_delta_ms_mean_ci=lat_delta_ci,
        candidate_p95_latency_ms_p95=cand_lat_p95,
        candidate_max_wake_miss_rate=cand_max_wake_miss,
        candidate_max_wake_latency_p95_ms=cand_max_wake_lat,
        entity_error_delta_pp_mean=ent_delta_mean,
        guardrails_passed=guardrails_passed,
        guardrail_failures=guardrail_failures,
        statistically_lower_power=statistically_lower_power,
        meets_t08_half_power_target=meets_t08,
        energy_win_admitted=energy_win_admitted,
        hardware_backed=hardware_backed,
        verdict=verdict,
    )


def audit_power_records(
    records: Sequence[Mapping[str, Any]],
    guardrails: PowerGuardrails | None = None,
    *,
    require_whole_device: bool = True,
    n_resamples: int = BOOTSTRAP_RESAMPLES,
    seed: int = BOOTSTRAP_SEED,
) -> PowerAuditReport:
    """Validate paired E-6a power records fail-closed and compute stratified bootstrap CIs."""
    cfg = guardrails or PowerGuardrails()
    errors: list[ValidationError] = []

    if not records:
        return PowerAuditReport(
            experiment_id="E-6a",
            status="invalid_rejected",
            evidence_class="empty_log",
            valid=False,
            n_records=0,
            n_valid_pairs=0,
            live_and_final_separated=True,
            hardware_blocked_reason="empty_input_records",
            errors=[ValidationError("<log>", "EMPTY_LOG", "E-6a power log contains zero paired records.")],
        )

    seen_pair_ids: set[str] = set()
    valid_pairs: list[Mapping[str, Any]] = []
    any_synthetic = False

    for idx, rec in enumerate(records):
        if not isinstance(rec, Mapping):
            errors.append(
                ValidationError(f"row-{idx}", "MALFORMED_PAIR_RECORD", "Record must be a JSON object.")
            )
            continue

        pair_id = _require_non_empty_str(rec.get("pair_id")) or f"row-{idx}"
        if not _require_non_empty_str(rec.get("pair_id")):
            errors.append(ValidationError(pair_id, "MISSING_PAIR_ID", "pair_id must be a non-empty string."))
        elif pair_id in seen_pair_ids:
            errors.append(ValidationError(pair_id, "DUPLICATE_PAIR_ID", f"Duplicate pair_id {pair_id!r}."))
        else:
            seen_pair_ids.add(pair_id)

        if bool(rec.get("synthetic_fixture", False)):
            any_synthetic = True

        pair_errors: list[ValidationError] = []
        _validate_pinned_controls(pair_id, rec, cfg, pair_errors)

        cand = rec.get("candidate")
        comp = rec.get("comparator")
        if isinstance(cand, Mapping) and isinstance(comp, Mapping):
            _validate_boundary(
                pair_id,
                rec.get("claimed_scope"),
                cand,
                comp,
                require_whole_device=require_whole_device,
                errors=pair_errors,
            )
            _validate_arm_metrics(pair_id, "candidate", cand, cfg, pair_errors)
            _validate_arm_metrics(pair_id, "comparator", comp, cfg, pair_errors)

        if pair_errors:
            errors.extend(pair_errors)
        else:
            valid_pairs.append(rec)

    # Fail closed: if ANY record in the log violates schema/unit/boundary/pinning rules,
    # reject the log and emit zero admitted strata.
    if errors:
        return PowerAuditReport(
            experiment_id="E-6a",
            status="invalid_rejected",
            evidence_class="synthetic_fixture" if any_synthetic else "hardware_candidate",
            valid=False,
            n_records=len(records),
            n_valid_pairs=len(valid_pairs),
            live_and_final_separated=not any(e.code == "MIXED_LIVE_FINAL_PASS" for e in errors),
            hardware_blocked_reason=(
                "synthetic_fixture_only_no_physical_wall_meter" if any_synthetic else None
            ),
            errors=errors,
            strata=[],
        )

    # Strictly stratify by (device, candidate, comparator, pass_mode, duty_cycle, boundary).
    grouped: dict[tuple[str, str, str, str, str, str], list[Mapping[str, Any]]] = defaultdict(list)
    for rec in valid_pairs:
        ctl = rec["controls"]
        key = (
            str(ctl["device_id"]),
            str(ctl["candidate_id"]),
            str(ctl["comparator_id"]),
            str(ctl["pass_mode"]),
            str(ctl["duty_cycle"]),
            str(rec["candidate"]["measurement_boundary"]),
        )
        grouped[key].append(rec)

    strata = [
        _evaluate_stratum(
            key,
            grouped[key],
            cfg,
            n_resamples=n_resamples,
            seed=seed,
            hardware_backed=(not any_synthetic and key[5] in WHOLE_DEVICE_BOUNDARIES),
        )
        for key in sorted(grouped)
    ]

    # Honest hardware-blocked reporting when running on synthetic fixtures.
    if any_synthetic:
        status = HARNESS_STATUS
        evidence_class = "synthetic_fixture"
        hw_reason: str | None = (
            "Headless host has no physical wall-plug/battery power meter; "
            "validated on synthetic_fixture records only ([EXPERIMENT NOT RUN])."
        )
    else:
        status = "hardware_log_validated"
        evidence_class = "hardware_meter_capture"
        hw_reason = None

    return PowerAuditReport(
        experiment_id="E-6a",
        status=status,
        evidence_class=evidence_class,
        valid=True,
        n_records=len(records),
        n_valid_pairs=len(valid_pairs),
        live_and_final_separated=True,
        hardware_blocked_reason=hw_reason,
        errors=[],
        strata=strata,
    )


def load_jsonl_strict(path: Path) -> list[dict[str, Any]]:
    """Read a JSONL file fail-closed (missing file or bad JSON raises)."""
    if not path.is_file():
        raise FileNotFoundError(f"E-6a log file not found: {path}")
    rows: list[dict[str, Any]] = []
    for lno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        stripped = line.strip()
        if not stripped:
            continue
        try:
            obj = json.loads(stripped)
        except json.JSONDecodeError as exc:
            raise ValueError(f"{path}:{lno}: invalid JSON: {exc}") from exc
        if not isinstance(obj, dict):
            raise ValueError(f"{path}:{lno}: JSONL line must be a JSON object")
        rows.append(obj)
    return rows


def audit_power_file(
    path: Path,
    guardrails: PowerGuardrails | None = None,
    *,
    require_whole_device: bool = True,
    n_resamples: int = BOOTSTRAP_RESAMPLES,
    seed: int = BOOTSTRAP_SEED,
) -> PowerAuditReport:
    records = load_jsonl_strict(path)
    return audit_power_records(
        records,
        guardrails=guardrails,
        require_whole_device=require_whole_device,
        n_resamples=n_resamples,
        seed=seed,
    )


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Validate E-6a paired whole-device speech power JSONL logs."
    )
    parser.add_argument("log_path", type=Path, help="Path to E-6a paired power JSONL file.")
    parser.add_argument(
        "--allow-sub-device-scope",
        action="store_true",
        help="Allow honest sub-device scopes (still rejects CPU-as-wall-plug misrepresentation).",
    )
    parser.add_argument(
        "--resamples",
        type=int,
        default=BOOTSTRAP_RESAMPLES,
        help=f"Bootstrap resamples (default: {BOOTSTRAP_RESAMPLES}).",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=BOOTSTRAP_SEED,
        help=f"Deterministic RNG seed (default: {BOOTSTRAP_SEED}).",
    )
    args = parser.parse_args(argv)

    try:
        report = audit_power_file(
            args.log_path,
            require_whole_device=not args.allow_sub_device_scope,
            n_resamples=args.resamples,
            seed=args.seed,
        )
    except (OSError, ValueError) as exc:
        print(json.dumps({"experiment_id": "E-6a", "valid": False, "error": str(exc)}, indent=2))
        return 2

    print(json.dumps(report.to_dict(), indent=2, sort_keys=True))
    return 0 if report.valid else 1


if __name__ == "__main__":
    sys.exit(main())
