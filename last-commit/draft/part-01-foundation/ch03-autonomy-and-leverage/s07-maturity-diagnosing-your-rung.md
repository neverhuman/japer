## Maturity: Diagnosing Your Rung {#sec-3-7}

Choose one class of work over a declared window. Ask its reviewer to produce the object they last signed off. If people inspect diffs for some orders and outcome records for others, start separate rows for those classes.

### Assisting, Delegating, Manufacturing, Compounding {#sec-3-7-1}

A team assisting a writer inspects the proposed diff. A team delegating a repair leaves the worker alone and judges its task result. Manufacturing puts a plan, merges and checks under human review while workers carry out its leaves. A claim of compounding asks for a measurement showing how the system improved and what the improvement cost. <!-- spine -->

Read against the ladder, assisting is the first zero, delegating the second, manufacturing the third and fourth, and compounding the fifth. The zeros are the model's label for a rung, and the scorecard's count is what a team got, so a count far below the label is a finding to report.

The same team can delegate repairs to command examples and still handle changes to compatibility policy by hand. That distinction determines which work can benefit from another worker and which work needs a clearer contract first.

### Why Skipping a Rung Fails {#sec-3-7-2}

Suppose a team hands a multi-file backlog to a parallel planner before any single worker has cleared an independent check end to end. The planner fans a schema migration out across workers whose local unit tests all turn green, yet none compares migrated rows against the source table. Before scaling a fleet plan, qualify one worker on a complete migration including reconciliation. <!-- illustrative -->

Writing about software-process maturity, Paulk and colleagues observed that "Skipping levels is counterproductive because each level forms a necessary foundation" [@paulk1993, 25]. <!-- L-18 --> They also allowed that an organization can benefit from testing an individual practice from a higher level [@paulk1993, 25]. <!-- L-18 --> Piloting a higher-rung practice generates useful data, while claiming that rung requires showing which inspection duty your team safely handed over.

> **Questions to Ask.** Before answering which rung your team occupies, ask: <!-- index: Questions to Ask -->
>
> - Which class of work, and which dates, does the answer cover?
> - Does the numerator count validated outcomes or only activity?
> - Whose hours of attention are in the denominator, and who logged them?
> - What is the baseline, and was it counted on the same class, the same way?
> - Who judged the outcomes, and was it the worker's own check?
> - Which companions read unknown, and what would make each known?
> - What does a person still inspect, and could a machine check it?

### The Worksheet {#sec-3-7-3}

The *autonomy scorecard*{.def} states one class of work over one window, cell by cell. Table 3-1 lists the cells. Write unknown beside a missing entry and name the record that could fill it. The final row asks what attention the work requires even if avoidable overhead disappears. The hours already spent belong in their own row. Appendix A holds a blank copy. <!-- index: autonomy scorecard -->

Table: Table 3-1. The autonomy scorecard for one class of work.

| Cell | What it records |
|-----------------------|-------------------------------------------------------------------------|
| Class and window | One declared class of work and the dates it covers, from intake to operation |
| Validated outcomes | Changes that reached production, met their contract, and survived the observation window, with pending kept apart |
| Attention hours | All attention charged to the cohort through the cutoff, including failed, declined and pending work and its share of operating labor |
| Baseline | What the work is compared with, and whether it was counted on the same class, the same way |
| Judge | Who decided each outcome was validated |
| Coverage | How many of the class's orders the claim covers, out of how many arrived |
| Declined orders | Orders turned away before work began, and by whom |
| Excluded risk classes | Kinds of order kept out of the claim, and why |
| Operating labor | Hours people spent keeping the system itself running |
| Later failures | Reverts, rework, and incidents traced to an outcome inside its window |
| Kept by people | What to build, the limits, release activation, and the stop control |
| h, ceiling, and rung | The estimated share a person cannot hand off, its ceiling, and the rung, named by the object inspected |

> **The Lab (constructed).** With contract W-17 in hand, the product owner and the operator write down what "100%" would mean for export-tooling orders like this one. <!-- lab illustrative -->
>
> The class runs from intake to operation. The team will observe a released change for fourteen nightly cycles. <!-- lab illustrative --> The product owner will judge whether each order has met its contract. <!-- lab --> Any order that would change the queue falls outside the class because the queue is read-only to the service. <!-- lab --> People keep the objective, the limits, release activation and the stop control. <!-- lab -->
>
> The remaining entries need records. To count validated outcomes the operator will need the release and its window record. <!-- lab --> An intake log will distinguish orders accepted from orders declined. <!-- lab --> The attention log will separate operating labor from the work of answering stops and judging changes. <!-- lab --> A baseline requires earlier orders counted by the same rule. <!-- lab --> Later failures are unknown because nothing has shipped. <!-- lab --> Estimating the attention floor will require seeing which decisions a person must still make. <!-- lab --> Four cells contain declarations and eight are unknown. <!-- lab illustrative -->
>
> **Artifact:** the intake-to-operation autonomy scorecard for export-tooling orders like W-17, most cells unknown, each with the record that would fill it. <!-- lab --> <!-- index: The Lab; autonomy scorecard -->
