"""Generate the approved monochrome teaching figure for Chapter 21."""
import re
from theme import FIGURES, FONT, ROOT, finish

ALT = 'The last useful alert is 05:30. In 2026 the alert at 05:40 is late and the file arrives at 06:07. In 2027 the alert at 05:20 is timely and the file arrives at 05:52, before the 06:00 cutoff.'
CAPTION = 'Figure 21-4. Two constructed July mornings in New York. The alert and the file have different deadlines.'


def main():
    dest = FIGURES / "ch21" / "fig-21-4-two-dashboards"
    source = dest.with_suffix(".src.svg")
    art = (ROOT / "audit-v5/clocks.svg").read_text().replace("DejaVu Sans", FONT)
    art = re.sub("<desc>.*?</desc>", "<desc>" + ALT + "</desc>", art)
    source.write_text(art + "\n")
    finish(source)
    dest.with_suffix(".spec.md").write_text(
        f"# {CAPTION}\n\n- Figure ID 21-4\n- Title {CAPTION}\n- Kind Comparison\n- Purpose {ALT}\n- Elements Two timelines, alert squares and delivery circles\n- Data Local time in New York. Constructed W-17 exercise, R-JK-31.\n"
        f"- One thing to see {ALT}\n- Caption {CAPTION}\n- Alt text {ALT}\n")


if __name__ == "__main__":
    main()
