## The Lifecycle and the Undercurrents in Invention {#sec-15-10}

When an optimizer writes the winning change, every shared lifecycle control stays locked, and three undercurrents bite hardest. <!-- spine -->

### Where the Loop Sits on the Lifecycle {#sec-15-10-1}

As mapped in Figure 15-1, search runs inside Execution and Learning without adding stages. Intent sets the objective, Planning bounds mutable paths, Verification runs the evaluator, Integration gates admission, and Learning appends the archive. An evolved routing table or predictor rule crosses the same checks, sign-offs, and rollback path as any human pull request, mirroring W-17's surviving rule. <!-- spine --> <!-- index: Execution; Learning -->

### Accountability and Provenance for a Design Nobody Wrote {#sec-15-10-2}

Principle 8 binds machine-searched artifacts to one accountable human per shipped change. <!-- spine --> That owner chose the objective, approved the budget, and holds the evaluator, answering for production behavior even when evolved parameters look unfamiliar. Provenance lives in the six-field search record logging target, judge, budget, baseline, discards, and champion. Open legal questions on protectability of machine-written code, inventorship, and liability (GAP-16) wait for Chapter 20. <!-- spine GAP-16 --> <!-- index: Accountability; Provenance; GAP-16 -->

### Security: A Search That Explores What It Should Not {#sec-15-10-3}

Optimizers probe edge paths people overlook, turning runtime security into action-space containment (Principle 5) and blast-radius limits (Principle 6). <!-- spine --> Keep search sandboxes read-only against production stores, mirroring W-17's untouched export queue. Block outbound network calls and runtime package installs during scoring to shut down shortcuts before execution. Prompt injection and unapproved dependency pulls remain open (GAP-07), and research loops ingesting external papers carry the same exposure. <!-- spine GAP-07 --> <!-- index: Security; GAP-07 -->

### Economics: The Cost of One Evaluation {#sec-15-10-4}

Principle 12 requires pricing the full campaign ahead of launch. <!-- spine --> Total spend equals per-evaluation cost times every search draw, control draw, invalid run, and discard, plus generator tokens and verifier upkeep. Estimate cloud compute hours for an overnight compiler-flag sweep before dispatching workers, because unmeasured costs are never zero. <!-- R-AD-12 spine --> Table 15-3 summarizes all six undercurrents for invention loops, pairing the three deep checks above with the standing obligations on Observability and Entropy. <!-- index: Economics -->

Table: Table 15-3. How the six undercurrents apply to an invention loop.

| Undercurrent | Standing obligation in search | Primary failure mode |
| -------- | -------- | -------- |
| Accountability | One human owns objective, budget, and evaluator | Orphaned winner nobody can defend |
| Security | Read-only evaluator mount, no outbound network | Agent mutates scorer or pulls unvetted code |
| Provenance | Six-field search record plus full discard archive | Cherry-picked champion with missing history |
| Observability | Log every seed, diff, crash, and reset verbatim | Irreproducible winning run |
| Economics | Price search arm, control arm, discards, and tokens | Hidden compute burn outruns manual work |
| Entropy | Constrain grammar and mutable file surface | Search wastes budget on malformed syntax |

<!-- spine -->

> **Try It.** Pick one decision rule inside your own system tuned by hand today. Before writing search code, put four items on one page: (1) the exact objective to optimize, (2) how you'll score candidates on sealed unseen data with zero post-decision fields, (3) the compute and wall-clock cost of one evaluation, and (4) what equal-budget random search will sample under that same cap. <!-- spine --> <!-- index: Try It -->
