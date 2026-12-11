"""Insert the reviewed study text into the specific Appendix C protocol cards."""
from pathlib import Path


def study_summary():
    cards = sorted((Path(__file__).parent / "appendix-c").glob("*.md"))
    if len(cards) != 9:
        raise ValueError("Appendix C needs nine result sections")
    return "\n".join(card.read_text() for card in cards)


def update(name, content):
    if name == "draft/front-matter/02-preface.md":
        marker = "## How This Book Was Made"
        addition = ("The experiment cards in Appendix C give the current status of each study. "
                    "Chapters 2 and 10 retain their frozen review wording. Chapter 10 describes the "
                    "routing question before the thirty-task pilot. The new pilot measures first attempts "
                    "and retrospective escalation. Production follow-up remains open.\n\n")
        if content.count(marker.encode()) != 1:
            raise ValueError("Missing preface anchor")
        return content.replace(marker.encode(), (addition + marker).encode())
    if name == "draft/appendices/appendix-e-lab-dossier.md":
        return content + ("\n\nThe executable companion is in `companion/w17-lab/` at study revision "
                          "`877f5c9`. Run `make lint-plan`, `make witness` and `make drill` there. "
                          "Appendix C explains which behavioral checks the witness exercised and which "
                          "dependencies a clean rebuild has to exclude.\n").encode()
    if name != "draft/appendices/appendix-c-experiment-protocols.md":
        return content
    text = content.decode()
    before, index = text.split("## Summary Index", 1)
    _, cards = index.split("### C.1 E-1:", 1)
    index = (Path(__file__).parent / "appendix-c-index.md").read_text().rstrip()
    text = before + index + "\n\n### C.1 E-1:" + cards
    updates = {
        "Overlap audit below.": "Overlap audit and thirty-task routing replay below.",
        "First submissions scored below.": "Four-arm first-artifact pilot and selection-control limits below.",
        "Localization pilot below.": "Localization pilot and three-layout worker comparison below.",
        "Country holdout pilot below.": "Country holdout and corrected matched-byte pilots below.",
        "Ledger rebuild pilot below.": "Ledger and W-17 service replays below.",
        "## Pre-Registration and Reporting Rules": (
            study_summary().strip()
            + "\n\n## Pre-Registration and Reporting Rules"
        ),
    }
    for old, new in updates.items():
        if text.count(old) != 1:
            raise ValueError(f"Unexpected Appendix C source around {old!r}")
        text = text.replace(old, new)
    resource_cards = {
        2: "Full protocol open. Twelve-order pilot scored below. Matched-spend field comparison open.",
        4: "Training open. Licensed corpus, checkpoint and compute allocation required.",
        6: "Physical study open. Fixture verification below.",
        10: "Full protocol open. Simulated queue replay below. Matched platform day outstanding.",
    }
    for number, result in resource_cards.items():
        heading = f"### C.{number} E-{number}:"
        head, tail = text.split(heading, 1)
        current, separator, following = tail.partition("\n##")
        marker = "| Result | Not run [EXPERIMENT NOT RUN] |"
        if current.count(marker) != 1:
            raise ValueError(f"Unexpected E-{number} result card")
        text = head + heading + current.replace(marker, f"| Result | {result} [EXPERIMENT NOT RUN] |") + separator + following
    return text.encode()
