"""Correct evidence labels, captions and accessible descriptions for five figures."""

import re
from xml.sax.saxutils import escape


LABELS = {
    "5-4": {
        "inspected sources (E-3 unrun)": "December 10 sources",
        "Closing experiment (none run as of December 10, 2026)": "Full protocol; see Appendix C for pilot results",
    },
    "8-6": {
        "Protocol only: not run": "Original design",
        "Factorial protocol design and single-agent control; zero results recorded": "Original factorial design and single-agent control",
        "Pending cell (unrun)": "Planned arm",
        "Pending (E-2)": "Planned arm",
        "Protocol E-2 is not run; zero cells hold results. A null outcome also settles the question.": "Pilot: 60 submissions, 12 parent orders. Matched spending remains unverified.",
    },
    "16-4": {
        "Separated pilot tracks versus the unrun joint test": "Separate manuscript tracks and the E-7 joint test",
        "Two carried manuscripts split speed, selection, and utility; only unrun E-7 tests all three together": "Two historical manuscripts used different artifacts. The E-7 pilot scored all three measures together.",
        "Above: carried split pilots  |  Below: proposed protocol (not run)": "Above: separate manuscript studies  |  Below: registered joint test",
        "Unrun: pending A-08/A-09": "Four-arm pilot",
        "Not run": "48 scored",
        "A-08 / A-09": "12 families",
        "Unrun protocol": "Joint protocol",
        "Note: Carried rows summarize prior author manuscripts (not independently replayed);": "The two manuscript studies above have separate designs. E-7 scored 48 artifacts on 12 families.",
        "E-7 is an unrun protocol pending clearance A-08/A-09. See the sources in the caption.": "Human comparison and independently generated runs under enforced isolation remain open.",
    },
    "17-3": {
        "Three independent tests, their measures, and present evidence status": "Three tests and evidence in the December 10 manuscripts",
        "Joint test: not run": "Full test open",
        "Status (Dec 2026)": "Manuscript status",
        "Open: not tested": "Untested there",
        "Joint claim on one committed artifact: E-7 not run": "Subsequent E-7 pilot: 48 artifacts on 12 families",
        "No independent replay on record; separate pilots never test the same bytes.": "All three measures rescored on each committed file. See Appendix C.",
        "All 3 on same bytes (open)": "Full comparison open",
        "Untested jointly (E-7)": "Full test open",
    },
    "17-4": {
        "Unrun protocol": "Five-arm design",
        "Normal tooling": "Pending arm",
        "(not run)": "48 scored",
        "Note: Proposed evaluation protocol (not yet run; zero measured outcomes plotted). Every candidate,": "Four arms supplied 48 selected artifacts. Human comparison and enforced isolation remain open.",
        "including failed builds, enters the denominator. Log all budgets up front. See the sources in the caption.": "Appendix C records the selector used and a sensitivity check with the diversity calculation restored.",
    },
}

DESCRIPTIONS = {
    "5-4": "Five rows compare support and open questions in the December 10 source snapshot for the canon, harness, forge, data compiler and speech stack. The canon row concerns the inspected sources. Appendix C reports a later pilot on twelve matched tasks across three layouts. Its paired intervals span zero. The figure's E labels name the full protocols.",
    "8-6": "Original E-2 design. Two planner tiers cross two worker tiers, with a separate single-agent control. Parent integration, repair cost and blocking questions are the proposed measures. The later pilot scored all sixty worker submissions on twelve matched parent orders. Its monetary spending was unverified. Appendix C reports the results.",
    "16-4": "Two historical manuscript studies used different artifacts. The first separates source-emission speed from utility. The second reports a selected first-move atlas alongside its full pool. The lower diagram shows E-7 committing an artifact before testing delivery, novelty and held-out utility together. The subsequent pilot scored forty-eight artifacts across twelve matched families. Human comparison and independent generation under enforced isolation remain open.",
    "17-3": "The historical manuscript column separates one-pass delivery, constructive novelty and held-out utility. Counterexamples illustrate why passing two criteria leaves a third unresolved. A subsequent four-arm E-7 pilot independently rescored all three measures on each of forty-eight hash-committed files from twelve matched families. The full comparison remains open.",
    "17-4": "Five-arm first-artifact design. A hash commits the submitted bytes before the feedback boundary. The evaluator tests delivery, novelty and held-out utility on that file. Four software arms supplied forty-eight selected artifacts. The human arm and independent generation under enforced feedback isolation remain outstanding. Appendix C describes the as-run selector and the later sensitivity analysis.",
}


CAPTIONS = {
    "5-4": ("The reference stack, with each part's largest open item given the same space as its support",
            "The reference stack before the Appendix C pilots, with the evidence beside each open question"),
    "8-6": ("Appendix C records what could be scored.",
            "Appendix C reports sixty scored submissions across twelve parent orders. Matched monetary spending remains unverified."),
    "16-4": ("Evidence boundaries of two carried author manuscripts contrasted with the original single-artifact protocol E-7, December 11, 2026",
             "Two historical manuscript studies and the E-7 design of December 11, 2026. The later four-arm pilot scored forty-eight artifacts on twelve families"),
    "17-3": ("showing separate unpublished tracks (†) and an unrun joint test.",
             "showing separate unpublished tracks (†). A subsequent four-arm pilot scored all three measures on the same committed files."),
    "17-4": ("joint scoring, and independent replay.",
             "joint scoring, and independent replay. Four software arms supplied artifacts. Human comparison and enforced feedback isolation remain open."),
}


def caption(figure_id: str, existing_caption: str) -> str:
    """Edit only the selected words, preserving reference keys and source notes."""
    if figure_id not in CAPTIONS:
        return existing_caption
    old, new = CAPTIONS[figure_id]
    if existing_caption.count(old) != 1:
        raise ValueError(f"Unexpected caption in figure {figure_id}")
    return existing_caption.replace(old, new)


def description(figure_id: str, existing_alt: str) -> str:
    return DESCRIPTIONS.get(figure_id, existing_alt)


def revise(figure_id: str, svg_bytes: bytes) -> bytes:
    """Revise the editable .src.svg while retaining its vectors and typography."""
    if figure_id not in LABELS:
        return svg_bytes
    src = svg_bytes.decode("utf-8")
    if "<text " not in src:
        raise ValueError(f"Figure {figure_id} requires the editable .src.svg")
    for old, new in LABELS[figure_id].items():
        needle = ">" + escape(old) + "</text>"
        if old.startswith("Note: "):
            needle = "><tspan font-weight=\"bold\">Note:</tspan> " + escape(old[6:]) + "</text>"
        expected = 5 if figure_id == "8-6" and old == "Pending (E-2)" else 1
        if src.count(needle) != expected:
            raise ValueError(f"Unexpected label count in figure {figure_id}: {old}")
        src = src.replace(needle, ">" + escape(new) + "</text>")
    src = re.sub(r"<desc>.*?</desc>", "<desc>" + escape(DESCRIPTIONS[figure_id]) + "</desc>", src, count=1)
    if figure_id == "16-4":
        src = src.replace("<title>Separated pilot tracks versus the unrun joint test</title>",
                          "<title>Separate manuscript tracks and the E-7 joint test</title>")
    return src.encode("utf-8")
