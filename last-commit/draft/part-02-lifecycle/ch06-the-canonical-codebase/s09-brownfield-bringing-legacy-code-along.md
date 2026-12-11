## Brownfield: Bringing Legacy Code Along {#sec-6-9}

Legacy code holds decisions nobody wrote down, and a worker must learn what they are before editing a line.[^ch06-brownfield]

### Legacy Code Is Undocumented Intent {#sec-6-9-1}

Here legacy code means undocumented intent, behavior a business relies on whose rationale sits outside checkable files. Michael Feathers gives a separate working lens in his 2005 book, defining legacy code as code without tests [@feathers2005, xvi]. <!-- L-42 --> Keep both frames distinct rather than treating Feathers's phrasing as universal. Asking a previous maintainer can recover unwritten history for a teammate, yet an executing agent sees solely the code, maps, and tests committed to disk. <!-- index: legacy code; Feathers, Michael C. -->

### The First Hour: Observe, Advise, Map, Baseline {#sec-6-9-2}

Turning every rule to blocking on day one halts delivery, so spend your first hour read-only. Emit findings as advice, draft owner and test maps from layout, and snapshot current finding counts as a baseline before enabling any ratchet. Historical debt stays parked inside that snapshot, allowing today's pull requests to merge on schedule while tomorrow's worker confronts only regressions introduced by its own diff.

### Characterization First {#sec-6-9-3}

Borrowing the name from Feathers, whose thirteenth chapter includes "Characterization Tests" [@feathers2005, 186], a *characterization test*{.def} records what existing code outputs now, right or wrong, so unintended shifts fail immediately. <!-- L-42 --> Requiring characterization before an agent edits legacy logic extends that practice. Suppose a helper pads exported filenames in a strange format nobody remembers designing. Lock that exact string in a test first. When a worker "tidies" the quirk away, a failing test turns silent cleanup into an explicit question asking the owner whether that quirk is a defect or a downstream promise. <!-- index: characterization test -->

### Zones: Agent-Ready, Agent-Assisted, Human-Only {#sec-6-9-4}

Rarely does a ten-year-old codebase fit one blanket rule across every folder. Divide the repository into three mapped zones marking how far a worker may act unaided. An *agent-ready*{.def} zone is owned, routed to checks, and covered by characterization tests where old behavior matters. An *agent-assisted*{.def} zone lets workers propose patches while a person reviews every diff. A *human-only*{.def} zone blocks worker edits under a dated exception. Encoding those autonomy boundaries directly on the map replaces tribal caution with an explicit gate every run reads. <!-- index: agent-ready; agent-assisted; human-only -->

### Ratchets and the Cost of Maintaining Maps {#sec-6-9-5}

Ratchets lock direction above the baseline, letting tracked counts drop freely on any commit while blocking upward drift. Be candid about upkeep, because owner maps, test maps, and manifests shift as modules split and teams reorganize. A stale map silently misroutes trusting workers to wrong checks, which is why B-05 counts net gain strictly after maintenance cost, with a separate estimate reserved for legacy code. <!-- B-05 -->

> **The Lab (constructed).** Before any worker edits the W-17 repository, its owner records who owns each path and which check covers it.
>
> The owner map assigns every path one owner role except the legacy queue client, which stays ownerless. The test map routes each directory to its smallest check, routing the export path to a byte-for-byte comparison with the legacy CSV because those bytes do not change. <!-- lab --> The generated zone lists its output path, source file, and regeneration command.
>
> The inventory then forces three decisions. Standardize: an owned helper script in a second language adds a toolchain and CI lane, so a worker records its outputs on fixed inputs and ports it to the primary language until outputs match. Retain: job finish and customer file arrival keep two names, because the deadline governs arrival. Fence: before any worker touches the legacy queue client, a person records its returns on recorded queue entries, right or wrong, as characterization tests. The client stays human-only, and the queue stays read-only under a 90-day dated exception held by the repository owner. <!-- illustrative --> Running `make test` inside `companion/w17-lab/` exercises the constructed service modules and CSV byte-parity checks locally. <!-- lab -->
>
> **Artifact:** the canonical repository map, the entropy inventory, and one dated exception. <!-- index: The Lab (constructed) -->

[^ch06-brownfield]: Chapter 5 defines brownfield repositories, and this section covers operating a canon inside one.
