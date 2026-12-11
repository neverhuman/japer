## Brownfield: Bringing Legacy Code Along {#sec-6-9}

Legacy code holds decisions nobody wrote down, and a worker must learn what they are before editing a line.[^ch06-brownfield]

### Legacy Code Is Undocumented Intent {#sec-6-9-1}

Here legacy code means undocumented intent, meaning behavior a business relies on whose rationale lives outside checkable files. Michael Feathers gives a separate working lens in his 2005 book, defining legacy code as code without tests [@feathers2005, xvi]. <!-- L-42 --> Keep the two frames distinct rather than treating Feathers's phrasing as a universal standard. When you inherit obscure code, a pause and a question to its previous maintainer can uncover what broke years ago. An executing worker lacks any hallway to walk down, acting solely on what code, maps, and tests record on disk. <!-- index: legacy code; Feathers, Michael C. -->

### The First Hour: Observe, Advise, Map, Baseline {#sec-6-9-2}

Turning every rule to blocking on day one halts delivery, so spend your first hour read-only. Emit findings strictly as advice, draft your initial owner map and test map from existing layout, and snapshot current finding counts as your baseline before switching on any ratchet. Historical findings remain parked inside that snapshot, allowing today's pull requests to merge right on schedule. Tomorrow's worker confronts only the new regressions introduced by its own diff instead of wading through years of inherited repository debt.

### Characterization First {#sec-6-9-3}

Borrowing the name from Feathers, whose thirteenth chapter includes a section titled "Characterization Tests" [@feathers2005, 186], a *characterization test*{.def} records what existing code outputs now, right or wrong, so any unintended shift triggers an immediate failure. <!-- L-42 --> Requiring characterization before an agent alters legacy logic is this book's extension of that practice. Suppose a helper pads exported filenames in a strange format nobody remembers designing. Lock that exact string in a test before scheduling refactors. When a worker treats the quirk as messy code and "tidies" it away, the failing test turns a silent cleanup into a question for the owning human: defect or downstream promise? <!-- index: characterization test -->

### Zones: Agent-Ready, Agent-Assisted, Human-Only {#sec-6-9-4}

Rarely does a ten-year-old codebase warrant a single blanket permission rule across every folder. Divide the repository into three mapped zones marking how far a worker may act unaided. An *agent-ready*{.def} zone is owned, routed to checks, and covered by characterization tests where older behavior matters. An *agent-assisted*{.def} zone lets workers propose patches while a person reviews every diff before merge. A *human-only*{.def} zone blocks worker edits outright under a dated exception stating why it stays fenced. Veterans sense danger zones by memory, whereas zones encode that autonomy straight onto the map, path by path. <!-- index: agent-ready; agent-assisted; human-only -->

### Ratchets and the Cost of Maintaining Maps {#sec-6-9-5}

Ratchets lock direction above the baseline, letting tracked counts drop freely on any commit while blocking upward drift. Be candid about the upkeep attached, because owner maps, test maps, and manifests shift as modules split and teams reorganize. A stale map silently steers every trusting worker to the wrong reviewer or validation lane, which is why B-05 counts a canon's gain strictly after maintenance cost, with a separate estimate reserved for legacy code. <!-- B-05 -->

> **The Lab (constructed).** Before any worker edits the W-17 repository, its owner writes down who owns each path and which check covers it.
>
> The owner map assigns every path one owner role except the legacy queue client, which stays listed as ownerless. The test map routes each directory to its smallest check, sending the export path to a byte-for-byte comparison with the legacy CSV because those bytes do not change. <!-- lab --> The generated zone lists its output path, source file, and regeneration command.
>
> The inventory then forces three decisions. Standardize: an owned helper script in a second language adds a toolchain and a CI lane. A worker captures its outputs on recorded inputs and ports it to the service's primary language. Once outputs match, both leave the inventory. Retain: the job's finish and the file's arrival at the customer keep two names, since the contract's deadline governs arrival. Fence: before any worker touches the legacy queue client, a person records what it returns for recorded queue entries, right or wrong, as characterization tests. The client stays unchanged and human-only, and the queue remains read-only. One dated exception covers it. The repository owner's role answers for the exception while the client stays unowned, stating scope, reason, passing characterization tests as the check, and an expiry 90 days out. <!-- illustrative -->
>
> **Artifact:** the canonical repository map, the entropy inventory, and one dated exception. <!-- index: The Lab (constructed) -->

[^ch06-brownfield]: Chapter 5 defines brownfield repositories; this section covers operating a canon inside one.
