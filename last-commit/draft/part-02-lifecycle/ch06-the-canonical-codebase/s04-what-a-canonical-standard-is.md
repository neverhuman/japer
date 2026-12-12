## What a Canonical Standard Is {#sec-6-4}

Prose guidelines state preference, while a canon enforces what your repository will merge. In this book, *canon*{.def} means a normative, versioned, tool-enforced standard for how code in a repository is shaped. <!-- spine --> <!-- index: canon -->

### One Obvious Way {#sec-6-4-1}

Tim Peters captured the ethic in the Zen of Python: "There should be one-- and preferably only one --obvious way to do it." [@peters2004] <!-- L-39 --> That maxim leaned on shared human taste. Because a stateless worker infers convention strictly from neighboring files on disk, a canon pins one default and blocks rival patterns from entering the tree. <!-- index: Peters, Tim -->

### Must, Should, May {#sec-6-4-2}

RFC 2119 formalizes requirement levels without prescribing repository standards.[^ch06-bcp14] On SHOULD, it notes "there may exist valid reasons in particular circumstances to ignore a particular item" after weighing tradeoffs [@bradner1997, sec. 3]. <!-- L-40 --> Workers lack authority for that weighing, so overriding SHOULD requires a dated, human-signed exception. <!-- index: RFC 2119; RFC 8174 -->

### Every Rule Is a Linter, a Test, or a Hook {#sec-6-4-3}

A rule no tool runs is advice. Enforce each check locally first, then backstop it in CI outside the worker's write path. Figure 6-2 draws the line between rungs a worker can edit or bypass and gates enforced against it.

![Figure 6-2. Five places a rule can live, from a sentence in a document to the merge decision, marked by whether a worker can skip or edit each.](../figures/ch06/fig-06-2-where-a-rule-lives.svg){#fig-6-2 alt="A ladder of five rungs from a sentence in a document through an editor or linter warning, a local hook or test, a required CI check outside the worker's write path, and the merge decision, separating rungs a worker can skip or edit from gates enforced against it."}

### Stable Rule Identifiers and Versions {#sec-6-4-4}

Permanent rule IDs tie findings and exceptions across upgrades, while a version file pins the standard revision your tree claims. Grouping retries by rule ID exposes recurring friction. A *conformance level*{.def} tracks structural adoption of a canon's rules, distinct from autonomy. <!-- R-JK-04 --> <!-- index: conformance level -->

The standard and the executable have their own version histories. Figure 6-3 describes the May 2026 standard. <!-- R-JK-01 --> The [public auditor release](https://api.github.com/repositories/1235920841/releases/tags/v1.7.6) identifies version 1.7.6 and a default score floor of 85. <!-- R-JK-01 --> Its linked rule catalog specifies the rules for that build. An organization can choose a different floor; a point lost in either policy still needs a named repair.

### Core Versus Profile {#sec-6-4-5}

Core rules apply on any stack, while a *reference profile*{.def} binds one concrete stack as a full example. <!-- index: reference profile --> Figure 6-3 summarizes Jankurai 0.9.0 [@jankurai-standard], which treats its reference stack as a profile so other stacks conform with equivalent evidence.[^ch06-rjk08] <!-- R-JK-01 R-JK-08 --> Match its quadrants against Table 6-1. <!-- index: Jankurai -->

![Figure 6-3. Jankurai standard 0.9.0 (May 12, 2026, reviewed December 10, 2026): core artifacts, rule families, closed decisions, and conformance levels.](../figures/ch06/fig-06-3-canon-on-one-page.svg){#fig-6-3 alt="Dated four-panel exhibit for Jankurai standard 0.9.0, published May 12, 2026 and reviewed December 10, 2026, summarizing ten required HL3 artifacts, five rule families across 48 stable rule IDs, the five-value closed decision set, and conformance levels HL0 to HL5."}

<!-- R-JK-01 R-JK-02 R-JK-03 R-JK-04 R-JK-05 R-JK-06 R-JK-07 R-JK-16 R-JK-17 -->

Table: Table 6-1. An entropy inventory pairs each variety source with its decision, count, and canonical remedy.

| Source | What a worker must resolve | What to count in the repository | The canon's answer |
|------------|----------------------------|--------------------------------|-------------|
| Languages | Which toolchain and tests apply | Languages in a build or CI lane | One profile, each extra priced |
| Frameworks | Which library does this job | Libraries doing one job | One approved choice, checked |
| Patterns | Which shape to copy | Patterns per concern | One canonical example |
| Layouts | Where a new file goes | Paths with no owner | The owner map |
| Names | Which word means which thing | Terms with two meanings | One checked glossary |
| Duplicated behavior | Which copy is right | Functions computing one result | Record current behavior, then merge or rename |

[^ch06-bcp14]: RFC 2119 [@bradner1997] and RFC 8174 [@leiba2017] form BCP 14, restricting normative key-word meanings to uppercase.
[^ch06-rjk08]: Per its mission document [@jankurai-mission], equivalent evidence covers owner routes, proof receipts, generated-zone checks, security and UX evidence, repair queues, and merge witnesses.
