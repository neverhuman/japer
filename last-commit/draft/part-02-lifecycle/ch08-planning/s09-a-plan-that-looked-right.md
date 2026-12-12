## A Plan That Looked Right {#sec-8-9}

Clean lint creates false confidence whenever green boxes share one unstated semantic assumption, whether an unnamed rounding rule or a subtle file-key schema mismatch. <!-- index: plan failure; fan-out cost -->

### The Failure, Told in Order {#sec-8-9-1}

Consider a multi-currency invoice settlement workplan [MODEL]. Seven leaves clear static lint with disjoint write paths, base-failing checks, and zero open blockers, so a rushed reviewer signs off immediately. <!-- illustrative --> The contract requires line taxes and net payouts to balance to the minor unit across Euro and Yen invoices, yet the shared interface omits an explicit rounding-mode field. Running in parallel, the tax leaf implements half-up rounding while the settlement leaf implements half-even rounding. Both pass isolated unit tests green because each checks its own fixture assumptions, until integration fails on half-cent drift across split invoices. <!-- illustrative -->

### What It Cost per Leaf {#sec-8-9-2}

Price that escape with Section 8.1's currencies [MODEL]. Catching the missing rounding field during plan review costs one replan pass (20,000 tokens and 0.5 human hours). <!-- illustrative --> Letting it escape forces rewrites across 4 of 7 leaves plus replanning and second review: 68,000 tokens, 16 CI minutes, and 1.5 human hours. <!-- illustrative --> Even with 3 of 7 leaves intact, one missing schema field cemented conflicting assumptions across parallel branches. <!-- illustrative -->

### What Changed Afterwards {#sec-8-9-3}

Do not hand-patch the settlement leaf and move on. Under Principle 11, harden the plan template and review checklist instead: require explicit rounding-mode and minor-unit precision fields on every monetary seam, add a rounding-parity checklist item, and require a mixed-currency half-cent test failing on base code. <!-- spine --> Section 8.11 shows the real-world mirror of this exact trap, where an unspecified `.py` filename suffix inside structured worker output sank 18 of 24 small-worker runs until harness-level diagnostics exposed it. <!-- E-2 -->
