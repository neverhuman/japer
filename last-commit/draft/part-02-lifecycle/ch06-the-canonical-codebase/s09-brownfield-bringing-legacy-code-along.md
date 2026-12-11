## Brownfield: Bringing Legacy Code Along {#sec-6-9}

Legacy code holds decisions nobody wrote down, and a worker must learn what they are before editing a line.[^ch06-brownfield]

### Legacy Code Is Undocumented Intent {#sec-6-9-1}

Here legacy code means undocumented intent, behavior a business relies on whose rationale sits outside checkable files. Michael Feathers gives a separate working lens in his 2005 book, defining legacy code as code without tests [@feathers2005, xvi]. <!-- L-42 --> Keep both frames distinct rather than treating Feathers's phrasing as universal. When you inherit obscure code, asking a previous maintainer uncovers what broke years ago, whereas an executing worker acts solely on code, maps, and tests on disk. <!-- index: legacy code; Feathers, Michael C. -->

### The First Hour: Observe, Advise, Map, Baseline {#sec-6-9-2}

Turning every rule to blocking on day one halts delivery, so spend your first hour read-only. Emit findings as advice, draft owner and test maps from layout, and snapshot current finding counts as a baseline before enabling any ratchet. Historical debt stays parked inside that snapshot, allowing today's pull requests to merge on schedule while tomorrow's worker confronts only regressions introduced by its own diff.

### Characterization First {#sec-6-9-3}

Borrowing the name from Feathers, whose thirteenth chapter includes "Characterization Tests" [@feathers2005, 186], a *characterization test*{.def} records what existing code outputs now, right or wrong, so unintended shifts fail immediately. <!-- L-42 --> Requiring characterization before an agent edits legacy logic extends that practice. Suppose a helper pads exported filenames in a strange format nobody remembers designing. Lock that exact string in a test first. When a worker "tidies" the quirk away, a failing test turns silent cleanup into an explicit question asking the owner whether that quirk is a defect or a downstream promise. <!-- index: characterization test -->

### Zones: Agent-Ready, Agent-Assisted, Human-Only {#sec-6-9-4}

Rarely does a ten-year-old codebase fit one blanket rule across every folder. Divide the repository into three mapped zones marking how far a worker may act unaided. An *agent-ready*{.def} zone is owned, routed to checks, and covered by characterization tests where old behavior matters. An *agent-assisted*{.def} zone lets workers propose patches while a person reviews every diff. A *human-only*{.def} zone blocks worker edits under a dated exception. Veterans sense danger zones by memory, whereas zones encode that autonomy straight onto the map. <!-- index: agent-ready; agent-assisted; human-only -->

### Ratchets and the Cost of Maintaining Maps {#sec-6-9-5}

Ratchets lock direction above the baseline, letting tracked counts drop freely on any commit while blocking upward drift. Be candid about upkeep, because owner maps, test maps, and manifests shift as modules split and teams reorganize. A stale map silently misroutes trusting workers to wrong checks, which is why B-05 counts net gain strictly after maintenance cost, with a separate estimate reserved for legacy code. <!-- B-05 -->

> **The Lab (constructed).** Before any worker edits the W-17 repository, its owner records who owns each path and which check covers it.
>
> The owner map assigns every path one owner role except the legacy queue client, which stays ownerless. The test map routes each directory to its smallest check, routing the export path to a byte-for-byte comparison with the legacy CSV because those bytes do not change. <!-- lab --> The generated zone lists its output path, source file, and regeneration command.
>
> The inventory then forces three decisions. Standardize: an owned helper script in a second language adds a toolchain and CI lane, so a worker captures its outputs on recorded inputs and ports it to the primary language until outputs match. Retain: job finish and customer file arrival keep two names, because the contract's deadline governs arrival. Fence: before any worker touches the legacy queue client, a person records its returns on recorded queue entries, right or wrong, as characterization tests. The client stays unchanged and human-only, and the queue remains read-only under one dated exception. The repository owner's role answers for the exception while the client stays unowned, stating scope, reason, passing characterization tests as the check, and an expiry 90 days out. <!-- illustrative -->
>
> **Artifact:** the canonical repository map, the entropy inventory, and one dated exception. <!-- index: The Lab (constructed) -->

[^ch06-brownfield]: Chapter 5 defines brownfield repositories; this section covers operating a canon inside one.
