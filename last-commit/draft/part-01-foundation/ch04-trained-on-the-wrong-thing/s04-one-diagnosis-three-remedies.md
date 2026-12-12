## One Diagnosis, Three Remedies {#sec-4-4}

Trace the missing fact to the first place that could preserve it for another worker. A house convention belongs with the code that follows it. Evidence that the right change shipped belongs with the platform that can identify the release. A learned preference requires a collection of accepted examples and a way to judge the model that learns them. Choosing among these remedies changes who owns the repair and how the team can tell whether it helped.

Follow the two arrows into the weights in Figure 4-4. What examples would a change to the code or platform make available for training?

![Figure 4-4. Code, platform, and weights in the proposed remedy order, where training draws on repository conventions and accepted platform traces.](../figures/ch04/fig-04-4-three-remedies.svg){#fig-4-4 alt="One diagnosis covers five mismatches. Three remedy boxes follow from left to right: the code, a canon; the platform, a forge; and the weights, evals, traces and a specialist. An upper arrow takes code in one shape to the weights. A lower arrow takes accepted changes and their traces from the platform to the weights. The suggested order starts with changes that are easier to reverse. Relative costs have not been measured."}

<!-- spine -->

### Reshape the Code: The Canon (Chapter 6) {#sec-4-4-1}

The code remedy puts conventions into a tool-enforced canon. <!-- spine --> Start wherever reviewers keep writing the same comment twice. Define the rule narrowly enough that two engineers agree on every violation, and pair its check with both a failing fixture and a nearby passing fixture so valid code stays permitted. <!-- index: canon -->

Enforcing conventions only through human review taxes every reviewer and forces every fresh worker to rediscover the rule. Moving that check into the repository lets the worker catch its own mistake before handoff. Weigh the rule's maintenance cost against the review minutes it removes.

### Rebuild the Platform: The Forge (Chapter 12) {#sec-4-4-2}

The platform remedy locks admission, gating, merge, release, and provenance inside the forge. <!-- spine --> When a passing receipt still refers to a stale commit rather than the merge candidate, adding stern prose to the contributor guide fixes nothing. Bind every gate verdict directly to the exact candidate digest at admission so any subsequent edit invalidates the old receipt automatically. <!-- index: forge -->

Binding the running release digest lets operations link every post-release incident straight back to the exact revision the gate certified, turning subjective blame into inspectable evidence.

### Retrain the Model: Evals, Traces, and a Specialist (Chapters 13, 14) {#sec-4-4-3}

Once the forge separates validated outcomes from failed attempts, a team can evaluate training a specialist coder. Hold out entire repository families and later time windows under production serving limits so memorization of familiar layouts never masquerades as generalization.

Protocol E-4 defines the 2×2 comparison crossing base and tuned checkpoints across canonical and non-canonical repositories while amortizing training spend across validated work (Appendix C), with multi-GPU training runs still open. <!-- E-4 --> Any cheaper-per-call specialist must beat hosted tiers across full retries, qualification checks, and serving overhead before earning production traffic.

### Why the Order Is Code First {#sec-4-4-4}

In fab engineering, I fix the cheapest, most reversible control surface first, and the same rule governs agentic engineering. A repository check is fast to inspect, easy to reverse, and immediately guides every model tier that enters the tree. Platform changes reshape every order crossing the gate, and fine-tuning commits a team to data curation and ongoing evaluation. Clean code and clean forge traces also feed any future specialist, since training trajectories require a platform that already separates accepted outcomes from noise. Change that order only when the missing fact lives strictly on the platform, such as binding a customer incident to a running release digest.

> **My Advice.** If another model is already qualified, swapping it in is a cheap diagnostic experiment. As of December 2026, I allow one model swap per failure class. <!-- D-17 --> If the exact same failure returns on the new model, stop swapping checkpoints and fix the underlying mismatch in the code, platform, or harness.
