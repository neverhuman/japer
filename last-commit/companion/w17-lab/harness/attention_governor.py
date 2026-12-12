"""Human attention governor, escalation ladder, and 9-day fleet replay simulator (Ch 10)."""

from __future__ import annotations

import json, random, sys
from collections import deque
from dataclasses import dataclass
from enum import Enum
from typing import Any


class EscalationTier(str, Enum):
    TIER_SMALL = "tier_small"
    TIER_MID = "tier_mid"
    TIER_FRONTIER = "tier_frontier"
    HUMAN_DECISION = "human_decision"


class Severity(str, Enum):
    LOW, MEDIUM, HIGH, CRITICAL = "low", "medium", "high", "critical"


_LADDER = (EscalationTier.TIER_SMALL, EscalationTier.TIER_MID, EscalationTier.TIER_FRONTIER, EscalationTier.HUMAN_DECISION)

# Sanitized illustrative 24-hour burst arrival profile (00:00..23:00 UTC).
# Overnight quiet hours (0.0) verify zero idle model launches and zero wakes.
HOURLY_BURST_PROFILE: tuple[float, ...] = (
    0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.5, 1.0, 2.0, 3.5, 4.4, 3.8,
    2.4, 3.0, 4.8, 5.2, 3.8, 2.2, 1.3, 0.8, 0.4, 0.2, 0.0, 0.0,
)


@dataclass(frozen=True)
class GovernorConfig:
    max_open_decisions: int = 3
    order_cooldown_s: int = 900
    window_s: int = 3600
    max_ordinary_wakes_per_window: int = 8
    critical_reserve_per_window: int = 2
    max_body_bytes: int = 8192


@dataclass(frozen=True)
class DeliveryDecision:
    order_id: str
    delivered: bool
    reason: str
    body_truncated: bool = False
    open_decisions: int = 0


def next_escalation_tier(
    current: EscalationTier, *, severity: Severity, objective_failure: bool,
    attempts_on_tier: int = 1, max_attempts_per_tier: int = 2,
) -> EscalationTier:
    """Monotonic ladder: tier_small -> tier_mid -> tier_frontier -> human_decision."""
    if severity == Severity.CRITICAL:
        return EscalationTier.HUMAN_DECISION
    if not objective_failure or attempts_on_tier < max_attempts_per_tier:
        return current
    return _LADDER[min(_LADDER.index(current) + 1, len(_LADDER) - 1)]


class AttentionGovernor:
    """Deterministic operator-attention rate limiter with idle-gated suppression."""

    def __init__(self, config: GovernorConfig | None = None) -> None:
        self.config = config or GovernorConfig()
        self.open_decisions: dict[str, str] = {}
        self.deferred_queue: deque[tuple[str, Severity, str]] = deque()
        self._last_order_delivery_s: dict[str, int] = {}
        self._ordinary_wakes: deque[int] = deque()
        self._critical_wakes: deque[int] = deque()
        self.max_open_observed = self.idle_ticks = self.idle_model_launches = self.idle_deliveries = 0

    def _prune_window(self, now_s: int) -> None:
        cutoff = now_s - self.config.window_s
        while self._ordinary_wakes and self._ordinary_wakes[0] <= cutoff:
            self._ordinary_wakes.popleft()
        while self._critical_wakes and self._critical_wakes[0] <= cutoff:
            self._critical_wakes.popleft()

    def evaluate_idle_tick(self, *, active_orders: int, pending_events: int) -> dict[str, int]:
        """Idle-gated delivery suppression: quiescent orders trigger 0 model launches and 0 wakes."""
        if active_orders == 0 and pending_events == 0:
            self.idle_ticks += 1
            return {"model_launches": 0, "coordinator_turns": 0, "deliveries": 0}
        return {"model_launches": active_orders, "coordinator_turns": 1, "deliveries": pending_events}

    def request_human_decision(
        self, order_id: str, *, severity: Severity, now_s: int, summary: str = "",
    ) -> DeliveryDecision:
        """Gate human attention via cooldown, max_open_decisions, and sliding-window wake caps."""
        self._prune_window(now_s)
        trunc = len(summary.encode("utf-8")) > self.config.max_body_bytes
        is_crit = severity == Severity.CRITICAL
        last_s = self._last_order_delivery_s.get(order_id)
        if not is_crit and last_s is not None and (now_s - last_s) < self.config.order_cooldown_s:
            return DeliveryDecision(order_id, False, "suppressed_cooldown", trunc, len(self.open_decisions))
        if order_id in self.open_decisions:
            return DeliveryDecision(order_id, False, "already_open", trunc, len(self.open_decisions))
        if len(self.open_decisions) >= self.config.max_open_decisions:
            self.deferred_queue.append((order_id, severity, summary[:256]))
            return DeliveryDecision(order_id, False, "deferred_max_open_decisions", trunc, len(self.open_decisions))
        wakes = self._critical_wakes if is_crit else self._ordinary_wakes
        cap = self.config.critical_reserve_per_window if is_crit else self.config.max_ordinary_wakes_per_window
        if len(wakes) >= cap:
            reason = "critical_reserve_exhausted" if is_crit else "suppressed_window_rate_cap"
            return DeliveryDecision(order_id, False, reason, trunc, len(self.open_decisions))
        wakes.append(now_s)
        self.open_decisions[order_id] = summary[: self.config.max_body_bytes]
        self._last_order_delivery_s[order_id] = now_s
        self.max_open_observed = max(self.max_open_observed, len(self.open_decisions))
        return DeliveryDecision(order_id, True, "delivered_critical" if is_crit else "delivered", trunc, len(self.open_decisions))

    def resolve_decision(self, order_id: str, *, now_s: int) -> list[DeliveryDecision]:
        """Resolve an open decision and admit deferred items up to max_open_decisions."""
        self.open_decisions.pop(order_id, None)
        admitted: list[DeliveryDecision] = []
        while self.deferred_queue and len(self.open_decisions) < self.config.max_open_decisions:
            next_id, sev, text = self.deferred_queue.popleft()
            dec = self.request_human_decision(next_id, severity=sev, now_s=now_s, summary=text)
            if dec.delivered:
                admitted.append(dec)
        return admitted


def simulate_governor(*, days: int = 9, seed: int = 20261212, config: GovernorConfig | None = None) -> dict[str, Any]:
    """Deterministic 9-day fleet replay using sanitized hourly bursts and prompt-cache hit ratios."""
    rng = random.Random(seed)
    gov = AttentionGovernor(config or GovernorConfig())
    tier_counts = {t.value: 0 for t in _LADDER}
    quiet_hours = total_orders = raw_reqs = delivered = sup_cool = def_cap = sup_rate = crit_hits = 0
    cache_hits: list[float] = []
    human_minutes = 0.0

    for day in range(days):
        for hour, rate in enumerate(HOURLY_BURST_PROFILE):
            hour_s = (day * 24 + hour) * 3600
            if rate <= 0.0:
                quiet_hours += 1
                tick = gov.evaluate_idle_tick(active_orders=0, pending_events=0)
                gov.idle_model_launches += tick["model_launches"]
                gov.idle_deliveries += tick["deliveries"]
                continue
            arrivals = max(1, int(round(rate + rng.uniform(-0.4, 0.9))))
            for idx in range(arrivals):
                total_orders += 1
                order_id = f"ord-d{day + 1}-h{hour:02d}-{idx:02d}"
                now_s = hour_s + int((idx + 0.5) * (3600 / arrivals))
                cache_hits.append(min(0.95, max(0.58, rng.gauss(0.85 if arrivals >= 3 else 0.72, 0.05))))
                tier = EscalationTier.TIER_SMALL
                sev = Severity.CRITICAL if rng.random() < 0.04 else (Severity.HIGH if rng.random() < 0.25 else Severity.LOW)
                if sev == Severity.CRITICAL:
                    tier = next_escalation_tier(tier, severity=sev, objective_failure=False)
                else:
                    for fail_p in (0.34, 0.42, 0.45):
                        if rng.random() < fail_p:
                            tier = next_escalation_tier(tier, severity=sev, objective_failure=True, attempts_on_tier=2)
                        else:
                            break
                tier_counts[tier.value] += 1
                if tier == EscalationTier.HUMAN_DECISION:
                    for ping in range(2 if sev != Severity.CRITICAL else 1):
                        raw_reqs += 1
                        dec = gov.request_human_decision(order_id, severity=sev, now_s=now_s + ping * 180, summary=f"Escalation {order_id}")
                        if dec.delivered:
                            delivered += 1
                            human_minutes += 3.5 if sev == Severity.CRITICAL else 2.0
                            crit_hits += int(sev == Severity.CRITICAL)
                        elif dec.reason == "suppressed_cooldown":
                            sup_cool += 1
                        elif dec.reason == "deferred_max_open_decisions":
                            def_cap += 1
                        else:
                            sup_rate += 1
            if hour % 3 == 2 and gov.open_decisions:
                gov.resolve_decision(next(iter(gov.open_decisions)), now_s=hour_s + 3500)

    mean_hit = sum(cache_hits) / len(cache_hits) if cache_hits else 0.0
    return {
        "seed": seed, "days_simulated": days, "hours_simulated": days * 24, "quiet_hours": quiet_hours,
        "idle_model_launches": gov.idle_model_launches, "idle_deliveries": gov.idle_deliveries,
        "total_orders": total_orders, "tier_counts": tier_counts, "raw_human_requests": raw_reqs,
        "delivered_human_decisions": delivered, "suppressed_by_cooldown": sup_cool,
        "deferred_by_open_cap": def_cap, "suppressed_by_rate_cap": sup_rate,
        "critical_bypass_deliveries": crit_hits,
        "suppression_ratio": round((raw_reqs - delivered) / raw_reqs, 4) if raw_reqs else 0.0,
        "max_concurrent_open_decisions": gov.max_open_observed,
        "mean_cache_hit_ratio": round(mean_hit, 4),
        "effective_billed_input_factor": round((1.0 - mean_hit) + 0.10 * mean_hit, 4),
        "human_minutes_spent": round(human_minutes, 2),
        "human_minutes_per_order": round(human_minutes / total_orders, 4) if total_orders else 0.0,
    }


if __name__ == "__main__":
    print(json.dumps(simulate_governor(), indent=2, sort_keys=True))
    sys.exit(0)
