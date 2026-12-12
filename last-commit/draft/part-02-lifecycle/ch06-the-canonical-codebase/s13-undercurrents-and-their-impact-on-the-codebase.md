## Undercurrents and Their Impact on the Codebase {#sec-6-13}

Every cross-cutting undercurrent acts directly on the repository's maps, exceptions, and static auditors because workers read those control files before modifying source code. Table 6-4 summarizes all six controls before unpacking the three undercurrents that bite hardest at the substrate: Accountability, Security, and Entropy. <!-- index: undercurrents -->

Table: Table 6-4. How the six undercurrents act on the canonical codebase.

| Undercurrent | Stage pressure | Enforced control |
|--------------|----------------------------------------------|----------------------------------------------------------------|
| Accountability | Ownerless paths stall unattended work | One human-backed owner per path and per exception |
| Security | Workers can rewrite maps or generated files | Keep maps, exceptions, and secrets outside worker write paths |
| Provenance | Auditor upgrades shift scores with zero diffs | Pin rule IDs, canon version, and auditor version per check |
| Observability | Failed runs stall without actionable errors | Emit 12-field JSON finding with location, fix, and rerun command |
| Economics | Extra languages and stale maps tax every run | Price verification lanes and subtract map upkeep from net gain |
| Entropy | Parallel workers amplify accidental variety | Track an entropy inventory and ratchet counts downward |

**Accountability** turns vague ownership into a hard gate. The owner map resolves ordinary source directories, while dated exceptions expose the harder operational seam. Every exception must name one accountable human owner even when the fenced legacy module itself stays unowned, as with W-17's legacy queue client, and that individual answers strictly for maintaining the characterization fence until expiry. Two co-owners on one directory collapse into zero ownership the night an automated change triggers a pager alert. <!-- index: Accountability -->

**Security** treats governance files as a first-class trust boundary. Workers may inspect generated zones without hand-editing them, and secrets remain unreadable across every session (`HLT-010-SECRET-SPRAWL`) [@jankurai-github]. Control maps require the same lock: give an agent write permission to `agent/owner-map.json` and it can reassign approval to a permissive lane, or let it modify `agent/test-map.json` and it can reroute its diff around slow integration checks. Keep owner maps, test maps, CI definitions, and dated exceptions strictly outside every worker's write grant. <!-- index: Security -->

**Entropy** is the quantity this chapter measures and ratchets downward. Asking how much structural variety a worker had to settle before writing its first line turns taste debates into engineering metrics. <!-- spine --> Tracking an entropy inventory across languages, patterns, layouts, and duplicate helpers while pinning CI ratchets guarantees that structural debt falls freely on routine commits and rises only through a dated, human-signed exception. <!-- index: Entropy -->

> **Try It.** Pick one directory you know well and draft two short JSON files modeled on Section 6.5: `agent/owner-map.json` and `agent/test-map.json`. Count the paths with zero owners, the paths with no mapped verification command, and the languages you would have to explain to a stateless worker. Add one dated exception for the messiest path, recording its human owner, scope, reason, characterization check, and expiry date. <!-- index: Try It -->
