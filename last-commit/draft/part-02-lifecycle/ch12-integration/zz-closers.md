## Where the Human Stays {#sec-12-human}

A named person owns release approval, deployment activation, and any inherently irreversible external effect by design. <!-- spine -->

## Open Problems {#sec-12-open}

- **GAP-04.** Long-horizon crash recovery and unknown-outcome external effects close once halted runs launch zero late writes, resumed jobs reconcile receipts, and rollbacks keep state intact. <!-- GAP-04 B-03 -->
- **GAP-06.** Shared agent credentials close by retiring the shared service account and publishing revocation tests. <!-- GAP-06 B-03 -->
- **GAP-08.** Integration throughput at agent scale closes once live production E-10 runs compare merge queues against incumbents alongside local replay. <!-- GAP-08 E-10 -->
- **GAP-15.** Human release approval and activation remain human by design in the reference forge. <!-- GAP-15 R-JY-03 -->
- **Parity and Migration.** Live E-5 client-version matrices and hosted-release gaps remain open beyond the local bare-Git parity harness. <!-- E-5 B-06 --> <!-- index: GAP-04; GAP-06; GAP-08; GAP-15; B-03; B-06 -->

## Half-Life {#sec-12-halflife}

**Durable.** Exact-head gating, speculative queueing, composite release digests, bounded observation windows, rehearsed cold rollbacks, and client-version parity matrices. **Perishable.** Every platform feature checklist.

## Conclusion {#sec-12-conclusion}

You can now diagnose where human-paced code platforms crack under agent volume and why naive queues backfire. In our 120-PR local E-10 replay, serial exact-head queueing worsened p95 wait from 15.6 to 23.6 minutes, while speculative `K = 4` batching dropped pre-gate wait to 0.01 minutes before the 4.0-minute gate run. <!-- E-10 --> You hold the controls required on any host: admission caps, exact-head queues separating eager refreshing from serial and speculative processing, distinct non-approving agent identities, and composite release digests fusing binary and configuration. Add fail-closed progressive holds, observation windows kept pending until attribution settles, and cold rollbacks any shift engineer can run. Before switching hosts, fill a pinned client-version compatibility matrix rather than trusting feature claims. The change is live and observed. Chapter 13 turns what happened into durable evals and lessons the system learns from.

## Additional Resources {#sec-12-resources}

- Jeryu merge-queue note [@jeryu-merge-queue]: September 18, 2026 rebase-storm record. <!-- R-JY-06 -->
- Jeryu release specification [@jeryu-release]: explicit `501` hosted-release refusal behavior. <!-- R-JY-13 -->
- Ananthanarayanan et al. [@ananthanarayanan2019]: SubmitQueue and conflict-graph merge queues at scale. <!-- L-81 -->
- Hoare [@hoare2014]: archived note on exact-head gating and `bors`. <!-- L-79 -->
- Zuul documentation [@zuul-gating]: speculative parallel gating and adaptive window sizing. <!-- L-80 -->
- Humble and Farley [@humble2010]: build-once hashes, staged rollout, and schema-safe rollback. <!-- L-82 -->
- Winters, Manshreck, and Wright [@winters2020]: Hyrum's Law on API compatibility. <!-- L-84 -->
