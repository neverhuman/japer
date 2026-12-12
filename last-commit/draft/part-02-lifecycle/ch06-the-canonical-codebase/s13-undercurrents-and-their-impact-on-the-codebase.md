## Undercurrents and Their Impact on the Codebase {#sec-6-13}

Every undercurrent acts directly on the canon's maps, exceptions, and auditors, because workers read those control files before writing code. Table 6-3 summarizes all six before we unpack the three that bite hardest at the substrate: Accountability, Security, and Entropy. <!-- index: undercurrents -->

Table: Table 6-3. How the six undercurrents act on the canonical codebase.

| Undercurrent | Stage pressure | Enforced control |
|--------------|----------------------------------------------|----------------------------------------------------------------|
| Accountability | Ownerless paths stall unattended work | One human-backed owner per path and per exception |
| Security | Workers can rewrite maps or generated files | Keep maps, exceptions, and secrets outside worker write paths |
| Provenance | Auditor upgrades shift scores with zero diffs | Pin rule IDs, canon version, and auditor version per check |
| Observability | Failed runs stall without actionable errors | Emit rule ID, revision, file location, and ordered fixes |
| Economics | Extra languages and stale maps tax every run | Price proof lanes and subtract map upkeep from net gain |
| Entropy | Parallel workers amplify accidental variety | Track an entropy inventory and ratchet counts downward |

### Accountability: An Owner for Every Path {#sec-6-13-1}

The owner map settles normal paths, while dated exceptions expose the harder seam. Every exception names one accountable human owner even when its fenced legacy module stays ownerless, as with W-17's legacy queue client, and that person answers strictly for keeping the fence intact. Two owners on one path equals zero accountability when an alert fires at midnight. <!-- index: Accountability -->

### Security: Generated Zones and Secrets Kept Out of an Agent's Reach {#sec-6-13-2}

Workers may read generated zones without hand-editing them, while secrets stay unreadable across every session. Governance maps form a hard security boundary too. Grant a worker write access to the owner map and it can self-approve its own edits, or let it modify the test map and it can route changes around verification. Lock maps, CI configs, and exception files strictly outside every worker's write path. <!-- index: Security -->

### Provenance: Versioned Rules and Exceptions That Carry a Date {#sec-6-13-3}

Log rule IDs, canon versions, exception dates, and the auditor's version on every decision so tool upgrades cannot masquerade as code regressions. <!-- index: Provenance -->

### Observability: Findings That Name a Location and a Fix {#sec-6-13-4}

Record rule ID, repository revision, location, and ordered fixes on every blocked change so both the active worker and the engineer debugging later can reproduce the finding identically. <!-- index: Observability -->

### Economics: The Cost of Proof for Each Change {#sec-6-13-5}

Size each validation lane to risk via the test map and count net savings strictly after subtracting map maintenance and extra-language overhead. <!-- B-05 --> <!-- index: Economics -->

### Entropy: This Chapter's Subject, Measured {#sec-6-13-6}

"How much variety did the agent have to resolve first?" <!-- spine --> An entropy inventory quantifies that starting friction across languages, patterns, layouts, and duplicated logic, while CI ratchets pin the direction so counts fall freely on ordinary commits and rise only under a dated, human-signed exception. <!-- index: Entropy -->

> **Try It.** Pick one directory you know well and draft two short files: an owner map and a test map. Count the paths with no owner, the paths no test covers, and the languages you would have to explain to a worker. Add one dated exception for the worst path, listing an owner, scope, reason, check, and expiry. <!-- index: Try It -->
