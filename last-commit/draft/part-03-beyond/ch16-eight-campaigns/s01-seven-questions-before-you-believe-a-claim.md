## Seven Questions Before You Believe a Claim {#sec-16-1}

Before you trust a headline gain from any automated search, pass that claim through seven gates. <!-- spine --> Skip one gate, and you let variance masquerade as product reliability.

### Who Chose the Objective? {#sec-16-1-1}

An optimization loop proposes candidates at high speed, yet a named person owns the objective because software carries zero risk appetite or legal authority. <!-- spine --> Always ask whose metric won when two engineering goals clashed inside the reward function. Picture a compiler pass-ordering search that cuts median latency while sharply expanding binary footprint, driven by an anonymous weighting script whose author left months earlier. <!-- illustrative --> Unassigned weights quietly convert accidental tuning quirks into silent product policy.

### What Judged It, and at What Tier? {#sec-16-1-2}

Check the evaluator second, using the three-tier order (screen, report, physical) established in Chapter 15. <!-- spine --> Your evaluator's tier caps the strongest noun a claim may earn, because proxy checks skip manufacturing tolerances and live couplings. <!-- spine --> Compare an antenna-gain solver running on a coarse mesh against milled brass tested inside an anechoic chamber. <!-- illustrative --> Both readings guide real engineering work, yet only the chamber measures fabricated hardware under physical coupling.

### What Was the Budget, and What Did Random Search Do with the Same One? {#sec-16-1-3}

Compute turns random noise into apparent brilliance, so every claimed gain needs its exact evaluation budget paired beside an equal-budget random baseline. <!-- spine --> In 2012, James Bergstra and Yoshua Bengio showed that random hyper-parameter search matched manual plus grid search on four of seven deep belief network datasets and beat it on one [@bergstra2012]. <!-- spine --> Their result sets a serious baseline instead of asserting that adaptive loops lose in general. Across the carried fluid-screen records, Campaign 1's de novo search swept all 8 registered pairs (768,384 evaluations per arm per seed) against matched random search, whereas Campaign 2's repaired screen dropped all 10 paired trials (450 evaluations per arm per seed), keeping both verdicts unpooled at screen tier. <!-- R-OT-05 -->

### What Was Discarded? {#sec-16-1-4}

Printing only the winning curve exaggerates reliability, because discard volume exposes selection pressure and near-miss defects. <!-- B-13 --> Suppose a query-index tuner outputs one fast plan after rejecting four hundred plans that timed out under lock contention. <!-- illustrative --> Without the failure pile, you can't gauge fragility.

### What Is the Status Today, and Who Holds the Rights? {#sec-16-1-5}

Frozen snapshots expire whenever operating constraints shift, and uncleared artifacts stay parked off the shipping line. <!-- spine --> Blocking clearances still gate status updates, private datasets, and project names across these records [A-20] [A-08] [A-21] [A-18]. <!-- spine --> Engineers sometimes worry that seven checks slow early prototyping, so save full filing for when a result crosses a team or customer boundary across drug hits, ad-bidding rules, or chip placement. Trace Figure 16-2 left to right to follow each missing-answer exit. <!-- spine --> <!-- index: seven questions; equal-budget control; evaluator tier; Questions to Ask -->

![Figure 16-2. The seven claim-sorting questions mapped onto fields one through nine of the campaign card, with the missing-answer exit beneath each gate.](../figures/ch16/fig-16-2-seven-questions-gate.svg){#fig-16-2 alt="Seven numbered boxes in a horizontal row labeled Q1 Chooser, Q2 Evaluator, Q3 Tier, Q4 Budget, Q5 Control, Q6 Discards, and Q7 Status and rights, linked left to right by solid forward arrows. Beneath each box, a dashed downward arrow points to a gray stop tag showing the gap left when that question has no answer: No objective, No judge, No noun cap, Unbounded cost, No baseline, Survivor bias, and Hold or blank. Brackets below link the seven questions to nine labeled slots representing fields F1 through F9 of the campaign card."}

> **Questions to Ask.**
>
> - Who chose the objective, and which named owner signed its trade-offs instead of leaving an anonymous reward script in charge?
> - What judged the candidates, and does that automated oracle sit apart from the generator?
> - At what tier (screen, report, or physical) did the evaluator run?
> - What exact budget of evaluations, wall time, or hardware paid for the search?
> - What did random search achieve with that exact same budget?
> - What was discarded, including rejection counts and dominant failure modes beside the winner?
> - What is the status today, and who holds the data, ethics, and rights clearances?
