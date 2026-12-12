## Where the Human Stays {#sec-9-human}

You set the hardware-style execution limits before launch, approve unrecoverable actions, and judge the worker's declared stop against independent evidence. <!-- index: Where the Human Stays -->

## Open Problems {#sec-9-open}

- **GAP-04.** Long-horizon crash recovery, receipt settlement, and unknown-outcome external effects remain open until interrupted runs emit zero post-halt writes, resumed attempts settle uncertain receipts, and rollbacks keep accepted state intact. <!-- GAP-04 B-03 -->
- **GAP-05.** Admiralty verifies isolated harness modules offline while native production coding execution stays unqualified until the composed native loop runs live and publishes its receipt. <!-- GAP-05 R-AD-10 --> <!-- index: Open Problems; GAP-04; GAP-05; B-03 -->

## Half-Life {#sec-9-halflife}

**Durable.** Harness responsibilities, context manifests, blast-radius isolation, deterministic hooks, truthful stops, and reconciliation-first recovery. **Perishable.** Context-window sizes, connector protocols, and specific sandbox runtimes. <!-- index: Half-Life -->

## Conclusion {#sec-9-conclusion}

You can now audit and build the controller around a single coding worker before stepping away from its terminal. Instead of mistaking an exit code of 0 on an untouched stub like the October 18 `opencode-ssh` incident for finished work, you pin the worker's world inside a context manifest. <!-- R-AD-09 --> You bound its action space with narrow tools, MCP interfaces, and blast-radius isolation, wire the three deterministic hooks and minimal wrapper harness from Section 9.7, and judge every stop with an independent verifier. You also hold a crash-recovery state machine that reconciles unknown-outcome effects before retrying, an append-only execution trace that redacts sensitive payloads at write time, and the discipline of fixing the harness rather than hand-patching outputs. One harnessed worker can now finish a bounded leaf and stop truthfully. Chapter 10 scales from one worker to multi-agent fleet orchestration, cost-aware routing, and cohort accounting. <!-- spine --> <!-- index: Conclusion -->

## Additional Resources {#sec-9-resources}

- LangChain (2026) [@langchain2026]: harness engineering gains on Terminal Bench 2.0 with frozen model weights.
- Admiralty repository (`https://github.com/neverhuman/admiralty`), harness architecture, and release status [@admiralty-github; @admiralty-harness; @admiralty-release-status]. <!-- R-AD-03 R-AD-10 -->
- Saltzer, Reed, and Clark (1984) [@saltzer1984]: end-to-end duplicate detection under lost acknowledgments. <!-- L-70 -->
- Smith et al. (1982) [@smith1982]: Xerox Star definition of progressive disclosure. <!-- L-63 -->
- Yao et al. (2023) [@yao2023]: ReAct interleaved reasoning and action loops. <!-- L-69 -->
- Yang et al. (2024) [@yang2024-sweagent]: SWE-agent interface principles for compact tool sets. <!-- X-18 -->
- Abbas, Krishnaprasad, and Dar (2015) [@abbas2015]: durable execution through replayed history. <!-- L-66 --> <!-- index: Additional Resources -->
