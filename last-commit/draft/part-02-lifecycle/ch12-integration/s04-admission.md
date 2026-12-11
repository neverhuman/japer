## Admission {#sec-12-4}

Every expensive failure prevented at the front door keeps scarce exact-head runners free for work capable of merging.

### Deciding What May Enter {#sec-12-4-1}

*Admission control*{.def} enforces the forge rules that check origin, contract link, rate, diff size, and ownership before granting an incoming change gate capacity. Cheap generation sits straight upstream of serialized checks. Admitting one malformed submission burns a full runner cycle on a defect detectable in milliseconds. Required preconditions belong at entry, checking a valid authenticated identity, an active contract or work-order link, sound target-branch metadata, and a merge witness when policy mandates upstream verification. Every denial emits a structured, logged refusal code so automated callers pause or repair cleanly instead of hammering the endpoint blindly. Admission also applies backpressure by verifying available queue headroom before letting bulk submissions consume shared slots. <!-- index: admission control; backpressure -->

### Rate, Size and Ownership {#sec-12-4-2}

Three concrete levers translate admission policy into steady flow. Per-identity rate caps bound submissions and pushes per hour for each agent, isolating urgent hotfix lanes from background cleanup fleets. Picture a retry harness stuck behind a timeout, force-pushing an invoice renderer diff 30 times in 10 minutes. <!-- illustrative --> A token-bucket cap stops it on attempt four with a structured retry delay instead of burning 30 integration runs. <!-- illustrative --> Diff-size ceilings send sprawling multi-subsystem diffs back to Planning before they inflate bisection work, using narrow logged exemptions for declared generated zones like pinned lockfiles. Declared path ownership refuses edits touching unowned files until an accountable owner exists. Test whether you can throttle one noisy automation credential without slowing human pushes. <!-- index: rate limit -->
