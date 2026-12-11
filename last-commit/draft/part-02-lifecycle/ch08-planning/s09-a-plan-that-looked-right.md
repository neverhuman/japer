## A Plan That Looked Right {#sec-8-9}

Clean lint breeds false comfort when green boxes share one wrong semantic assumption, so trace how quickly one missing unit spreads. <!-- index: plan failure; fan-out cost -->

### The Failure, Told in Order {#sec-8-9-1}

Because no cleared workplan postmortem enters this provisional draft yet, walk through a constructed counterfactual in the export-warning domain, separate from the Lab [SCENE NEEDED]. <!-- illustrative --> A seven-leaf workplan passes static lint with disjoint write paths, base-failing checks, and zero blockers, so a rushed reviewer signs off right away. <!-- illustrative --> <!-- illustrative --> Although the contract promises customer-local deadlines, the predictor leaf assumes UTC and omits an explicit timezone field from its output schema. Downstream ledger and fixture leaves lock UTC stamps into passing unit tests. Every producer turns green until cross-zone acceptance data misfires at integration. A warehouse cutover treating local midnight as UTC across four scripts fails identically. <!-- illustrative -->

### What It Cost per Leaf {#sec-8-9-2}

Measure rework using the equal-unit placeholder from earlier, where catching that missing timezone unit in review costs a single replan pass. Letting it escape across dispatch forces a predictor rewrite, regenerated ledger fixtures, updated sink assertions, and a fresh integration order run, alongside the replan pass and another full review cycle. Even when four of seven leaves survive untouched, one omitted format multiplies rework because isolated unit tests faithfully cemented the wrong seam in parallel. <!-- illustrative -->

### What Changed Afterwards {#sec-8-9-3}

Patching the predictor alone feels faster until a later feature re-reads the unchanged template and repeats the slip, so under Principle 11 harden the template and checklist instead. <!-- spine --> Add a mandatory timezone-unit field on every interface edge transporting timestamps, add a direct UTC-versus-local question to the review pass, and require at least one cross-zone base-failing fixture whenever deadlines appear. Now the same defect hits the gate before any worker boots.

> **Failure File.** Overlapping writers from a sourced run: parallel workers edited the same path, what the failure cost, and what guard changed afterwards [SCENE NEEDED]. <!-- spine -->

<!-- index: Failure File -->
