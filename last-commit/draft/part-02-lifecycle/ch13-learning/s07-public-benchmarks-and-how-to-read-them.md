## Public Benchmarks and How to Read Them {#sec-13-7}

External leaderboards compress complex engineering into single numbers that mislead routing calls whenever teams drop their definitions.

### What a Time Horizon Measures {#sec-13-7-1}

Following Kwa and colleagues (2025), a 50% time horizon estimates typical human duration for tasks a model finishes half the time, a 1-of-2 coin flip rather than production reliability [@kwa2025]. <!-- L-91 illustrative --> On November 20, 2026, METR combined `TH1.1` and `TH2` to report 50% time horizons doubling roughly every 3.61 months (95% interval 2.08 to 4.94 months, or 110 days). <!-- X-06 --> It also flagged weaker agent judgment on tasks lacking clear empirical feedback [@metr2026-q4]. <!-- X-06 -->

### Contamination and Saturation {#sec-13-7-2}

Two silent distortions age public suites: contamination leaks test items into training corpora, and saturation compresses top models into ceiling noise. METR noted recent models saturated `TH1.1` enough to lose a well-defined 50% time horizon on it alone, motivating the combined `TH1.1` and `TH2` fit [@metr2026-q4]. <!-- X-06 -->

### Your Suite Outranks Theirs {#sec-13-7-3}

Use maintained public benchmarks strictly as an early pre-filter to narrow six candidate models to two finalists. Route production traffic solely on your own completed work orders scored behind your own harness, canon, and latency caps (for example, 60 past incident bundles). <!-- illustrative --> <!-- index: public benchmarks; time horizon; contamination; saturation -->

> **Questions to Ask.** Before acting on any public benchmark headline:
>
> - How is success defined, and at what reliability bar (a 50% time horizon or production acceptance)? <!-- L-91 -->
> - Which task suites were merged, and are top models already saturating the older set?
> - What uncertainty interval surrounds the headline, and in what unit?
> - What harness, tools, retry cap, and time budget wrapped the model?
> - Are tasks withheld from training corpora behind an access-controlled split?
> - Does the benchmark need judgment without clear empirical feedback, and who graded it? <!-- index: Questions to Ask -->
