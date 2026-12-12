## Entropy {#sec-6-3}

Before writing a line, a worker chooses among the ways your codebase already handles that task, and you can count those branches.

### The Variety an Agent Must Resolve Before It Can Act {#sec-6-3-1}

Here, *entropy*{.def} means the variety an agent must resolve before it can act. <!-- spine --> Belady and Lehman stated the structural law in 1976: "The entropy of a system (its unstructuredness) increases with time" [@belady1976, 228]. <!-- L-43 --> Unstructuredness climbs unless deliberate work holds it down [@belady1976, 228]. <!-- L-43 --> We track live forks an agent settles on entry, and ratchets block new ones on every patch. <!-- index: entropy; Belady, Laszlo A.; Lehman, Meir M. -->

### Sources: Languages, Frameworks, Patterns, Layouts, Names, Duplicated Behavior {#sec-6-3-2}

Six sources create entry friction: extra languages, rival frameworks, competing patterns, uneven layouts, overloaded names, and duplicated logic. On W-17, suppose two helpers check export lateness, one testing job finish and the other customer arrival. A teammate asks which applies. An agent grabs whichever file loads first and keeps coding.

### Human Entropy: Habit, Preference, History {#sec-6-3-3}

*Human entropy*{.def} is variety inherited from habit, preference, and history. <!-- spine --> Old naming conventions linger in one package, a favored library sits in another, and a stalled migration splits error handling in two. Institutional memory hides the dead half from veterans, yet nothing on disk warns a fresh session. <!-- index: human entropy -->

### Observable Proxies: Paths Inspected, Choices Offered, Disagreement, Tokens {#sec-6-3-4}

Measure entropy two ways. An *entropy inventory*{.def} maps each source to its count and canonical rule (Table 6-1). Four live proxies track pre-edit friction: paths read, options offered, diff disagreement across runs, and pre-edit tokens. Hand one work order to several isolated workers tomorrow and count how many competing patterns appear. <!-- index: entropy inventory -->

### Why Agents Pay More for It than People Do {#sec-6-3-5}

Stateless resets trigger the tax,[^ch06-ch4-entropy] and parallel runs amplify it. Concurrent workers hitting one fork merge opposite styles, turning both into live precedent for tomorrow's fleet. Section 6.11 tests directly whether cutting that loop lifts pass rates.

[^ch06-ch4-entropy]: See Chapter 4 for why stateless workers reset between sessions and miss unrecorded conventions.
