## Brownfield: Bringing Legacy Code Along {#sec-6-9}

Legacy code holds business decisions nobody wrote down, and a worker must respect them before editing a line.[^ch06-brownfield] Here legacy code means undocumented intent, live behavior customers rely on whose rationale sits outside checkable files. Michael Feathers offered a companion definition in 2005, calling legacy code "code without tests" [@feathers2005, xvi]. <!-- L-42 --> A human maintainer can ask a veteran colleague why a parser pads filenames strangely. An executing worker reads only the code, maps, and tests on disk. <!-- index: legacy code; Feathers, Michael C. -->

Turning every rule to blocking on day one halts delivery. Bring brownfield repositories under control through a **30/60/90-day strangler playbook** that bounds risk without freezing releases: <!-- illustrative -->

- **Days 1 to 30 (Observe, Map, and Baseline).** Spend your first hour read-only. <!-- illustrative --> Run `jankurai adopt . --mode observe` and `jankurai audit . --mode advisory` to inventory debt without blocking merges [@jankurai-github]. Commit initial `agent/owner-map.json` and `agent/test-map.json` files, snapshot existing findings into `agent/baselines/main.repo-score.json`, and assign three autonomy zones in the map: *agent-ready*{.def} (owned, routed, safe for autonomous diffs), *agent-assisted*{.def} (workers draft, people review every diff), and *human-only*{.def} (worker writes blocked under a dated exception). <!-- illustrative --> <!-- index: agent-ready; agent-assisted; human-only -->
- **Days 31 to 60 (Characterize and Fence Hot Paths).** Lock down live behavior before any worker touches legacy modules. <!-- illustrative --> Borrowing from Feathers [@feathers2005, 186], a *characterization test*{.def} records what existing code returns right now, quirks included, so silent shifts fail immediately. <!-- L-42 --> Capture idiosyncratic formatting or quoting byte for byte first so a tidy refactor never breaks customer scripts. Wire CI (`jankurai diff-audit --base-ref origin/main`) to block only new hard findings in changed files while historical debt stays parked in the baseline [@jankurai-github]. <!-- index: characterization test -->
- **Days 61 to 90 (Ratchet and Expand).** Enable ratchet mode against the accepted baseline so defect counts drop freely on cleanup commits and fail on upward drift. <!-- illustrative --> Convert repeated review comments into new auditor rules, retire duplicate helpers one bounded slice at a time behind passing characterization tests, and promote mapped packages from `agent-assisted` to `agent-ready`.

Budget honestly for map maintenance as teams reorganize or split services. A stale map misroutes trusting workers to wrong checks. Any fair evaluation counts net leverage strictly after subtracting map upkeep hours. <!-- B-05 -->

> **The Lab (constructed).** Before any worker touches the W-17 tree, the repository owner maps accountability and verification lanes.
>
> Every path receives one owner role except the legacy queue client, which stays ownerless. The test map routes each directory to its smallest check, wiring the export path to a byte-for-byte comparison with the legacy CSV because those bytes do not change. <!-- lab --> The generated zone binds its output path to its source and regeneration command.
>
> The inventory forces three calls. Standardize: a worker records outputs for a second-language helper script and ports it to the core language until outputs match. Retain: job finish and customer arrival keep separate names because the deadline governs arrival. Fence: a person locks the legacy queue client's live returns into characterization tests, holding it human-only and keeping the queue read-only under a 90-day dated exception. <!-- illustrative --> Local execution in `companion/w17-lab/` verifies the service modules and CSV byte parity. <!-- lab -->
>
> **Artifact:** the canonical repository map, the entropy inventory, and one dated exception. <!-- index: The Lab (constructed) -->

[^ch06-brownfield]: Chapter 5 defines brownfield repositories, and this section covers enforcing a canon inside one.
