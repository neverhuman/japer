"""Tests for harness/attention_governor.py: open-decision caps, cooldowns, idle silence, ladder, 9-day replay."""

from __future__ import annotations

from harness.attention_governor import (
    AttentionGovernor,
    EscalationTier,
    GovernorConfig,
    Severity,
    next_escalation_tier,
    simulate_governor,
)


def test_max_open_decisions_defers_and_drains_on_resolution() -> None:
    gov = AttentionGovernor(GovernorConfig(max_open_decisions=2, order_cooldown_s=60))

    d1 = gov.request_human_decision("ord-1", severity=Severity.HIGH, now_s=100, summary="need approval 1")
    d2 = gov.request_human_decision("ord-2", severity=Severity.HIGH, now_s=110, summary="need approval 2")
    d3 = gov.request_human_decision("ord-3", severity=Severity.HIGH, now_s=120, summary="need approval 3")

    assert d1.delivered is True and d1.open_decisions == 1
    assert d2.delivered is True and d2.open_decisions == 2
    assert d3.delivered is False and d3.reason == "deferred_max_open_decisions"
    assert gov.max_open_observed == 2

    admitted = gov.resolve_decision("ord-1", now_s=200)
    assert len(admitted) == 1
    assert admitted[0].order_id == "ord-3"
    assert set(gov.open_decisions) == {"ord-2", "ord-3"}


def test_per_order_cooldown_suppresses_repeated_wakes_until_window_expires() -> None:
    gov = AttentionGovernor(GovernorConfig(max_open_decisions=4, order_cooldown_s=300))

    first = gov.request_human_decision("ord-10", severity=Severity.MEDIUM, now_s=1000)
    assert first.delivered is True
    gov.resolve_decision("ord-10", now_s=1050)

    # Inside 300s cooldown window -> suppressed.
    too_soon = gov.request_human_decision("ord-10", severity=Severity.MEDIUM, now_s=1200)
    assert too_soon.delivered is False
    assert too_soon.reason == "suppressed_cooldown"

    # Once cooldown expires (>= 1300) -> allowed again.
    after_cooldown = gov.request_human_decision("ord-10", severity=Severity.MEDIUM, now_s=1300)
    assert after_cooldown.delivered is True


def test_critical_reserve_and_8kib_body_cap_enforced() -> None:
    gov = AttentionGovernor(
        GovernorConfig(
            max_open_decisions=5,
            order_cooldown_s=900,
            max_ordinary_wakes_per_window=1,
            critical_reserve_per_window=2,
            max_body_bytes=8192,
        )
    )
    # Ordinary cap = 1; second ordinary order suppressed by rate cap.
    assert gov.request_human_decision("ord-a", severity=Severity.LOW, now_s=10).delivered is True
    capped = gov.request_human_decision("ord-b", severity=Severity.LOW, now_s=20)
    assert capped.delivered is False and capped.reason == "suppressed_window_rate_cap"

    # Critical safety stops still use critical reserve (2 per window) and truncate >8 KiB payloads.
    oversized = "X" * 10000
    c1 = gov.request_human_decision("ord-c1", severity=Severity.CRITICAL, now_s=30, summary=oversized)
    c2 = gov.request_human_decision("ord-c2", severity=Severity.CRITICAL, now_s=40, summary="halt")
    c3 = gov.request_human_decision("ord-c3", severity=Severity.CRITICAL, now_s=50, summary="halt")
    assert c1.delivered is True and c1.body_truncated is True
    assert len(gov.open_decisions["ord-c1"].encode("utf-8")) <= 8192
    assert c2.delivered is True
    assert c3.delivered is False and c3.reason == "critical_reserve_exhausted"


def test_idle_gated_delivery_suppression_emits_zero_launches_when_quiescent() -> None:
    gov = AttentionGovernor()
    total_launches = 0
    total_turns = 0
    for _ in range(30):
        res = gov.evaluate_idle_tick(active_orders=0, pending_events=0)
        total_launches += res["model_launches"]
        total_turns += res["coordinator_turns"]
    assert gov.idle_ticks == 30
    assert total_launches == 0
    assert total_turns == 0

    active = gov.evaluate_idle_tick(active_orders=2, pending_events=1)
    assert active["model_launches"] == 2 and active["coordinator_turns"] == 1


def test_severity_escalation_ladder_monotonic_and_critical_shortcut() -> None:
    # No escalation without objective failure or before attempt cap.
    assert next_escalation_tier(EscalationTier.TIER_SMALL, severity=Severity.LOW, objective_failure=False) == EscalationTier.TIER_SMALL
    assert next_escalation_tier(EscalationTier.TIER_SMALL, severity=Severity.MEDIUM, objective_failure=True, attempts_on_tier=1) == EscalationTier.TIER_SMALL

    # Strict single-step progression on objective failure.
    t1 = next_escalation_tier(EscalationTier.TIER_SMALL, severity=Severity.HIGH, objective_failure=True, attempts_on_tier=2)
    t2 = next_escalation_tier(t1, severity=Severity.HIGH, objective_failure=True, attempts_on_tier=2)
    t3 = next_escalation_tier(t2, severity=Severity.HIGH, objective_failure=True, attempts_on_tier=2)
    t4 = next_escalation_tier(t3, severity=Severity.HIGH, objective_failure=True, attempts_on_tier=2)
    assert (t1, t2, t3, t4) == (
        EscalationTier.TIER_MID,
        EscalationTier.TIER_FRONTIER,
        EscalationTier.HUMAN_DECISION,
        EscalationTier.HUMAN_DECISION,
    )

    # Critical safety stop escalates immediately to human_decision.
    assert next_escalation_tier(EscalationTier.TIER_SMALL, severity=Severity.CRITICAL, objective_failure=False) == EscalationTier.HUMAN_DECISION


def test_simulate_governor_9_day_replay_is_deterministic_and_bounded() -> None:
    cfg = GovernorConfig(max_open_decisions=3, order_cooldown_s=900)
    rep_a = simulate_governor(days=9, seed=20261212, config=cfg)
    rep_b = simulate_governor(days=9, seed=20261212, config=cfg)
    assert rep_a == rep_b

    assert rep_a["days_simulated"] == 9
    assert rep_a["hours_simulated"] == 216
    assert rep_a["quiet_hours"] == 72
    assert rep_a["idle_model_launches"] == 0
    assert rep_a["idle_deliveries"] == 0
    assert rep_a["max_concurrent_open_decisions"] <= cfg.max_open_decisions
    assert sum(rep_a["tier_counts"].values()) == rep_a["total_orders"]
    assert (
        rep_a["delivered_human_decisions"]
        + rep_a["suppressed_by_cooldown"]
        + rep_a["deferred_by_open_cap"]
        + rep_a["suppressed_by_rate_cap"]
        == rep_a["raw_human_requests"]
    )
    assert rep_a["suppressed_by_cooldown"] > 0
    assert rep_a["deferred_by_open_cap"] > 0
    assert 0.55 <= rep_a["mean_cache_hit_ratio"] <= 0.95
    assert rep_a["effective_billed_input_factor"] < 0.50
