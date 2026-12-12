---
chapter: 6
title: "The Canonical Codebase: Standards, Entropy, and Legacy Code"
part: "part-02-lifecycle"
words_ceiling: 6800
pages: 20
budget_opening: 250
budget_sections: 5170
budget_lab: 250
budget_boxes: 780
budget_closing: 350
status: split
source: "11-part-2-the-lifecycle-in-depth.md"
---

# Chapter 6. The Canonical Codebase: Standards, Entropy, and Legacy Code

Split verbatim from `11-part-2-the-lifecycle-in-depth.md`. Enrichment fills the section files. It does not rewrite this contract.

## Meta

substrate beneath all stages · owns undercurrent: Entropy · depends on: 2, 5 · evidence: R-JK-01 to R-JK-17, R-AD-13, R-JY-11 · author inputs: A-11 · draft: S

## Promise

You will be able to count the variety in your codebase, shape a repository so agents can find owners and proof, and bring legacy code along without stopping delivery.

## The month test

Everyone has written an instructions file. Few have a versioned, tool-enforced standard, an entropy inventory, or a safe first hour for a ten-year-old repository.

## Story beat

The repository stops being a place people remember and becomes a place agents can prove things. The chapter names "human entropy" and says what would show the argument is wrong.

## Thesis box

T-02 (bible, section 5).

## Agent goals

1. Entropy is defined operationally, with observable proxies.
2. The reader understands what makes a standard canonical: normative, versioned, enforced.
3. The machine-readable artifacts are each taught with a minimal example.
4. The language argument is made from proof cost, not taste, and the case for variety is made at full strength.
5. "Score is posture. Witness is decision." is used correctly from here on.
6. The first hour of adoption on legacy code is safe.

## Agent instructions

- This chapter is the first of the three remedies named in Chapter 4, and the substrate drawn beneath the lifecycle figure. Thesis T-02 appears in a Thesis box in the section "What Would Prove This Chapter Wrong".
- Teach the idea of a canon generically, then show Jankurai as one. "Proof" is used only in the standard's sense: repository-local evidence receipts.
- The standard is pre-1.0. Say so wherever its authority is discussed.
- **Causal claims are not established.** That a higher score, fewer languages, or less human entropy improves agent outcomes is a hypothesis with a mechanism and an experiment (E-3). If A-11 is satisfied, print the result with intervals.
- The rubric's scores are, in the paper's words, synthesis scores and not laboratory measurements. Repeat that wherever one appears. The reference profile is one profile (R-JK-08).
- Use entropy as practitioner shorthand. Use Shannon's term only with a sampled distribution and defined alternatives.
- Do not disparage any language or its community.
- Include one conforming change that still violates its contract at run time, and forward to Chapter 11.
- Conformance levels measure adoption of the standard. They are not autonomy levels.
- Characterization before change is the rule for legacy code.

## Opening

S-04.

## Signature exhibit

The canon on one page (artifacts, rule families, decision enum, conformance levels) beside an entropy inventory for one codebase.

## Exhibits

The canon on one page · an entropy inventory · owner map and test map excerpt · the enforcement hierarchy · score against witness.

## The Lab

The W-17 repository gets an owner map, a test map and generated zones. A helper script in a second language is priced and ported. The legacy queue client nobody owns is characterized before any worker touches it. **Artifact:** the canonical repository map, the entropy inventory and one dated exception.

## Budget

Ceiling 6800 words: opening 250 · sections 5170 · the Lab 250 · other boxes 780 · closing elements 350.

The planner may move up to 20% between sections. The chapter total is a ceiling.

## Sections

| File | Section | Words |
|---|---|---:|
| [s01-code-as-habitat.md](s01-code-as-habitat.md) | 6.1 Code as Habitat | 350 |
| [s02-key-engineering-considerations-for-the-codebase.md](s02-key-engineering-considerations-for-the-codebase.md) | 6.2 Key Engineering Considerations for the Codebase | 300 |
| [s03-entropy.md](s03-entropy.md) | 6.3 Entropy | 500 |
| [s04-what-a-canonical-standard-is.md](s04-what-a-canonical-standard-is.md) | 6.4 What a Canonical Standard Is | 500 |
| [s05-the-machine-readable-repository.md](s05-the-machine-readable-repository.md) | 6.5 The Machine-Readable Repository | 620 |
| [s06-languages-as-proof-cost-compression.md](s06-languages-as-proof-cost-compression.md) | 6.6 Languages as Proof-Cost Compression | 450 |
| [s07-one-obvious-way.md](s07-one-obvious-way.md) | 6.7 One Obvious Way | 350 |
| [s08-scoring-and-deciding.md](s08-scoring-and-deciding.md) | 6.8 Scoring and Deciding | 350 |
| [s09-brownfield-bringing-legacy-code-along.md](s09-brownfield-bringing-legacy-code-along.md) | 6.9 Brownfield: Bringing Legacy Code Along | 500 |
| [s10-the-case-for-variety.md](s10-the-case-for-variety.md) | 6.10 The Case for Variety | 350 |
| [s11-what-would-prove-this-chapter-wrong.md](s11-what-would-prove-this-chapter-wrong.md) | 6.11 What Would Prove This Chapter Wrong | 300 |
| [s12-whom-you-ll-work-with.md](s12-whom-you-ll-work-with.md) | 6.12 Whom You'll Work With | 200 |
| [s13-undercurrents-and-their-impact-on-the-codebase.md](s13-undercurrents-and-their-impact-on-the-codebase.md) | 6.13 Undercurrents and Their Impact on the Codebase | 400 |

## Devices

Engine Room: Jankurai, wins and gaps from G-JK, blocker B-05 · Run the Numbers: the marginal cost of one more language across a fleet-month · Questions to Ask before adding a language, framework or pattern · Failure File: a hand-edited generated file · My Advice on language count and where to start · From the Floor: a team that reduced its language count, or one that chose not to.

## Try it

Write an owner map and a test map for one directory. Count the paths with no owner, the paths no test covers, and the languages you would have to explain.

## Human review

A standard maintainer checks every rule ID against the pinned text. A reader from a different stack reads 6.10. No causal claim is printed without A-11.

## Where the human stays

Owning the standard and deciding what variety is worth its price.

## Open problems

GAP-09, GAP-10. Pre-1.0 standard; ten conformance fixtures; static analysis only; no controlled study of conformance or language count against agent outcomes (B-05).

## Half-life

*Durable:* entropy as a cost; ownership; proof routing; enforcement over advice; characterize first. *Perishable:* thresholds, rule counts, which languages win a rubric this year.

## Handoff

The repository can now reject wrong code quickly. Chapter 7 says what right means for one request.

## V4 decision

Cost one repair queue and inspect its false positives.

Cross-check these additional sources against the claims in this chapter before approval. B-01, L-39, L-40, L-42, L-43, R-JK-30, T-01.
