## Two Honest Clocks {#sec-1-2}

One constructed incident exposes the gap between finishing code and meeting a commitment before we adopt formal definitions. <!-- index: W-17; clocks -->

### A Green Job and a Late File {#sec-1-2-1}

Order W-17 is this book's running teaching lab (see the Preface for Lab conventions). <!-- spine --> A company runs a nightly export service where each customer holds a contractual delivery deadline. <!-- spine --> On July 15, 2026, the export job turns green at 05:58, yet the file reaches the customer at 06:07 against a 06:00 America/New_York contract. <!-- spine --> Both clocks are honest. <!-- spine -->

Translated into UTC, the service records its warning decision at queue entry (09:40 UTC), job completion at 09:58 UTC, the contractual cutoff at 10:00 UTC, and customer arrival at 10:07 UTC. <!-- spine --> Internal status tracks execution inside your compute boundary, while the contract tracks arrival outside it, much like a payment webhook returning accepted on enqueue while bank settlement misses clearing. Trace Figure 1-2 across both axes, watching the dashed delivery bar cross 06:00 while the shaded job track stays green. <!-- spine --> <!-- index: W-17; deadline; UTC -->

![Figure 1-2. Illustrative internal job clock versus customer delivery clock for constructed Lab order W-17 on July 15, 2026. <!-- illustrative -->](../figures/ch01/fig-01-2-two-honest-clocks.svg){#fig-1-2 alt="Dual horizontal timeline for constructed Lab order W-17 on July 15, 2026, badged as constructed and illustrative. The top scale shows America/New_York time and the bottom scale shows UTC from 09:35 to 10:12. A vertical dashed rule marks the contractual deadline at 06:00 local time, 10:00 UTC. The upper shaded track, labeled Internal job clock, starts at a hollow diamond at 05:40 local, 09:40 UTC, labeled warning decision at queue entry, and ends with a filled circle at 05:58 local, 09:58 UTC, labeled job turns green. The lower white track, labeled Customer delivery clock, extends as a dashed line past the deadline to a filled triangle at 06:07 local, 10:07 UTC, labeled file arrives. A bracket across the gap from 06:00 to 06:07 notes 7 minutes past contract while internal status remains green. Three small boxes at the bottom list Obligation 1 predict miss, Obligation 2 warn once open, and Obligation 3 queue read-only."}

### Three Sentences, Three Obligations {#sec-1-2-2}

Confronted with a late file beside a green monitor, the operator issues three plain directives. One asks for a forecast, "Tell me which exports will miss their deadline." <!-- spine --> Another constrains alerting in three words, "Warn me once," and the third guards shared state by ordering, "Leave the queue alone." <!-- spine -->

Prediction, deduplication, and access limits fail independently, so each needs its own check. Pause on *once*. Does it span a calendar night, a customer account, or a revised delivery target after schedules shift? Guessing inside code turns an unmade product choice into a recurring defect, so we hold *once* open for the product owner to settle in the next chapter's contract. <!-- spine --> <!-- index: obligations; ambiguity; W-17 -->

### Why a Script Written in an Afternoon Is Not the Test {#sec-1-2-3}

An agent can draft a polling script in minutes, yet turning an internal indicator green inherits the same blind spot that celebrated 05:58 while delivery missed 06:00. <!-- spine --> Throwaway audits need no heavy harness, provided they stay off production. Once recurring code binds a customer cutoff every morning, speed of drafting stops being the test. <!-- index: false green; contract boundary -->

### The Order That Runs Through This Book {#sec-1-2-4}

Before adopting formal terminology, walk through one complete trustworthy delegation on this problem to feel the full control loop from start to finish. First comes the operator's request for early late-export warnings without altering the queue. Second comes ambiguity. Because *once* and the external arrival clock are undefined in prose, you hold dispatch until the product owner pins customer-zone cutoffs and opens a blocking question on duplicate scope. Third comes a bounded grant. The harness issues a read-only token for the export queue, branch-scoped write access to the warning module, and zero access to the protected evaluation harness.

Fourth comes a plausible failure. The worker emits clean code whose own unit tests pass green, yet it checks internal completion (05:58) rather than projecting external arrival (06:07) and attempts a status write back to the queue. <!-- spine --> Fifth comes the objective check. Outside the worker's write path, an independent replay oracle runs a historical late-delivery trace, fails the green draft immediately for missing the 06:07 breach, and blocks the forbidden queue write at the permission boundary. <!-- spine --> Sixth comes repair or a truthful stop. Fed the failing receipt, the worker switches to queue-entry forecasting against customer-zone cutoffs and passes the sealed replay, while halting cleanly on any unsigned clause instead of guessing. Seventh comes unit cost. The entire cycle spends roughly 18 minutes of human attention across ambiguity sign-off, grant approval, and receipt review, replacing hours of post-release incident triage. <!-- illustrative -->

Later chapters revisit order W-17 inside labeled Lab boxes, layering a signed contract, workplan, trace, merge witness, and permission grant onto these same clocks while keeping legacy CSV bytes unchanged, before the closing chapter returns to the same dashboard one year later. <!-- spine --> <!-- index: W-17; validated outcome -->

> **The Lab (constructed).** Station 1 turns the operator's request on order W-17 into a structured intake separating three testable obligations while keeping legacy CSV bytes unchanged. <!-- spine -->
>
> - **Obligation 1 (Prediction).** Flag exports likely to miss a customer's contractual cutoff before the window closes, reconciling UTC event timestamps against customer-zone deadlines. <!-- spine -->
> - **Obligation 2 (Notification).** Bound duplicate alerts under the "once" rule, leaving the exact scope of *once* open until the product owner signs it into the next chapter's contract. <!-- spine -->
> - **Obligation 3 (Authority limit).** Hold the export queue strictly read-only so nothing built under W-17 modifies queue state. <!-- spine -->
>
> **Artifact:** the annotated request for W-17 naming three testable obligations (prediction, notification, authority limit) and one open blocking term (*once*). <!-- spine --> <!-- index: The Lab -->
