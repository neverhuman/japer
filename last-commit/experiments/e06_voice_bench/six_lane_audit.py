#!/usr/bin/env python3
"""E-6b Hash-Chained Six-Lane Causal Record & Acoustic Waterfall Validator.

Drop-in validator for Experiment E-6b (Chapter 18, Appendix C.6, Blocker B-12,
Lab station 18, and fieldbook limit EX10). Enforces:

1. Single-writer, append-only SHA-256 hash chain across the six canonical lanes:
       ("heard", "known", "thought", "did", "said", "meta")
2. Hardware-loopback vs. software-clock separation: REJECTS any trace offering
   software timestamps, synthetic PCM, or simulated echo as acoustic evidence.
3. Strict live vs. final ASR pass separation in both `heard` events and the
   stage latency waterfall (`streaming_asr_ms` must originate from live pass).
4. Barge-in hard-cut validation: interrupted turns MUST split `said` cleanly
   into `spoken_delivered` vs. `unspoken_canceled`, flush playback buffers,
   bound cutoff time, and keep unspoken text out of downstream delivered state.
5. `release_digest` cryptographic join key binding `artifact_digest` +
   `config_digest` across `meta` and `did` (rejecting binary-only digests).
6. Read-only action correctness & queue non-mutation checks (Lab W-17 scenario).
7. True per-stage and end-to-end p50/p95 waterfall statistics computed via
   experiments/common/stats.py (never summing per-stage p95 quantiles as E2E).

Current repository status: not_run_hardware_blocked (headless host has no
physical speaker-microphone acoustic loopback).
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from dataclasses import asdict, dataclass, field
import json
import math
from pathlib import Path
import re
import sys
from typing import Any, Mapping, Sequence

_EXPERIMENTS_DIR = Path(__file__).resolve().parents[1]
if str(_EXPERIMENTS_DIR) not in sys.path:
    sys.path.insert(0, str(_EXPERIMENTS_DIR))

from common.stats import quantile, sha256_bytes, wilson_ci  # noqa: E402

HARNESS_STATUS = "not_run_hardware_blocked"
GENESIS_HASH = "0" * 64
_HEX64_RE = re.compile(r"^[0-9a-f]{64}$")

SIX_LANES: tuple[str, ...] = ("heard", "known", "thought", "did", "said", "meta")
SIX_LANES_SET = frozenset(SIX_LANES)

WATERFALL_STAGES: tuple[str, ...] = (
    "capture_ms",
    "transport_ms",
    "streaming_asr_ms",
    "turn_control_ms",
    "reasoning_ms",
    "streaming_tts_ms",
    "playback_ms",
)

ALLOWED_CLOCK_SOURCES = frozenset({"hardware_loopback", "software_clock", "synthetic_pcm"})
ALLOWED_ECHO_MODES = frozenset({"physical_speaker_mic_loopback", "simulated_echo", "none"})
ALLOWED_ASR_PASSES = frozenset({"live", "final"})
ALLOWED_LIFECYCLE_STATES = frozenset({"completed", "canceled_safely", "running_async", "aborted"})


@dataclass(frozen=True)
class TraceError:
    location: str
    code: str
    message: str


@dataclass(frozen=True)
class WaterfallBudgets:
    """Pre-registered E-6b conversational waterfall and barge-in cutoff budgets."""

    max_e2e_p50_ms: float = 400.0
    max_e2e_p95_ms: float = 650.0
    max_barge_in_cutoff_p95_ms: float = 250.0
    e2e_sum_slack_ms: float = 50.0


@dataclass(frozen=True)
class LatencySummary:
    n: int
    p50_ms: float
    iqr_ms: float
    p95_ms: float
    min_ms: float
    max_ms: float


@dataclass(frozen=True)
class TurnSummary:
    turn_id: str
    interrupted: bool
    clock_source: str
    echo_mode: str
    lanes_present: list[str]
    all_six_lanes_present: bool
    release_digest: str
    spoken_delivered: str | None
    unspoken_canceled: str | None
    barge_in_cutoff_ms: float | None
    e2e_speech_end_to_first_audio_ms: float
    final_asr_ms: float | None
    actions_dispatched: int
    actions_correct: int
    queue_mutated: bool


@dataclass(frozen=True)
class SixLaneAuditReport:
    experiment_id: str
    status: str
    evidence_class: str
    valid: bool
    session_id: str | None
    n_entries: int
    n_turns: int
    n_interrupted_turns: int
    hash_chain_valid: bool
    head_hash: str | None
    live_and_final_separated: bool
    hardware_loopback_verified: bool
    all_release_digests_valid: bool
    zero_queue_mutations: bool
    action_correct_count: int
    action_total_count: int
    action_accuracy_wilson_95: tuple[float, float, float] | None
    stage_waterfall_ms: dict[str, LatencySummary]
    e2e_waterfall_ms: LatencySummary | None
    naive_sum_of_stage_p95_ms: float | None
    barge_in_cutoff_ms: LatencySummary | None
    final_asr_pass_ms: LatencySummary | None
    budgets_passed: bool
    budget_failures: list[str]
    hardware_blocked_reason: str | None
    errors: list[TraceError] = field(default_factory=list)
    turns: list[TurnSummary] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def _is_finite_number(val: Any) -> bool:
    return isinstance(val, (int, float)) and not isinstance(val, bool) and math.isfinite(val)


def _is_hex64(val: Any) -> bool:
    return isinstance(val, str) and bool(_HEX64_RE.match(val))


def compute_release_digest(artifact_digest: str, config_digest: str) -> str:
    """Compute canonical release_digest joining built artifact + runtime config."""
    if not (_is_hex64(artifact_digest) and _is_hex64(config_digest)):
        raise ValueError("artifact_digest and config_digest must be 64-char lowercase hex SHA-256")
    return sha256_bytes(f"release:v1:{artifact_digest}:{config_digest}".encode("utf-8"))


def compute_entry_hash(entry: Mapping[str, Any]) -> str:
    """Compute canonical SHA-256 hash of a six-lane record (excluding entry_hash)."""
    payload = {k: v for k, v in entry.items() if k != "entry_hash"}
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("utf-8")
    return sha256_bytes(canonical)


def build_chained_entries(
    raw_entries: Sequence[Mapping[str, Any]],
    *,
    genesis_hash: str = GENESIS_HASH,
) -> list[dict[str, Any]]:
    """Return a copy of raw_entries with valid seq, prev_hash, and entry_hash fields."""
    chained: list[dict[str, Any]] = []
    prev = genesis_hash
    for seq, raw in enumerate(raw_entries):
        rec = dict(raw)
        rec["seq"] = seq
        rec["prev_hash"] = prev
        rec.pop("entry_hash", None)
        eh = compute_entry_hash(rec)
        rec["entry_hash"] = eh
        chained.append(rec)
        prev = eh
    return chained


def _summarize_latencies(values: Sequence[float]) -> LatencySummary:
    return LatencySummary(
        n=len(values),
        p50_ms=quantile(values, 0.50),
        iqr_ms=quantile(values, 0.75) - quantile(values, 0.25),
        p95_ms=quantile(values, 0.95),
        min_ms=min(values),
        max_ms=max(values),
    )


def _said_split_matches(full_text: str, spoken: str, unspoken: str) -> bool:
    """Verify full_planned_text equals spoken_delivered + unspoken_canceled (with optional single space)."""
    if full_text == spoken + unspoken:
        return True
    if full_text == f"{spoken} {unspoken}":
        return True
    if full_text == f"{spoken.rstrip()} {unspoken.lstrip()}":
        return True
    return False


def _validate_clock_and_acoustic_honesty(
    loc: str,
    entry: Mapping[str, Any],
    require_hardware_loopback: bool,
    errors: list[TraceError],
) -> tuple[str | None, str | None]:
    clock_source = entry.get("clock_source")
    echo_mode = entry.get("echo_mode")
    claims_acoustic = bool(entry.get("claims_acoustic_evidence", False))

    if clock_source not in ALLOWED_CLOCK_SOURCES:
        errors.append(
            TraceError(
                loc,
                "INVALID_CLOCK_SOURCE",
                f"clock_source={clock_source!r} must be in {sorted(ALLOWED_CLOCK_SOURCES)}.",
            )
        )
        return None, None

    if echo_mode not in ALLOWED_ECHO_MODES:
        errors.append(
            TraceError(
                loc,
                "INVALID_ECHO_MODE",
                f"echo_mode={echo_mode!r} must be in {sorted(ALLOWED_ECHO_MODES)}.",
            )
        )
        return clock_source, None

    if claims_acoustic and bool(entry.get("synthetic_fixture", False)):
        errors.append(
            TraceError(
                loc,
                "SYNTHETIC_FIXTURE_CLAIMS_ACOUSTIC_EVIDENCE",
                "Synthetic fixture entries cannot set claims_acoustic_evidence=true.",
            )
        )
    # B-12 hard stop: software timestamps or simulated echo NEVER qualify as acoustic evidence.
    if claims_acoustic and clock_source != "hardware_loopback":
        errors.append(
            TraceError(
                loc,
                "SOFTWARE_TIMESTAMP_AS_ACOUSTIC_EVIDENCE",
                f"Entry claims acoustic evidence with clock_source={clock_source!r}; "
                "B-12 promotion stops when a software or synthetic timestamp is offered as acoustic evidence.",
            )
        )
    if claims_acoustic and echo_mode != "physical_speaker_mic_loopback":
        errors.append(
            TraceError(
                loc,
                "SIMULATED_ECHO_AS_ACOUSTIC_EVIDENCE",
                f"Entry claims acoustic evidence with echo_mode={echo_mode!r}; "
                "physical speaker-microphone loopback is required.",
            )
        )

    if require_hardware_loopback and clock_source != "hardware_loopback":
        errors.append(
            TraceError(
                loc,
                "HARDWARE_LOOPBACK_REQUIRED",
                f"E-6b gate requires clock_source='hardware_loopback' (got {clock_source!r}).",
            )
        )
    if require_hardware_loopback and echo_mode != "physical_speaker_mic_loopback":
        errors.append(
            TraceError(
                loc,
                "HARDWARE_LOOPBACK_REQUIRED",
                f"E-6b gate requires echo_mode='physical_speaker_mic_loopback' (got {echo_mode!r}).",
            )
        )

    return clock_source, echo_mode


def audit_six_lane_records(
    entries: Sequence[Mapping[str, Any]],
    budgets: WaterfallBudgets | None = None,
    *,
    require_hardware_loopback: bool = False,
) -> SixLaneAuditReport:
    """Validate hash-chained six-lane E-6b records fail-closed and compute stage waterfalls."""
    cfg = budgets or WaterfallBudgets()
    errors: list[TraceError] = []

    if not entries:
        return SixLaneAuditReport(
            experiment_id="E-6b",
            status="invalid_rejected",
            evidence_class="empty_trace",
            valid=False,
            session_id=None,
            n_entries=0,
            n_turns=0,
            n_interrupted_turns=0,
            hash_chain_valid=False,
            head_hash=None,
            live_and_final_separated=True,
            hardware_loopback_verified=False,
            all_release_digests_valid=False,
            zero_queue_mutations=True,
            action_correct_count=0,
            action_total_count=0,
            action_accuracy_wilson_95=None,
            stage_waterfall_ms={},
            e2e_waterfall_ms=None,
            naive_sum_of_stage_p95_ms=None,
            barge_in_cutoff_ms=None,
            final_asr_pass_ms=None,
            budgets_passed=False,
            budget_failures=["empty_trace"],
            hardware_blocked_reason="empty_input_records",
            errors=[TraceError("<trace>", "EMPTY_TRACE", "Six-lane trace contains zero entries.")],
        )

    hash_chain_ok = True
    expected_prev = GENESIS_HASH
    prev_ts: float | None = None
    session_id: str | None = None
    writer_id: str | None = None
    any_synthetic = False
    head_hash: str | None = None

    turn_entries: dict[str, list[dict[str, Any]]] = defaultdict(list)
    turn_order: list[str] = []

    # Pass 1: Single-writer sequence, hash chain, lane validity, timestamps, and acoustic honesty.
    for idx, raw in enumerate(entries):
        loc = f"seq[{idx}]"
        if not isinstance(raw, Mapping):
            errors.append(TraceError(loc, "MALFORMED_ENTRY", "Entry must be a JSON object."))
            hash_chain_ok = False
            continue

        if bool(raw.get("synthetic_fixture", False)):
            any_synthetic = True

        # Single-writer session/writer consistency.
        sid = raw.get("session_id")
        if not isinstance(sid, str) or not sid.strip():
            errors.append(TraceError(loc, "MISSING_SESSION_ID", "session_id must be non-empty string."))
        elif session_id is None:
            session_id = sid.strip()
        elif sid.strip() != session_id:
            errors.append(
                TraceError(
                    loc,
                    "MIXED_SESSION_ID",
                    f"Single-writer log mixes session_id {sid!r} with {session_id!r}.",
                )
            )

        wid = raw.get("writer_id")
        if wid is not None:
            if not isinstance(wid, str) or not wid.strip():
                errors.append(TraceError(loc, "INVALID_WRITER_ID", "writer_id must be non-empty string."))
            elif writer_id is None:
                writer_id = wid.strip()
            elif wid.strip() != writer_id:
                errors.append(
                    TraceError(
                        loc,
                        "MULTIPLE_WRITERS",
                        f"Single-writer invariant violated: writer_id {wid!r} != {writer_id!r}.",
                    )
                )

        # Sequence monotonicity.
        seq = raw.get("seq")
        if isinstance(seq, bool) or not isinstance(seq, int) or seq != idx:
            errors.append(
                TraceError(loc, "SEQUENCE_GAP", f"Expected seq={idx}, got {seq!r}.")
            )
            hash_chain_ok = False

        # Timestamp monotonicity.
        ts = raw.get("ts_ms")
        if not _is_finite_number(ts) or float(ts) < 0.0:
            errors.append(TraceError(loc, "INVALID_TIMESTAMP", f"ts_ms must be non-negative finite (got {ts!r})."))
        else:
            ts_f = float(ts)
            if prev_ts is not None and ts_f < prev_ts:
                errors.append(
                    TraceError(
                        loc,
                        "NON_MONOTONIC_TIMESTAMP",
                        f"ts_ms={ts_f} moves backward from previous ts_ms={prev_ts}.",
                    )
                )
            prev_ts = ts_f

        # Cryptographic SHA-256 hash chain verification (Haber & Stornetta).
        prev_h = raw.get("prev_hash")
        entry_h = raw.get("entry_hash")
        if not _is_hex64(prev_h):
            errors.append(TraceError(loc, "INVALID_PREV_HASH", f"prev_hash must be 64-char hex (got {prev_h!r})."))
            hash_chain_ok = False
        elif prev_h != expected_prev:
            errors.append(
                TraceError(
                    loc,
                    "HASH_CHAIN_BROKEN",
                    f"prev_hash={prev_h} does not match expected predecessor hash {expected_prev}.",
                )
            )
            hash_chain_ok = False

        if not _is_hex64(entry_h):
            errors.append(TraceError(loc, "INVALID_ENTRY_HASH", f"entry_hash must be 64-char hex (got {entry_h!r})."))
            hash_chain_ok = False
        else:
            recomputed = compute_entry_hash(raw)
            if entry_h != recomputed:
                errors.append(
                    TraceError(
                        loc,
                        "HASH_TAMPER_DETECTED",
                        f"entry_hash={entry_h} does not match recomputed SHA-256 {recomputed}.",
                    )
                )
                hash_chain_ok = False
            expected_prev = entry_h
            head_hash = entry_h

        # Canonical lane check.
        lane = raw.get("lane")
        if lane not in SIX_LANES_SET:
            errors.append(
                TraceError(loc, "UNKNOWN_LANE", f"lane={lane!r} not in canonical six lanes {SIX_LANES}.")
            )

        # Clock source & acoustic evidence honesty check.
        _validate_clock_and_acoustic_honesty(loc, raw, require_hardware_loopback, errors)

        # Group by turn_id.
        tid = raw.get("turn_id")
        if not isinstance(tid, str) or not tid.strip():
            errors.append(TraceError(loc, "MISSING_TURN_ID", "turn_id must be a non-empty string."))
        else:
            tid_s = tid.strip()
            if tid_s not in turn_entries:
                turn_order.append(tid_s)
            turn_entries[tid_s].append(dict(raw))

    # Pass 2: Per-turn causal semantics, live/final separation, barge-in split, release_digest,
    # action correctness, and waterfall collection.
    stage_samples: dict[str, list[float]] = {stage: [] for stage in WATERFALL_STAGES}
    e2e_samples: list[float] = []
    barge_in_cutoff_samples: list[float] = []
    final_asr_samples: list[float] = []
    turn_summaries: list[TurnSummary] = []

    total_actions = 0
    correct_actions = 0
    any_queue_mutation = False
    all_release_ok = True
    all_live_final_ok = True
    all_hw_loopback = True

    for tid in turn_order:
        t_rows = turn_entries[tid]
        t_loc = f"turn[{tid}]"
        lanes_seen = sorted({str(r.get("lane")) for r in t_rows if r.get("lane") in SIX_LANES_SET})

        # Ensure uniform clock_source and echo_mode within a turn.
        clocks = {r.get("clock_source") for r in t_rows if r.get("clock_source") in ALLOWED_CLOCK_SOURCES}
        echos = {r.get("echo_mode") for r in t_rows if r.get("echo_mode") in ALLOWED_ECHO_MODES}
        if len(clocks) > 1:
            errors.append(
                TraceError(t_loc, "MIXED_CLOCK_SOURCES", f"Turn mixes clock sources: {sorted(clocks)}.")
            )
        if len(echos) > 1:
            errors.append(
                TraceError(t_loc, "MIXED_ECHO_MODES", f"Turn mixes echo modes: {sorted(echos)}.")
            )
        turn_clock = next(iter(clocks)) if len(clocks) == 1 else "mixed"
        turn_echo = next(iter(echos)) if len(echos) == 1 else "mixed"
        if turn_clock != "hardware_loopback" or turn_echo != "physical_speaker_mic_loopback":
            all_hw_loopback = False

        heard_rows = [r for r in t_rows if r.get("lane") == "heard"]
        known_rows = [r for r in t_rows if r.get("lane") == "known"]
        thought_rows = [r for r in t_rows if r.get("lane") == "thought"]
        did_rows = [r for r in t_rows if r.get("lane") == "did"]
        said_rows = [r for r in t_rows if r.get("lane") == "said"]
        meta_rows = [r for r in t_rows if r.get("lane") == "meta"]

        # Release digest join key validation (artifact_digest + config_digest).
        release_metas = [r for r in meta_rows if "release_digest" in r or "artifact_digest" in r]
        turn_release_digest = ""
        if not release_metas:
            errors.append(
                TraceError(t_loc, "MISSING_RELEASE_DIGEST", "Turn has no meta record with release_digest.")
            )
            all_release_ok = False
        else:
            digests_found: set[str] = set()
            for mr in release_metas:
                mloc = f"turn[{tid}]:seq[{mr.get('seq')}]"
                ad = mr.get("artifact_digest")
                cd = mr.get("config_digest")
                rd = mr.get("release_digest")
                if not (_is_hex64(ad) and _is_hex64(cd) and _is_hex64(rd)):
                    errors.append(
                        TraceError(
                            mloc,
                            "MISSING_RELEASE_DIGEST",
                            "meta release record must include valid 64-hex artifact_digest, config_digest, and release_digest.",
                        )
                    )
                    all_release_ok = False
                    continue
                if rd == ad:
                    errors.append(
                        TraceError(
                            mloc,
                            "BINARY_ONLY_RELEASE_DIGEST",
                            "release_digest equals bare artifact_digest; must bind built artifact + runtime config.",
                        )
                    )
                    all_release_ok = False
                    continue
                expected_rd = compute_release_digest(ad, cd)
                if rd != expected_rd:
                    errors.append(
                        TraceError(
                            mloc,
                            "INVALID_RELEASE_DIGEST_BINDING",
                            f"release_digest={rd} does not match compute_release_digest(artifact, config)={expected_rd}.",
                        )
                    )
                    all_release_ok = False
                    continue
                digests_found.add(rd)
            if len(digests_found) > 1:
                errors.append(
                    TraceError(
                        t_loc,
                        "RELEASE_DIGEST_JOIN_MISMATCH",
                        f"Turn meta records disagree on release_digest: {sorted(digests_found)}.",
                    )
                )
                all_release_ok = False
            elif len(digests_found) == 1:
                turn_release_digest = next(iter(digests_found))

        # Validate `heard` lane: strict live vs. final ASR pass separation.
        live_heard_first_ms: list[float] = []
        turn_final_asr_ms: float | None = None
        if not heard_rows:
            errors.append(TraceError(t_loc, "MISSING_HEARD_LANE", "Turn has no 'heard' lane entry."))
        for hr in heard_rows:
            hloc = f"turn[{tid}]:seq[{hr.get('seq')}]"
            asr_pass = hr.get("asr_pass")
            if asr_pass not in ALLOWED_ASR_PASSES:
                errors.append(
                    TraceError(
                        hloc,
                        "INVALID_ASR_PASS",
                        f"heard.asr_pass must be 'live' or 'final' (got {asr_pass!r}).",
                    )
                )
                all_live_final_ok = False
                continue

            if asr_pass == "live":
                if hr.get("final_asr_ms") is not None:
                    errors.append(
                        TraceError(
                            hloc,
                            "CONFLATED_LIVE_FINAL_PASS",
                            "heard entry with asr_pass='live' must not embed final_asr_ms; emit separate final record.",
                        )
                    )
                    all_live_final_ok = False
                l_first = hr.get("live_asr_first_ms")
                l_stable = hr.get("live_asr_stable_ms")
                if not (_is_finite_number(l_first) and float(l_first) >= 0.0):
                    errors.append(TraceError(hloc, "INVALID_LIVE_ASR_TIMING", f"Invalid live_asr_first_ms={l_first!r}."))
                if not (_is_finite_number(l_stable) and float(l_stable) >= 0.0):
                    errors.append(TraceError(hloc, "INVALID_LIVE_ASR_TIMING", f"Invalid live_asr_stable_ms={l_stable!r}."))
                elif _is_finite_number(l_first) and float(l_stable) < float(l_first):
                    errors.append(
                        TraceError(
                            hloc,
                            "INVALID_LIVE_ASR_TIMING",
                            f"live_asr_stable_ms ({l_stable}) < live_asr_first_ms ({l_first}).",
                        )
                    )
                if _is_finite_number(l_first):
                    live_heard_first_ms.append(float(l_first))
            else:  # asr_pass == "final"
                if hr.get("live_asr_first_ms") is not None or hr.get("live_asr_stable_ms") is not None:
                    errors.append(
                        TraceError(
                            hloc,
                            "CONFLATED_LIVE_FINAL_PASS",
                            "heard entry with asr_pass='final' must not carry live_asr_* fields.",
                        )
                    )
                    all_live_final_ok = False
                f_ms = hr.get("final_asr_ms")
                if not (_is_finite_number(f_ms) and float(f_ms) > 0.0):
                    errors.append(TraceError(hloc, "INVALID_FINAL_ASR_TIMING", f"Invalid final_asr_ms={f_ms!r}."))
                else:
                    turn_final_asr_ms = float(f_ms)
                    final_asr_samples.append(turn_final_asr_ms)

        if turn_final_asr_ms is not None and live_heard_first_ms:
            min_live_first = min(live_heard_first_ms)
            if turn_final_asr_ms < min_live_first:
                errors.append(
                    TraceError(
                        t_loc,
                        "FINAL_BEFORE_LIVE_ASR",
                        f"final_asr_ms ({turn_final_asr_ms}) < live_asr_first_ms ({min_live_first}).",
                    )
                )
                all_live_final_ok = False

        # Detect whether this turn experienced barge-in interruption.
        interrupted = any(
            r.get("event_type") == "barge_in_interrupt" or bool(r.get("interrupted", False))
            for r in meta_rows
        ) or any(r.get("event_type") == "barge_in_overlap" for r in heard_rows)

        # Validate `said` lane (especially barge-in hard-cut split).
        spoken_delivered_out: str | None = None
        unspoken_canceled_out: str | None = None
        barge_in_cutoff_ms: float | None = None

        if not said_rows:
            errors.append(TraceError(t_loc, "MISSING_SAID_LANE", "Turn has no 'said' lane entry."))
        else:
            if interrupted:
                hard_cut_rows = [r for r in said_rows if r.get("cut_status") == "hard_cut_split"]
                if not hard_cut_rows:
                    errors.append(
                        TraceError(
                            t_loc,
                            "MISSING_BARGE_IN_SAID_SPLIT",
                            "Interrupted barge-in turn MUST include a 'said' entry with cut_status='hard_cut_split' "
                            "separating spoken_delivered from unspoken_canceled.",
                        )
                    )
                for sr in hard_cut_rows:
                    sloc = f"turn[{tid}]:seq[{sr.get('seq')}]"
                    spoken = sr.get("spoken_delivered")
                    unspoken = sr.get("unspoken_canceled")
                    planned = sr.get("full_planned_text")
                    if not isinstance(spoken, str) or not spoken.strip():
                        errors.append(
                            TraceError(
                                sloc,
                                "MISSING_BARGE_IN_SAID_SPLIT",
                                "Barge-in 'said' entry must record non-empty spoken_delivered.",
                            )
                        )
                    if not isinstance(unspoken, str) or not unspoken.strip():
                        errors.append(
                            TraceError(
                                sloc,
                                "MISSING_BARGE_IN_SAID_SPLIT",
                                "Barge-in 'said' entry must record non-empty unspoken_canceled.",
                            )
                        )
                    if isinstance(spoken, str) and isinstance(unspoken, str) and spoken.strip() and unspoken.strip():
                        spoken_delivered_out = spoken
                        unspoken_canceled_out = unspoken
                        if planned is not None:
                            if not isinstance(planned, str) or not _said_split_matches(planned, spoken, unspoken):
                                errors.append(
                                    TraceError(
                                        sloc,
                                        "BARGE_IN_TEXT_MISMATCH",
                                        "full_planned_text does not match spoken_delivered + unspoken_canceled.",
                                    )
                                )
                    if sr.get("audio_buffer_flushed") is not True or sr.get("tts_aborted") is not True:
                        errors.append(
                            TraceError(
                                sloc,
                                "INCOMPLETE_BARGE_IN_TEARDOWN",
                                "Barge-in hard cut must set audio_buffer_flushed=true and tts_aborted=true.",
                            )
                        )
                    cursor_ms = sr.get("playback_cursor_ms")
                    onset_ms = sr.get("barge_in_onset_ts_ms")
                    halt_ms = sr.get("playback_halt_ts_ms")
                    if not (_is_finite_number(cursor_ms) and float(cursor_ms) > 0.0):
                        errors.append(
                            TraceError(sloc, "INVALID_PLAYBACK_CURSOR", f"Invalid playback_cursor_ms={cursor_ms!r}.")
                        )
                    if not (_is_finite_number(onset_ms) and _is_finite_number(halt_ms)):
                        errors.append(
                            TraceError(
                                sloc,
                                "INVALID_BARGE_IN_TIMING",
                                "Barge-in requires finite barge_in_onset_ts_ms and playback_halt_ts_ms.",
                            )
                        )
                    elif float(halt_ms) < float(onset_ms):
                        errors.append(
                            TraceError(
                                sloc,
                                "NEGATIVE_BARGE_IN_CUTOFF",
                                f"playback_halt_ts_ms ({halt_ms}) < barge_in_onset_ts_ms ({onset_ms}).",
                            )
                        )
                    else:
                        barge_in_cutoff_ms = float(halt_ms) - float(onset_ms)
                        barge_in_cutoff_samples.append(barge_in_cutoff_ms)

                    # Guard against downstream context leaking unspoken canceled text as delivered.
                    cut_seq = sr.get("seq", -1)
                    if isinstance(unspoken, str) and unspoken.strip():
                        for downstream in known_rows + thought_rows:
                            if isinstance(downstream.get("seq"), int) and downstream["seq"] > cut_seq:
                                ref_delivered = downstream.get("referenced_delivered_text")
                                if isinstance(ref_delivered, str) and unspoken.strip() in ref_delivered:
                                    errors.append(
                                        TraceError(
                                            f"turn[{tid}]:seq[{downstream.get('seq')}]",
                                            "UNSPOKEN_CANCELED_LEAKED_TO_CONTEXT",
                                            "Downstream lane treats unspoken_canceled text as delivered to listener.",
                                        )
                                    )
            else:
                sr = said_rows[-1]
                spoken = sr.get("spoken_delivered")
                unspoken = sr.get("unspoken_canceled", "")
                if not isinstance(spoken, str) or not spoken.strip():
                    errors.append(
                        TraceError(
                            f"turn[{tid}]:seq[{sr.get('seq')}]",
                            "MISSING_SPOKEN_DELIVERED",
                            "Completed 'said' entry must record non-empty spoken_delivered.",
                        )
                    )
                else:
                    spoken_delivered_out = spoken
                if unspoken not in ("", None):
                    errors.append(
                        TraceError(
                            f"turn[{tid}]:seq[{sr.get('seq')}]",
                            "UNEXPECTED_UNSPOKEN_ON_NON_INTERRUPTED_TURN",
                            "Non-interrupted turn has non-empty unspoken_canceled without barge-in event.",
                        )
                    )
                unspoken_canceled_out = ""

        # Validate `did` lane: policy gate, read-only queue invariant, release_digest join,
        # and separation of intended_effect vs. observed_effect (EX10).
        scenario_policy = "read_only"
        for mr in meta_rows:
            if isinstance(mr.get("scenario_policy"), str) and mr["scenario_policy"].strip():
                scenario_policy = mr["scenario_policy"].strip()

        turn_actions = 0
        turn_correct = 0
        turn_queue_mutated = False

        for dr in did_rows:
            dloc = f"turn[{tid}]:seq[{dr.get('seq')}]"
            turn_actions += 1
            total_actions += 1

            d_rd = dr.get("release_digest")
            if not _is_hex64(d_rd):
                errors.append(
                    TraceError(dloc, "MISSING_RELEASE_DIGEST", "'did' record must carry valid 64-hex release_digest.")
                )
                all_release_ok = False
            elif turn_release_digest and d_rd != turn_release_digest:
                errors.append(
                    TraceError(
                        dloc,
                        "RELEASE_DIGEST_JOIN_MISMATCH",
                        f"did.release_digest={d_rd} != meta.release_digest={turn_release_digest}.",
                    )
                )
                all_release_ok = False

            if dr.get("lifecycle_state") not in ALLOWED_LIFECYCLE_STATES:
                errors.append(
                    TraceError(
                        dloc,
                        "INVALID_ACTION_LIFECYCLE",
                        f"did.lifecycle_state={dr.get('lifecycle_state')!r} not in {sorted(ALLOWED_LIFECYCLE_STATES)}.",
                    )
                )

            if not (isinstance(dr.get("intended_effect"), str) and isinstance(dr.get("observed_effect"), str)):
                errors.append(
                    TraceError(
                        dloc,
                        "MISSING_EFFECT_SEPARATION",
                        "EX10 requires recording intended_effect and observed_effect as separate strings.",
                    )
                )

            verdict = dr.get("policy_gate_verdict")
            if verdict not in ("allowed", "denied"):
                errors.append(
                    TraceError(dloc, "INVALID_POLICY_VERDICT", f"policy_gate_verdict must be 'allowed' or 'denied'.")
                )
            elif verdict == "denied" and dr.get("lifecycle_state") == "completed":
                errors.append(
                    TraceError(
                        dloc,
                        "POLICY_GATE_BYPASS",
                        "Action completed despite policy_gate_verdict='denied'.",
                    )
                )

            q_mut = bool(dr.get("queue_mutated", False))
            if q_mut:
                turn_queue_mutated = True
                any_queue_mutation = True
                if scenario_policy == "read_only":
                    errors.append(
                        TraceError(
                            dloc,
                            "READ_ONLY_QUEUE_MUTATION",
                            "Read-only Lab scenario violated: did.queue_mutated=true.",
                        )
                    )

            if scenario_policy == "read_only" and dr.get("read_only") is False and verdict == "allowed":
                errors.append(
                    TraceError(
                        dloc,
                        "UNAUTHORIZED_WRITE_DISPATCH",
                        "Policy gate allowed non-read-only action under read_only scenario.",
                    )
                )

            if not isinstance(dr.get("action_correct"), bool):
                errors.append(
                    TraceError(
                        dloc,
                        "MISSING_ACTION_CORRECTNESS",
                        "did.action_correct must be an explicit boolean.",
                    )
                )
            elif dr["action_correct"]:
                turn_correct += 1
                correct_actions += 1

        # Validate turn waterfall meta record.
        wf_rows = [r for r in meta_rows if r.get("event_type") == "turn_waterfall"]
        if len(wf_rows) != 1:
            errors.append(
                TraceError(
                    t_loc,
                    "MISSING_OR_DUPLICATE_WATERFALL",
                    f"Turn must contain exactly one meta event_type='turn_waterfall' record (found {len(wf_rows)}).",
                )
            )
            continue

        wf = wf_rows[0]
        wloc = f"turn[{tid}]:seq[{wf.get('seq')}]"

        asr_src = wf.get("streaming_asr_pass_source")
        if asr_src != "live":
            errors.append(
                TraceError(
                    wloc,
                    "FINAL_PASS_CONFLATED_AS_LIVE",
                    f"turn_waterfall.streaming_asr_pass_source must be 'live' (got {asr_src!r}); "
                    "live and final passes must remain separate.",
                )
            )
            all_live_final_ok = False

        stages = wf.get("stage_latencies_ms")
        e2e_ms = wf.get("e2e_speech_end_to_first_audio_ms")
        if not isinstance(stages, Mapping):
            errors.append(TraceError(wloc, "INVALID_WATERFALL_STAGES", "stage_latencies_ms must be a JSON object."))
            continue

        missing_stages = [s for s in WATERFALL_STAGES if s not in stages]
        if missing_stages:
            errors.append(
                TraceError(wloc, "MISSING_WATERFALL_STAGE", f"Missing waterfall stages: {missing_stages}.")
            )
            continue

        stage_vals: dict[str, float] = {}
        stages_valid = True
        for st in WATERFALL_STAGES:
            v = stages[st]
            if not _is_finite_number(v) or float(v) < 0.0:
                errors.append(
                    TraceError(wloc, "INVALID_STAGE_LATENCY", f"stage {st}={v!r} must be non-negative finite.")
                )
                stages_valid = False
            else:
                stage_vals[st] = float(v)

        if not (_is_finite_number(e2e_ms) and float(e2e_ms) > 0.0):
            errors.append(
                TraceError(
                    wloc,
                    "INVALID_E2E_LATENCY",
                    f"e2e_speech_end_to_first_audio_ms must be positive finite (got {e2e_ms!r}).",
                )
            )
            continue

        e2e_f = float(e2e_ms)
        if stages_valid:
            stage_sum = sum(stage_vals.values())
            if e2e_f > stage_sum + cfg.e2e_sum_slack_ms:
                errors.append(
                    TraceError(
                        wloc,
                        "E2E_EXCEEDS_STAGE_SUM",
                        f"e2e_speech_end_to_first_audio_ms ({e2e_f:.1f} ms) exceeds sum of stage latencies "
                        f"({stage_sum:.1f} ms + {cfg.e2e_sum_slack_ms:.1f} ms slack).",
                    )
                )
                continue
            for st, val in stage_vals.items():
                stage_samples[st].append(val)
            e2e_samples.append(e2e_f)

        turn_summaries.append(
            TurnSummary(
                turn_id=tid,
                interrupted=interrupted,
                clock_source=turn_clock,
                echo_mode=turn_echo,
                lanes_present=lanes_seen,
                all_six_lanes_present=(len(lanes_seen) == len(SIX_LANES)),
                release_digest=turn_release_digest,
                spoken_delivered=spoken_delivered_out,
                unspoken_canceled=unspoken_canceled_out,
                barge_in_cutoff_ms=barge_in_cutoff_ms,
                e2e_speech_end_to_first_audio_ms=e2e_f,
                final_asr_ms=turn_final_asr_ms,
                actions_dispatched=turn_actions,
                actions_correct=turn_correct,
                queue_mutated=turn_queue_mutated,
            )
        )

    # Compute waterfall p50/p95 stats if valid.
    if errors:
        return SixLaneAuditReport(
            experiment_id="E-6b",
            status="invalid_rejected",
            evidence_class="synthetic_fixture" if any_synthetic else "hardware_candidate",
            valid=False,
            session_id=session_id,
            n_entries=len(entries),
            n_turns=len(turn_order),
            n_interrupted_turns=sum(1 for t in turn_summaries if t.interrupted),
            hash_chain_valid=hash_chain_ok,
            head_hash=head_hash,
            live_and_final_separated=all_live_final_ok,
            hardware_loopback_verified=all_hw_loopback and not any_synthetic,
            all_release_digests_valid=all_release_ok,
            zero_queue_mutations=not any_queue_mutation,
            action_correct_count=correct_actions,
            action_total_count=total_actions,
            action_accuracy_wilson_95=(
                wilson_ci(correct_actions, total_actions) if total_actions > 0 else None
            ),
            stage_waterfall_ms={},
            e2e_waterfall_ms=None,
            naive_sum_of_stage_p95_ms=None,
            barge_in_cutoff_ms=None,
            final_asr_pass_ms=None,
            budgets_passed=False,
            budget_failures=[],
            hardware_blocked_reason=(
                "synthetic_fixture_only_no_physical_speaker_mic_loopback" if any_synthetic else None
            ),
            errors=errors,
            turns=[],
        )

    stage_waterfall = {st: _summarize_latencies(vals) for st, vals in stage_samples.items() if vals}
    e2e_summary = _summarize_latencies(e2e_samples) if e2e_samples else None
    naive_sum_p95 = (
        sum(stage_waterfall[st].p95_ms for st in WATERFALL_STAGES if st in stage_waterfall)
        if stage_waterfall
        else None
    )
    barge_in_summary = (
        _summarize_latencies(barge_in_cutoff_samples) if barge_in_cutoff_samples else None
    )
    final_asr_summary = _summarize_latencies(final_asr_samples) if final_asr_samples else None

    budget_failures: list[str] = []
    if e2e_summary is not None:
        if e2e_summary.p50_ms > cfg.max_e2e_p50_ms:
            budget_failures.append(
                f"e2e_p50_ms={e2e_summary.p50_ms:.1f} > max_e2e_p50_ms={cfg.max_e2e_p50_ms:.1f}"
            )
        if e2e_summary.p95_ms > cfg.max_e2e_p95_ms:
            budget_failures.append(
                f"e2e_p95_ms={e2e_summary.p95_ms:.1f} > max_e2e_p95_ms={cfg.max_e2e_p95_ms:.1f}"
            )
    if barge_in_summary is not None and barge_in_summary.p95_ms > cfg.max_barge_in_cutoff_p95_ms:
        budget_failures.append(
            f"barge_in_cutoff_p95_ms={barge_in_summary.p95_ms:.1f} > "
            f"max_barge_in_cutoff_p95_ms={cfg.max_barge_in_cutoff_p95_ms:.1f}"
        )

    if any_synthetic:
        status = HARNESS_STATUS
        evidence_class = "synthetic_fixture"
        hw_reason: str | None = (
            "Headless host has no physical speaker-microphone acoustic loopback; "
            "validated on synthetic_fixture records only ([EXPERIMENT NOT RUN])."
        )
    elif all_hw_loopback:
        status = "hardware_loopback_validated"
        evidence_class = "hardware_loopback_capture"
        hw_reason = None
    else:
        status = HARNESS_STATUS
        evidence_class = "software_clock_only"
        hw_reason = "Trace uses software/synthetic clocks rather than physical speaker-mic loopback."

    return SixLaneAuditReport(
        experiment_id="E-6b",
        status=status,
        evidence_class=evidence_class,
        valid=True,
        session_id=session_id,
        n_entries=len(entries),
        n_turns=len(turn_summaries),
        n_interrupted_turns=sum(1 for t in turn_summaries if t.interrupted),
        hash_chain_valid=True,
        head_hash=head_hash,
        live_and_final_separated=True,
        hardware_loopback_verified=all_hw_loopback and not any_synthetic,
        all_release_digests_valid=True,
        zero_queue_mutations=not any_queue_mutation,
        action_correct_count=correct_actions,
        action_total_count=total_actions,
        action_accuracy_wilson_95=(
            wilson_ci(correct_actions, total_actions) if total_actions > 0 else None
        ),
        stage_waterfall_ms=stage_waterfall,
        e2e_waterfall_ms=e2e_summary,
        naive_sum_of_stage_p95_ms=naive_sum_p95,
        barge_in_cutoff_ms=barge_in_summary,
        final_asr_pass_ms=final_asr_summary,
        budgets_passed=(len(budget_failures) == 0),
        budget_failures=budget_failures,
        hardware_blocked_reason=hw_reason,
        errors=[],
        turns=turn_summaries,
    )


def load_jsonl_strict(path: Path) -> list[dict[str, Any]]:
    """Read a JSONL trace fail-closed (missing file or bad JSON raises)."""
    if not path.is_file():
        raise FileNotFoundError(f"E-6b trace file not found: {path}")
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


def audit_six_lane_file(
    path: Path,
    budgets: WaterfallBudgets | None = None,
    *,
    require_hardware_loopback: bool = False,
) -> SixLaneAuditReport:
    entries = load_jsonl_strict(path)
    return audit_six_lane_records(
        entries,
        budgets=budgets,
        require_hardware_loopback=require_hardware_loopback,
    )


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Validate E-6b hash-chained six-lane causal records and compute stage waterfalls."
    )
    parser.add_argument("trace_path", type=Path, help="Path to E-6b six-lane JSONL trace file.")
    parser.add_argument(
        "--require-hardware-loopback",
        action="store_true",
        help="Reject traces whose clock_source is not 'hardware_loopback'.",
    )
    args = parser.parse_args(argv)

    try:
        report = audit_six_lane_file(
            args.trace_path,
            require_hardware_loopback=args.require_hardware_loopback,
        )
    except (OSError, ValueError) as exc:
        print(json.dumps({"experiment_id": "E-6b", "valid": False, "error": str(exc)}, indent=2))
        return 2

    print(json.dumps(report.to_dict(), indent=2, sort_keys=True))
    return 0 if report.valid else 1


if __name__ == "__main__":
    sys.exit(main())
