"""Generate the approved monochrome teaching figure for Chapter 16."""
import re
from theme import FIGURES, FONT, ROOT, finish

ALT = 'Across 500 paired windows of 2,000 requests, a fixed priority list saves 9.484 reads on average for hot keys 0 through 7 and costs 66.584 extra reads for keys 64 through 71.'
CAPTION = 'Figure 16-4. Mean reads saved against LRU per synthetic window. Renaming the hot keys reverses the advantage.'


def main():
    dest = FIGURES / "ch16" / "fig-16-4-two-tracks-single-shot"
    source = dest.with_suffix(".src.svg")
    art = (ROOT / "audit-v5/reversal.svg").read_text().replace("DejaVu Sans", FONT)
    art = re.sub("<desc>.*?</desc>", "<desc>" + ALT + "</desc>", art)
    source.write_text(art + "\n")
    finish(source)
    dest.with_suffix(".spec.md").write_text(
        f"# {CAPTION}\n\n- Figure ID 16-4\n- Title {CAPTION}\n- Kind Comparison\n- Purpose {ALT}\n- Elements Reads per window, bars against a common zero\n- Data Mean reads saved per synthetic window. Source audit-v5/traffic.csv, R-EZ-31.\n"
        f"- One thing to see {ALT}\n- Caption {CAPTION}\n- Alt text {ALT}\n")


if __name__ == "__main__":
    main()
