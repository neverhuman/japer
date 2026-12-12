## Supply Chain {#sec-19-4}

Agents pick dependencies, run builds, and open pull requests at machine speed, demanding automated supply-chain gates.

### Agents Choose Dependencies {#sec-19-4-1}

Allowing live package installs lets workers pick suppliers unattended because fixing a failing import rewards pulling the first plausible package name. <!-- GAP-07 --> A frozen lockfile gate stops an unvetted helper until you approve intake, trading immediate convenience for explicit package admission. <!-- illustrative -->

### Build Provenance and Verified Installs {#sec-19-4-2}

Ken Thompson showed why source inspection alone misses subverted build toolchains [@thompson1984]. Frameworks like `in-toto` chain signed attestations across build and packaging steps [@torresarias2019]. Jeryu's release installer checks checksums and `cosign` signatures against one pinned signer with zero defaults, while its host release runbook leaves host releases unsigned [@jeryu-readme] [@jeryu-release-scripts]. <!-- R-JY-16 R-JY-15 --> Delivery speed metrics like DORA's five throughput and instability indicators sit separate from security verification [@dora2026]. <!-- X-21 L-12 --> OpenSSF SLSA v1.2 separates source and build requirements [@slsa-v1-2]. A signed checksum alone cannot establish a conformance level. <!-- X-21 -->

### Securing the Code Agents Write {#sec-19-4-3}

Pull requests create a refusal boundary rather than semantic certainty: static taint checks on pull-request-only workcells catch shell interpolation while adding merge-queue review time [@jeryu-workcell]. <!-- R-JY-08 illustrative --> <!-- index: supply chain; SLSA; in-toto; provenance; GAP-07 -->
