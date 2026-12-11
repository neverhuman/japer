## Where the Human Stays {#sec-9-human}

You set the execution limits before launch, approve irreversible actions, and verify the declared stop against independent evidence. <!-- index: Where the Human Stays -->

## Open Problems {#sec-9-open}

- **GAP-04.** Long-horizon recovery: restart, settlement, effects whose outcome is unknown. <!-- GAP-04 B-03 --> Closes when blocker B-03's test passes: a stopped worker starts no new effects, a resumed run reconciles uncertain receipts, and rollback preserves accepted state. <!-- B-03 -->
- **GAP-05.** Admiralty ships separate harness building blocks, yet no qualified end-to-end production path exists for native coding execution. <!-- GAP-05 R-AD-10 --> Closes by qualifying the native task loop and publishing its receipt. <!-- GAP-05 --> <!-- index: Open Problems; GAP-04; GAP-05; B-03 -->

## Half-Life {#sec-9-halflife}

**Durable.** Harness responsibilities, context manifests, blast-radius isolation, truthful stops, and recovery state machines. **Perishable.** Context-window sizes, connector protocols, and specific sandbox technologies. <!-- index: Half-Life -->

## Conclusion {#sec-9-conclusion}

You can now audit the harness around a single coding worker before stepping away from its terminal. Instead of treating an exit code of 0 like the one in this chapter's opening as finished work, you can inspect the world the worker saw, the reach its tools and sandbox permitted, the hooks that ran regardless of model output, and the independent check that judged its stop. <!-- R-AD-09 --> You hold a schema for pinning context as a manifest instead of inflating a root prompt, a state machine for resuming interrupted runs without replaying unconfirmed side effects, and a trace format that keeps evidence inspectable while redacting sensitive text. Every recurring mistake feeds back into a tighter map, a sharper tool, or a firmer hook. One harnessed worker can now finish a leaf and stop truthfully. Chapter 10 scales from that single worker to multi-agent orchestration, fleet routing, and coordination limits across concurrent leaves, counting what the fleet finishes. <!-- spine --> <!-- index: Conclusion -->

## Additional Resources {#sec-9-resources}

- Admiralty reference harness architecture in `docs/operators/harness.md`, paired with open release gates in `docs/operators/release-status.md` [@admiralty-harness; @admiralty-release-status] [A-18]. <!-- R-AD-03 R-AD-10 -->
- Saltzer, Reed, and Clark (1984) [@saltzer1984]: end-to-end duplicate detection under lost acknowledgments. <!-- L-70 -->
- Smith et al. (1982) [@smith1982]: early Xerox Star definition of progressive disclosure. <!-- L-63 -->
- Yao et al. (2023) [@yao2023]: ReAct interleaved reasoning and action prompting. <!-- L-69 -->
- Yang et al. (2024) [@yang2024-sweagent]: SWE-agent interface principles for narrow tool sets [VERIFY]. <!-- X-18 -->
- Abbas, Krishnaprasad, and Dar (2015) [@abbas2015]: durable execution via replayed history. <!-- L-66 --> <!-- index: Additional Resources -->
