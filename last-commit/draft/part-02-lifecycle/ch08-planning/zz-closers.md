## Where the Human Stays {#sec-8-human}

You stay at the approval gate, inspecting the linted workplan, settling blocking questions, signing written rationales above the small tier, and keeping indivisible work whole. Plan review replaces line-by-line diff review as your primary quality gate.

## Open Problems {#sec-8-open}

GAP-01 asks when strongest-planner routing beats cheaper or single-agent baselines at matched spend on production parent orders. <!-- GAP-01 --> Across 12 multi-file orders, initial strict scoring yielded `10/12` for `frontier+mid`, `9/12` for `single-agent mid`, `4/12` for `frontier+small`, and `2/12` for `small+small`. <!-- E-2 --> Adding the pre-registered `.py` filename seam in 24 fresh live runs lifted `small+small` to `6/12` (`+33.3 pp`) yet moved `frontier+small` only to `5/12` (`-33.3 pp` below `single-agent mid`), disconfirming post-hoc `10/12` rescoring. <!-- E-2 --> GAP-01 closes once matched-spend production cohorts measure planner-by-worker crossovers on unseen enterprise parent orders. <!-- GAP-01 B-04 E-2 R-AD-05 --> <!-- index: GAP-01; Planning -->

## Half-Life {#sec-8-halflife}

**Durable.** Disjoint work orders, one writer per path, deterministic pre-dispatch lint, baseline preflight checks, and human review of cross-leaf seams. **Perishable.** Which tier plans best this year and exact token or task caps.

## Conclusion {#sec-8-conclusion}

You can now convert a signed contract into disjoint, check-bound work orders wired into an acyclic dependency graph closed by a dedicated integration leaf. Keeping your planner strictly read-only stops architectural design from dissolving into local patching, while conditional tier routing focuses frontier spend on high-fan-out seams and contract ambiguity rather than routine single-file edits. <!-- R-AD-06 --> Running the full `PL001`–`PL013` static lint catalog alongside `PB001`–`PB004` baseline preflight catches cycles, overlapping writes, protected-path violations, and non-discriminating checks in milliseconds. <!-- R-AD-04 --> That mechanical admission gate reserves your eyes for semantic boundaries such as rounding modes, time zones, and exact output-key contracts, and stops you from promoting post-hoc rescoring without a fresh pre-registered rerun. You also know when to pair frontier plans with capable mid-tier workers and when to leave single-thought, exploratory, or tightly coupled changes intact. You have a linted, human-reviewed workplan. Chapter 9 hands one leaf to one worker and builds the controller that keeps it on track. <!-- spine -->

## Additional Resources {#sec-8-resources}

- Admiralty static lint (`lint.rs`), baseline preflight (`PB001`–`PB004`), and `workplan-import.md` preview reference [@admiralty-harness-lint; @admiralty-harness-baseline; @admiralty-workplan-import].
- Admiralty `MODEL_ROUTING_PLAYBOOK.md`: tiered routing, escalation limits, and written justifications [@admiralty-playbook].
- Parnas (1972): modular decomposition and information hiding before parallel module work [@parnas1972].
- Fagan (1976): formal design inspections, roles, five-step sequence, and exit criteria [@fagan1976].
- Johnson (1978): static checking design and managing signal-to-noise [@johnson1978].
- Brooks (1975): chapters 2 and 4 on sequential constraints and conceptual integrity [@brooks1975].
