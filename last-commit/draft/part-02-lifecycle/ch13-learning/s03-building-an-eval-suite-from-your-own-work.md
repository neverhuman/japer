## Building an Eval Suite from Your Own Work {#sec-13-3}

Completed work orders already carry the repo conventions, coupling, and malformed inputs that break agents in production.

### Completed Orders as Cases {#sec-13-3-1}

An *eval suite*{.def} is a versioned collection of tasks built from real work orders, each paired with frozen inputs, an isolated environment, and a grader that scores candidate setups against the same contract. Synthetic toy prompts strip away the awkward cross-module dependencies where real defects hide. When a rate-limiter backoff bug escapes and gets fixed, turn it into a reusable case by pinning the parent commit, mock clock seed, burst request payload, and retry-after assertion. Two limits still apply. Past work orders trail greenfield workflows your fleet hasn't attempted yet, and snapshotting outputs cleared by a weak older check bakes false green straight into the suite.

### Hidden and Visible Splits {#sec-13-3-2}

Keeping evaluation fixtures inside the working repository turns a test into an open-book lookup. Divide cases by access control instead. A *hidden split*{.def} is the access-controlled partition of an eval suite withheld from agents and harness engineers during development and run only when deciding whether a change advances. That boundary extends Chapter 7's protected oracle from one contract check to an entire regression suite. Place the standard rate-limiter burst case in the visible split so builders can inspect traces and debug failures. Withhold a jitter-overflow variant on a separate endpoint family inside an external repository outside every worker's read grant.

### Keeping It from Leaking {#sec-13-3-3}

Leakage sneaks in through ordinary developer plumbing. Truncate repository history at the parent commit SHA so a worker tool call can't inspect the merged fix or post-merge comments via Git history. Block trace ingestion jobs from copying hidden fixtures into shared retrieval indexes or chat archives, returning verdict digests instead of raw failing payloads from promotion runs. Access control limits routine exposure without blocking every leak. Figure 13-2 maps the intake gate, split wall, and one-way demotion path that moves any suspected leaked case into the visible split while fresh work orders replenish the hidden partition. <!-- index: eval suite; hidden split; visible split; leakage; protected oracle -->

![Figure 13-2. Flow from completed work orders to visible development splits and access-controlled hidden splits.](../figures/ch13/fig-13-2-eval-from-work.svg){#fig-13-2 alt="A left-to-right flow diagram. On the left, two stacked boxes labeled Completed work orders and Escaped defects feed arrows into a box labeled Rights and schema screen, then into a box labeled Frozen eval case containing input snapshot, isolated environment, and grader. A fork sends frozen cases into two right-hand boxes separated by a thick dashed line labeled Access boundary, worker cannot read or edit. The upper shaded box, labeled Visible split, serves debugging and sends a dashed arrow labeled saturated or obsolete to a box labeled Retired archive. The lower box, outlined heavily with a square H badge and labeled Hidden split, runs promotion checks only and sends a dashed upward arrow labeled on suspected leak, demote to the Visible split while receiving a dashed inflow labeled fresh work orders."}
