## Attention as a Budget {#sec-10-4}

Human attention stays fixed as worker counts rise, so a fleet without interrupt limits saturates its operator before saturating compute.

### Wakes, Interrupts, and the Span of Supervision {#sec-10-4-1}

Every extra lane emits status pings, lint alerts, and clarifying questions. Herbert Simon diagnosed this limit decades ago, noting that "a wealth of information creates a poverty of attention" [@simon1971, 40]. <!-- L-07 --> Chapter 3 showed the validation bound as plain arithmetic. If every order claims a fixed slice of your time, extra workers stall unless routine traffic stays quiet. In wafer fabs, alarm floods bury real tool excursions until operators mute boards. I size software fleets by how rarely healthy runs interrupt you. <!-- index: span of supervision; attention budget -->

### An Attention Governor {#sec-10-4-2}

Protect your focus with an *attention governor*{.def}, capping ordinary wakes per role and message size inside each window. Admiralty prototypes defaults per 60 logical ticks: 12 ordinary wakes for a worker, 4 for a captain (Commodore), and 2 for a super captain (Admiral) [@admiralty-context-governor; @admiralty-native-observer]. <!-- R-AD-11 --> Each role also keeps 2 critical reserve wakes and an 8 KiB body cap [@admiralty-context-governor]. <!-- R-AD-11 --> Its documentation labels those limits "policy examples, not measured optimal settings" and marks the module an unwired prototype [@admiralty-context-governor]. <!-- R-AD-11 --> <!-- index: attention governor -->

### When the Fleet Should Stay Silent {#sec-10-4-3}

Quiet operation is a testable invariant rather than passive luck. Admiralty's offline seeded-fault suite checks that 30 simulated idle minutes trigger zero model launches [@admiralty-seeded-manifest]. <!-- R-AD-05 S-10 --> A disciplined fleet stays silent while checks pass, batches routine status into digests, and wakes you strictly on blocked contracts, exhausted retries, unowned path denials, or safety trips. <!-- index: idle silence; S-10 -->
