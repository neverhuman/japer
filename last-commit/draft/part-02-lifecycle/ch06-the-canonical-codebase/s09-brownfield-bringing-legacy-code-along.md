## Brownfield: Bringing Legacy Code Along {#sec-6-9}

Legacy code holds business decisions nobody wrote down, and a worker must learn them before editing a line.[^ch06-brownfield]

For the first 30 days, choose one service and record a failing customer case before touching its layout. <!-- illustrative --> By day 60, run the auditor beside the existing build and follow one finding from report to repaired behavior. <!-- illustrative --> Promote that rule to a merge gate by day 90 only if a seeded regression trips it and an ordinary change can clear it. <!-- illustrative --> If it sends engineers chasing harmless files, keep it advisory and repair the rule. These are review dates a team can try.

### Legacy Code Is Undocumented Intent {#sec-6-9-1}

Here legacy code means undocumented intent, behavior your business relies on whose rationale lives outside checkable files. Michael Feathers offered a companion definition in 2005, calling legacy code "code without tests" [@feathers2005, xvi]. <!-- L-42 --> A human maintainer can sometimes ask a veteran colleague what a quirk means, while an executing agent reads only the code, maps, and tests on disk. <!-- index: legacy code; Feathers, Michael C. -->

### The First Hour: Observe, Advise, Map, Baseline {#sec-6-9-2}

Turning every rule to blocking on day one stops delivery, so spend your first hour read-only. Emit findings as advice, generate initial owner and test maps from the tree, and snapshot existing findings as a baseline before switching on ratchets. Historical debt stays parked inside that snapshot so active pull requests merge on schedule while every new diff faces only regressions it introduces itself.

### Characterization First {#sec-6-9-3}

Borrowing from Feathers [@feathers2005, 186], a *characterization test*{.def} records what existing code returns right now, right or wrong, so silent behavioral shifts fail immediately. <!-- L-42 --> Require characterization before any worker touches legacy code. When a helper pads filenames in a peculiar format nobody remembers writing, lock that exact string into a test first. If a worker "tidies" the quirk away, the red test turns silent refactoring into an explicit owner decision. <!-- index: characterization test -->

### Zones: Agent-Ready, Agent-Assisted, Human-Only {#sec-6-9-4}

Rarely does a decade-old tree fit one rule across every folder. Mark three autonomy zones directly in your map. An *agent-ready*{.def} zone is owned, routed to checks, and protected by characterization tests where old behavior matters. An *agent-assisted*{.def} zone lets workers draft changes while a person reviews every diff. A *human-only*{.def} zone blocks worker edits under a dated exception. Writing those boundaries into the map replaces tribal caution with a gate every run obeys. <!-- index: agent-ready; agent-assisted; human-only -->

### Ratchets and the Cost of Maintaining Maps {#sec-6-9-5}

Ratchets lock direction above your baseline, allowing tracked counts to drop on any commit while blocking upward drift. Budget for upkeep honestly, because owner maps and test maps shift whenever teams reorganize or split services. A stale map misroutes trusting workers to wrong checks, which is why our evaluation counts net gain strictly after subtracting map maintenance. <!-- B-05 -->

> **The Lab (constructed).** [LAB] Before any worker touches the W-17 tree, the repository owner maps accountability and proof lanes.
>
> Every path receives one owner role except the legacy queue client, which stays ownerless. The test map routes each directory to its smallest check, wiring the export path to a byte-for-byte comparison with the legacy CSV because those bytes do not change. <!-- lab --> The generated zone binds its output path to its source and regeneration command.
>
> The inventory forces three calls. Standardize: a worker records outputs for a second-language helper script and ports it to the core language until outputs match. Retain: job finish and customer arrival keep separate names because the deadline governs arrival. Fence: a person locks the legacy queue client's live returns into characterization tests, holding it human-only and keeping the queue read-only under a 90-day dated exception. <!-- illustrative --> Local execution in `companion/w17-lab/` verifies the service modules and CSV byte parity. <!-- lab -->
>
> **Artifact:** the canonical repository map, the entropy inventory, and one dated exception. <!-- index: The Lab (constructed) -->

[^ch06-brownfield]: Chapter 5 defines brownfield repositories, and this section covers enforcing a canon inside one.
