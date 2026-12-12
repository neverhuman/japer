"""Figure 16-4. Preserve denominators when selecting examples."""
from theme import FIGURES, INK, PAPER, TINT, finish, rect, svg, text

TITLE = "What did the gallery leave out?"
ALT = ("Constructed example. Among 1,649 tasks, 353 wins and 247 close losses "
       "appear in the gallery. The remaining 1,049 losses disappear from view.")
CAPTION = "Figure 16-4. Selecting on the outcome changes the apparent win rate in this constructed example."


def draw():
    body = [text(4, 15, TITLE, size=13, weight="bold", anchor="start"),
            text(4, 33, "ILLUSTRATIVE   /   Same winners, different denominators", 9, anchor="start")]
    for y, total, label in [(57, 1649, "Full roster"), (122, 600, "Selected gallery")]:
        body.append(text(4, y, label, 11, weight="bold", anchor="start"))
        body.append(text(361, y, f"353 of {total:,}   ({353/total:.1%})", 11, anchor="end"))
        left = 4
        for count, bg, fg in [(353, INK, PAPER), (247, TINT, INK), (total - 600, PAPER, INK)]:
            if count:
                width = 356 * count / 1649
                body.append(rect(left, y+7, width, 23, fill=bg, sw=.9))
                body.append(text(left+width/2, y+22, f"{count:,}", 10, weight="bold", fill=fg))
                left += width
    body.extend([text(42, 100, "Wins", 9), text(107, 100, "Close losses", 9),
                 text(247, 100, "Other losses", 9),
                 text(255, 144, "1,049 losses omitted", 11, weight="bold")])
    return svg(367.2, 158, body, TITLE, ALT)


def main():
    dest = FIGURES / "ch16" / "fig-16-4-two-tracks-single-shot"
    source = dest.with_suffix(".src.svg")
    source.write_text(draw())
    finish(source)
    dest.with_suffix(".spec.md").write_text(f"""# {TITLE}

- Figure ID 16-4
- Title {TITLE}
- Kind Comparative bars
- Purpose Identify selection bias before comparing policies.
- Data Constructed arithmetic from the gallery example in §17.7. No measured result.
- Elements Equal horizontal scales, black wins, shaded close losses, outlined other losses.
- One thing to see The winner count stays constant while the selected denominator shrinks.
- Caption {CAPTION}
- Alt text {ALT}
""")


if __name__ == "__main__":
    main()
