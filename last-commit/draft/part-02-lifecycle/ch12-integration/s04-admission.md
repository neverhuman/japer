## Admission {#sec-12-4}

Every bad submission rejected at entry saves scarce exact-head runners for diffs that can merge.

### Deciding What May Enter {#sec-12-4-1}

*Admission control*{.def} enforces forge rules checking identity, contract link, rate, diff size, and path ownership before granting gate capacity. Cheap generation sits right upstream of serialized runners, so check valid credentials, active work-order links, target metadata, and required merge witnesses in milliseconds. Return structured refusal codes so callers pause or fix cleanly instead of hammering the queue, and apply backpressure when queue headroom fills. <!-- index: admission control; backpressure -->

### Rate, Size and Ownership {#sec-12-4-2}

Three levers hold steady flow. Per-identity rate caps bound submissions per hour, stopping a stuck retry loop from pushing 30 times in 10 minutes on attempt four with an explicit retry delay. <!-- illustrative --> Diff-size ceilings send sprawling edits back to Planning (exempting declared generated zones), and path ownership refuses diffs touching unowned files. <!-- index: rate limit -->
