## Protected Oracles {#sec-7-6}

Checks placed inside a worker's view become targets to optimize against, so deciding checks belong outside its reach.

### Visible Checks and Hidden Checks {#sec-7-6-1}

An *oracle*{.def} means whatever decides whether an outcome is correct [in the published testing literature, the term *test oracle* is traced to William Howden in 1978 by @barr2015, 510; see also @howden1978]. <!-- spine --> A protected oracle cannot be read or changed by the worker it judges. <!-- spine --> Visible checks, the worker's own tests plus supplied samples, steer coding, while hidden checks held by another custodian decide acceptance. Martin Fowler reported an unnamed Design by Contract proponent objecting that a supplier could pass test specifications by hard-coding answers for known inputs. Fowler replied that tests "are always going to be incomplete" [@fowler2004]. Automated edit-and-test retries make overfitting to exposed fixtures practical and fast, turning unit suites into gaming surfaces. Keep the examples you hand a worker strictly advisory, reserving acceptance decisions for hidden checks. <!-- index: oracle; protected oracle -->

### Three Ways Protection Fails {#sec-7-6-2}

Closing one gap in oracle protection leaves the other two wide open, and Figure 7-3 maps all three breaches beside the boundaries that shut them. Each fix applies one form of independence from Chapter 2, pairing strict read isolation, a separate identity preventing worker writes, and independent authorship of the cases. Moving fixtures to a read-locked vault stops peeking, yet cases drafted earlier by the worker still encode its original reading. Renaming a directory path adds zero security, because obscurity operates like an unlocked door, so audit your read scope, write scope, and authorship individually.

![Figure 7-3. Three ways a protected oracle stops being protected: the worker can read it, can edit it, or wrote it.](../figures/ch07/fig-07-3-three-ways-protection-fails.svg){#fig-7-3 alt="Three panels side by side, labeled the worker can read it, the worker can edit it, and the worker wrote it. Each shows a box for the worker and a box for the oracle's hidden cases. In the first panel, an arrow carries the cases into the worker's view through five labeled channels: the prompt, a retrieval index, commit messages, generated documentation, and cached tool output. In the second, an arrow runs from the worker to the oracle's expected results. In the third, the oracle's cases name the worker as their author. Under each panel a line says what closes it: cases kept outside anything the worker's identity can read, no write path from the worker's identity to the oracle, and cases written by the holder, or drafted apart from the work and signed by the holder."}

### Who Holds the Oracle {#sec-7-6-3}

Hide oracle cases, keeping every clause public. Adapting Meyer's rule against hidden clauses, every withheld case tests a line the worker can read [@meyer1992, 41–42]. Custody sits with the signer or a named delegate, excluding the executing worker (Principle 7). <!-- spine --> Cases drafted inside the active working session embed that session's reading even after human sign-off. A case written by the holder, or drafted by a separate agent in an isolated run and then signed, escapes inheriting the worker's session, though ambiguous phrasing can still steer separate runs alike. I hold that the evaluator is the hard part [AUTHOR: approve]. <!-- spine --> Here the oracle serves as that evaluator, built without the worker's help. Checking the oracle itself belongs to Verification.

### Refreshing an Oracle That Has Leaked {#sec-7-6-4}

A leaked case calls for routine maintenance. Move it into the visible suite for feedback, add a fresh hidden case covering that clause, and log the swap on the contract. Fix faulty hidden cases openly. The holder amends the case or clause, signs again, and reruns affected submissions. Suppose a withheld edge case turns up quoted inside documentation your worker generated from a failure trace during troubleshooting. Assign its replacement owner now, before the leak happens.

> **Asset Note.** A signed contract and the oracle that judges it are the first parts of the generator a firm owns. A hidden case that has caught a wrong change keeps judging every later change to that line for as long as it stays hidden. Later stages add workplans, receipts, and eval cases to the same holdings.

<!-- index: Asset Note -->
