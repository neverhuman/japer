## Undercurrents and Their Impact on Planning {#sec-8-13}

Every lifecycle undercurrent shapes the workplan before any worker boots, so encode all six inside structured plan fields like a signed deployment manifest [DECISION: D-12]. <!-- spine --> <!-- index: Accountability; Security; Provenance; Observability; Economics; Entropy -->

### Accountability: Who Approved the Plan {#sec-8-13-1}

Bind one named human signer to every linted plan revision before admission under Principle 8. <!-- spine --> Models draft candidate graphs and highlight architectural tradeoffs, yet the frontier model can't answer for a production cut. Recording the signer grounds incident review in human authority. <!-- spine -->

### Security: Leaves That Touch Secrets or Production {#sec-8-13-2}

Tag privileged or external-facing leaves explicitly and assign minimal credentials to each leaf under Principle 5. <!-- spine --> A TLS-certificate rotation leaf carries a restricted grant while neighboring documentation and test leaves hold zero secrets. Freeze the task graph before reading untrusted inputs to uphold the prompt-injection threat model in Chapter 19. <!-- spine -->

### Provenance: Plan Versions and Why They Changed {#sec-8-13-3}

Store content-addressed digests covering source plan bytes and every generated leaf, linked back to rejected lint logs and blocker answers under Principle 10. <!-- spine --> Retaining compact lint receipts linked to the parent digest traces every draft without bloating storage.

### Observability: Progress Against the Graph {#sec-8-13-4}

Track pending, running, blocked, escalated, and passed states per individual node and across each execution wave. Keep the parent order visibly marked pending until its downstream integration order clears the protected oracle, because stalled waves can hide behind a wall of green upstream producer leaves. <!-- spine -->

### Economics: The Plan Sets the Bill {#sec-8-13-5}

Leaf count, capsule token caps, and assigned starting tiers lock expected spend under Principle 12, while human review cost climbs beside leaf count too. <!-- spine --> Record unknown token costs explicitly as unknown, strictly separate from zero.

### Entropy: Canonical Shapes for Leaves {#sec-8-13-6}

Standardize one repository-wide work-order schema and predictable module directory paths across every service under Principle 9. <!-- spine --> Uniform shapes trim structural variety, speed plan inspection, and shrink the hidden edge cases your planner must juggle whenever fresh contracts arrive.

> **Try It.** Take a change that touched more than five files. Write the workplan you wish you had been given. Count the leaves a small model could have passed. Check your draft for overlapping write paths, missing base-failing checks, and one unstated cross-leaf assumption.

<!-- index: Try It -->
