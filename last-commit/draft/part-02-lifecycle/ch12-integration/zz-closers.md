## Where the Human Stays {#sec-12-human}

A named person owns release approval, deployment activation, and any inherently irreversible external effect by design. <!-- spine -->

## Open Problems {#sec-12-open}

- **GAP-04.** Long-horizon crash recovery and unknown-outcome external effects close once halted runs launch zero late writes, resumed jobs reconcile receipts, and rollbacks keep state intact. <!-- GAP-04 B-03 -->
- **GAP-06.** Shared agent credentials close once every deployment retires shared service accounts behind published revocation tests. <!-- GAP-06 B-03 -->
- **GAP-08.** Integration throughput at agent scale closes once live production runs compare merge queues against incumbents alongside the local replay. <!-- GAP-08 E-10 -->
- **GAP-15.** Human release approval and activation stay human by design in the reference forge. <!-- GAP-15 R-JY-03 -->
- **Parity and Migration.** Live multi-client compatibility matrices and hosted-release storage remain open beyond the local bare-Git parity harness. <!-- E-5 B-06 --> <!-- index: GAP-04; GAP-06; GAP-08; GAP-15; B-03; B-06 -->

## Half-Life {#sec-12-halflife}

**Durable.** Exact-head gating, speculative queueing, co-designed change models, composite release digests, bounded observation windows, rehearsed cold rollbacks, and client-version parity matrices. **Perishable.** Every platform feature checklist.

## Conclusion {#sec-12-conclusion}

You can now diagnose where human-paced code platforms crack under agent volume and why naive queues backfire. In the 120-PR local replay, serial exact-head queueing worsened p95 wait from 15.6 to 23.6 minutes, while speculative `K = 4` batching dropped pre-gate wait to 0.01 minutes before the 4.0-minute gate run. <!-- E-10 --> You hold the controls needed on any host: admission caps, exact-head speculative queues, distinct non-approving agent principals, and local change tools co-designed with disjoint planner write sets. You can also fuse binary and configuration hashes into one composite release digest, enforce fail-closed progressive holds, read a 14-day Delivery Scorecard without fake zeros, and rehearse cold rollbacks any shift engineer can execute. <!-- spine --> When you are ready to evaluate an agent-native forge, launch a shadow-forge pilot backed by a tested compatibility matrix rather than a feature list. Your change is now live and observed. Chapter 13 turns that operational history into durable evals and lessons your system retains over time.

## Additional Resources {#sec-12-resources}

- Jeryu repository (`https://github.com/neverhuman/jeryu`) [@jeryu-github]: local-first Rust agent-native Git forge, compiled CI runner, and Delivery Scorecard docs.
- Repowise [@repowise2026]: comparison of Git worktrees, Jujutsu, GitButler, and Sapling for parallel coding agents.
- Jeryu merge-queue note [@jeryu-merge-queue] and release spec [@jeryu-release]: rebase-storm record and explicit `501` refusal behavior. <!-- R-JY-06 R-JY-13 -->
- Ananthanarayanan et al. [@ananthanarayanan2019]: SubmitQueue and conflict-graph merge queues at scale. <!-- L-81 -->
- Hoare [@hoare2014]: archived note on exact-head gating and `bors`. <!-- L-79 -->
- Zuul documentation [@zuul-gating]: speculative parallel gating and adaptive window sizing. <!-- L-80 -->
- Humble and Farley [@humble2010]: build-once hashes, staged rollout, and schema-safe rollback. <!-- L-82 -->
- Winters, Manshreck, and Wright [@winters2020]: Hyrum's Law on API compatibility. <!-- L-84 -->
