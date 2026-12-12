## Where the Human Stays {#sec-17-human}

People define the task families, guard the forbidden-feedback boundary, and judge whether an output delivers real engineering value. Authority over intent, acceptance, and stopping a release remains firmly with people. <!-- spine -->

## Open Problems {#sec-17-open}

**GAP-19.** Independent verification of first-artifact synthesis beyond the matched-tier automated benchmark (`experiments/e07_first_artifact/`). <!-- GAP-19 --> Holding the generative tier identical (`flash`) across twelve unseen algorithmic families removed the initial tier confound, yielding `11/12` (`+64.07%` held-out margin) for `first_artifact_commit` versus `12/12` for `best_of_4` (`+67.92%`, `-3.85 pp` gap) and `iterative_loop_4` (`+67.58%`, `-3.51 pp` gap) across `48` SHA-256 commits. <!-- GAP-19 E-7 B-10 --> Closing GAP-19 now requires the fifth human-expert baseline arm, independent third-party replay on the frozen manifest, and immutable production artifacts. <!-- GAP-19 B-10 B-13 E-7 --> <!-- index: GAP-19; E-7; B-10 -->

## Half-Life {#sec-17-halflife}

**Durable.** Two places to put a search, separating first-artifact commitment from a single forward pass, separating utility from novelty, and the first-artifact test. **Perishable.** Every pilot score, published input bound, and cost curve in this chapter. <!-- spine -->

## Conclusion {#sec-17-conclusion}

You can now audit any claim of first-artifact synthesis past headline speed. Keep autoregressive token-by-token inference separate from external feedback: first-artifact commitment locks candidate bytes under a SHA-256 hash before any external test-and-repair round trip, excluding catalog lookup, hidden reranking, and compiler retries while permitting deterministic builds. <!-- spine --> Separate delivery, AST structural novelty, and held-out utility so tested catalog routines are never misread as useless and separate pilots never blur into one verdict. Use the first-artifact test with its forbidden-feedback boundary, matched-tier controls, and declared amortized budgets to judge whether compressing search into weights pays back before task families drift. Even when weights absorb search, faster generation shifts your tightest bottleneck upstream toward specifying intent and judging outcomes. A search can live in a loop or in the weights. Chapter 18 turns to the scarcest input of all, a person's attention. <!-- spine -->

## Additional Resources {#sec-17-resources}

- Mankowitz and colleagues [@mankowitz2023]: AlphaDev discovering fixed `sort3` through `sort5` routines shipped into LLVM `libc++`.
- Rice [@rice1976]: classic algorithm-selection framework separating closed-catalog picking from synthesis.
- Silver and colleagues [@silver2018]: AlphaZero distilling tree search into separate per-game networks.
- Dwork and colleagues [@dwork2015]: bounded adaptive holdout reuse contrasted with strict zero-feedback isolation.
- Müller, Curino, and Ramakrishnan [@mueller2025-mothernet]: hypernetwork precedent emitting standalone tabular classifier weights.
- Hollmann and colleagues [@hollmann2023]: TabPFN, in-context tabular prediction precursor on small numerical benchmarks.
- Ha, Dai, and Le [@ha2017]: foundational paper introducing hypernetworks for generating neural network weights.
