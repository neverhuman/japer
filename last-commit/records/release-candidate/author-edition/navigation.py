"""Give the blank forms and measured results stable reader destinations."""

import re

FORMS = {
    "A.1 Autonomy Scorecard (Blank)": ("scorecard-form", "autonomy scorecard; scorecard"),
    "A.4 Cohort Record (Blank)": ("cohort-form", "cohort record"),
    "B.1 Contract": ("contract-form", "contract; work-order contract"),
    "E.3 The Two Timelines": ("app-e-3", "W-17; order W-17"),
}
CARDS = {
    "C.2": ("Did the planner and worker integrate a passing parent?", "planner-worker-results"),
    "C.7": ("Did the first committed artifact pass all three gates?", "artifact-results"),
    "C.8": ("What does the matched-byte control actually teach?", "compiled-data-results"),
    "C.9": ("What did the replacement resolver pass?", "resolver-results"),
}


def revise(text):
    for title, (anchor, index_terms) in FORMS.items():
        pattern = rf"(?m)^## {re.escape(title)} \{{[^}}]*\}}\n\n"
        line = f"## {title} {{#{anchor} .unnumbered}}\n\n"
        text, count = re.subn(pattern, line, text)
        if count != 1:
            raise ValueError(title)
        # A raw block works even when the first content is a table.
        start = text.index(line) + len(line)
        commands = "".join(r"\index{" + term + "}" for term in index_terms.split("; "))
        text = text[:start] + f"```{{=latex}}\n{commands}\n```\n\n" + text[start:]
    for card, (title, anchor) in CARDS.items():
        target = f"### {title} {{.unnumbered}}"
        if text.count(target) != 1:
            raise ValueError(title)
        text = text.replace(target, f"### {title} {{#{anchor} .unnumbered}}")
        pattern = rf"(?m)^(### {re.escape(card)} E-.*\}})\n"
        text, count = re.subn(pattern, rf"\1\n\nRecorded result: [{title}](#{anchor})\n", text)
        if count != 1:
            raise ValueError(card)
    lead = "This provisional edition contains all 21 chapters, five appendices and a glossary."
    if text.count(lead) != 1:
        raise ValueError("Missing opening note")
    return text.replace(
        lead,
        "This author working edition includes all 21 chapters, five appendices and a glossary. "
        "For a team reading, start with the [blank scorecard](#scorecard-form), "
        "[cohort record](#cohort-form) and [contract](#contract-form).",
    )
