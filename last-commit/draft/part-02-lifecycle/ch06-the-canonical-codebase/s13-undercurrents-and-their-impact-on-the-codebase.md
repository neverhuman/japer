## How Security, Provenance, and Economics Bind the Plant {#sec-6-13}

Every cross-cutting undercurrent acts directly on the repository's maps, exceptions, and static auditors because workers read those control files before modifying source code. Table 6-5 summarizes all six controls before unpacking the three undercurrents that bite hardest at the substrate: Accountability, Security, and Entropy. <!-- index: undercurrents -->

Table: Table 6-5. Six undercurrent controls enforced across the canonical codebase.

| Undercurrent | Stage pressure | Enforced control |
| ---- | ---- | ---- |
| Accountability | Ownerless paths stall unattended work | One human-backed owner per path and per exception |
| Security | Workers can rewrite maps or generated files | Keep maps, exceptions, and secrets outside worker write paths |
| Provenance | Auditor upgrades shift scores with zero diffs | Pin rule IDs, canon version, and auditor version per check |
| Observability | Failed runs stall without actionable errors | Emit 12-field JSON finding with location, fix, and rerun command |
| Economics | Extra languages and stale maps tax every run | Price verification lanes and subtract map upkeep from net gain |
| Entropy | Parallel workers amplify accidental variety | Track an entropy inventory and ratchet counts downward |

**Accountability** turns vague ownership into a hard gate. The owner map resolves source directories, while dated exceptions expose the harder seam. Every exception names one human owner even for an unowned legacy module like W-17's queue client, answering for the characterization fence until expiry. Two co-owners on one directory collapse into zero ownership during an automated pager alert. <!-- index: Accountability -->

**Security** treats governance files as a first-class trust boundary. Workers inspect generated zones without hand-editing them, and secrets remain unreadable (`HLT-010-SECRET-SPRAWL`) [@jankurai-github]. Control maps require the same lock. Give a worker write permission to `agent/owner-map.json` or `agent/test-map.json` and it can reroute approvals or bypass integration checks. Keep maps, CI workflows, and dated exceptions strictly outside every worker's write grant. <!-- index: Security -->

**Entropy** is the quantity this chapter measures and ratchets downward. Counting the structural variety a worker settles before writing line one turns taste debates into engineering metrics. <!-- spine --> Pairing an entropy inventory with CI ratchets ensures debt drops freely on routine commits and rises only under a dated, human-signed exception. <!-- index: Entropy -->

> **Try It.** Pick one directory you know well and draft two short JSON control files modeled on Listings 6-1 and 6-2, mapping owners and verification commands. <!-- spine --> Count the paths with zero owners, the paths with no mapped verification command, and the languages you would have to explain to a stateless worker. Add one dated exception for the messiest path, recording its human owner, scope, reason, characterization check, and expiry date. <!-- index: Try It -->
