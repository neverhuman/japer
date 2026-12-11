#!/usr/bin/env python3
"""Draw Figure 4-1: What a saved file of code shows, against the two timelines of a change.

Follows records/ch04.plan.md (section 5, section 12 items 14 and 22) and reuses Figure 2-4's
committed timelines, marks, labels, horizontal spacing, and single digest connector from
tools/figures/ch02_timelines.py unchanged (raising diamond outline strokes from 0.6 pt to
0.8 pt for print compliance; every drawn stroke is at least 0.8 pt and every label is at
least 8.0 pt in Linux Biolinum O).

Added elements:
- A short solid ink bracket directly over the change mark labeled "what a saved file of code
  shows".
- Stacked above it for direct span comparison, a long solid accent bracket spanning from the
  contract mark on the upper line to the observation record diamond on the lower line labeled
  "what a validated outcome requires", linked only by fine dashed witness guides broken cleanly
  across the upper timeline and connector label (zero arrowheads to any mark).
- Separated below both timelines by whitespace and a light horizontal rule, two full-width gray
  bands carrying the chapter's wording with no arrows to any mark and no edges aligned to marks:
  "pretraining: very large corpora of human-written code and text" and
  "post-training: details mostly unpublished".

    python3 tools/figures/ch04_signal.py
"""

from __future__ import annotations

import sys
from pathlib import Path
from xml.sax.saxutils import escape

sys.path.insert(0, str(Path(__file__).resolve().parent))

from theme import (  # noqa: E402
    ACCENT,
    FIGURES,
    FONT,
    GRAY_DARK,
    GRAY_LIGHT,
    INK,
    MIN_PT,
    PAPER,
    PT_PER_IN,
    TEXT_WIDTH_IN,
    finish,
    line,
    path,
    rect,
    svg,
    text,
)

# Preserved verbatim from Figure 2-4 (tools/figures/ch02_timelines.py).
BUILD_LABEL, USE_LABEL = "building the service", "using the service"
UPPER: list[list[str]] = [["contract"], ["workplan"], ["change"], ["receipt"], ["merge"], ["release"]]
LOWER: list[list[str]] = [
    ["starts", "running"],
    ["requests", "served"],
    ["observation", "record"],
    ["incident"],
    ["operator’s", "action"],
]
UPPER_VERDICT, UPPER_JUDGES = 3, "judges a revision"
LOWER_VERDICT, LOWER_JUDGES = 2, "judges a release in use"
DIGEST = "digest of the running release"

# Added Chapter 4 scope-bracket and training-band labels (records/ch04.plan.md, section 5).
SHORT_LABEL = "what a saved file of code shows"
LONG_LABEL = "what a validated outcome requires"
BAND_PRE = ("pretraining:", " very large corpora of human-written code and text")
BAND_POST = ("post-training:", " details mostly unpublished")

TITLE = "What a saved file of code shows, against the two timelines of a change"
CAPTION = (
    "Figure 4-1. The two timelines of one change, the short stretch of them a saved file of code "
    "shows, and the long one a validated outcome requires."
)
ALT = (
    "Two horizontal timelines, one above the other, as in Figure 2-4. The upper line, building "
    "the service, has marks for a contract, a workplan, a change, a receipt labeled judges a "
    "revision, a merge, and a release. The lower line, using the service, has marks for the "
    "release starting to run, requests served, an observation record labeled judges a release in "
    "use, an incident, and an operator's action, and one vertical connector labeled digest of the "
    "running release joins the release to the point where it starts running. A short bracket over "
    "the change mark is labeled what a saved file of code shows. Above it, a long bracket "
    "spanning from the contract on the upper line to the observation record on the lower line is "
    "labeled what a validated outcome requires. Below both lines, two full-width gray bands "
    "appear with no arrows to any mark: one reads pretraining: very large corpora of "
    "human-written code and text, and the second reads post-training: details mostly unpublished."
)
SEE = (
    "A saved file of code covers one mark, the change, while a validated outcome runs from the "
    "contract through the observation record."
)
PURPOSE = (
    "The training signal against engineering outcome exhibit, drawn on the marks the reader "
    "already knows from Figure 2-4, so no new vocabulary competes with Chapter 2's."
)
ELEMENTS = [
    "Figure 2-4's two horizontal timelines with its marks, shapes, and labels unchanged (diamond "
    "outline stroke raised from 0.6 pt to 0.8 pt for print compliance). The upper line, building "
    "the service, carries a contract, a workplan, a change, a receipt (accent diamond labeled "
    "judges a revision), a merge, and a release. The lower line, using the service, carries "
    "starts running, requests served, an observation record (accent diamond labeled judges a "
    "release in use), an incident, and an operator's action. The single heavy vertical connector, "
    "digest of the running release, joins the release mark to the point where it starts running.",
    "Above the change mark, a short solid ink bracket (23 pt wide, with a fine dashed vertical "
    "witness guide and no arrowhead) labeled what a saved file of code shows.",
    "Stacked directly above the short bracket for immediate span comparison, a long solid accent "
    "bracket (253 pt wide, spanning from the contract mark on the upper line to the observation "
    "record mark on the lower line, with taller end ticks, bold label, and fine dashed vertical "
    "witness guides broken cleanly where crossing the upper line and digest label; no arrowheads) "
    "labeled what a validated outcome requires.",
    "Separated below both timelines by whitespace and a light horizontal divider, two full-width "
    "gray bands carrying no arrows to any mark and leaving both horizontal ends flush with the "
    "frame rather than aligned to timeline marks: a solid-bordered band reading pretraining: very "
    "large corpora of human-written code and text, and a dashed-bordered band reading "
    "post-training: details mostly unpublished.",
    "Uses Figure 2-4's existing vocabulary only and makes no claim about what training corpora do "
    "or do not contain. Meaning does not rely on color alone: the two verdict marks pair accent "
    "fill with diamond geometry and italic labels, the two scope brackets differ roughly elevenfold "
    "in horizontal length and vertical tier with direct text labels, and the two gray bands pair "
    "solid and dashed dark-gray borders on light-gray fill.",
]

SPEC = """# Figure 4-1: {title}

- **Figure ID:** fig-04-1
- **Title:** {title}
- **Kind:** diagram (two labeled timelines)
- **Section:** 4.1.1, after the sentence that introduces it, which names Figure 2-4
- **Purpose:** {purpose}
- **Data:** None. A diagram that makes no claim.
- **Elements:**
{elements}
- **The one thing to see:** {see}
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch04_signal.py`. Do not redraw or relabel; change the generator.
"""

LABEL_PT, LEAD = 8.0, 9.5
DASH_ON, DASH_OFF = 1.6, 2.6


def dashed_witness(x: float, y1: float, y2: float, stroke: str, sw: float = 0.8) -> str:
    """Draw a vertical dashed witness line centered in [y1, y2] ending on full dashes."""
    avail = y2 - y1
    period = DASH_ON + DASH_OFF
    n_gaps = max(0, int((avail - DASH_ON) // period))
    span = n_gaps * period + DASH_ON
    pad = (avail - span) / 2.0
    return line(x, y1 + pad, x, y2 - pad, stroke=stroke, sw=sw, dash=f"{DASH_ON},{DASH_OFF}")


def tick(x: float, y: float) -> str:
    return line(x, y - 4.0, x, y + 4.0, stroke=INK, sw=1.0)


def dot(x: float, y: float) -> str:
    return f'<circle cx="{x:.2f}" cy="{y:.2f}" r="3.2" fill="{INK}" stroke="none"/>'


def diamond(x: float, y: float, r: float = 4.8) -> str:
    return path(
        f"M{x:.2f},{y - r:.2f} L{x + r:.2f},{y:.2f} L{x:.2f},{y + r:.2f} L{x - r:.2f},{y:.2f} Z",
        stroke=INK,
        sw=0.8,
        fill=ACCENT,
    )


def bracket_above(x1: float, x2: float, y: float, tip: float, stroke: str, sw: float) -> str:
    d = f"M{x1:.2f},{y + tip:.2f} L{x1:.2f},{y:.2f} L{x2:.2f},{y:.2f} L{x2:.2f},{y + tip:.2f}"
    return path(d, stroke=stroke, sw=sw)


def band_text(x: float, y: float, lead: str, rest: str, size: float = 8.5) -> str:
    assert size >= MIN_PT, f"text below {MIN_PT} pt: {lead!r}"
    return (
        f'<text x="{x:.2f}" y="{y:.2f}" font-family="{FONT}" font-size="{size}" '
        f'fill="{INK}" text-anchor="start">'
        f'<tspan font-weight="bold">{escape(lead)}</tspan>{escape(rest)}</text>'
    )


def draw() -> str:
    W = TEXT_WIDTH_IN * PT_PER_IN  # 367.2 pt (5.10 in)
    x_start, x_end = 1.0, W - 1.0
    s_up, s_low = 35.0, 39.0
    x_up0 = 15.5
    xs_up = [x_up0 + k * s_up for k in range(len(UPPER))]
    x_contract = xs_up[0]  # 15.5
    x_change = xs_up[2]    # 85.5
    x_rel = xs_up[-1]      # 190.5
    xs_low = [x_rel + k * s_low for k in range(len(LOWER))]
    x_obs = xs_low[LOWER_VERDICT]  # 268.5

    # Vertical anchors (keeping Figure 2-4's exact 52.0 pt inter-timeline separation).
    y_long_label = 17.5
    y_long = 23.0
    y_short_label = 43.5
    y_short = 48.5
    y_up = 89.0
    y_low = y_up + 52.0  # 141.0
    y_digest = (y_up + y_low) / 2.0 + 3.2  # 118.2
    y_low_judges = y_low + 13.0 + LEAD + 11.5  # 175.0
    y_div = y_low_judges + 15.5  # 190.5

    band_h = 21.0
    band_gap = 6.5
    y_band1 = y_div + 11.0       # 201.5
    y_band2 = y_band1 + band_h + band_gap  # 229.0
    H = y_band2 + band_h + 8.5   # 258.5 pt

    body: list[str] = [rect(0, 0, W, H, fill=PAPER, stroke="none", sw=0)]

    # ── Scope-bracket vertical witness guides (no arrowheads; drawn behind lines/labels) ──
    # Left end of long bracket -> above "contract" on the upper line.
    body.append(dashed_witness(x_contract, y_long + 7.5, y_up - 17.8, stroke=ACCENT))
    # Right end of long bracket -> above the "observation record" diamond on the lower line,
    # broken cleanly across the uninterrupted upper timeline and digest connector label.
    body.append(dashed_witness(x_obs, y_long + 7.5, y_up - 3.8, stroke=ACCENT))
    body.append(dashed_witness(x_obs, y_up + 3.8, y_digest - 8.2, stroke=ACCENT))
    body.append(dashed_witness(x_obs, y_digest + 4.0, y_low - 7.8, stroke=ACCENT))
    # Center of short bracket -> above "change" on the upper line.
    body.append(dashed_witness(x_change, y_short + 2.0, y_up - 17.8, stroke=GRAY_DARK))

    # ── Scope brackets above Figure 2-4 ───────────────────────────────────────────────────
    body.append(
        text(
            (x_contract + x_obs) / 2.0,
            y_long_label,
            LONG_LABEL,
            size=8.5,
            weight="bold",
            fill=ACCENT,
            anchor="middle",
        )
    )
    body.append(bracket_above(x_contract, x_obs, y_long, tip=6.0, stroke=ACCENT, sw=1.4))

    short_half = 11.5  # 23.0 pt total span embracing the single "change" mark
    body.append(
        text(
            x_change,
            y_short_label,
            SHORT_LABEL,
            size=8.2,
            weight="bold",
            fill=INK,
            anchor="middle",
        )
    )
    body.append(bracket_above(x_change - short_half, x_change + short_half, y_short, tip=4.8, stroke=INK, sw=1.15))

    # ── Figure 2-4 timelines, connector, marks, and labels (preserved unchanged) ──────────
    for y in (y_up, y_low):
        body.append(line(x_start, y, x_end, y, stroke=INK, sw=0.9, marker="arrow"))
    body.append(text(x_start + 0.5, y_up + 15.0, BUILD_LABEL, size=9, weight="bold", fill=INK, anchor="start"))
    body.append(text(x_start + 0.5, y_low + 15.0, USE_LABEL, size=9, weight="bold", fill=INK, anchor="start"))

    body.append(line(x_rel, y_up, x_rel, y_low, stroke=INK, sw=1.6))
    body.append(text(x_rel + 7.0, y_digest, DIGEST, size=9, style="italic", fill=INK, anchor="start"))

    for k, (x, label) in enumerate(zip(xs_up, UPPER)):
        if k == UPPER_VERDICT:
            body.append(diamond(x, y_up))
        elif k == len(UPPER) - 1:
            body.append(dot(x, y_up))
        else:
            body.append(tick(x, y_up))
        body.append(text(x, y_up - 9.0, label[0], size=LABEL_PT, fill=INK))
    body.append(text(xs_up[UPPER_VERDICT], y_up - 20.0, UPPER_JUDGES, size=LABEL_PT, style="italic", fill=ACCENT))

    for k, (x, label) in enumerate(zip(xs_low, LOWER)):
        if k == LOWER_VERDICT:
            body.append(diamond(x, y_low))
        elif k == 0:
            body.append(dot(x, y_low))
        else:
            body.append(tick(x, y_low))
        for j, s in enumerate(label):
            body.append(text(x, y_low + 13.0 + j * LEAD, s, size=LABEL_PT, fill=INK))
    body.append(text(x_obs, y_low_judges, LOWER_JUDGES, size=LABEL_PT, style="italic", fill=ACCENT))

    # ── Two unlinked full-width gray bands below both timelines (no arrows to any mark) ───
    body.append(line(x_start, y_div, x_end, y_div, stroke=GRAY_LIGHT, sw=0.8))

    band_w = x_end - x_start
    body.append(rect(x_start, y_band1, band_w, band_h, fill=GRAY_LIGHT, stroke=GRAY_DARK, sw=0.85, rx=0))
    body.append(band_text(x_start + 10.0, y_band1 + 13.4, BAND_PRE[0], BAND_PRE[1], size=8.5))

    body.append(
        rect(
            x_start,
            y_band2,
            band_w,
            band_h,
            fill=GRAY_LIGHT,
            stroke=GRAY_DARK,
            sw=0.85,
            rx=0,
            dash="4.5,2.8",
        )
    )
    body.append(band_text(x_start + 10.0, y_band2 + 13.4, BAND_POST[0], BAND_POST[1], size=8.5))

    return svg(W, H, body, TITLE, ALT)


def main() -> int:
    assert '"' not in ALT and "{" not in ALT and "}" not in ALT, "ALT must not contain double quotes or braces"
    dest = FIGURES / "ch04" / "fig-04-1-training-signal"
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    src.write_text(draw())
    finish(src)
    dest.with_name(dest.name + ".spec.md").write_text(
        SPEC.format(
            title=TITLE,
            purpose=PURPOSE,
            elements="\n".join(f"  - {e}" for e in ELEMENTS),
            see=SEE,
            caption=CAPTION,
            alt=ALT,
        )
    )
    print(f"ch04_signal: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
