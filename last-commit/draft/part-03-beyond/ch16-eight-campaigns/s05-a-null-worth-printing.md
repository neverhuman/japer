## A Null Worth Printing {#sec-16-5}

A bounded search that spends its full budget and retains the starting baseline earns the same prominence as any win. <!-- R-OT-06 -->

### Three Hundred Fifty-Six Formulas and No Winner {#sec-16-5-1}

A *held negative result*{.def} is a bounded search whose interval crosses its comparator and keeps the baseline, logged with its exact denominator instead of dropped or coded zero. <!-- spine --> The 356-formula feature-search run gives you a complete nine-field null card. <!-- R-OT-06 -->

1. **Objective and chooser.** Automated feature synthesis on a synthetic tabular task inside the research group. <!-- R-OT-06 -->
2. **Evaluator and tier.** Screen-tier ROC-AUC difference from the incumbent baseline. <!-- R-OT-06 -->
3. **Algorithm.** Bounded symbolic formula search. <!-- R-OT-06 -->
4. **Budget.** Exactly 356 candidate formulas evaluated end to end. <!-- R-OT-06 -->
5. **Equal-budget control.** The incumbent baseline feature set. <!-- R-OT-06 -->
6. **Result.** Difference-from-baseline ROC-AUC intervals crossed zero across the suite, accompanied by two validation reversals, so the team retained the baseline. <!-- R-OT-06 -->
7. **Discards.** All 356 candidate formulas rejected and archived. <!-- R-OT-06 -->
8. **Status.** Completed held negative result at screen tier. <!-- R-OT-06 -->
9. **Rights.** Internal research-group record, with underlying row counts held pending release review. <!-- R-OT-06 -->

### Why the Baseline Was Kept {#sec-16-5-2}

Keeping the incumbent baseline saves engineering time immediately because adopting a noisy winner adds maintenance debt for unsupported lift. <!-- spine --> Suppressing flat runs creates the *file drawer problem*{.def}, named by Robert Rosenthal in 1979 (after Theodore Sterling's 1959 journal-bias study), where buried nulls distort every downstream decision [@rosenthal1979]. <!-- spine --> Separate three distinct states on every ledger: a completed null, a literal zero score, and an uncleared blank slot. <!-- R-OT-06 --> If your organization rewards only wins, filing 356 rejections feels slow. <!-- R-OT-06 --> Skip that card, and another engineer will spend the same compute next quarter rediscovering the exact same dead end. <!-- R-OT-06 --> <!-- index: held negative result; file drawer problem -->
