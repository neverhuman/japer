## When Generation Becomes Cheap {#sec-1-5}

Dropping the cost of creating code doesn't lower delivery risk. Unverified work piles up straight behind your review and testing gates. <!-- index: validation; bottleneck -->

### Validation Becomes the Constraint {#sec-1-5-1}

When candidate patches turn cheap, review and testing become your binding constraint. Generating a dozen SQL migration variants in seconds delivers zero production value unless a staging replay confirms intact rows and bounded lock duration. <!-- illustrative --> Pharmaceutical chemistry hits the same wall when synthesizing candidate compounds outruns running reliable assays. Addy Osmani flags a parallel split between inexpensive generation and stubborn verification cost [@osmani-agentic-eng]. <!-- X-01 -->

Unverified patch stacks drain reviewer attention faster than one patch already screened by a protected oracle. Every plausible diff forces a reader to re-derive assumptions from scratch unless an automated judge narrows the field first. Throwaway prototypes offer the narrow exception, since formal receipts slow early exploration down, provided discarded sketches stay off your release branch. <!-- index: validation; oracle; throughput -->

### Rejection as the Scarce Resource {#sec-1-5-2}

Fast generation makes accurate rejection scarce. Admitting one subtle production defect costs far more cleanup than discarding a dozen flawed drafts. A legacy planning companion for Jankurai, the reference coding standard, states the rule in five words, writing "The scarce resource is rejection" [@jankurai-language-history-legacy] [A-18]. <!-- R-JK-15 --> Repository checks earn their keep by stopping bad edits before human eyes ever spend time on them.

On order W-17, an agent can draft an alert handler in moments. Rejecting a candidate handler that drops alerts silently under network timeout, or pages operators twice on a rescheduled cutoff, takes reproducible evidence tied to the exact candidate revision. Fast creation without strict rejection turns a coding fleet into a defect multiplier. <!-- index: rejection; Jankurai; W-17 -->

### From Technical Debt to Evidence Debt {#sec-1-5-3}

Ward Cunningham coined the financial debt metaphor in his 1992 report (printed April 1993), writing "Shipping first time code is like going into debt" to describe deliberate initial releases built to learn a domain [@cunningham1992]. <!-- L-68c --> The exact phrase *technical debt* is absent there, and Cunningham meant conscious borrowing rather than sloppy haste [@cunningham1992]. <!-- L-68c --> Agentic throughput introduces a second liability. Here, *evidence debt*{.def} is the missing verification record behind a generated, merged change, with no stored receipt tying a named check and its result to the merged revision. Unlike *comprehension debt*, where you lose track of how running code works, evidence debt hides whether that code ever passed as merged. Chapter 11 builds the receipts that clear evidence debt and treats comprehension debt directly. <!-- spine --> <!-- index: technical debt; evidence debt; comprehension debt; receipt; Cunningham, Ward -->

### Verifiable Work Versus Judgment Work {#sec-1-5-4}

Cheap validation holds only where an independent check separates passing work from failure. *Verifiable work* carries an oracle that grades output without asking the worker, such as a schema suite, a type checker, or a ledger replay. *Judgment work* lacks that oracle, leaving taste, product trade-offs, or unstated customer expectations to decide success. Work with no oracle, judgment-heavy tasks, stands as an open problem that closes only when you add a check the worker cannot edit. <!-- GAP-03 --> The final section turns to dated external benchmark findings across that divide, testing where automated checks reach and where human experts still diverge. <!-- index: verifiable work; judgment work; oracle; GAP-03 -->
