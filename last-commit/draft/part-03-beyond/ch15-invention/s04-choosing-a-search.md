## Choosing a Search {#sec-15-4}

Match your operator to problem structure, starting with a control that exposes hollow machinery.

### Random Search: The Control Every Method Must Beat {#sec-15-4-1}

*Equal-budget random search*{.def} is a baseline control drawing random candidates under the identical evaluation budget as the method under test. Bergstra and Bengio showed that random trials rival or beat grid and manual hyperparameter tuning under low effective dimensionality, scoped to those baselines [@bergstra2012]. <!-- spine --> If your fancy operator trails a shuffle, drop the operator. Raw draw volume and restarts mimic intelligence on noisy surfaces, so one lucky seed settles little.

A fluid-screen campaign from the author's December 2026 records shows both sides [A-20]. <!-- R-OT-05 --> Across all 8 tested seeds, one de novo lane cleared its equal-budget random control, yielding a recomputed sign test of one-sided p = 0.0039 and two-sided p = 0.0078 [A-20]. <!-- R-OT-05 --> Under its separate 450-evaluation budget per arm, the repaired lane lost every single paired seed, finishing 0 of 10 against random control [A-20]. <!-- R-OT-05 --> Both outcomes stay screen results only, untested in water, covering two unpooled runs rather than one combined rate. <!-- R-OT-05 --> Splitting half your fraud-threshold sweep for random draws stings, yet skipping it hides zero-lift tooling.

### Evolution and Islands {#sec-15-4-2}

Greedy hill-climbing hugs the first steep ridge it meets and traps the campaign inside a local optimum. Evolutionary search maintains a diverse population of mutating and recombining lineages capable of crossing low-scoring valleys instead. Holland formalized genetic algorithms in 1975 alongside peers advancing the broader evolutionary-computation tradition [@holland1992]. <!-- spine --> An *island model*{.def}, rooted in Sewall Wright's 1931 paper, splits that population across parallel subpopulations with bounded migration so one early leader stops erasing structural diversity [@holland1992]. <!-- spine --> Exact campaign island counts appear in the next chapter. For shift scheduling or warehouse pick-path heuristics, periodic ring migration keeps distinct operational templates alive with minimal state.

### Model-Guided Program Search {#sec-15-4-3}

Conditioning a language model on the archive turns mutation into directed synthesis. All four loop obligations stay intact because semantic drafts still emit syntax errors and regressions. In January 2024, FunSearch paired a language model with island archives to evolve isolated Python functions [@romeraparedes2024]. <!-- spine --> AlphaEvolve followed via a May 2025 blog post and a June 2025 technical preprint reporting algorithm results, outside peer-reviewed journal publication. <!-- X-17 --> Its November 2026 repository describes `/src` as "a minimal implementation of AlphaEvolve with local evaluation" [@deepmind2025-alphaevolve] [@novikov2025-alphaevolve]. <!-- X-17 --> CodeEvolve appeared in October 2026 at the Findings of EMNLP 2026 [@assumpcao2026-codeevolve]. <!-- spine --> When evolving a Python bin-packing scorer, archive broken generations beside fast winners.

### Self-Play {#sec-15-4-4}

*Self-play* trains candidates against archived copies whenever tasks pair competing roles with an exact mechanical rule check. Arthur Samuel demonstrated this mechanism in 1959 on checkers running on an IBM 704, where exact terminal game outcomes supplied a moving curriculum without hand-labeled positions [@samuel1959]. <!-- spine --> Adversarial parser fuzzing and fixed-rule auction bidding reuse that same competitive geometry. Keeping frozen past checkpoints inside the archive breaks brittle cycles where today's candidate defeats yesterday's copy while losing badly to older styles. Learned search inside weights waits for later in Part III.

### Matching the Search to the Problem {#sec-15-4-5}

Wolpert and Macready's 1997 no-free-lunch theorems establish that averaged uniformly over all finite black-box cost functions, every optimizer ties [@wolpert1997]. <!-- spine --> Gains on one class trade against losses elsewhere. That 1997 paper addressed head-to-head minimax distinctions separately from their 2005 coevolutionary free-lunch work, and practical engineering brings domain structure you exploit deliberately [@wolpert1997]. <!-- spine --> Figure 15-3 puts two stop gates and the random baseline ahead of four search families for kernel tuning, retry sweeps, and training scripts. <!-- illustrative -->

![Figure 15-3. A screening flow that filters out problems lacking an oracle or control budget before routing candidates among four search families.](../figures/ch15/fig-15-3-search-selector.svg){#fig-15-3 alt="Two-tier branching decision diagram. Across the top row, Candidate problem feeds Gate 1 asking Protected oracle and Gate 2 asking Budget buys control. Answering No drops along a dashed arrow to a double-bordered stop box advising against running search. Answering Yes to both enters a required accent-bordered box labeled Run random baseline at matched budget, whose trunk splits down into a two-by-two grid of four leaf cards with distinct left edge patterns: Evolution and islands, Model-guided search, One-file auto research, and Self-play."}

<!-- illustrative --> <!-- index: random search; island model; model-guided program search; self-play -->

> **Run the Numbers.** Apply pure unit division to an illustrative $100 evaluation budget split evenly, giving $50 to your search arm and $50 to random control. <!-- illustrative --> At $0.01 per evaluation, each arm runs 5,000 candidates. <!-- illustrative --> At $1.00 per evaluation, each arm runs 50 candidates. <!-- illustrative --> At $100.00 per evaluation, pairing is infeasible with 0 complete pairs, since one candidate per arm needs $200. <!-- illustrative --> These numbers omit generator tokens, failed infrastructure runs, and engineering upkeep, because unknown costs are never zero. <!-- R-AD-12 illustrative --> Zero paired runs at $100 per check tells you immediately to build a cheaper screen or tune by hand. <!-- illustrative --> <!-- index: Run the Numbers -->
