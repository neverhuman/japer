## Five Tests for a Dynamic Asset {#sec-20-7}

All five tests below belong together because failing even one exposes a distinct failure mode across fragility, opacity, blocked rights, stagnation, or key-person lock-in. <!-- index: five tests -->

### Regenerable {#sec-20-7-1}

Regenerability asks whether you can rebuild a capability from saved generator inputs when a requirement, model, or dependency changes. I separate working today from regenerable tomorrow because passing health checks hide whether a recipe survives vendor churn, the same way an untested backup hides whether a restore works under pressure. Reserve full five-test discipline for revenue-bearing, regulated, or customer-facing capabilities rather than throwaway scripts. <!-- index: regenerable -->

### Provable {#sec-20-7-2}

Provability requires digest-linked lineage, evaluation receipts, and a join tying the deployed release directly to its inputs and configuration. <!-- spine B-07 --> Passing this gate lets an auditor trace any shipped output back through the exact contract, build rules, and checks that admitted it. <!-- index: provable -->

### Lawful {#sec-20-7-3}

Lawfulness requires written rights per component covering every intended action across access, train, retain, modify, serve, transfer, and distribute. <!-- B-07 --> Passing the first two gates with missing grants builds a reproducible liability rather than an ownable asset. <!-- index: lawful -->

### Improving {#sec-20-7-4}

Improvement demands protected evaluators and captured failure traces that lift validated outcomes across successive cycles. <!-- spine --> A pipeline emitting byte-identical code every week while repeating the same customer defects is reproducible, yet it stopped improving. <!-- index: improving -->

### Transferable {#sec-20-7-5}

Transferability confirms an independent second team can operate and rebuild the capability from logged inputs without calling its original authors. An invoice-matching pipeline passing the first four tests yet leaning on one departing engineer's unwritten environment variables fails right here. Figure 20-4 pairs each test with its pass evidence and exact failure signature. <!-- index: transferable -->

![Figure 20-4. Five qualification tests separating a dynamic asset from a static snapshot, pairing required evidence with each failure signature.](../figures/ch20/fig-20-4-five-tests-gate.svg){#fig-20-4 alt="Five-row structured qualification diagram with three columns labeled test, evidence required to pass, and failure signature if missing. Row 1, regenerable, pairs rebuilding from a sealed dossier under change with stalling when a vendor changes. Row 2, provable, pairs digest-linked lineage and eval receipts with undocumented origin. Row 3, lawful, pairs per-action grants cleared per jurisdiction with blocked reuse, training, or transfer. Row 4, improving, pairs eval gains and captured failure traces with a reproducible snapshot where defects recur. Row 5, transferable, pairs a second team rebuilding with logged inputs against tacit knowledge trapped in the origin team. A bottom strip notes that working today is not regenerable and reproducible is not improvable."}

> **Questions to Ask.** Before calling any software capability an asset your firm owns, ask these seven questions. <!-- index: Questions to Ask -->
>
> - Could a second team rebuild this capability from a frozen dossier?
> - What breaks if one contract requirement or upstream model changes?
> - Does a digest join what is running to its inputs and configuration?
> - For every component, what grant permits training, retention, transfer, and distribution?
> - If one third-party grant ended tomorrow, which artifacts enter stop-use?
> - Do protected evaluators and captured traces improve each new rebuild?
> - Has counsel reviewed ownership assumptions in every operating jurisdiction?
