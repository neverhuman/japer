# Book editions

Use VERSION for the book independently of tool and experiment versions. The first numbered release in this sequence is v5.0.0, a major author-review edition. Keep the V4 snapshot at 9831bd2. Build with `make release` and verify with `python3 tools/verify_review.py`. Tag a verified commit as `last-commit-vMAJOR.MINOR.PATCH`. Keep prior tags immutable.

A major release changes the teaching architecture, evidence model or end-to-end exercises. A minor release adds compatible cases or chapters. A patch corrects errors without changing the promise or expected workflow. Each release records evidence limits and has its own export directory. A release number identifies an edition. Commercial clearance is a separate decision.

## Proposed milestones

- v5.0.0 ties the operator’s warning, corrected commands, cache reversal and independent receipt to a versioned companion.
- v6.0.0 should prove a complete cold-start build through deployment rehearsal, including interrupted work and recovery.
- v7.0.0 should bring independent production cohorts and live queue evidence, with exclusions and maintenance costs.
- v8.0.0 should add externally reproduced discovery campaigns and qualified withdrawal policies.
- v9.0.0 should establish transfer to another team, rights review and operator recovery under pressure.
- v10.0.0 is the target for a reader-tested reference with independently reviewed evidence and approved physical production.

Future milestones are proposals. Never assign a version in advance of its evidence.
