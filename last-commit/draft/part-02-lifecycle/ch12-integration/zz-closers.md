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

A merge may be clean while yesterday’s configuration is still live. Ask the release lead which artifact and configuration reached the customer, and what state a rollback would leave behind. Keep the observation open until someone can answer for that combination. <!-- spine --> Chapter 13 uses the outcome of that observation to build the next evaluation. <!-- spine -->

## Additional Resources {#sec-12-resources}

- Jeryu merge-queue note [@jeryu-merge-queue]: September 18, 2026 rebase-storm record. <!-- R-JY-06 -->
- Jeryu release specification [@jeryu-release]: explicit `501` hosted-release refusal behavior. <!-- R-JY-13 -->
- Ananthanarayanan et al. [@ananthanarayanan2019]: SubmitQueue and conflict-graph merge queues at scale. <!-- L-81 -->
- Hoare [@hoare2014]: archived note on exact-head gating and `bors`. <!-- L-79 -->
- Zuul documentation [@zuul-gating]: speculative parallel gating and adaptive window sizing. <!-- L-80 -->
- Humble and Farley [@humble2010]: build-once hashes, staged rollout, and schema-safe rollback. <!-- L-82 -->
- Winters, Manshreck, and Wright [@winters2020]: Hyrum's Law on API compatibility. <!-- L-84 -->
