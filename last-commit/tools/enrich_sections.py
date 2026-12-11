#!/usr/bin/env python3
"""Fill section claim fields from the ledger, or mark them as teaching.

Word counts under each subsection are a planning split. They sum to the
section ceiling. They are not a claim about emphasis.

Pass chapter numbers to limit the run: python3 tools/enrich_sections.py 2 10
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTLINE = ROOT / "outline"

# Sections whose job is the ledger sentence. Allowed text is scanned, so it
# uses the scoped sentence and not the headline the ledger refuses.
MEASURED: dict[str, tuple[str, str, str]] = {
    "10.6": (
        "On 18 October 2026, across five projects, fleet leads recorded a first judgment on the cheapest hosted tier for 223 tasks. 216 were judged a pass. Five of the other seven later passed on the same tier. The leads judged their own fleet's work. In the same hours 128 tasks were first judged on stronger or other models. The export carries token counts for four of the 683 cheapest-tier events, and one of those four fields is zero. 216 of 223 is 96.9%. A 95% interval runs from 93.7% to 98.5%, describes sampling error only, and treats the labels as independent. It does not correct for who judged the work or for the tasks first judged on another tier. A sixth pair in the by-project list, 1 of 2, is a fleet lead's own label and not a sixth project. The 145 of 149 figure drops events before 05:00Z and then takes first judgments. It is not the 144 of 148 reading. The 223 are task labels as the leads wrote them: 31 group more than one work item and all 31 passed, and the other 192 passed 185 times. 247 labels were first routed to the cheapest tier. 24 of those were never judged in the export. None of those 247 was first judged on another tier. File order reads 5 fail and 2 escalated. A tied pair can be read as 7 fail and 0 escalated, and that reading is not used here. On the same day, dashboard snapshots before about 05:00Z read about 11% rather than about 90% or higher, because the collector then counted a task's first event, including started. The last exported snapshot that day reads 96.8. The file does not say the fleet was unchanged, and it does not say when that counting stopped. The larger claim waits on E-1. The bare rate is not a sentence.",
        "R-AD-18, R-AD-24, R-AD-17, E-1",
        "The bare rate as a sentence. A token budget. A rate for all orders. Any wording wider than ledger section 9 or R-AD-17. The label and routing boundaries are not added to the figure.",
    ),
    "18.5": (
        "In the project's paired runs on one desktop CPU core, live mode used 57% of the CPU energy per audio-second of the nearest efficient streaming baseline, at 2.2 times its throughput. The accuracy difference in that mode was inconclusive. The figure is CPU-register energy, not whole-device power, on one hardware family. The final pass uses more energy than the comparator. E-6 has not been run.",
        "R-VX-01, R-VX-02, E-6",
        "An unqualified power claim. A whole-device result. A claim that the final pass holds the live-mode ratio. A superlative.",
    ),
    "12.13": (
        "Jeryu gates main at the exact head and treats agents as accounts. The documentation supports a named version of the incumbent's command-line client against a REST dialect, a small read-only GraphQL subset, and refuses release creation with a 501. The merge queue is a design. Mirror push has not succeeded. The family includes a TypeScript web application. E-5 and E-10 have not been run.",
        "G-JY, C-01, E-5, E-10",
        "Parity as a finished fact. A one-language claim for the whole family. A snapshot newer than the ledger.",
    ),
    "13.10": (
        "On its development splits, the compiler's artifact of under 2 KiB scored 87.9 where a copy of the real rows scored 96.1. The lead over the strongest baseline has an interval that includes zero. The project labels the results selection-exposed. The work is tabular. There is no formal differential privacy. Status in the sources is HOLD at v4. E-8 has not been run.",
        "G-DP, R-DP-03, R-DP-07, E-8",
        "A sealed-panel win. A bridge from tables to code, traces, or speech. The phrase the brief used for a best converter.",
    ),
    "14.1": (
        "A configured own-model tier and a qualification procedure are in the sources. No training run, dataset, or evaluation for a canon-tuned coder is in the sources. The mechanism and E-4 are the claim. E-4 has not been run.",
        "G-TN, E-4",
        "Any training result, loss curve, or comparison that this pass did not run.",
    ),
    "17.6": (
        "An author manuscript reports fitted source for ten synthetic regression tasks in a median of about 13 ms. It does not show that the same first program is novel and useful on held-out tasks. There is no independent replay. A-07 is open. E-7 has not been run.",
        "R-EZ-01, A-07, E-7",
        "A qualified single-shot solution. A joint result on one artifact. An independent replay.",
    ),
    "8.6": (
        "The fleet's routing order starts every task on the cheapest model that can pass its success criteria and escalates only on objective failure. Whether a stronger planner buys a better integrated outcome has a benchmark design and no result. E-2 has not been run.",
        "G-AD, E-2",
        "A live comparison. A claim that the strongest model in the plan has been shown to win.",
    ),
    "6.8": (
        "A field scan on 6 May 2026, auditor 0.8.8, covered 30 public repositories. Scores ran from 14 to 47 and averaged 33.0, with 20,024 findings. The source frames this as posture, not certification. The entry is carried and was not re-read for this edition.",
        "R-JK-09",
        "A claim that the average predicts first-pass rate or cost. E-3's result. The entry was not re-read.",
    ),
    "6.11": (
        "No experiment in the sources shows that a higher canon score, or fewer languages, predicts a higher first-pass rate or a lower cost. E-3 has not been run.",
        "G-JK, E-3, B-05",
        "A causal result. A score rise treated as an outcome.",
    ),
    "20.3": (
        "Working definition, until A-06: a firm's maintained, provable and lawful ability to regenerate a valuable solution when requirements, data, or constraints change. The asset is the generator, the rights to each component, and the rate at which it improves. Ledger section 9 adds that this is an operating concept, not a legal category.",
        "A-06",
        "The author's own page, which has not been supplied. A legal conclusion. A completed regeneration drill.",
    ),
    "20.8": (
        "No published regeneration drill is in the sources. E-9 has not been run.",
        "A-06, E-9, B-07",
        "A drill result. Counsel's review of what could lawfully be rebuilt.",
    ),
}

HOMES = {
    "1.1": "the-last-commit",
    "2.1": "lifecycle",
    "3.1": "leverage",
    "3.2": "whole-job-counting",
    "3.4": "ladder",
    "4.3": "five-mismatches",
    "4.4": "diagnosis",
    "5.2": "twelve-principles",
    "6.3": "entropy",
    "6.4": "canon",
    "7.4": "contracts",
    "7.6": "protected-oracles",
    "7.7": "delegated-authority",
    "8.5": "workplans",
    "8.6": "T-03",
    "9.3": "context",
    "9.9": "recovery",
    "10.5": "routing",
    "10.6": "T-04",
    "11.4": "receipts",
    "11.5": "merge-witness",
    "11.6": "false-green",
    "12.13": "T-05",
    "13.3": "evals",
    "13.8": "traces",
    "13.10": "compiled-data",
    "14.1": "T-06",
    "15.6": "auto-research",
    "16.2": "campaign-cards",
    "17.6": "T-07",
    "18.2": "speech-loop",
    "18.5": "T-08",
    "19.1": "threat-model",
    "19.3": "containment",
    "19.7": "accountability",
    "20.3": "T-09",
    "20.8": "regeneration-drill",
    "21.3": "adoption",
    "21.9": "initial-commit",
}

CHAPTER_FORBID = {
    3: "A tenfold gain per ladder rung printed as a measurement. The exponents are a labeled model.",
    10: "The bare cohort rate as a finding. The number in the chapter title is a question.",
    12: 'The phrases "100% parity", "drop-in replacement", and "100% Rust" as the state of the forge.',
    13: 'The phrase "best real-data".',
    14: "A training result. E-4 has not been run.",
    17: "A qualified single-shot solution.",
    18: 'The phrases "half the power" and "50% power".',
    19: "A legal conclusion. [COUNSEL] stays until counsel reviews it.",
    20: "A legal conclusion. The working definition stands until A-06. [COUNSEL] stays on the legal section.",
    1: "An invented scene. [SCENE NEEDED] stays until A-14 is supplied.",
    21: "An invented scene. A headcount prediction. [SCENE NEEDED] stays until A-14 is supplied.",
    16: "A combined success rate across campaigns. An uncleared card printed as filled. [A-20] [A-08] [A-21] stay.",
}


def section_number(text: str) -> str:
    match = re.search(r'^section:\s*"?([^"\n]+)"?\s*$', text, re.M)
    if not match:
        raise SystemExit("section id missing")
    return match.group(1).strip()


def chapter_number(text: str) -> int:
    match = re.search(r"^chapter:\s*(\d+)\s*$", text, re.M)
    if not match:
        raise SystemExit("chapter id missing")
    return int(match.group(1))


def ceiling(text: str) -> int:
    match = re.search(r"^words:\s*(\d+)\s*$", text, re.M)
    if not match:
        raise SystemExit("words missing")
    return int(match.group(1))


def split_words(total: int, count: int) -> list[int]:
    if count == 0:
        return []
    base, extra = divmod(total, count)
    return [base + (1 if i < extra else 0) for i in range(count)]


def replace_field(text: str, heading: str, body: str) -> str:
    pattern = re.compile(rf"(## {re.escape(heading)}\n\n)(.*?)(\n## )", re.S)
    match = pattern.search(text)
    if not match:
        raise SystemExit(f"missing field {heading}")
    return text[: match.start()] + match.group(1) + body.rstrip() + "\n" + match.group(3) + text[match.end() :]


def enrich(path: Path) -> None:
    text = path.read_text()
    sec = section_number(text)
    chapter = chapter_number(text)
    total = ceiling(text)
    text = text.replace("status: split", "status: enriched", 1)
    if sec in HOMES:
        text = text.replace("home_concepts: []", f"home_concepts: [{HOMES[sec]}]", 1)
    parts = split_words(total, len(re.findall(r"^- words: unallocated\s*$", text, re.M)))
    for words in parts:
        text = text.replace("- words: unallocated", f"- words: {words}", 1)
    if parts and "Planning split, not emphasis." not in text:
        text = text.replace(
            "## Subsections\n\n",
            "## Subsections\n\nPlanning split, not emphasis. The counts below sum to the section ceiling.\n\n",
            1,
        )
    text = text.replace(
        "3. Do not add a claim, a scene, or an example the brief does not contain. Leave every `TODO: enrich` field for the enrichment pass.",
        "3. Do not add a claim, a scene, or an example the brief does not contain. Stay inside the Allowed claims below.",
    )
    text = text.replace("- example: TODO: enrich", "- example: none supplied by the brief")
    text = text.replace("- must-not: TODO: enrich", "- must-not: the section Forbidden claims")
    if sec in MEASURED:
        allowed, evidence, extra_forbid = MEASURED[sec]
    else:
        allowed = "teaching, not a measured claim"
        evidence = "NONE. This section teaches its job. It does not add a measured claim."
        extra_forbid = ""
    forbid_lines = [
        "A measured rate, a benchmark, a scene, or a system status that the Allowed claims do not contain.",
        "An invented person, dialogue, or company.",
    ]
    if chapter in CHAPTER_FORBID:
        forbid_lines.append(CHAPTER_FORBID[chapter])
    if extra_forbid:
        forbid_lines.append(extra_forbid)
    text = replace_field(text, "Allowed claims", allowed)
    text = replace_field(text, "Forbidden claims", "\n".join(forbid_lines))
    text = replace_field(text, "Evidence to load", evidence)
    text = replace_field(
        text,
        "Lab",
        "NONE\n\nThe Lab station stays on the chapter file. This section does not repeat it.",
    )
    text = replace_field(
        text,
        "Depends on",
        "The previous section in this chapter, when there is one. A concept owned by an earlier chapter is pointed to, not retaught. See docs/11-continuity.md.",
    )
    text = replace_field(
        text,
        "Handoff",
        "The next section may assume this section's job, and no measured claim beyond the Allowed claims.",
    )
    path.write_text(text)


def main() -> int:
    wanted = {int(arg) for arg in sys.argv[1:]}
    count = 0
    for path in sorted(OUTLINE.rglob("s*.md")):
        text = path.read_text()
        if wanted and chapter_number(text) not in wanted:
            continue
        enrich(path)
        count += 1
    print(f"enriched {count} sections")
    return 0


if __name__ == "__main__":
    sys.exit(main())
