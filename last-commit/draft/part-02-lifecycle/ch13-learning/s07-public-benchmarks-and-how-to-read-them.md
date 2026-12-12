## Public Benchmarks and How to Read Them {#sec-13-7}

External leaderboards compress messy software engineering into single scores that mislead routing calls whenever teams drop their definitions. Following Kwa and colleagues (2025), a 50% time horizon estimates typical human duration for tasks a model finishes half the time [@kwa2025]. <!-- L-91 --> That is a 1-of-2 coin flip rather than production reliability [@kwa2025]. <!-- L-91 illustrative --> In November 2026, METR combined `TH1.1` and `TH2` to report 50% time horizons doubling roughly every 3.61 months (95% interval 2.08 to 4.94 months, or 110 days) while flagging weaker judgment on tasks lacking clear empirical feedback [@metr2026-q4]. <!-- X-06 -->

Two silent distortions age public suites fast: contamination leaks test items into training corpora, and saturation compresses top models into ceiling noise. METR noted that recent models saturated `TH1.1` enough to lose a well-defined 50% time horizon on that split alone, driving the combined `TH1.1` and `TH2` fit [@metr2026-q4]. <!-- X-06 -->

Use maintained public benchmarks strictly as an early pre-filter to narrow six candidate models down to two finalists. Route production work solely on your own completed work orders scored behind your own harness, canon, and latency caps, such as 60 past incident bundles. <!-- illustrative --> <!-- index: public benchmarks; time horizon; contamination; saturation -->

> **Questions to Ask.** Before acting on any public benchmark headline:
>
> - How is success defined, and at what reliability bar (a 50% time horizon or production acceptance)? <!-- L-91 -->
> - Which task suites were merged, and are top models already saturating the older set?
> - What uncertainty interval surrounds the headline, and in what unit?
> - What harness, tools, retry cap, and time budget wrapped the model?
> - Are tasks withheld from training corpora behind an access-controlled split?
> - Does the benchmark need judgment without clear empirical feedback, and who graded it? <!-- index: Questions to Ask -->
