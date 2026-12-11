#!/usr/bin/env python3
"""Draw Figure 1-2: Two honest clocks on constructed order W-17.

Chapter 1 (Section 1.2.1, A Green Job and a Late File) dual-axis parallel
timeline diagram built with tools/figures/theme.py:

  - Top framed corner badge explicitly marks the case as constructed and
    illustrative: ``Constructed Lab (W-17); illustrative``.
  - Linear dual horizontal time axis spanning 37 minutes at 7.00 pt/min:
      * Top scale: America/New_York, July 15, 2026 (05:35 to 06:12)
      * Bottom scale: UTC, July 15, 2026 (09:35 to 10:12)
  - Inverted top deadline pill and full-height vertical dashed reference rule
    at 06:00 local time (10:00 UTC): Contractual deadline: 06:00 (10:00 UTC).
  - Track 1 (Internal job clock, inside boundary; shaded TINT band with solid
    left rail and solid inverted status chip):
      * Solid accent bar framed in solid ink from 05:40 (09:40 UTC) to 05:58
        (09:58 UTC), 2 minutes before the deadline.
      * Hollow diamond marker at 05:40 (09:40 UTC): Queue entry: warning
        decision.
      * Filled circle marker at 05:58 (09:58 UTC): Job turns green: 05:58
        (09:58 UTC).
      * Quiet status note right of the deadline noting that status stays green
        because the internal clock stops at 05:58.
  - Track 2 (Customer delivery clock, outside boundary; white band with dashed
    left rail and dashed white status chip):
      * Vertical start cap aligned via a dotted drop line to 05:40 (09:40 UTC).
      * Bold dashed ink line extending past the 06:00 (10:00 UTC) deadline rule
        across a pure-vector diagonally hatched overshoot band to 06:07 (10:07
        UTC).
      * Filled upward triangle marker at 06:07 (10:07 UTC): File arrives: 06:07
        (10:07 UTC).
      * Underside bracket spanning 06:00 to 06:07 anchored to a framed white
        knockout badge: 7 min past contract; internal status still green.
  - Single-row four-item swatch key matching marker shapes, line styles, and
    the hatched past-contract span.
  - Bottom three-card strip recording the three operator obligations without
    resolving "once": Obligation 1 (predict miss), Obligation 2 (warn once,
    marked open in a tinted dashed card), and Obligation 3 (queue read-only).

Illustrative constructed Lab case (no empirical data). Designed for the 5.10 in
(367.2 pt) printed text block and black-and-white Amazon KDP paperback output:
every text label is horizontal Linux Biolinum O at >= 8.0 pt, every non-zero
stroke is >= 0.85 pt (clearing KDP's 0.75 pt floor with margin), zero em dashes
appear in the SVG source, zero raster elements or opacity attributes are used,
and redundant shapes, line dashes, fills, polarity, and pure-vector hatching
preserve every distinction in monochrome print.
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from theme import (  # noqa: E402
    ACCENT,
    FIGURES,
    FONT,
    GRAY_DARK,
    GRAY_LIGHT,
    INK,
    PAPER,
    PT_PER_IN,
    TEXT_WIDTH_IN,
    TINT,
    finish,
    line,
    path,
    rect,
    svg,
    text,
)

SLUG = "fig-01-2-two-honest-clocks"
TITLE = "Two honest clocks on constructed order W-17"
DESC = (
    "Dual-axis horizontal timeline for constructed Lab order W-17 on July 15, 2026, "
    "comparing the internal job clock that turns green at 05:58 America/New_York "
    "(09:58 UTC) against the customer delivery clock where the file arrives at 06:07 "
    "(10:07 UTC), seven minutes past the 06:00 (10:00 UTC) contractual deadline."
)

CAPTION = (
    "Figure 1-2. Illustrative comparison of the internal job clock and the customer "
    "delivery clock for constructed Lab order W-17 on July 15, 2026, in "
    "America/New_York and UTC."
)

# Strictly zero double quotes (") and zero braces ({}).
ALT = (
    "Dual horizontal timeline for constructed Lab order W-17 on July 15, 2026, "
    "badged as constructed and illustrative. The top scale shows America/New_York "
    "time from 05:35 to 06:12 and the bottom scale shows UTC from 09:35 to 10:12. "
    "A vertical dashed rule headed by a dark banner marks the contractual deadline "
    "at 06:00 local time, 10:00 UTC. The upper shaded track, labeled Internal job "
    "clock and tagged Reports green, starts at a hollow diamond at 05:40 local, "
    "09:40 UTC, labeled Queue entry warning decision, and runs as a solid bar "
    "ending two minutes before the deadline at a filled circle at 05:58 local, "
    "09:58 UTC, labeled Job turns green. The lower white track, labeled Customer "
    "delivery clock and tagged Reports late, aligns to the same 05:40 start and "
    "extends as a bold dashed line past the deadline across a diagonally hatched "
    "overshoot band to a filled triangle at 06:07 local, 10:07 UTC, labeled File "
    "arrives. A bracket across the gap from 06:00 to 06:07 points to a white "
    "framed badge reading 7 min past contract; internal status still green. Below "
    "a single-row legend matching the diamond, solid bar with circle, dashed line "
    "with triangle, and hatched overshoot swatch, three boxes list the operator "
    "obligations: Obligation 1 predict miss under Prediction, Obligation 2 warn "
    "once marked open in a shaded dashed box, and Obligation 3 queue read-only "
    "under Authority."
)

SPEC = """# Figure 1-2: {title}

- **Figure ID:** fig-01-2
- **Title:** {title}
- **Kind:** dual-axis parallel timeline diagram (constructed Lab illustration; docs/04-format.md, Figures)
- **Section:** 1.2 (specifically 1.2.1, A Green Job and a Late File; placed after introduction and before 1.2.2)
- **Purpose:** show visually how an internal job clock and an external customer-delivery clock both report truthfully yet deliver opposite verdicts on whether the nightly export met its contract, pairing `America/New_York` and `UTC` on the same July 15, 2026 morning without collapsing delivery into internal completion or resolving the open term `once`.
- **Data:** illustrative (constructed Lab station 1, `LAB-01`, order `W-17`, July 15, 2026; not empirical data and not a measurement of any real system or team). Fixed timeline stamps: `05:40 America/New_York` (`09:40 UTC`) warning decision at queue entry, `05:58` (`09:58 UTC`) internal job turns green, `06:00` (`10:00 UTC`) contractual deadline, `06:07` (`10:07 UTC`) customer file arrives. Horizontal scale unit: linear minutes (`7.00 pt/min`, spanning `05:35` to `06:12 America/New_York` / `09:35` to `10:12 UTC`, `5-min` labeled ticks).
- **Elements:** opaque white backdrop spanning the full 5.10 in (`367.2 pt`) printed text block by `345.0 pt` tall (`4.79 in`, leaving ample room for caption and surrounding copy inside the 7 x 10 in page typeblock). The header pairs the bold title `Two honest clocks on order W-17` and subtitle `Same morning, opposite verdicts across the service boundary` on the left with a top-right tinted framed corner badge reading `Constructed Lab (W-17); illustrative` (`0.85 pt` gray border) above a `1.25 pt` ink divider. Centered over the `06:00 / 10:00 UTC` coordinate sits an inverted ink banner labeled `Contractual deadline: 06:00 (10:00 UTC)`, dropping a full-height vertical dashed ink reference rule (`1.30 pt`, dash `4.4, 2.8`) through opaque white label knockouts. Two linear time axes bound the timeline panel (`x = 96.0` to `355.0 pt`, `7.00 pt/min`): the top axis labels `America/New_York, July 15, 2026` (`05:35` to `06:10` at 5-minute intervals, with end-cap tick at `06:12` and bold `06:00` plus a short accent tick notch at `05:58`); the bottom axis labels `UTC, July 15, 2026` (`09:35` to `10:10`, with end-cap tick at `10:12`, bold `10:00`, a short ink tick notch at `10:07`, and right-aligned note `5-min ticks; ends 10:12 UTC`). Subtle `0.85 pt` light-gray vertical gridlines mark 5-minute intervals across two parallel horizontal lanes separated by a `0.85 pt` dark-gray divider. The upper shaded lane (`#F1F1EE` tint, solid dark-gray left rail) represents `Internal job clock` (`Inside boundary`) with an inverted teal solid-bordered chip `Reports: green`; its `6.0 pt` solid teal bar framed in `0.95 pt` solid ink runs from a white-haloed hollow diamond at `05:40 / 09:40 UTC` (vertical callout stem to `Queue entry: / warning decision`, timestamp `05:40 (09:40 UTC)` beneath) to a white-haloed filled teal-and-ink circle at `05:58 / 09:58 UTC` (vertical callout stem to left-striped white pill `Job turns green: / 05:58 (09:58 UTC)`, sub-label `2 min before deadline` beneath). To the right of `06:00` in the shaded lane sits the italic note `Status stays green / clock stops at 05:58`. The lower white lane (dashed `1.45 pt` ink left rail) represents `Customer delivery clock` (`Outside boundary`) with a dashed white-filled chip `Reports: late`; a dotted vertical guide links `05:40 / 09:40 UTC` to a `1.35 pt` vertical start cap, from which a bold `2.45 pt` dashed ink line (labeled quietly above `Delivery clock still running` on an opaque knockout) runs past the `06:00` deadline rule through a pure-vector 45-degree diagonally hatched overshoot band (`06:00` to `06:07`, `step = 6.8 pt`, `sw = 0.85 pt`, dark-gray lines matching the legend swatch with an opaque white strip behind the dashes) to a white-haloed filled upward ink triangle at `06:07 / 10:07 UTC` (vertical callout stem to left-striped white pill `File arrives: / 06:07 (10:07 UTC)`). Below the overshoot band, a `1.15 pt` ink bracket from `06:00` to `06:07` anchors to an opaque white framed badge spanning across the dashed deadline line and reading `7 min past contract; internal status still green`. Below the bottom axis divider runs a single-row four-item swatch key (`Warning decision`, `Internal green`, `Customer arrival`, `Past contract`). Below a second divider sits the eyebrow `Three obligations from the operator request (order W-17):` above three equal-width cards: `Obligation 1` (`Prediction`, solid border and solid left rail, `Predict miss`), `Obligation 2` (framed `open` tag, `#F1F1EE` tint fill and dashed border leaving the term unresolved, `Warn once (notification)`), and `Obligation 3` (`Authority`, solid border and solid left rail, `Queue read-only`). A footer line states `Constructed Lab case (not empirical data). Order W-17 clocks stay fixed across the book.` Every non-zero stroke is `>= 0.85 pt`, every text label is horizontal `Linux Biolinum O` at `>= 8.0 pt`, zero raster objects, opacity attributes, or em dashes are used, and redundant shapes, dashes, fills, polarity, and hatching preserve full readability in monochrome KDP print.
- **The one thing to see:** Turning green two minutes before the deadline and arriving seven minutes after it are both truthful readings from clocks measuring different boundaries.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch01_two_clocks.py`. Do not redraw or relabel; change the generator.
"""


def clip_diag_hatch(
    x: float,
    y: float,
    w: float,
    h: float,
    step: float = 6.2,
    stroke: str = GRAY_LIGHT,
    sw: float = 0.85,
) -> list[str]:
    """Emit analytically clipped 45-degree pure-vector hatch segments in (x, y, w, h)."""
    assert step >= 5.0, "hatch step must be >= 5.0 pt for clean KDP print"
    assert sw >= 0.80, "hatch stroke width must be >= 0.80 pt"
    out: list[str] = []
    if w <= 1.0 or h <= 1.0:
        return out
    c = step * 0.50
    while c < w + h:
        x1 = max(0.0, c - h)
        y1 = c - x1
        x2 = min(w, c)
        y2 = c - x2
        if math.hypot(x2 - x1, y2 - y1) >= 1.2:
            out.append(line(x + x1, y + y1, x + x2, y + y2, stroke=stroke, sw=sw))
        c += step
    return out


def circle(
    cx: float,
    cy: float,
    r: float,
    fill: str = INK,
    stroke: str = "none",
    sw: float = 0.0,
) -> str:
    sw_attr = f' stroke-width="{sw:.2f}"' if stroke != "none" and sw > 0 else ' stroke-width="0"'
    return f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{fill}" stroke="{stroke}"{sw_attr}/>'


def diamond(
    cx: float,
    cy: float,
    r: float,
    fill: str = PAPER,
    stroke: str = INK,
    sw: float = 1.40,
) -> str:
    d = (
        f"M{cx:.2f},{cy - r:.2f} "
        f"L{cx + r:.2f},{cy:.2f} "
        f"L{cx:.2f},{cy + r:.2f} "
        f"L{cx - r:.2f},{cy:.2f} Z"
    )
    return path(d, stroke=stroke, sw=sw if stroke != "none" else 0.0, fill=fill)


def triangle_up(
    cx: float,
    cy: float,
    half_w: float = 6.1,
    top_h: float = 6.5,
    bot_h: float = 4.4,
    fill: str = INK,
    stroke: str = INK,
    sw: float = 0.85,
) -> str:
    d = (
        f"M{cx:.2f},{cy - top_h:.2f} "
        f"L{cx + half_w:.2f},{cy + bot_h:.2f} "
        f"L{cx - half_w:.2f},{cy + bot_h:.2f} Z"
    )
    return path(d, stroke=stroke, sw=sw if stroke != "none" else 0.0, fill=fill)


def draw() -> str:
    W = TEXT_WIDTH_IN * PT_PER_IN  # 367.2 pt (5.10 in)
    H = 345.0  # 4.79 in (well below 545.0 pt ceiling on 7 x 10 in KDP page)

    ml = 4.0
    mr = W - 4.0  # 363.2 pt
    span = mr - ml  # 359.2 pt

    # Linear time axis: 05:35..06:12 America/New_York == 09:35..10:12 UTC (37 min)
    x_axis_l = 96.0
    pt_per_min = 7.0
    total_min = 37
    x_axis_r = x_axis_l + pt_per_min * total_min  # 355.0 pt

    def tx(minutes_after_start: float) -> float:
        return x_axis_l + pt_per_min * minutes_after_start

    x_warn = tx(5)      # 05:40 / 09:40 -> 131.0 pt
    x_green = tx(23)    # 05:58 / 09:58 -> 257.0 pt
    x_due = tx(25)      # 06:00 / 10:00 -> 271.0 pt
    x_arrive = tx(32)   # 06:07 / 10:07 -> 320.0 pt

    # Vertical bands
    y_top_rule = 36.5
    y_axis_top = 84.0
    y_track_mid = 150.0
    y_axis_bot = 236.0
    y1 = 126.0  # Track 1 (internal job clock) centerline
    y2 = 191.0  # Track 2 (customer delivery clock) centerline
    y_key_rule = 267.0
    y_key_cy = 276.8
    y_obl_rule = 286.5

    body: list[str] = []

    # Opaque PAPER backdrop (zero transparency)
    body.append(rect(0.0, 0.0, W, H, fill=PAPER, stroke="none", sw=0))

    # --- Band 1: Header + top-right constructed Lab corner badge ---
    body.append(text(6.0, 17.6, "Two honest clocks on order W-17", size=9.8, weight="bold", fill=INK, anchor="start"))
    body.append(
        text(
            6.0,
            29.6,
            "Same morning, opposite verdicts across the service boundary",
            size=8.0,
            weight="normal",
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    badge_w = 137.2
    badge_x = mr - badge_w  # 226.0 pt
    body.append(rect(badge_x, 6.0, badge_w, 20.0, fill=TINT, stroke=GRAY_DARK, sw=0.85, rx=1.5))
    body.append(
        text(
            badge_x + badge_w / 2.0,
            18.7,
            "Constructed Lab (W-17); illustrative",
            size=8.0,
            weight="normal",
            fill=INK,
            anchor="middle",
        )
    )
    body.append(line(ml, y_top_rule, mr, y_top_rule, stroke=INK, sw=1.25))

    # --- Band 2: Track background lanes (before vertical grid & deadline rule) ---
    # Track 1: shaded TINT band with solid dark-gray left rail
    body.append(rect(ml, y_axis_top, span, y_track_mid - y_axis_top, fill=TINT, stroke="none", sw=0))
    body.append(rect(ml, y_axis_top, 3.2, y_track_mid - y_axis_top, fill=GRAY_DARK, stroke="none", sw=0))
    # Track 2: white band (backdrop) with bold dashed ink left rail
    body.append(line(ml + 1.6, y_track_mid + 2.5, ml + 1.6, y_axis_bot - 2.5, stroke=INK, sw=1.45, dash="4.0, 2.5"))

    # Vertical 5-minute plot gridlines + outer end boundaries
    tick_minutes = list(range(0, 36, 5))  # 0, 5, 10, 15, 20, 25, 30, 35
    for m in tick_minutes:
        xm = tx(m)
        if m == 25:
            continue  # bold dashed contractual deadline rule sits here
        body.append(line(xm, y_axis_top, xm, y_axis_bot, stroke=GRAY_LIGHT, sw=0.85))
    body.append(line(x_axis_r, y_axis_top, x_axis_r, y_axis_bot, stroke=GRAY_LIGHT, sw=0.85))

    # Pure-vector diagonal hatch shading the 7-min late overshoot zone on Track 2
    hatch_y = y2 - 9.5
    hatch_h = 19.0
    body.append(rect(x_due, hatch_y, x_arrive - x_due, hatch_h, fill=PAPER, stroke="none", sw=0))
    body.extend(clip_diag_hatch(x_due, hatch_y, x_arrive - x_due, hatch_h, step=6.8, stroke=GRAY_DARK, sw=0.85))
    body.append(line(x_arrive, hatch_y, x_arrive, hatch_y + hatch_h, stroke=GRAY_DARK, sw=0.85))
    # Opaque knockout channel inside the hatch so the bold dashed delivery line stays sharp
    body.append(rect(x_due + 1.2, y2 - 3.6, (x_arrive - x_due) - 6.8, 7.2, fill=PAPER, stroke="none", sw=0))

    # Horizontal divider separating Track 1 and Track 2
    body.append(line(ml, y_track_mid, mr, y_track_mid, stroke=GRAY_DARK, sw=0.85))

    # --- Top deadline banner & full-height vertical dashed reference rule ---
    due_pill_w = 162.0
    due_pill_x = x_due - due_pill_w / 2.0  # 190.0..352.0 pt
    due_pill_y = 42.0
    due_pill_h = 16.5
    body.append(line(x_due, due_pill_y + due_pill_h, x_due, y_axis_bot, stroke=INK, sw=1.30, dash="4.4, 2.8"))
    body.append(rect(due_pill_x, due_pill_y, due_pill_w, due_pill_h, fill=INK, stroke=INK, sw=1.00, rx=1.5))
    body.append(
        text(
            x_due,
            due_pill_y + 10.9,
            "Contractual deadline: 06:00 (10:00 UTC)",
            size=8.0,
            weight="bold",
            fill=PAPER,
            anchor="middle",
        )
    )

    # --- Dual horizontal time axes (top: America/New_York, bottom: UTC) ---
    body.append(
        text(x_axis_l, 66.5, "America/New_York, July 15, 2026", size=8.0, weight="bold", fill=INK, anchor="start")
    )
    body.append(text(6.0, 78.2, "Clock / scope", size=8.0, weight="bold", fill=GRAY_DARK, anchor="start"))

    body.append(line(x_axis_l, y_axis_top, x_axis_r, y_axis_top, stroke=INK, sw=1.00))
    body.append(line(x_axis_l, y_axis_bot, x_axis_r, y_axis_bot, stroke=INK, sw=1.00))

    for m in tick_minutes:
        xm = tx(m)
        loc_total = 5 * 60 + 35 + m
        utc_total = 9 * 60 + 35 + m
        loc_lbl = f"{loc_total // 60:02d}:{loc_total % 60:02d}"
        utc_lbl = f"{utc_total // 60:02d}:{utc_total % 60:02d}"
        is_due = m == 25
        tick_stroke = INK if is_due else GRAY_DARK
        tick_sw = 1.20 if is_due else 0.85
        lbl_weight = "bold" if is_due else "normal"
        lbl_fill = INK if is_due else GRAY_DARK

        body.append(line(xm, y_axis_top, xm, y_axis_top - 3.3, stroke=tick_stroke, sw=tick_sw))
        if is_due:
            body.append(rect(xm - 12.8, 69.4, 25.6, 10.8, fill=PAPER, stroke="none", sw=0))
        body.append(text(xm, 78.2, loc_lbl, size=8.0, weight=lbl_weight, fill=lbl_fill, anchor="middle"))

        body.append(line(xm, y_axis_bot, xm, y_axis_bot + 3.3, stroke=tick_stroke, sw=tick_sw))
        body.append(text(xm, 249.0, utc_lbl, size=8.0, weight=lbl_weight, fill=lbl_fill, anchor="middle"))

    # End-cap ticks at 06:12 local / 10:12 UTC and short reference notches at 05:58 & 10:07
    body.append(line(x_axis_r, y_axis_top, x_axis_r, y_axis_top - 2.6, stroke=GRAY_DARK, sw=0.85))
    body.append(line(x_axis_r, y_axis_bot, x_axis_r, y_axis_bot + 2.6, stroke=GRAY_DARK, sw=0.85))
    body.append(line(x_green, y_axis_top, x_green, y_axis_top + 2.8, stroke=ACCENT, sw=1.05))
    body.append(line(x_arrive, y_axis_bot, x_arrive, y_axis_bot - 2.8, stroke=INK, sw=1.05))

    body.append(text(x_axis_l, 260.8, "UTC, July 15, 2026", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(
        text(x_axis_r, 260.8, "5-min ticks; ends 10:12 UTC", size=8.0, weight="normal", fill=GRAY_DARK, anchor="end")
    )

    # --- Band 3: Track 1 (Internal job clock) ---
    body.append(text(12.0, 107.0, "Internal job clock", size=8.4, weight="bold", fill=INK, anchor="start"))
    body.append(text(12.0, 118.0, "Inside boundary", size=8.0, weight="normal", fill=GRAY_DARK, anchor="start"))
    body.append(rect(12.0, 124.5, 68.0, 14.0, fill=ACCENT, stroke=INK, sw=0.90, rx=1.5))
    body.append(text(46.0, 134.1, "Reports: green", size=8.0, weight="bold", fill=PAPER, anchor="middle"))

    # Callout box A: Queue entry: warning decision (above 05:40 hollow diamond)
    ba_x, ba_y, ba_w, ba_h = 99.0, 89.5, 76.0, 23.5
    body.append(rect(ba_x, ba_y, ba_w, ba_h, fill=PAPER, stroke=GRAY_DARK, sw=0.85, rx=0))
    body.append(text(ba_x + ba_w / 2.0, ba_y + 9.8, "Queue entry:", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(
        text(ba_x + ba_w / 2.0, ba_y + 19.3, "warning decision", size=8.0, weight="normal", fill=INK, anchor="middle")
    )
    body.append(line(x_warn, ba_y + ba_h + 0.7, x_warn, y1 - 7.4, stroke=GRAY_DARK, sw=0.85))

    # Callout box B: Job turns green: 05:58 (09:58 UTC) (5.0 pt clear left of 06:00 deadline)
    bb_x, bb_y, bb_w, bb_h = 186.0, 89.5, 80.0, 23.5
    body.append(rect(bb_x, bb_y, bb_w, bb_h, fill=PAPER, stroke="none", sw=0, rx=0))
    body.append(rect(bb_x, bb_y, 3.2, bb_h, fill=ACCENT, stroke="none", sw=0))
    body.append(rect(bb_x, bb_y, bb_w, bb_h, fill="none", stroke=INK, sw=1.10, rx=0))
    bb_tcx = bb_x + 3.2 + (bb_w - 3.2) / 2.0
    body.append(text(bb_tcx, bb_y + 9.8, "Job turns green:", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text(bb_tcx, bb_y + 19.3, "05:58 (09:58 UTC)", size=8.0, weight="normal", fill=INK, anchor="middle"))
    body.append(line(x_green, bb_y + bb_h + 0.7, x_green, y1 - 7.0, stroke=INK, sw=0.95))

    # Halos behind bar so vertical gridlines clear endpoints while solid bar meets markers cleanly
    body.append(diamond(x_warn, y1, r=7.2, fill=TINT, stroke="none", sw=0))
    body.append(circle(x_green, y1, r=6.8, fill=TINT, stroke="none", sw=0))

    # Solid bar from 05:40 to 05:58
    bar_h = 6.0
    body.append(rect(x_warn, y1 - bar_h / 2.0, x_green - x_warn, bar_h, fill=ACCENT, stroke=INK, sw=0.95))

    # Endpoint markers
    body.append(diamond(x_warn, y1, r=5.4, fill=PAPER, stroke=INK, sw=1.45))
    body.append(circle(x_green, y1, r=5.0, fill=ACCENT, stroke=INK, sw=1.40))

    # Sub-labels beneath Track 1 bar with TINT knockouts over gridlines
    body.append(rect(x_warn - 30.5, 134.8, 61.0, 10.6, fill=TINT, stroke="none", sw=0))
    body.append(text(x_warn, 143.0, "05:40 (09:40 UTC)", size=8.0, weight="normal", fill=GRAY_DARK, anchor="middle"))

    body.append(rect(189.5, 134.8, 76.0, 10.6, fill=TINT, stroke="none", sw=0))
    body.append(text(264.0, 143.0, "2 min before deadline", size=8.0, weight="normal", fill=GRAY_DARK, anchor="end"))

    # Status note right of deadline inside Track 1
    body.append(rect(278.5, 113.2, 70.0, 23.0, fill=TINT, stroke="none", sw=0))
    body.append(text(313.5, 122.9, "Status stays green", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"))
    body.append(text(313.5, 132.4, "clock stops at 05:58", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"))

    # --- Band 4: Track 2 (Customer delivery clock) ---
    body.append(text(12.0, 173.0, "Customer delivery", size=8.4, weight="bold", fill=INK, anchor="start"))
    body.append(text(12.0, 183.5, "clock", size=8.4, weight="bold", fill=INK, anchor="start"))
    body.append(text(12.0, 194.5, "Outside boundary", size=8.0, weight="normal", fill=GRAY_DARK, anchor="start"))
    body.append(rect(12.0, 201.0, 68.0, 14.0, fill=PAPER, stroke=INK, sw=1.10, rx=1.5, dash="3.2, 2.0"))
    body.append(text(46.0, 210.6, "Reports: late", size=8.0, weight="bold", fill=INK, anchor="middle"))

    # Dotted vertical guide tying Track 1's 05:40 warning decision to Track 2's origin cap
    body.append(line(x_warn, 146.2, x_warn, y2 - 6.6, stroke=GRAY_DARK, sw=0.90, dash="1.8, 2.6"))
    body.append(line(x_warn, y2 - 5.6, x_warn, y2 + 5.6, stroke=INK, sw=1.35))

    # Quiet inline label above dashed bar before deadline
    body.append(rect(155.0, 173.4, 92.0, 10.6, fill=PAPER, stroke="none", sw=0))
    body.append(text(201.0, 181.6, "Delivery clock still running", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"))

    # Bold dashed ink delivery bar crossing past 06:00 deadline to 06:07 triangle
    body.append(line(x_warn + 1.0, y2, x_arrive - 6.8, y2, stroke=INK, sw=2.45, dash="6.4, 3.2"))

    # Callout box C: File arrives: 06:07 (10:07 UTC) (5.0 pt clear right of 06:00; flush with 06:12 edge)
    bc_x, bc_y, bc_w, bc_h = 276.0, 154.5, 79.0, 23.5
    body.append(rect(bc_x, bc_y, bc_w, bc_h, fill=PAPER, stroke="none", sw=0, rx=0))
    body.append(rect(bc_x, bc_y, 3.2, bc_h, fill=INK, stroke="none", sw=0))
    body.append(rect(bc_x, bc_y, bc_w, bc_h, fill="none", stroke=INK, sw=1.20, rx=0))
    bc_tcx = bc_x + 3.2 + (bc_w - 3.2) / 2.0
    body.append(text(bc_tcx, bc_y + 9.8, "File arrives:", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text(bc_tcx, bc_y + 19.3, "06:07 (10:07 UTC)", size=8.0, weight="normal", fill=INK, anchor="middle"))
    body.append(line(x_arrive, bc_y + bc_h + 0.7, x_arrive, y2 - 8.2, stroke=INK, sw=0.95))

    # Filled upward triangle marker at 06:07 with opaque white halo
    body.append(triangle_up(x_arrive, y2, half_w=7.9, top_h=8.4, bot_h=5.8, fill=PAPER, stroke="none", sw=0))
    body.append(triangle_up(x_arrive, y2, half_w=6.1, top_h=6.5, bot_h=4.4, fill=INK, stroke=INK, sw=0.85))

    # Overshoot bracket spanning 06:00 to 06:07 with framed white knockout badge (right-aligned to 355.0 pt)
    y_brk_top = 202.0
    y_brk_bar = 207.4
    x_brk_mid = (x_due + x_arrive) / 2.0  # 295.5 pt
    body.append(
        path(
            f"M{x_due:.2f},{y_brk_top:.2f} L{x_due:.2f},{y_brk_bar:.2f} "
            f"L{x_arrive:.2f},{y_brk_bar:.2f} L{x_arrive:.2f},{y_brk_top:.2f}",
            stroke=INK,
            sw=1.15,
        )
    )
    gap_w, gap_h = 178.5, 17.0
    gap_x = x_axis_r - gap_w  # 176.5..355.0 pt
    gap_y = 211.5
    body.append(line(x_brk_mid, y_brk_bar, x_brk_mid, gap_y, stroke=INK, sw=1.15))
    body.append(rect(gap_x, gap_y, gap_w, gap_h, fill=PAPER, stroke=INK, sw=1.05, rx=1.5))
    gap_cx = gap_x + gap_w / 2.0
    body.append(
        f'<text x="{gap_cx:.2f}" y="222.60" font-family="{FONT}" font-size="8.0" '
        f'fill="{INK}" text-anchor="middle">'
        f'<tspan font-weight="bold">7 min past contract;</tspan>'
        f" internal status still green</text>"
    )

    # --- Band 5: Single-row compact swatch key ---
    body.append(line(ml, y_key_rule, mr, y_key_rule, stroke=GRAY_LIGHT, sw=0.85))

    body.append(diamond(20.0, y_key_cy, r=3.8, fill=PAPER, stroke=INK, sw=1.30))
    body.append(text(28.0, y_key_cy + 2.6, "Warning decision", size=8.0, fill=INK, anchor="start"))

    body.append(rect(101.0, y_key_cy - 2.6, 17.5, 5.2, fill=ACCENT, stroke=INK, sw=0.85))
    body.append(circle(118.5, y_key_cy, r=3.6, fill=ACCENT, stroke=INK, sw=1.25))
    body.append(text(126.5, y_key_cy + 2.6, "Internal green", size=8.0, fill=INK, anchor="start"))

    body.append(line(188.0, y_key_cy, 205.5, y_key_cy, stroke=INK, sw=2.20, dash="4.8, 2.4"))
    body.append(triangle_up(208.5, y_key_cy, half_w=4.1, top_h=4.4, bot_h=3.0, fill=INK, stroke=INK, sw=0.85))
    body.append(text(217.0, y_key_cy + 2.6, "Customer arrival", size=8.0, fill=INK, anchor="start"))

    sw_x, sw_y, sw_w, sw_h = 287.0, y_key_cy - 4.2, 14.0, 8.4
    body.append(rect(sw_x, sw_y, sw_w, sw_h, fill=PAPER, stroke="none", sw=0))
    body.extend(clip_diag_hatch(sw_x, sw_y, sw_w, sw_h, step=5.0, stroke=GRAY_DARK, sw=0.85))
    body.append(rect(sw_x, sw_y, sw_w, sw_h, fill="none", stroke=GRAY_DARK, sw=0.85))
    body.append(text(305.5, y_key_cy + 2.6, "Past contract", size=8.0, fill=INK, anchor="start"))

    # --- Band 6: Three obligations strip (leaving "once" open) ---
    body.append(line(ml, y_obl_rule, mr, y_obl_rule, stroke=GRAY_LIGHT, sw=0.85))
    body.append(
        text(
            ml,
            296.9,
            "Three obligations from the operator request (order W-17):",
            size=8.0,
            weight="bold",
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    card_w = 115.4
    card_gap = 6.5
    card_y = 301.5
    card_h = 26.5

    c1_x = ml
    c2_x = c1_x + card_w + card_gap
    c3_x = c2_x + card_w + card_gap

    # Obligation 1: predict miss
    body.append(rect(c1_x, card_y, card_w, card_h, fill=PAPER, stroke="none", sw=0, rx=0))
    body.append(rect(c1_x, card_y, 3.0, card_h, fill=INK, stroke="none", sw=0))
    body.append(rect(c1_x, card_y, card_w, card_h, fill="none", stroke=INK, sw=0.95, rx=0))
    body.append(text(c1_x + 8.0, card_y + 10.6, "Obligation 1", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(
        text(c1_x + card_w - 6.5, card_y + 10.6, "Prediction", size=8.0, weight="normal", fill=GRAY_DARK, anchor="end")
    )
    body.append(text(c1_x + 8.0, card_y + 21.0, "Predict miss", size=8.0, weight="normal", fill=INK, anchor="start"))

    # Obligation 2: warn once (open; shaded + dashed border to encode unresolved choice)
    body.append(rect(c2_x, card_y, card_w, card_h, fill=TINT, stroke=INK, sw=1.00, rx=0, dash="3.8, 2.2"))
    body.append(text(c2_x + 7.0, card_y + 10.6, "Obligation 2", size=8.0, weight="bold", fill=INK, anchor="start"))
    pill_w = 27.5
    pill_x = c2_x + card_w - 6.0 - pill_w
    body.append(rect(pill_x, card_y + 2.5, pill_w, 11.2, fill=PAPER, stroke=INK, sw=0.85, rx=1.2))
    body.append(text(pill_x + pill_w / 2.0, card_y + 10.1, "open", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(
        text(c2_x + 7.0, card_y + 21.0, "Warn once (notification)", size=8.0, weight="normal", fill=INK, anchor="start")
    )

    # Obligation 3: queue read-only
    body.append(rect(c3_x, card_y, card_w, card_h, fill=PAPER, stroke="none", sw=0, rx=0))
    body.append(rect(c3_x, card_y, 3.0, card_h, fill=INK, stroke="none", sw=0))
    body.append(rect(c3_x, card_y, card_w, card_h, fill="none", stroke=INK, sw=0.95, rx=0))
    body.append(text(c3_x + 8.0, card_y + 10.6, "Obligation 3", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(
        text(c3_x + card_w - 6.5, card_y + 10.6, "Authority", size=8.0, weight="normal", fill=GRAY_DARK, anchor="end")
    )
    body.append(text(c3_x + 8.0, card_y + 21.0, "Queue read-only", size=8.0, weight="normal", fill=INK, anchor="start"))

    # --- Footer ---
    body.append(
        text(
            ml,
            339.2,
            "Constructed Lab case (not empirical data). Order W-17 clocks stay fixed across the book.",
            size=8.0,
            weight="normal",
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    return svg(W, H, body, TITLE, DESC)


def main() -> int:
    out_dir = FIGURES / "ch01"
    out_dir.mkdir(parents=True, exist_ok=True)
    src_svg = out_dir / f"{SLUG}.src.svg"
    spec_md = out_dir / f"{SLUG}.spec.md"

    src_svg.write_text(draw(), encoding="utf-8")
    finish(src_svg)
    spec_md.write_text(SPEC.format(title=TITLE, caption=CAPTION, alt=ALT), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
