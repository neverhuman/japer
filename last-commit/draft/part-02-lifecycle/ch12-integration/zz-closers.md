## Where the Human Stays {#sec-12-human}

A named person owns release approval and deployment activation by design, plus any inherently irreversible external effect. <!-- spine -->

## Open Problems {#sec-12-open}

- **GAP-04.** Long-horizon recovery: restart, settlement, and effects whose outcome is unknown. Closes on B-03: independent stop, reconciled receipts, state-preserving rollback. <!-- GAP-04 B-03 -->
- **GAP-06.** Agent identity: shared or borrowed credentials. Closes by retiring the shared service account and publishing revocation (B-03). <!-- GAP-06 B-03 -->
- **GAP-08.** Integration throughput: rebase storms, review queues, and gate capacity. Closes on E-10 against an incumbent on live production hosts. <!-- GAP-08 E-10 -->
- **GAP-15.** In the reference forge, release approval and deployment activation stay human by design. Design fact, not missing feature. <!-- GAP-15 R-JY-03 -->
- **B-06 / E-5.** Client-version parity and forge migration: local parity and bare-Git restore harnesses pass offline, while live client matrices and hosted-release gaps listed in the Section 12.13 Engine Room remain open. <!-- E-5 B-06 --> <!-- index: GAP-04; GAP-06; GAP-08; GAP-15; B-03; B-06 -->

## Half-Life {#sec-12-halflife}

**Durable.** Exact-head gating, release digest, bounded observation window, rehearsed rollback, parity matrix. **Perishable.** Every platform feature list.

## Conclusion {#sec-12-conclusion}

You can now trace where a human-paced code platform strains as agent volume rises, when review queues saturate, rebases grow quadratically across open changes on one base, gate hosts fill, and shared accounts blur responsibility. You have the controls to require whichever host you keep, from admission gates and exact-head merge queues to scoped agent identities, a release record joining artifact and configuration into one deployed digest, incremental delivery with automatic holds, an observation window kept pending until time and attribution both close, and a rehearsed rollback. Before replacing an incumbent, you can fill a client-version compatibility matrix instead of trusting feature lists, keeping code commits separate from user commitments. The change is in production and observed. Chapter 13 turns what happened into something the system can learn from.

## Additional Resources {#sec-12-resources}

- Jeryu merge-queue doc [@jeryu-merge-queue]: September 18, 2026 rebase cycles [A-18]. <!-- R-JY-06 -->
- Jeryu release doc [@jeryu-release]: 501 hosted-release refusal statement. <!-- R-JY-13 -->
- Ananthanarayanan et al. [@ananthanarayanan2019]: merge queues at scale. <!-- L-81 -->
- Hoare [@hoare2014]: archived note on exact-head gating and `bors`. <!-- L-79 -->
- Zuul docs [@zuul-gating]: speculative parallel gating and adaptive windows. <!-- L-80 -->
- Humble and Farley [@humble2010]: build-once hashes, rollout, and rollback. <!-- L-82 -->
- Winters, Manshreck, and Wright [@winters2020]: Hyrum's Law on compatibility. <!-- L-84 -->
