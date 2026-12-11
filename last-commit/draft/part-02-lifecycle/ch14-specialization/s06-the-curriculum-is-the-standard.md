## The Curriculum Is the Standard {#sec-14-6}

Dataset curation drives specialist quality harder than squeezing extra billion-parameter counts into a rack. Pretraining treats public source code as flat prose to predict next tokens. Agent specialization demands executable provenance linking every diff to a contract, a tool-schema version, a verification receipt, and cleared rights. <!-- index: curriculum pipeline; accepted trajectories; deduplication; leakage; data rights -->

### Canonical Repositories {#sec-14-6-1}

Start with tagged snapshots of repositories that conform to your current canon. Pair implementation files with contracts, schema definitions, build scripts, and representative tests so the model reads complete module boundaries. Drop archived branches, vendorized third-party trees, generated artifacts, and half-migrated services because uncurated sprawl blurs the exact convention you want weights to favor. Stamp every retained snapshot with its canon version tag so later migrations can retire stale inputs cleanly.

### Accepted Trajectories {#sec-14-6-2}

Static snapshots reveal finished shape yet hide how to recover from a failing build. Executable coding trajectories fill that gap by recording reads, searches, edits, command diagnostics, repair turns, and truthful stops. Peer-reviewed Python benchmarks illustrate synthetic and executable collection at small-repo scope, as SWE-smith synthesizes test-breaking tasks from real repositories [@yang2025-swesmith] and SWE-Gym gathers executable interactive trajectories inside containerized Python tasks [@pan2024-swegym]. <!-- X-20 --> Both cover open Python suites and establish zero results for private canonical estates [@yang2025-swesmith; @pan2024-swegym]. <!-- X-20 -->

Include valid abstentions in your own mix, because an episode that halts cleanly over an ambiguous tax-jurisdiction field teaches restraint better than a forced patch. Slice long runs at tool-state boundaries while keeping the failing traceback attached so every recovery stays grounded.

### Rights, Deduplication, Leakage {#sec-14-6-3}

Filtering to single-shot green diffs looks tidy yet discards the error-recovery transitions triggered mid-run. Before training begins, every file and trace must clear four checks shown in Figure 14-3. Strip repositories or customer traces lacking explicit internal training rights, and route uncertain grants to counsel before ingestion [COUNSEL]. <!-- B-07 GAP-12 --> Remove near-duplicates so copied templates can't hijack sampling weights. Seal held-out repository families and later timestamps using read-only hash matching, extending the contamination guards from Chapter 13. Log every dropped artifact beside its exclusion reason.

![Figure 14-3. Pipeline from canonical repositories and accepted trajectories to rights-cleared, deduplicated training mixes.](../figures/ch14/fig-14-3-curriculum-pipeline.svg){#fig-14-3 alt="A left-to-right pipeline diagram. Two input boxes on the left, canonical repositories with tagged canon versions and accepted trajectories joined to receipts, outcomes, and abstentions, merge into four sequential filter boxes: one, rights and license filter, two, near-duplicate removal, three, family and time-split seal, and four, state-boundary slice and action-loss mask. Dashed downward arrows drop rejected items from filters one, two, and three into a shaded bottom bar labeled excluded items logged for unknown rights, duplicates, or held-out families. Above filter three, separated by a thick dashed wall labeled no eval overlap, a box labeled held-out eval pool sends a dashed read-only hash check arrow into filter three. Filter four outputs to a heavily outlined box with an M badge labeled versioned training mix and manifest."}
