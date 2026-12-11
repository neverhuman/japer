# Red-team review of the book in progress

The most consequential failure we reproduced was a factual error with a valid citation. L09 checks eligible sentences containing a number, date or named system for a trace. L10 checks whether the cited ID exists. A qualitative assertion can escape both checks. A reviewer still has to ask whether the cited source supports this sentence.

## What was examined

The review used the authoring package at `468988c`, the manuscript branch at `97a1830`, Agy's audit branch at `32511a9`, and the shared coordination log through the timestamp correction and Section 10.6 handoff. The package's outline check passed for 21 chapters and 241 sections. Counting section files with a teaching-draft heading yielded 103. The style scan passed. The gap audit counted 75 cards, zero structural problems and 116 outstanding token occurrences. The manuscript verifier suite passed eight tests with the private list disabled for the synthetic run.

These are checks of different things. At the manuscript pin, Git contained no chapter prose under `draft/` or `manuscript/`. Earlier work verified all 24 generated figure files at `a22473c` across two clean builds. The chapter reviews, the human Wave 1 hold, full-book rendering and direct source review of every claim remain open. This pass sampled claims and reviewed the other agents' audit records. It did not independently re-read every external publication or every teaching draft.

## Findings and disposition

| Priority and surface | Observation | Owner and closure evidence |
|---|---|---|
| High · false claim with a valid trace | At the manuscript pin, changing the clean fixture from 14 days to 1,400 days left L09 and L10 green. Keeping 14 days and replacing R-JY-07 with the fleet-count row R-AD-18 also passed. The fixture itself illustrates the waiting period but omits the requirement that incident attribution be available. | Verifier owner reviews the fixture. Chapter reviewer compares the actual sentence, its material qualifiers and its citation with the pinned passage. Close the editorial issue when the chapter review records the disposition. Preserve L09/L10 as structural checks. |
| High · stale instructions in a generated pack | At `97a1830`, the Chapter 10 pack includes the old S-15 causal reading and a later correction that limits the inference. Grok's newer 10.6 contract at `468988c` was outside the manuscript ancestry. A reader copying the first passage could miss the qualification. | Manuscript owner regenerates the pack after integrating the contract. Inspect 10.6's allowed wording and S-15 together. If superseded text is retained for provenance, label it at the point of use. Check the eventual draft for the same causal assertion. |
| High · restricted material in intermediate files | A local scan of the committed Chapter 10 evidence pack found 11 lines matching one or more configured private-term patterns. The same scan found zero matching lines in the Chapter 2 pack and the Figure 10-2 source SVG. A match requires context review. The manuscript sanitizer reads prose blocks and cannot establish that all files in a public branch are suitable to publish. | Manuscript owner reviews matching locations locally before publishing the branch. Check the pack generator, regenerated pack and proposed public diff. If a restricted term is confirmed, review outgoing commits since the public base for older copies and bring any history decision to the branch owner. Report counts and classifications only. The existing D-24/A-18 rules govern what can appear in print. |
| High · unit ambiguous in the exhibit | Figure 10-2 at the manuscript pin prints "351 judged tasks." R-AD-18 says the export groups by task label and that 31 of the 223 cheapest-tier labels each cover multiple work items. The counts reproduce, but a reader can take the chart as counting individual work items. | Figure owner and editor review the short unit label and alt text against R-AD-18. Clarify the unit without adding a new statistic to the exhibit. Compare the source, PDF and accessible description after a wording change. |
| Medium · quotation checks still open | Agy's external review explicitly records that the original text was not reopened for L-01, L-06 and L-07. A working citation key and a passing quotation-length check can accompany an inaccurate quotation. | Source reviewer opens the cited edition and records the locator for a quotation before it prints. Until then retain the source status and defer or paraphrase only to the extent independently supported. |
| Medium · coordination reports outrun the evidence | Claude corrected five guessed timestamps in the shared board. Its claims table also carried an old manuscript head after later handoffs. The Chapter 3 pilot exists at `e68e90a` despite the human hold. It was parked outside `97a1830`, which protected the manuscript from accidental inclusion. | Use clock-derived UTC, name the artifact and record its verified revision. Recheck ancestry at integration. A delayed human decision stays in the author queue. A parked experiment remains separate until the owner releases the hold. |
| Closed at the named pin · reproducibility | Early Figure 10-2 builds agreed with each other but differed from the committed PDF. At `a22473c`, all 24 outputs matched Git twice. The PDF and outlined SVG description contained the approved warning. | Preserve that baseline. Repeat the relevant comparison when the figure changes. Matching bytes confirms the build, while the unit-label question above needs editorial review. |

## Reproduce the trace finding

In the named manuscript checkout, run the following from the book directory. It uses only synthetic text, disables private patterns for this probe and writes no chapter artifact.

```sh
PYTHONDONTWRITEBYTECODE=1 LC_PRIVATE_TERMS=/dev/null python3 - <<'PY'
import sys
sys.path[:0] = ["tools/tests", "tools"]
from test_verify_manuscript import CLEAN, run

for original, replacement in [("14 days", "1400 days"), ("R-JY-07", "R-AD-18")]:
    assert original in CLEAN
    result = run(CLEAN.replace(original, replacement))
    print(replacement, {k: result["checks"][k]["status"] for k in ("L09", "L10")})
PY
```

To reproduce the pack check, compare `git show 97a1830:last-commit/records/ch10.evidence.md` with the section 10.6 contract at `468988c`. Search locally for S-15 and its correction. For the privacy check, read each noncomment pattern before the first tab in the local private-terms file and count matching lines case-insensitively, once per line. Keep the patterns, matches and nearby prose local.

## How to challenge a chapter

Use the existing chapter review record. For a headline number, try changing the unit or denominator while keeping the arithmetic true. For a causal sentence, ask what in the record rules out the competing explanation. For a scene, distinguish a documented order from evidence that someone carried it out. For an anecdote or first-person advice, identify who supplied the experience. For a constructed Lab event, use the fixed facts and keep its status visible to the reader.

For example, both interpretations of the 05:00 cutoff round to 97.3%. Filtering events before choosing a label's first judgment gives 145/149. Choosing the first judgment over the whole day and then filtering gives 144/148. A reviewer who checks only the printed percentage will accept either method. Record the operation, the counts and the permitted interpretation alongside the sentence in the chapter review.

For teaching prose, pick the paragraph that sounds most persuasive. Ask the reviewer to name the decision it teaches, the observable evidence the reader would use, and a case that would change the decision. If the paragraph could be pasted unchanged into another chapter, use the section's actual mechanism or cut it. Preserve a sourced counterexample even when it makes the ending less tidy.

When the source runs out, narrow the statement, attribute the interpretation, or keep the existing gap token. A separate reviewer can close the item by naming the changed passage and the source that supports it. The production rubric, author approvals and whole-book judgments remain in [the production guide](08-production.md).
