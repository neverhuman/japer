## Designs That Exist Only in Simulation {#sec-16-3}

Cross-domain physical simulators offer a sharp analogy for every software team running synthetic microbenchmarks. When the oracle is external and the control shares the budget, the loop exposes both genuine wins and silent regressions, yet no simulator certifies live behavior. <!-- R-OT-04 R-OT-05 spine --> One physical-design hand-tool track scaled warm-started island search to 296,400 simulation evaluations without an equal-budget random control, a discard log, or a built prototype. <!-- R-OT-04 --> Its unverified geometry scores stay parked in Table 16-3. What earns space here is the pinned repository snapshot in the Failure File below, where binary hard gates rejected an entire wave instead of bending to pass one. <!-- R-OT-02 -->

> **Failure File.**
>
> Viewed as a campaign card, the pinned hand-tool evolution wave from Chapter 15 shows how rigid gates defend a record. <!-- R-OT-02 --> Field one targeted a reproducible design clearing 16 engineering gates and 10 hard proxy gates. <!-- R-OT-02 --> Field two ran those binary checks strictly at screen tier, holding every threshold fixed when scores arrived. <!-- R-OT-02 --> Field six logged 0 of 4 qualifying entries and zero certified designs. <!-- R-OT-02 --> Field seven captured the payoff: every gate stayed intact on an empty wave, and field eight noted that the snapshot made no live merge-readiness assertion. <!-- R-OT-02 -->

The cleared fluid-screen record sharpens the analogy further because it pairs a decisive win beside a decisive defeat across two strictly unpooled lanes. <!-- R-OT-05 -->

1. **Objective and chooser.** Flow-surface optimization inside the author's research group. <!-- R-OT-05 -->
2. **Evaluator and tier.** Computational fluid simulator plus an automated claim audit, screen tier only. <!-- R-OT-05 -->
3. **Algorithm.** Two distinct loops: de novo search in Campaign 1 versus a repaired screening loop in Campaign 2. <!-- R-OT-05 -->
4. **Budget.** Eight registered seed pairs at 768,384 evaluations per arm per seed (Campaign 1) versus ten paired seeds at 450 evaluations per arm per seed (Campaign 2). <!-- R-OT-05 -->
5. **Equal-budget control.** Random search under each campaign's own cap. <!-- R-OT-05 -->
6. **Result.** Unpooled verdicts printed whole. Campaign 1 beat matched random across all 8 of 8 registered seed pairs, ranking feasible designs ahead of infeasible ones. <!-- R-OT-05 --> That yields an exact Dixon and Mood paired sign test of one-sided p = 1/256 (0.0039) and two-sided p = 2/256 (0.0078) [@dixon1946]. <!-- R-OT-05 --> Campaign 2 finished behind random in all 10 of 10 paired seeds (0 of 10 wins), with a mean paired difference of -0.805 score units (-0.804948 exact). <!-- R-OT-05 -->
7. **Discards.** Campaign 2's 0-of-10 loss stays paired beside Campaign 1's 8-of-8 sweep rather than pooled or pruned, as Figure 16-3 shows. <!-- R-OT-05 -->
8. **Status.** Computational screens only, with zero units tested in water and eight seed pairs counted as one campaign. <!-- R-OT-05 -->
9. **Rights.** Internal research-group record held at screen tier ahead of physical testing. <!-- R-OT-05 -->

Why did Campaign 1 run 768,384 evaluations per arm per seed while the repaired Campaign 2 ran 450? <!-- R-OT-05 --> Campaign 1 used a fast, inexpensive de novo screen under a feasible-first rank endpoint that scored hundreds of thousands of candidates per seed. <!-- R-OT-05 --> Campaign 2 replaced that evaluator with a repaired, heavier screening loop capped at 450 evaluations per arm per seed under a final best-score endpoint. <!-- R-OT-05 --> That budget gap, combined with separate seed rosters and distinct endpoints, makes pooling impossible. Each lane answers strictly against its own matched random baseline, and whether the repaired loop would overtake random search at a larger budget stays untested. <!-- R-OT-05 -->

![Figure 16-3. Two non-pooled computational screen campaigns versus equal-budget random control (Campaign 1: 8 of 8 registered pairs at 768,384 evaluations per arm per seed, exact sign test p = 1/256 one-sided, 2/256 two-sided, and Campaign 2: 0 of 10 paired seeds at 450 evaluations per arm per seed, mean difference -0.805 score units), screen tier only.](../figures/ch16/fig-16-3-two-lanes-control.svg){#fig-16-3 alt="A two-panel stacked vector chart separated by a full-width hatched non-pooling barrier banner above a bottom scope strip. Panel A shows Campaign 1, de novo search versus equal-budget random control across 8 registered seed pairs at 768,384 evaluations per arm per seed under a feasible-first rank endpoint, displaying 8 of 8 winning pairs beside the exact Binomial(n = 8, p = 0.5) sign-test null bar chart where k = 8 marks p = 1/256 (0.0039) one-sided and k = 0 or 8 marks p = 2/256 (0.0078) two-sided. The middle banner warns never to pool different seed rosters, budgets (768,384 vs. 450), and endpoints, and states computational screens only. Panel B shows Campaign 2, repaired screen versus equal-budget random control across 10 paired seeds at 450 evaluations per arm per seed under the final best screen score endpoint, displaying 0 of 10 wins (10 of 10 losses) beside a horizontal bar extending from 0.0 to -0.804948, labeled -0.805 score units."}

> **Run the Numbers.**
>
> Verify Campaign 1's 8-of-8 sweep with Dixon and Mood's 1946 sign test [@dixon1946]. <!-- R-OT-05 --> If search and random tie under the 768,384-evaluation screen, each independent pair wins with probability 0.5. <!-- R-OT-05 --> Winning all 8 pairs has one-sided probability (1/2)^8 = 1/256 (0.0039) and two-sided tail probability 2/256 = 1/128 (0.0078). <!-- R-OT-05 --> Four facts sit outside 1/256: gain magnitude, seed independence, physical water behavior, and Campaign 2's separate 0-of-10 loss (mean -0.805 score units at 450 evaluations per arm), kept strictly unpooled. <!-- R-OT-05 -->

Every optimizer exploits flaws inside its simulator right beside the physics or software model you trust. <!-- spine --> Jakobi, Husbands, and Harvey named that drop the *reality gap*{.def} after evolved robot controllers failed on physical hardware [@jakobi1995]. <!-- spine --> Software teams hit the same gap whenever synthetic microbenchmarks diverge from production tail latency. Marking a card *computational only* obliges you to name the skipped target-world test and cap field eight at screen nouns (Table 16-2). <!-- B-13 --> <!-- index: reality gap; computational only; sign test; warm start; Failure File; Run the Numbers -->

Table: Table 16-2. Evaluator tiers, claim rules, and the strongest noun permitted in field eight.

| Tier (field 2) | What ran | Allowed noun | Barred noun | To move up |
| ------------------ | ---------------------- | ------------------------- | --------------------- | ---------------------------- |
| Screen | Proxy or simulation | Screen candidate | Certified product | Run report or sealed panel |
| Report | Held-out benchmark | Benchmark result | Field-tested design | Test physical or live use |
| Physical | Fabricated live trial | Tested physical artifact | Fleet rollout claim | Replicate across conditions |
| Held or uncleared | Pending clearance or replay | Held slot | Unverified private score | Close clearance and replay |
