## What a Canonical Standard Is {#sec-6-4}

Prose guidelines express preference, and a canon enforces what your repository will merge. In this book, *canon*{.def} means a normative, versioned, tool-enforced standard for how code in a repository is shaped. <!-- spine --> <!-- index: canon -->

### One Obvious Way {#sec-6-4-1}

Tim Peters stated the ethic in the Zen of Python, writing "There should be one\-\- and preferably only one \-\-obvious way to do it." [@peters2004] <!-- L-39 --> That aphorism relied on shared taste across a team. Because an automated run infers convention strictly from neighboring files on disk, a canon turns that preference into a pinned default and blocks any rival pattern from entering the tree. <!-- index: Peters, Tim -->

### Must, Should, May {#sec-6-4-2}

RFC 2119 defines capitalized requirement levels without originating them or endorsing repository canons.[^ch06-bcp14] On SHOULD, it observes "there may exist valid reasons in particular circumstances to ignore a particular item" after weighing implications [@bradner1997, sec. 3]. <!-- L-40 --> Because a worker lacks authority for that weighing, overriding SHOULD requires a dated, human-signed exception. <!-- index: RFC 2119; RFC 8174 -->

### Every Rule Is a Linter, a Test, or a Hook {#sec-6-4-3}

A rule no tool runs is advice. Enforce each check at the cheapest local tool first, then backstop it above the worker's write path where shell flags lose reach. Requiring one owner per path binds once CI blocks any unowned directory. In Figure 6-2, spot the line dividing rungs a worker can edit or bypass from checks enforced against it.

![Figure 6-2. Five places a rule can live, from a sentence in a document to the merge decision, marked by whether a worker can skip or edit each.](../figures/ch06/fig-06-2-where-a-rule-lives.svg){#fig-6-2 alt="A ladder of five rungs. From the bottom: a sentence in a document; an editor or linter warning in the worker's checkout; a hook or local test in the worker's checkout; a required check in continuous integration, defined outside the worker's write path; and the merge decision. The bottom three are bracketed as places the worker can skip or edit. The top two are bracketed as enforced against a worker. An arrow up the side is labeled later in the change."}

### Stable Rule Identifiers and Versions {#sec-6-4-4}

Permanent rule IDs tie findings, exceptions, and changelogs across releases, while a version file names the revision your repository claims. Clustering retries by rule ID reveals where workers repeatedly collide with a constraint. A *conformance level*{.def} measures how far a repository adopts a canon's rules, which we treat as adoption rather than autonomy. <!-- R-JK-04 --> <!-- index: conformance level -->

### Core Versus Profile {#sec-6-4-5}

Core rules apply to any stack, while a *reference profile*{.def} binds one concrete stack as a full conformance example. Separating both lets workers carry uniform core mechanics across repositories and load one set of stack conventions per layer. <!-- index: reference profile --> Figure 6-3 puts one canon on one page, showing Jankurai, the reference coding standard, at pre-1.0 version 0.9.0 [@jankurai-standard]. <!-- R-JK-01 --> It labels its reference stack one profile rather than its core, letting other stacks conform with equivalent evidence.[^ch06-rjk08] <!-- R-JK-08 --> Compare its four quadrants against Table 6-1's inventory. <!-- index: Jankurai -->

![Figure 6-3. Jankurai standard 0.9.0 (May 12, 2026; read December 10, 2026): HL3-or-higher artifacts, rule families, closed decisions, and enforced conformance levels (R-JK-01 to R-JK-07, R-JK-16, R-JK-17).](../figures/ch06/fig-06-3-canon-on-one-page.svg){#fig-6-3 alt="Dated four-panel exhibit with header Jankurai standard 0.9.0, pre-1.0, published May 12, 2026, read at revision c9ad653a1c15 on December 10, 2026. Panel 1, titled What a repository claiming HL3 or higher must carry, lists ten items by role: a short root pointer file, owner map, test map, generated-zones manifest or equivalent, standard-version file, copied or vendored standard, canonical runbook root, CI-produced score file, fast and full validation commands, and an audit on every pull request. Panel 2, titled Which rules hold it, summarizes five sections: 48 stable rule IDs with 044 to 048 advisory and experimental off the hard-cap path; hard size limits including 180 lines for a Markdown agent instruction file; a required twelve-field error contract for every controlled error crossing a boundary; a 39-item failure catalog with hard rules; and short root pointers plus maps replacing prose path lists. Panel 3, titled What a decision can be, lists the closed set pass, review, block, ratchet_fail, release_fail. Panel 4, titled What each conformance level enforces, displays levels HL0 to HL5 using the standard's own level labels with no adoption gloss."}

<!-- R-JK-01 R-JK-02 R-JK-03 R-JK-04 R-JK-05 R-JK-06 R-JK-07 R-JK-16 R-JK-17 -->

Table: Table 6-1. An entropy inventory pairs each variety source with its decision, count, and canonical remedy.

| Source | What a worker must resolve | What to count in the repository | The canon's answer |
|------------|----------------------------|--------------------------------|-------------|
| Languages | Which toolchain and tests apply | Languages in a build or CI lane | One profile, each extra priced |
| Frameworks | Which library does this job | Libraries doing one job | One approved choice, checked |
| Patterns | Which shape to copy | Patterns per concern | One canonical example |
| Layouts | Where a new file goes | Paths with no owner | The owner map |
| Names | Which word means which thing | Terms with two meanings | One checked glossary |
| Duplicated behavior | Which copy is right | Functions computing one result | Merge after recording current behavior, or rename |

[^ch06-bcp14]: RFC 2119 [@bradner1997] and RFC 8174 [@leiba2017] form BCP 14. RFC 2119 section 8 notes it synthesizes earlier RFCs (such as RFC 1122 in October 1989), and section 6 restricts imperatives to interoperation or harm prevention. RFC 8174 makes key words optional and restricts defined meanings to uppercase, so headings stay title case while normative terms print uppercase.
[^ch06-rjk08]: Per its mission document [@jankurai-mission], equivalent evidence covers owner routes, proof receipts, generated-zone evidence, security and user-experience evidence where applicable, repair queues, and merge witnesses.
