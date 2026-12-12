## The Curriculum Is the Standard {#sec-14-6}

Dataset curation drives specialist quality far more than adding raw parameters. Agent specialization demands executable provenance linking every edit to a contract, tool-schema version, independent receipt, and cleared training rights. <!-- index: curriculum pipeline; accepted trajectories; deduplication; leakage; data rights -->

### Canonical Repositories {#sec-14-6-1}

Pull tagged snapshots conforming to your current canon, pairing source with contracts, schemas, build files, and tests. Drop archived branches, vendor trees, generated zones, and half-migrated services, stamping every retained snapshot with its canon version tag.

### Accepted Trajectories {#sec-14-6-2}

Static snapshots show finished syntax while hiding recovery from broken builds. Executable trajectories capture searches, edits, compiler diagnostics, repair loops, and valid abstentions when contracts are ambiguous. Open Python suites such as SWE-smith [@yang2025-swesmith] and SWE-Gym [@pan2024-swegym] illustrate executable trajectory curation without establishing private-canon gains. <!-- X-20 -->

### Rights, Deduplication, Leakage {#sec-14-6-3}

Before training starts, every file and trace must clear four filters in Figure 14-3. Drop items lacking verified training rights (routing ambiguous licenses to counsel), remove near-duplicates, and seal held-out repository families and later timestamps by read-only hash match (Chapter 13). <!-- B-07 GAP-12 --> Slice runs at tool-state boundaries and log every exclusion.

![Figure 14-3. Pipeline from canonical repositories and accepted trajectories to rights-cleared, deduplicated training mixes.](../figures/ch14/fig-14-3-curriculum-pipeline.svg){#fig-14-3 alt="Pipeline filtering canonical repos and receipt-joined trajectories through rights screening, deduplication, family and time-split seal, and state-boundary slicing into a versioned training mix."}
