## You Cannot Improve What You Cannot Score {#sec-13-1}

Agent systems improve predictably when a versioned score tracks whether an edit beat its prior baseline.

### Evals as the Instrument Panel {#sec-13-1-1}

Spot-checking two prompts after a model swap tells you almost nothing about tomorrow's release. <!-- illustrative --> Learning answers what the system keeps from finished work, and an evaluation suite supplies its instrument panel. <!-- spine --> Because agents sample stochastically, a single passing rerun of yesterday's failure masks variance across sibling routes. Appending one instruction alters attention weights and tool-call order inside the fixed context window of every unrelated task sharing that harness. A repeatable suite pinned to contract outcomes turns hunches about improvement into inspectable signals. Still, a suite checks the slice of behavior already encoded. On exploratory prototypes whose interfaces shift daily, locking cases too early measures loyalty to yesterday's draft instead of real utility. <!-- index: Learning; eval suite; instrument panel -->

### What a Team Without Evals Is Doing {#sec-13-1-2}

Operating without a suite doesn't stop optimization. You still optimize, aimed at the loudest recent outage. Imagine an execution worker skipping an idempotency header on a webhook retry handler. You append an explicit header clause to your harness instructions, rerun that lone webhook order until it passes, and ship the patch. Overnight, that extra clause crowds out timeout guidance inside queue-consumer tasks loaded into the same context window. Silent retry loops accumulate across parallel runs until fresh pages fire. Without a shared score recorded across untouched tasks, each fix trades one visible bug for unseen regressions waiting behind the next deploy.
