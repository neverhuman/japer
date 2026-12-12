## Attention as a Budget {#sec-10-4}

Human attention stays fixed as worker counts rise, so a fleet without interrupt limits saturates its operator long before saturating compute. Every extra lane emits status pings, lint notices, and clarifying questions. Herbert Simon diagnosed this bottleneck decades ago, observing that "a wealth of information creates a poverty of attention" [@simon1971, 40]. <!-- L-07 --> Chapter 3 derived the validation bound directly: if every order claims a fixed slice of human time, adding lanes stalls unless routine traffic stays silent. In wafer fabs, alarm floods bury real tool excursions until operators mute dashboards. I size software fleets by how rarely healthy runs interrupt the Owner. <!-- index: span of supervision; attention budget -->

Protect operator focus with an *attention governor*{.def}, a deterministic rate limiter capping ordinary wakes per role and payload size inside each sliding window. In Admiralty's prototype design, defaults per 60 logical ticks allocate 12 ordinary wakes for a task worker, 4 for a Commodore, and 2 for the Admiral [@admiralty-context-governor; @admiralty-native-observer]. <!-- R-AD-11 --> Each role holds 2 critical reserve wakes for hard safety stops and an 8 KiB body cap so raw logs never spill into human inboxes [@admiralty-context-governor]. <!-- R-AD-11 --> Admiralty's documentation explicitly labels those limits "policy examples, not measured optimal settings" and notes the module remains an unwired prototype requiring live tuning [@admiralty-context-governor]. <!-- R-AD-11 --> <!-- index: attention governor -->

Quiet operation is a testable controller invariant rather than good luck. Admiralty's offline seeded-fault suite enforces zero model launches and zero Admiral LLM turns across 30 simulated idle minutes (`F6`) [@admiralty-seeded-manifest; @admiralty-github]. <!-- R-AD-05 S-10 --> A disciplined fleet stays silent while checks pass, aggregates routine progress into scheduled digests, and wakes the Owner strictly on four triggers: a blocked contract term, exhausted retries, an unowned path denial, or a safety trip. <!-- index: idle silence; S-10 -->

The companion lab ships a runnable pure-Python implementation in `companion/w17-lab/harness/attention_governor.py`. <!-- illustrative --> Listing 10-1 prints its core policy configuration, monotonic escalation ladder, idle-gated zero-launch suppression, and human-decision gate verbatim. <!-- illustrative -->

```{.python #lst-10-1 caption="Listing 10-1. Attention Governor, Idle Suppression, and Monotonic Escalation Ladder from attention_governor.py."}
@dataclass(frozen=True)
class GovernorConfig:
    max_open_decisions: int = 3
    order_cooldown_s: int = 900
    window_s: int = 3600
    max_ordinary_wakes_per_window: int = 8
    critical_reserve_per_window: int = 2
    max_body_bytes: int = 8192

def next_escalation_tier(
    current: EscalationTier, *, severity: Severity, objective_failure: bool,
    attempts_on_tier: int = 1, max_attempts_per_tier: int = 2,
) -> EscalationTier:
    if severity == Severity.CRITICAL:
        return EscalationTier.HUMAN_DECISION
    if not objective_failure or attempts_on_tier < max_attempts_per_tier:
        return current
    return _LADDER[min(_LADDER.index(current) + 1, len(_LADDER) - 1)]

class AttentionGovernor:
    def evaluate_idle_tick(self, *, active_orders: int, pending_events: int) -> dict[str, int]:
        if active_orders == 0 and pending_events == 0:
            self.idle_ticks += 1
            return {"model_launches": 0, "coordinator_turns": 0, "deliveries": 0}
        return {"model_launches": active_orders, "coordinator_turns": 1, "deliveries": pending_events}

    def request_human_decision(
        self, order_id: str, *, severity: Severity, now_s: int, summary: str = "",
    ) -> DeliveryDecision:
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
```

Running `PYTHONPATH=. python3 harness/attention_governor.py` inside `companion/w17-lab/` replays 9 simulated days (`216` hours, `72` quiet hours, `401` orders, seed `20261212`). <!-- illustrative --> Quiet hours trigger `0` idle model launches and `0` idle deliveries. <!-- illustrative --> Out of `62` raw human escalation requests, the governor delivers `25` (`14` critical bypasses), suppresses `11` by cooldown, and defers `26` under `max_open_decisions = 3`. <!-- illustrative --> That deterministic cap blocks `37 of 62` raw interrupts (`59.7%`), holds concurrent open decisions at `<= 3`, and spends `71.0` human minutes total (`0.1771` minutes per order). <!-- illustrative -->
