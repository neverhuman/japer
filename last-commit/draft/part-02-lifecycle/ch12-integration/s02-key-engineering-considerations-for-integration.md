## Key Engineering Considerations for Integration {#sec-12-2}

Five structural questions expose weak integration seams before you compare platform vendors. Faster runners paired with stale checks, shared tokens, or unrehearsed rollback only ship defects faster. <!-- index: Integration, key considerations -->

### Is What Merged Exactly What Was Gated? {#sec-12-2-1}

Branch-tip checks go stale the instant another commit advances `main`. At fleet volume, testing the exact composite target tree stops silent semantic breaks.

### What Breaks First as Open Changes Grow Tenfold? {#sec-12-2-2}

Review queues saturate, rebase storms scale quadratically on shared bases, runners burn compute on discarded replays, and shared tokens merge blast radii. Admission limits and speculative queues absorb the surge.

### Does Every Agent Act Under Its Own Identity? {#sec-12-2-3}

One shared token flattens audit logs, breaks per-agent rate caps, turns one runaway worker into a fleet-wide revocation, and weakens self-approval bars.

### How Long Is the Observation Window, and What Ends It Early? {#sec-12-2-4}

Match window length to real operating cycles exercising the edited path, paired with pre-declared fail-closed hold triggers and complete incident attribution.

### Could an Operator Who Did Not Build the Change Take It Back? {#sec-12-2-5}

Cold recovery requires a pinned prior digest and standalone runbook an unfamiliar on-call engineer can execute at 03:00 UTC, separating binary rollback from persistent state. <!-- illustrative -->
