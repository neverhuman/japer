## Key Engineering Considerations for Orchestration {#sec-10-2}

Before launching a second concurrent lane, settle five operational choices separating a governed fleet from noisy terminals.

### Who Is the One Owner of This Fleet? {#sec-10-2-1}

Name one engineer who holds routing policy, spend caps, and the global stop switch so response never stalls when lanes collide overnight. <!-- index: fleet owner; Accountability -->

### Was the Cohort Fixed Before Routing Began? {#sec-10-2-2}

Freeze your parent-order roster, exclusions, and judge rules before dispatching the first worker because post-hoc log filters turn hard failures into hidden omissions. <!-- index: fixed cohort -->

### What Counts as an Objective Failure That Justifies a Stronger Tier? {#sec-10-2-3}

Bind every tier escalation to a recorded check failure such as a broken test, compiler error, or rejected witness, never to impatience or dodging a gate. <!-- index: escalation; objective failure -->

### Which of the Four Meanings of "Completed" Does Each Report Use? {#sec-10-2-4}

Require every status board to distinguish clean exits, green unit tests, lead passes, and changes surviving production so raw activity never poses as shipped value. <!-- index: four meanings of completed -->

### What Does a Validated Outcome Cost, and Which Parts of That Cost Are Unknown? {#sec-10-2-5}

Price tokens, compute, calendar time, and human attention per validated parent order, printing `unknown` beside every missing meter rather than zero. <!-- index: cost per validated outcome -->
