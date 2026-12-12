## Moving Up the Validation Stack {#sec-3-5}

Ask the person who last accepted a repair to put the object they inspected on the table. A diff, the transcript of an installation, and the test that judges that transcript put different demands on their attention.

### From Characters to Diffs to Task Results {#sec-3-5-1}

The *validation stack*{.def} is what a person inspects, from lowest to highest: characters, diffs, task results, plans and merges, checks, evaluators, objectives. <!-- spine --> At the keyboard a maintainer changes a command and watches the result. With assistance the maintainer reads the proposed change. With delegation the question becomes what the recorded result establishes about a reader starting from a clean installation. The worker might have run the command in an environment that already contained the dependency the guide forgot. Finding that condition in the test setup can matter more than reading the spelling of the command. <!-- index: validation stack -->

### To Plans and Merges; to Checks; to Evaluators {#sec-3-5-2}

When several leaves share a contract, the plan itself deserves inspection. A writer may update the guide while a second writer updates a fixture built from the same mistaken assumption. Both can produce patches that look right in isolation. Examine what the integration check will compare against an independent reference. The team maintains that reference and pays for the attention required to keep it trustworthy.

Figure 3-4 follows the reviewer's attention from an individual change to the criteria used to judge many changes.

![Figure 3-4. The validation stack: what a person inspects at each rung, from characters to objectives.](../figures/ch03/fig-03-4-validation-stack.svg){#fig-3-4 alt="A vertical stack of seven equal horizontal bars showing what a person inspects, rising from Characters at the bottom to Objectives and taste at the top. A vertical axis beside the stack connects seven markers indicating the matching rung of the Six Zeros model: Characters at 1x Craft (filled black circle, baseline); Diffs at 10x Assistance (filled teal square, mixed evidence); Task results at 100x Delegation (filled teal square, evidence on verifiable work); Plans and merges at 1,000x Parallelism (half-filled teal square, partial evidence); Checks at 10,000x Self-verification (half-filled teal square, partial or thin evidence); Evaluators at 100,000x Self-improvement (hollow circle, projection, dashed bar); Objectives and taste at 1,000,000x Invention peak (hollow circle, projection, dashed bar). Each bar carries a one-phrase horizontal summary. A footer notes the validation bound (leverage cannot exceed 1/h) and states that the rung exponents are a model."}

An evaluator takes this question a step further. If several candidate repairs receive scores, test whether the scoring procedure rewards a candidate that merely avoids the difficult case. A reviewer can learn that by designing a deliberately unhelpful candidate and inspecting the reasons it scored well. Discovering a bad incentive here saves the cost of reading a pile of polished, unhelpful repairs.

### Objectives and Taste {#sec-3-5-3}

Suppose a search ranks database indexes by read latency on a replay of yesterday's queries. If the winner adds an index for every slow read, the answers may be correct and the read suite fast. What happens when the service has to write? Before keeping the winner, replay the write workload against the candidate schema. The person who owns the service must decide how much write latency and storage the read improvement is worth. Which winning index would you refuse, and why? Your answer belongs in the next objective. <!-- illustrative -->
