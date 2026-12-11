## A Plan That Looked Right {#sec-8-9}

Clean lint breeds false comfort when green boxes share one wrong semantic assumption, so trace how quickly an unnamed rounding rule spreads. <!-- index: plan failure; fan-out cost -->

### The Failure, Told in Order {#sec-8-9-1}

Walk through a constructed illustration from multi-currency invoice settlement. A seven-leaf billing workplan clears static lint with disjoint write paths, base-failing unit checks, and zero open blockers, so a rushed reviewer approves dispatch immediately. <!-- illustrative --> Although the signed contract requires line-item taxes and net payouts to balance to the minor currency unit across Euro and Yen invoices, the shared invoice-item interface omits an explicit rounding-mode field. Working in parallel, the tax-calculator leaf applies half-up rounding while the payout-settlement leaf applies half-even (banker's) rounding. Every producer passes its isolated unit suite green because each leaf checks internal arithmetic against its own fixture assumptions, until multi-currency reconciliation fails at integration on half-cent settlement drift across split invoices. <!-- illustrative -->

### What It Cost per Leaf {#sec-8-9-2}

Price that escape using Section 8.1's illustrative operational currencies. Catching the missing rounding field during plan review costs one replan pass (20,000 tokens and half an hour of review). <!-- illustrative --> Letting it slip past review forces rewrites across the tax leaf, settlement leaf, fixture generator, and integration order alongside a replan and second review cycle, spending 68,000 tokens, 16 CI minutes, and 1.5 human hours across 4 rerun leaves plus replanning. <!-- illustrative --> Even when 3 of 7 leaves survive untouched, one omitted schema field multiplies rework because isolated unit suites faithfully cemented incompatible rounding habits in parallel. <!-- illustrative -->

### What Changed Afterwards {#sec-8-9-3}

Hand-patching the settlement leaf feels quicker until a future billing feature re-reads the same loose template and repeats the slip, so under Principle 11 harden the template and checklist instead. <!-- spine --> Require an explicit rounding-mode and minor-unit precision field on every monetary interface edge, add a rounding-parity check to plan review, and require at least one mixed-currency half-cent fixture that fails on base code. The next missing rounding rule now stops at admission before any worker boots.
