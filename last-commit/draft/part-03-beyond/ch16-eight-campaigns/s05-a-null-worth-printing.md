## A Null Worth Printing {#sec-16-5}

A *held negative result*{.def} records why the incumbent survived a search. Distinguish uncertainty about a possible gain from a tie forced by the workload.

### A Stream Without a Second Visit {#sec-16-5-1}

In the companion, run `python3 trials.py` in `cache-campaign` and read the null row. <!-- illustrative --> Predict the result on paper before opening the program. Which request would be the first hit?

1. **Objective and chooser.** The operator wants fewer backend reads.
2. **Evaluator and tier.** A separate queue implementation counts misses on synthetic traffic.
3. **Algorithm.** Refresh recently used keys in a selected priority set.
4. **Budget.** Six sets per arm, each scored on the same 2,000 development requests. <!-- illustrative -->
5. **Control.** Random key order with the same prefix sizes. Ordinary LRU supplies a fixed reference.
6. **Result.** Both winners and the reference miss all 2,000 held-out requests. <!-- illustrative -->
7. **Discards.** Five alternatives per arm lose the tie-break on set size. <!-- illustrative -->
8. **Status.** Keep the incumbent. Every key appears once.
9. **Rights.** The script constructs the streams locally.

### Why the Baseline Was Kept {#sec-16-5-2}

Keeping the incumbent baseline saves engineering time immediately because adopting a noisy winner adds maintenance debt for unsupported lift. <!-- spine --> Suppressing flat runs creates the *file drawer problem*{.def}, named by Robert Rosenthal in 1979 (after Theodore Sterling's 1959 journal-bias study), where buried nulls distort every downstream decision [@rosenthal1979]. <!-- spine --> Separate three distinct states on every ledger: a completed null, a literal zero score, and an uncleared blank slot. <!-- illustrative --> If your organization rewards only wins, recording a tie feels slow. <!-- illustrative --> Skip that card, and another engineer will spend the same compute next quarter rediscovering the exact same dead end. <!-- illustrative --> <!-- index: held negative result; file drawer problem -->
