## Key Engineering Considerations for Integration {#sec-12-2}

Following the model book's considerations pattern, five structural questions expose weak integration joints before you compare vendors [@reis2022]. <!-- L-05 --> Each guards a separate link, because faster runners paired with stale checks, shared tokens, blind attribution, or unrehearsed rollback ship broken changes faster. <!-- index: Integration, key considerations -->

### Is What Merged Exactly What Was Gated? {#sec-12-2-1}

Branch-tip checks go stale whenever another commit moves mainline. Base drift outpaces check latency at machine volume, so testing the exact composite tree stops silent semantic breaks.

### What Breaks First as Open Changes Grow Tenfold? {#sec-12-2-2}

Review queues saturate, rebase cascades climb quadratically on shared bases, runners starve on discarded replays, and shared tokens fuse blast radii. Admission limits and ordered queues absorb that surge.

### Does Every Agent Act Under Its Own Identity? {#sec-12-2-3}

One shared token flattens audit logs, breaks per-agent throttling, turns one bad loop into a fleet-wide revocation, and weakens self-approval bars. Distinct revocable principals isolate failures promptly.

### How Long Is the Observation Window, and What Ends It Early? {#sec-12-2-4}

Match window length to real operating cycles that run the edited path, paired with pre-declared stop triggers and incident attribution. Offline internal read-only scripts can shorten both checks to fit their blast radius.

### Could an Operator Who Did Not Build the Change Take It Back? {#sec-12-2-5}

Picture a webhook formatter shipping overnight under a shared token and emitting broken JSON after a header rename. Recovery requires a prior digest and runbook you can execute cold, separating code from state. Mark yes, no, or unknown beside each question on your repository.
