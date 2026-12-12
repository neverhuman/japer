## Maturity: Diagnosing Your Rung {#sec-3-7}

Diagnose your team's rung on one declared class of work over one fixed window by asking reviewers to put the last artifact they approved on the table. When engineers inspect line diffs for billing migrations while trusting task receipts for routine validators, track those two classes on separate scorecard rows.

Four operational postures map cleanly onto the validation stack. Teams *assisting* an engineer still inspect every proposed diff. Teams *delegating* leave a single worker alone inside a harness and judge its task result. Teams *manufacturing* govern workplans, merges, and protected checks while parallel workers execute isolated leaves. Teams claiming *compounding* back it with before-and-after measurements showing how retained evals or canon rules cut attention cost net of maintenance. <!-- spine --> Read against the capability model, assisting aligns with the first zero, delegating with the second, manufacturing with the third and fourth, and compounding with the fifth. Because the zeros are model ceilings while your scorecard holds observed counts, an observed ratio far below your rung's ceiling is a diagnostic finding rather than a failure to hide.

Skipping a rung fails predictably. Handing a multi-file schema migration to a parallel fleet before a single worker has cleared an independent row-integrity check end to end distributes unverified patches across more branches. <!-- illustrative --> Writing about software-process maturity, Paulk and colleagues noted that "Skipping levels is counterproductive because each level forms a necessary foundation," while allowing teams to pilot an individual higher-level practice carefully [@paulk1993, 25]. <!-- L-18 --> Piloting parallel planning generates useful data, yet claiming that rung requires demonstrating which manual inspection step your team safely retired.

> **Questions to Ask.** Before answering which rung your team occupies, ask: <!-- index: Questions to Ask -->
>
> - Which class of work, and which dates, does the answer cover?
> - Does the numerator count validated outcomes or only activity?
> - Whose hours of attention are in the denominator, and who logged them?
> - What is the baseline, and was it counted on the same class, the same way?
> - Who judged the outcomes, and was it the worker's own check?
> - Which companions read unknown, and what would make each known?
> - What does a person still inspect, and could a machine check it?

The *autonomy scorecard*{.def} captures one declared work class and window cell by cell (Table 3-1, with a blank printable worksheet in Appendix A). Write `unknown` beside any missing cell and name the exact log or check required to fill it. Keep the bottom serial-floor row separate from observed attention hours so you never confuse avoidable overhead with irreducible human decisions. <!-- index: autonomy scorecard -->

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
