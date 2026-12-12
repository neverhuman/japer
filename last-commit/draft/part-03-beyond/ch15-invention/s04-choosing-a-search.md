## Choosing a Search {#sec-15-4}

Match the search operator to problem structure, starting with a control that exposes hollow machinery.

### Random Search: The Control Every Method Must Beat {#sec-15-4-1}

*Equal-budget random search*{.def} is a baseline control drawing random candidates under the identical evaluation budget as the method under test. Bergstra and Bengio showed that random trials rival or beat grid and manual hyperparameter tuning under low effective dimensionality [@bergstra2012]. <!-- spine --> If a complex search operator loses to a shuffle, drop the operator. Raw draw volume and restarts mimic intelligence on noisy surfaces, so one lucky seed settles little.

A fluid-screen campaign from December 2026 records shows both sides of that rule. <!-- R-OT-05 --> Across all 8 tested seeds, one de novo lane beat equal-budget random search, yielding a sign test of one-sided p = 0.0039 and two-sided p = 0.0078. <!-- R-OT-05 --> Under its separate 450-evaluation budget per arm, the repaired lane lost every paired seed, finishing 0 of 10 against random control. <!-- R-OT-05 --> Both figures remain computational screens untested in water and stay unpooled across the two distinct runs. <!-- R-OT-05 --> Reserving half your budget for random draws stings, yet skipping it hides zero-lift tooling.

### Evolution and Islands {#sec-15-4-2}

Greedy hill-climbing hugs the first steep ridge it finds and traps search in a local optimum. Evolutionary search maintains a population of mutating and recombining lineages that cross low-scoring valleys instead. Holland formalized genetic algorithms in 1975 alongside the wider evolutionary-computation field [@holland1992]. <!-- spine --> An *island model*{.def}, rooted in Sewall Wright's 1931 work, splits the population across parallel subpopulations with bounded migration so one early leader stops erasing structural diversity [@holland1992]. <!-- spine --> For shift scheduling or query-plan heuristics, periodic ring migration keeps distinct operational templates alive with low coordination overhead.

### Model-Guided Program Search {#sec-15-4-3}

Conditioning a language model on the archive turns blind mutation into directed synthesis while keeping every loop obligation intact, because semantic drafts still emit syntax errors and regressions. FunSearch paired a language model with island archives in January 2024 to evolve isolated Python functions [@romeraparedes2024]. <!-- spine --> AlphaEvolve followed in a May 2025 blog post and June 2025 preprint reporting algorithm gains outside peer review, with a November 2026 repository providing a minimal local-evaluation implementation [@deepmind2025-alphaevolve; @novikov2025-alphaevolve]. <!-- X-17 --> CodeEvolve appeared in October 2026 at the Findings of EMNLP 2026 [@assumpcao2026-codeevolve]. <!-- spine --> When evolving a Python bin-packing scorer, archive broken generations beside fast winners.

### Self-Play {#sec-15-4-4}

*Self-play* trains candidates against archived copies whenever tasks pair competing roles with an exact rule check. Arthur Samuel demonstrated the mechanism in 1959 on checkers running on an IBM 704, where terminal game outcomes supplied a moving curriculum without hand-labeled positions [@samuel1959]. <!-- spine --> Adversarial parser fuzzing and auction bidding reuse the same competitive geometry. Keeping frozen past checkpoints inside the archive breaks brittle cycles where today's candidate beats yesterday's copy while losing to older styles. Learned search inside weights waits for Chapter 17.

### Matching the Search to the Problem {#sec-15-4-5}

Wolpert and Macready's 1997 no-free-lunch theorems establish that averaged uniformly over all finite black-box cost functions, every optimizer ties [@wolpert1997]. <!-- spine --> Gains on one class trade against losses elsewhere, which means practical engineering wins by matching domain structure deliberately [@wolpert1997]. <!-- spine --> Figure 15-3 puts two stop gates and the random baseline ahead of four search families for kernel tuning, retry sweeps, and training scripts. <!-- illustrative -->

![Figure 15-3. A screening flow that filters out problems lacking an oracle or control budget before routing candidates among four search families.](../figures/ch15/fig-15-3-search-selector.svg){#fig-15-3 alt="Two-tier branching decision diagram. Across the top row, Candidate problem feeds Gate 1 asking Protected oracle and Gate 2 asking Budget buys control. Answering No drops along a dashed arrow to a double-bordered stop box advising against running search. Answering Yes to both enters a required accent-bordered box labeled Run random baseline at matched budget, whose trunk splits down into a two-by-two grid of four leaf cards with distinct left edge patterns: Evolution and islands, Model-guided search, One-file auto research, and Self-play."}

<!-- illustrative --> <!-- index: random search; island model; model-guided program search; self-play -->

> **Run the Numbers.** Split a $100 evaluation budget evenly: $50 to the search arm and $50 to random control. <!-- illustrative --> At $0.01 per evaluation, each arm tests 5,000 candidates. <!-- illustrative --> At $1.00 per evaluation, each arm tests 50 candidates. <!-- illustrative --> At $100.00 per evaluation, pairing hits 0 complete pairs because one candidate per arm needs $200. <!-- illustrative --> Generator tokens, failed runs, and verifier upkeep sit on top of these numbers because unmeasured costs are never zero. <!-- R-AD-12 illustrative --> Zero paired runs at $100 per check tells you immediately to build a cheaper screen or tune by hand. <!-- illustrative --> <!-- index: Run the Numbers -->
