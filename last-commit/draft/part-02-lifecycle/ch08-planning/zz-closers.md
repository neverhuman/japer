## Where the Human Stays {#sec-8-human}

You stay at the approval gate, inspecting the linted workplan, settling blocking questions, signing written rationales above the small tier, and keeping indivisible work whole. Reviewing the plan is the new code review.

## Open Problems {#sec-8-open}

GAP-01 asks when strongest-planner routing beats cheaper or single-agent baselines at matched spend. <!-- GAP-01 --> In our 12-order E-2 pilot, strict primary scoring exposed an 18-of-24 small-worker `.py` key-drop defect and yielded +8.3 pp for `frontier+mid` over `single-agent mid` (spanning zero). <!-- E-2 --> Post-hoc suffix normalization separately showed a +25.0 pp planner gain on both worker tiers. <!-- E-2 --> GAP-01 closes once production matched-spend cohorts confirm when frontier planning wins on unseen parent orders. <!-- GAP-01 B-04 E-2 R-AD-05 --> <!-- index: GAP-01; Planning -->

## Half-Life {#sec-8-halflife}

**Durable.** Disjoint work orders, one writer per path, deterministic pre-dispatch lint, and human review of cross-leaf seams. **Perishable.** Which tier plans best this year and exact token or task caps.

## Conclusion {#sec-8-conclusion}

You can now convert a signed contract into disjoint, check-bound work orders wired into an acyclic dependency graph with dedicated integration leaves. Keep your planner read-only so architecture never blurs into local patching, and apply strongest-planner routing conditionally based on fan-out, ambiguity, and receipt data rather than dogma. <!-- R-AD-06 --> Static plan lint stops cycles, path collisions, and missing base-failing checks in milliseconds. That reserves your eyes for semantic seams such as units, rounding rules, time zones, and exact output schemas. Our E-2 pilot showed why strict primary scoring must stay distinct from post-hoc forensics: an 18-of-24 `.py` JSON key-drop looked like weak small-model reasoning until trace inspection exposed a fixable harness seam. <!-- T-03 E-2 B-04 --> You also know when to leave indivisible, exploratory, or coupled work whole. You have a linted workplan. Chapter 9 hands one leaf to one worker and leaves it alone. <!-- spine -->

## Additional Resources {#sec-8-resources}

- Admiralty static lint (`lint.rs`) and `workplan-import.md` preview reference [@admiralty-harness-lint; @admiralty-workplan-import].
- Admiralty `MODEL_ROUTING_PLAYBOOK.md`: tiered routing, escalation limits, and written justifications [@admiralty-playbook].
- Parnas (1972): modular decomposition and information hiding before parallel module work [@parnas1972].
- Fagan (1976): formal design inspections, roles, five-step sequence, and exit criteria [@fagan1976].
- Johnson (1978): static checking design and managing signal-to-noise [@johnson1978].
- Brooks (1975): chapters 2 and 4 on sequential constraints and conceptual integrity [@brooks1975].
