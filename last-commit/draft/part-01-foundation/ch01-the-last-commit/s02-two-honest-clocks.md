## Two Honest Clocks {#sec-1-2}

One constructed incident exposes the gap between finishing code and meeting a commitment before we adopt formal definitions. <!-- index: W-17; clocks -->

### A Green Job and a Late File {#sec-1-2-1}

Order W-17 is a constructed, illustrative running case built to anchor the lifecycle without standing in for live fleet evidence [DECISION: D-21]. <!-- spine --> A company runs a nightly export service where each customer holds a contractual delivery deadline. <!-- spine --> On July 15, 2026, the export job turns green at 05:58, yet the file reaches the customer at 06:07. <!-- spine --> The contract said 06:00 America/New_York. <!-- spine --> Both clocks are honest. <!-- spine -->

Translated into UTC, the service's internal log records the warning decision at queue entry (09:40 UTC), job completion at 09:58 UTC, the contractual cutoff at 10:00 UTC, and customer arrival at 10:07 UTC. <!-- spine --> Neither instrument lies. Internal status tracks execution inside your compute boundary, while the contract tracks arrival outside it. A payment webhook splits the same way when it returns accepted on enqueue while bank settlement misses clearing. Trace Figure 1-2 across both axes, watching the dashed delivery bar cross 06:00 while the shaded job track stays green. <!-- spine --> <!-- index: W-17; deadline; UTC -->

![Figure 1-2. Illustrative internal job clock versus customer delivery clock for constructed Lab order W-17 on July 15, 2026. <!-- illustrative -->](../figures/ch01/fig-01-2-two-honest-clocks.svg){#fig-1-2 alt="Dual horizontal timeline for constructed Lab order W-17 on July 15, 2026, badged as constructed and illustrative. The top scale shows America/New_York time and the bottom scale shows UTC from 09:35 to 10:12. A vertical dashed rule marks the contractual deadline at 06:00 local time, 10:00 UTC. The upper shaded track, labeled Internal job clock, starts at a hollow diamond at 05:40 local, 09:40 UTC, labeled warning decision at queue entry, and ends with a filled circle at 05:58 local, 09:58 UTC, labeled job turns green. The lower white track, labeled Customer delivery clock, extends as a dashed line past the deadline to a filled triangle at 06:07 local, 10:07 UTC, labeled file arrives. A bracket across the gap from 06:00 to 06:07 notes 7 minutes past contract while internal status remains green. Three small boxes at the bottom list Obligation 1 predict miss, Obligation 2 warn once open, and Obligation 3 queue read-only."}

### Three Sentences, Three Obligations {#sec-1-2-2}

Confronted with a late file beside a green monitor, the operator speaks plainly. One line requests a forecast, asking, "Tell me which exports will miss their deadline." <!-- spine --> Another sentence governs alerts in three sharp words, "Warn me once." <!-- spine --> The closing line guards shared state by directing, "Leave the queue alone." <!-- spine -->

Each obligation needs its own check, since prediction, alert deduplication, and access limits fail independently. Pause on the word *once* inside that middle line. Does it cover a calendar night, a customer account, or a revised delivery target after schedules shift? We leave *once* open here on purpose. Guessing silently inside implementation code turns an unmade business choice into a recurring defect, so the next chapter's Lab locks that definition into a written contract with the product owner. <!-- spine --> <!-- index: obligations; ambiguity; W-17 -->

### Why a Script Written in an Afternoon Is Not the Test {#sec-1-2-3}

Writing a quick polling script that reads logs and emails alerts takes minutes once an agent drafts the code, yet turning an internal indicator green misses the operational test. A hurried script inherits the same narrow boundary that reported green at 05:58 while delivery lagged until 06:07. <!-- spine --> Cold-chain freight sees the same split when a truck thermometer reads normal while cargo spoils on a loading dock. For a throwaway audit with no repeat duty or shared queue, a quick script fits well, since formal controls would cost more than the risk they contain. Once recurring execution binds an external deadline every morning, fast coding stops answering the real operational demand. <!-- index: false green; contract boundary -->

### The Order That Runs Through This Book {#sec-1-2-4}

Later chapters revisit order W-17 inside labeled Lab boxes, layering new artifacts onto the same opening clocks. You'll watch a contract, workplan, trace, merge witness, and permission grant attach step by step while 06:07 arrival and the legacy CSV bytes hold fixed, before the closing chapter returns to the same dashboard for a new constructed delivery one year later. <!-- spine --> Because W-17 is constructed and illustrative, it gives engineers, operators, and leaders one shared mental model rather than empirical evidence for any tool or benchmark. Keeping one request steady from intake to release shows how upstream structure catches specification and authority defects long before customers see a missed cutoff. <!-- index: W-17; validated outcome -->

> **The Lab (constructed).** Station 1 turns the operator's request on order W-17 into a structured intake separating three testable obligations while keeping legacy CSV bytes unchanged. <!-- spine -->
>
> - **Obligation 1 (Prediction).** Flag exports likely to miss a customer's contractual cutoff before the window closes, reconciling UTC event timestamps against customer-zone deadlines. <!-- spine -->
> - **Obligation 2 (Notification).** Bound duplicate alerts under the "once" rule, leaving the exact scope of *once* open until the product owner signs it into the next chapter's contract. <!-- spine -->
> - **Obligation 3 (Authority limit).** Hold the export queue strictly read-only so nothing built under W-17 modifies queue state. <!-- spine -->
>
> **Artifact:** the annotated request for W-17 naming three testable obligations (prediction, notification, authority limit) and one open blocking term (*once*). <!-- spine --> <!-- index: The Lab -->
