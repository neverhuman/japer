## Integration {#sec-2-6}

Integration carries a verified change to the people it was for, and keeps a way to take it back. It receives receipts and a decision from Verification, and hands a release and an observation record to Learning. Whatever this stage lets through, users meet first.

### The Question, What It Produces, How It Fails {#sec-2-6-1}

Did it reach users, and can it be taken back? <!-- spine --> The product is a release and an observation record, and the typical failures are a change merged but not shipped and a change with no way back. <!-- spine --> Take a change merged behind a flag that nobody turns on. The work order reads done, and no user sees anything. Now take a migration that drops a column, where reverting the code does not bring the data back, so the way back had to be built before the merge. A merged change that you cannot see in use, or cannot take back, has not finished this stage. <!-- index: Integration -->

### Admission, Gate, Merge, Release, Deploy {#sec-2-6-2}

The *forge*{.def} is the system of record for changes: where they are admitted, gated, merged, released, and traced. <!-- spine --> Each step is a place where a change can be refused, and a step with no rule for refusing is a step in name only. Admission asks whose change this is, under which contract, and from which worker. The gate runs checks on the revision that will merge. Merge joins the change to the main line, and release builds an artifact. Deploy activates that artifact with its configuration, and a person keeps authority over activation. <!-- spine --> Admission and the gate are this stage's sensors, and the gate depends on admission, because a change you admit with no contract named gives it nothing to check against. <!-- index: forge; admission; gate; release -->

### The Observation Window and the Way Back {#sec-2-6-3}

A *validated outcome*{.def} is a change that reached production, met its contract, and was not reverted or reworked inside its observation window. <!-- spine --> The window is the period you watch before counting a change as validated. Take a change that merges on a Monday, passes every check, and is reverted on Thursday after a failure is traced to it. On Monday you would have called it finished, and inside its window it was never a validated outcome. <!-- index: validated outcome; observation window -->

Forsgren, Humble, and Kim treat failure after a change as expected, "failure is inevitable," and ask how quickly service can be restored [@forsgren2018, 17]. <!-- L-03 --> Their measures come from self-reported surveys, set no window, and have since been renamed and redefined by DORA. <!-- L-03 --> An agent's run ends before the window closes, so restoring service falls to a person who did not write the diff. The way back is part of the release. It counts only after someone has rehearsed it. I consider a change ready to merge when its window is named and its rollback has run. When an effect such as a sent message cannot be reversed, a person's approval replaces the way back. <!-- index: Forsgren, Nicole; way back; rollback -->
