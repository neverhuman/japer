## Supply Chain {#sec-19-4}

Agents pick packages, invoke compilers, and submit diffs at machine speed, demanding automated supply-chain gates.

### Agents Choose Dependencies {#sec-19-4-1}

Permitting live package installs lets your worker choose suppliers unattended, because clearing a failing import rewards fetching the first plausible library name [VERIFY]. <!-- GAP-07 --> A frozen lockfile gate stalls an unvetted CSV-date helper until you approve intake. <!-- illustrative --> Locked manifests delay routine updates behind human review queues, trading immediate convenience for explicit package admission.

### Build Provenance and Verified Installs {#sec-19-4-2}

In his 1983 lecture (published August 1984), Ken Thompson showed why source review alone misses subverted compilers [@thompson1984]. <!-- L-Ch19-4 --> Supply-chain frameworks such as `in-toto` address that gap by chaining signed attestations across build and packaging steps [@torresarias2019]. <!-- L-Ch19-5 --> Jeryu's published-release installer verifies checksums and `cosign` signatures against one exact release-tag signer, requiring site values without defaults [@jeryu-readme] [A-18]. <!-- R-JY-16 --> On a separate path, its host release runbook calls host releases unsigned, leaving full `in-toto` unclaimed [@jeryu-release-scripts]. <!-- R-JY-15 L-Ch19-5 --> Delivery benchmarks cannot stand in for that verification, because DORA measures five throughput and instability metrics, including incident-driven production rework, separate from security [@dora2026]. <!-- X-21 L-12 --> OpenSSF SLSA v1.2 (November 2025) sets Build Track L0 to L3 and adds Source Track L1 (versioned), L2 (immutable history, platform attestations), L3 (continuous technical controls), and L4 (two-party review) [@slsa-v1-2]. <!-- X-21 --> Jeryu logs zero SLSA levels here, and explicit signing adds key-rotation work. <!-- X-21 -->

### Securing the Code Agents Write {#sec-19-4-3}

Pull requests create a refusal point instead of semantic assurance, because diff checks enforce declared rules while missing logic bugs. Jeryu limits workcell egress to pull requests [@jeryu-workcell], letting static taint checks catch shell interpolation at the cost of merge-queue delay. <!-- R-JY-08 illustrative --> <!-- index: supply chain; SLSA; in-toto; provenance; GAP-07 -->
