## Public Benchmarks and How to Read Them {#sec-13-7}

External leaderboards compress intricate engineering work into tidy numbers that mislead promotion calls whenever teams strip away their scope.

### What a Time Horizon Measures {#sec-13-7-1}

Define the metric before reading any horizon figure. Following Kwa and colleagues (2025), a 50% time horizon estimates typical human completion duration for tasks an AI system finishes half the time, though not every item carries direct human timing [@kwa2025]. <!-- L-91 --> Passing 1 of 2 tasks is a coin flip. <!-- illustrative --> In its November 20, 2026 update (linking in a footnote to its March 19, 2025 post on Kwa and colleagues), METR fits combined `TH1.1` and `TH2` suites and reports 50% time horizons doubling roughly every 3.61 months (95% interval 2.08 to 4.94 months), restated as 110 days with no day interval [@metr2026-q4]. <!-- X-06 --> On METR's tasks requiring choices without clear empirical feedback, agents appear to have worse judgment than human experts [@metr2026-q4]. <!-- X-06 -->

### Contamination and Saturation {#sec-13-7-2}

Two quiet distortions age every public benchmark. Contamination occurs when published tasks leak into training corpora, turning novel reasoning tests into memory recall. Saturation hits when strong models clear most scored items, compressing meaningful gaps into ceiling noise. METR notes in footnote 1 that recent models lack a well-defined 50% time horizon on `TH1.1` alone after saturating many tasks, explaining the combined `TH1.1` and `TH2` fit [@metr2026-q4]. <!-- X-06 --> Check suite versions whenever headlines jump.

### Your Suite Outranks Theirs {#sec-13-7-3}

Public benchmarks stay useful when kept in their lane. Before you accumulate completed work orders, a maintained external suite with intervals and active rotation beats ad-hoc demos as a coarse pre-filter. Screening models for an incident-triage summarizer works like that. A leaderboard trims six candidates to two finalists, then production routing waits until both run behind your tool wrappers on 60 past incident bundles scored for severity and citations. <!-- illustrative --> Public suites omit your canon, private APIs, latency cap, and error asymmetry. Put every claim through these checks. <!-- index: public benchmarks; time horizon; contamination; saturation -->

> **Questions to Ask.** Before acting on any public benchmark claim:
>
> - How is success defined, and at what reliability threshold (a 50% time horizon, or production acceptance)? <!-- L-91 -->
> - Which task suites were combined, and are recent models already saturating the older subset?
> - What is the uncertainty interval around the headline, and in what unit did the source compute it?
> - What harness, retry budget, tools, and time limit wrapped the model during the run?
> - Are benchmark tasks excluded from training data and withheld behind a split the candidate never saw?
> - Does the task set require judgment without empirical feedback, and who graded those outputs? <!-- index: Questions to Ask -->
