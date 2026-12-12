## Rights and Lineage {#sec-20-5}

Provenance sits beneath your generator as a standing undercurrent, yet a hash alone links bytes to parents without recording legal permission. <!-- B-07 spine --> <!-- index: Provenance; undercurrent -->

### Own, License, Permitted to Train, Permitted to Transfer {#sec-20-5-1}

Cryptographic hashing establishes identity, not authority. <!-- B-07 --> Beside Figure 20-2, maintain a *rights ledger*{.def} mapping each artifact to its origin, owner, and written permissions by action: access, train, retain, modify, serve, transfer, and distribute. <!-- B-07 --> Keep licenses, contracts, and data rights distinct because serving permission does not cover fine-tuning. <!-- index: datasheets -->

### A Lineage Graph {#sec-20-5-2}

Tracing input flow requires a *lineage graph*{.def}, a directed acyclic graph linking inputs, transforms, evaluators, weights, and releases. The W3C PROV-DM recommendation defines Entity, Activity, Agent, Derivation, and Bundle [@moreau2013-prov-dm]. <!-- spine --> Like SLSA records and datasheets [@gebru2021-datasheets], it tracks derivation rather than permission [@slsa-v1-2]. <!-- X-21 B-07 --> Join it to the deployed release digest (built artifact plus configuration), as Figure 20-3 maps out. <!-- spine --> <!-- index: lineage graph; release digest -->

![Figure 20-3. Illustrative directed lineage graph showing how withdrawing one input grant propagates stop-use and receipt invalidation to downstream artifacts while unaffected inputs remain reusable.](../figures/ch20/fig-20-3-lineage-withdrawn-grant.svg){#fig-20-3 alt="Left-to-right directed acyclic graph with nine nodes representing an illustrative software and model pipeline, where each node displays identity and grant slots. Solid arrows show derivation links and a dashed arrow shows evaluation. Four white solid-bordered nodes marked OK remain unaffected: contract v2, harness rules, internal eval suite, and licensed base weights. One double-bordered teal node marked revoked, third-party dataset G, connects forward into four diagonally hatched dashed-border nodes marked stop-use: merged training slice, fine-tuned checkpoint, prior eval receipt labeled stale and invalidated, and deployed release R labeled artifact plus config digest. A shaded strip across the bottom lists four disposition options: revoke access, retrain without G, replace component, and counsel review, noting no claim of exact weight forgetting."}

### Withdrawn Grants and Stop-Use {#sec-20-5-3}

Revoking one grant triggers *stop-use*{.def}, halting training, serving, transfer, or distribution of an artifact and tainted descendants while invalidating stale receipts. Like food-recall barcodes isolating affected pallets, revoking an expired clinic dataset halts its scaler and checkpoint while sparing hand-written rules. Because trained weights offer no exact forgetting mechanism, revoke access, retrain clean, replace the component, or escalate under GAP-12. <!-- B-07 GAP-12 --> Apply full seven-action tracking to shared data, weights, and distributed goods while internal code inherits repository defaults. <!-- illustrative --> <!-- index: stop-use; withdrawn grant -->
