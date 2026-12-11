## Undercurrents and Their Impact on the Codebase {#sec-6-13}

Each undercurrent reaches the canon itself, because its maps, exceptions, and auditor are repository artifacts a worker reads and someone must guard [DECISION: D-12]. <!-- index: undercurrents -->

### Accountability: An Owner for Every Path {#sec-6-13-1}

The owner map answers for paths, while exceptions supply the sharper edge case. Every exception names a human owner even when its fenced path remains ownerless, as with the Lab's legacy queue client, and that owner answers for the fence alone. Two owners on one path equals none. <!-- index: Accountability -->

### Security: Generated Zones and Secrets Kept Out of an Agent's Reach {#sec-6-13-2}

Workers may read generated zones without hand-editing them, while secret files stay unreadable across sessions. Governance maps form a security boundary too. Grant a worker write access to the owner map and it can claim ownership, or let it patch the test map and it can route edits past verification. Keep maps and exceptions outside every worker's write path. <!-- index: Security -->

### Provenance: Versioned Rules and Exceptions That Carry a Date {#sec-6-13-3}

Rule IDs, canon versions, and exception dates tie each decision to its policy. Log the auditor's version beside them, because upgrading the auditor moves scores with zero source edits and otherwise mimics code regression. <!-- index: Provenance -->

### Observability: Findings That Name a Location and a Fix {#sec-6-13-4}

Findings carrying a location and fix help the active worker. To serve the engineer debugging later, record the rule ID, repository revision, and auditor version on every blocked change so another teammate can rerun the audit identically. <!-- index: Observability -->

### Economics: The Cost of Proof for Each Change {#sec-6-13-5}

Every patch pays for its validation lane, sized to risk by the test map, while keeping a second language or stale map silently taxes every run. B-05 counts net gain strictly after subtracting map maintenance. <!-- B-05 --> <!-- index: Economics -->

### Entropy: This Chapter's Subject, Measured {#sec-6-13-6}

"How much variety did the agent have to resolve first?" <!-- spine --> An entropy inventory captures that starting load, and the ratchet fixes direction so tracked counts drop freely and climb solely under a dated exception. <!-- index: Entropy -->

> **Try It.** Pick one directory you know well and draft two short files: an owner map and a test map. Count the paths with no owner, the paths no test covers, and the languages you would have to explain to a worker. Add one dated exception for the worst path, listing an owner, scope, reason, check, and expiry. <!-- index: Try It -->
