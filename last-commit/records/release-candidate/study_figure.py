"""Build Chapter 16's paired E-8 plot using the release recipe's pinned theme."""
from __future__ import annotations

import json
from pathlib import Path

STEM = "fig-16-6-corrected-control"
TITLE = "Compiled training data at four times the original row count"
COMPARATORS = [
    ("real_matched_bytes", "Decoded byte-matched rows"),
    ("real_full", "Full real training rows"),
]
METRICS = [("roc_auc", "ROC-AUC"), ("macro_f1", "Macro-F1")]
ALT = (
    "Four paired differences in score show the compiled generator relative to each comparator. "
    "Against decoded byte-matched rows, mean ROC-AUC rises 0.024 and macro-F1 rises 0.050. "
    "Both intervals lie above zero. Against full real training rows, the respective means are "
    "minus 0.001 and minus 0.007, and both intervals include zero. Six regimes were resampled, "
    "keeping the two evaluators together."
)


def add_caption(chapters: dict[int, str]) -> None:
    anchor = "## Open Problems {#sec-13-open}"
    comparison = "## Search in the Weights {#sec-16-6}"
    placement = "## The Lifecycle and the Undercurrents in the Campaigns {#sec-16-8}"
    if chapters[13].count(anchor) != 1 or any(chapters[16].count(k) != 1 for k in (comparison, placement)):
        raise ValueError("The E-8 discussion and figure require their reviewed chapter headings")
    pointer = (
        "When deciding whether to keep real training rows, compare both controls in "
        "Figure 16-6. <!-- E-8 --> Appendix C records the corrected byte budget and the open confirmation study. <!-- E-8 -->"
    )
    discussion = (
        "Figure 16-6 shows why the choice of baseline matters in the separate E-8 pilot. <!-- E-8 --> "
        "Both mean scores favored the generator under the matched storage budget. <!-- E-8 --> "
        "Against the full real training split, both intervals included zero. <!-- E-8 -->"
    )
    image = (
        "![Figure 16-6. Paired score differences for the E-8 generator against each control "
        "with uncertainty estimated across six open regimes.]"
        f"(../figures/ch16/{STEM}.svg)" + '{#fig-16-6 alt="' + ALT + '"}'
    )
    chapters[13] = chapters[13].replace(anchor, f"{pointer}\n\n{anchor}")
    chapters[16] = chapters[16].replace(comparison, f"{discussion}\n\n{comparison}")
    chapters[16] = chapters[16].replace(placement, f"{image}\n\n{placement}")


def prepare_assets(out: Path, root: Path) -> None:
    import theme  # The release recipe puts its pinned figure-generator directory on sys.path.

    receipt = root / "records/release-candidate/e08/corrected.json"
    evidence = json.loads(receipt.read_text())
    if len(evidence["observations"]) != 6:
        raise ValueError("Review chart scope when the E-8 panel changes")

    def pos(value: float) -> float:
        return 80 + (value + 0.02) * 1580

    body = [theme.text(2, 12, "Compiled score minus comparator score", 11, "bold", anchor="start"),
            theme.text(2, 26, "Six regimes, two evaluators per regime", 9, anchor="start"),
            theme.text(361, 26, "Mean", 9, "bold", anchor="end"),
            theme.line(pos(0), 46, pos(0), 138, theme.GRAY_DARK, 1, "3 3")]
    for index, (key, label) in enumerate(COMPARATORS):
        top = 43 + 51 * index
        body.append(theme.text(2, top, label, 9.5, "bold", anchor="start"))
        values = evidence["comparisons"][f"compiled_gmm_copula_4x minus {key}"]
        for row, (metric, name) in enumerate(METRICS):
            y = top + 14 + row * 17
            stats = values[metric]
            low, high = stats["ci95"]
            mean = stats["mean"]
            if not -0.02 <= low <= mean <= high <= 0.13:
                raise ValueError("E-8 interval is outside the fixed chart axis")
            body.extend([theme.text(8, y + 3, name, 9, anchor="start"),
                         theme.line(pos(low), y, pos(high), y, sw=1.3),
                         theme.line(pos(low), y - 3, pos(low), y + 3, sw=1),
                         theme.line(pos(high), y - 3, pos(high), y + 3, sw=1),
                         theme.rect(pos(mean) - 2, y - 2, 4, 4, theme.INK, sw=1),
                         theme.text(361, y + 3, f"{mean:+.3f}".replace("-", "−"), 9, anchor="end")])
    body.append(theme.line(pos(-0.02), 139, pos(0.13), 139, sw=1))
    for value in (-0.02, 0, 0.04, 0.08, 0.12):
        label = "0" if value == 0 else f"{value:+.2f}".replace("-", "−")
        body.extend([theme.line(pos(value), 139, pos(value), 143, sw=1),
                     theme.text(pos(value), 155, label, 9)])
    source = out / "figures" / "ch16" / f"{STEM}.src.svg"
    source.parent.mkdir(parents=True, exist_ok=True)
    source.write_text(theme.svg(367.2, 161, body, TITLE, ALT))
    theme.finish(source)
    source.with_name(STEM + ".spec.md").write_bytes((Path(__file__).parent / "fig-16-6-spec.md").read_bytes())
