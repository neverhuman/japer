#!/usr/bin/env python3
"""Draw Figure 11-2: Reviewer-hours per day against change volume by review fraction.

Chapter 11 illustrative arithmetic chart (Section 11.1, 11.1.1 Reading Does Not
Scale; complements Run the Numbers without repeating its fixed check-maintenance
hours), built strictly with tools/figures/theme.py in pure vector SVG coordinates
(no matplotlib, no raster images, zero observed fleet data):

- Log-10 x-axis (changes per day from 1 to 10,000, major ticks at each power of
  ten) paired with four muted decade brackets marking illustrative order-of-
  magnitude ranges (single dev, small team, agent fleet, high-rate fleet; no
  measurement claim).
- Log-10 y-axis (reviewer-hours per day from 0.1 to 1,000, major ticks at each
  power of ten; horizontal axis title above the plot frame).
- Formula hours = changes * 0.25 * h, assuming 15 minutes (0.25 h) per full diff
  review and excluding check maintenance, plotted for three B&W-distinct human
  review fractions analytically clipped to the [1, 10,000] x [0.1, 1,000] frame:
    * h = 1.00 (100% read): solid ink line with filled circle markers; enters at
      (1, 0.25), reaches 1,000 h at 4,000 changes/day (2,500 h at 10,000/day in
      the readout table below), crosses 8 h at 32 changes/day.
    * h = 0.10 (10% tiered/sampled): dashed accent line with hollow white-filled
      square markers; enters at (4, 0.1), ends at (10,000, 250), crosses 8 h at
      320 changes/day.
    * h = 0.01 (1% sample only): dotted dark-gray line with filled dark-gray
      ink-outlined upward triangle markers; enters at (40, 0.1), ends at
      (10,000, 25), crosses 8 h at 3,200 changes/day.
- Horizontal dash-dot reference line at y = 8 h labeled One 8-hour reviewer-day,
  with a subtle light tint above 8 h and three vertical tick drop-marks marking
  exact intersections at 32, 320, and 3,200 changes/day.
- Compact bottom readout table listing exact reviewer-hours at 10, 100, 1,000,
  and 10,000 changes/day (including the two values outside the plotted y range)
  alongside the 8-hour crossing column.

    python3 tools/figures/ch11_review_hours.py
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from theme import (  # noqa: E402
    ACCENT,
    FIGURES,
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

FIG_ID = "fig-11-2"
SLUG = "fig-11-2-reviewer-hours-by-rung"
TITLE = "Reviewer-hours per day against change volume by review fraction"
SUBTITLE = "hours = changes \u00d7 0.25 \u00d7 h (15 min per diff)  \u00b7  Illustrative arithmetic, not fleet data"
CAPTION = (
    "Figure 11-2. Illustrative reviewer-hours per day against change volume at three "
    "human-review fractions, assuming 15 minutes per full diff read."
)
ALT = (
    "Log-log line chart plotting illustrative reviewer-hours per day from 0.1 to 1,000 "
    "against changes per day from 1 to 10,000, assuming 15 minutes per full diff read "
    "with the formula hours equals changes times 0.25 times h. Four muted brackets "
    "under the horizontal axis label illustrative scale ranges: single dev from 1 to 10, "
    "small team from 10 to 100, agent fleet from 100 to 1,000, and high-rate fleet from "
    "1,000 to 10,000. A horizontal dash-dot line marks one 8-hour reviewer-day, with "
    "the region above lightly shaded. Three upward straight lines represent human-review "
    "fractions: a solid black line with filled circles for h equals 1.00 or 100 percent "
    "read, entering at 0.25 hours for 1 change, crossing 8 hours at 32 changes per day, "
    "and exiting the top frame at 1,000 hours for 4,000 changes per day; a dashed teal "
    "line with hollow squares for h equals 0.10 or 10 percent tiered or sampled review, "
    "entering at 4 changes, crossing 8 hours at 320 changes per day, and reaching 250 "
    "hours at 10,000 changes per day; and a dotted dark-gray line with filled triangles "
    "for h equals 0.01 or 1 percent sample only, entering at 40 changes, crossing 8 "
    "hours at 3,200 changes per day, and reaching 25 hours at 10,000 changes per day. "
    "A top-left legend box pairs each line style and marker shape. Below the axis, a "
    "compact table lists exact daily reviewer-hours at 10, 100, 1,000, and 10,000 "
    "changes per day: 2.5, 25, 250, and 2,500 hours for h equals 1.00; 0.25, 2.5, 25, "
    "and 250 hours for h equals 0.10; and 0.025, 0.25, 2.5, and 25 hours for h equals "
    "0.01, alongside the 8-hour crossing column at 32, 320, and 3,200 per day. Footer "
    "notes mark the curves as illustrative arithmetic at 15 minutes per diff review "
    "excluding check maintenance, note that scale bands are illustrative ranges rather "
    "than measured claims, and flag values outside the plotted 0.1 to 1,000 hour range."
)

SPEC = """# Figure 11-2: {title}

- **Figure ID:** {fig_id} (Figure 11-2)
- **Title:** {title}
- **Kind:** Line chart (log-10 x-axis vs. log-10 y-axis) with compact plotted-value readout table (deterministic illustrative arithmetic)
- **Section:** 11.1 The Review Bottleneck (11.1.1 Reading Does Not Scale; referenced before insertion; complements Run the Numbers without repeating fixed check-maintenance hours)
- **Purpose:** Visualize the validation bound (1/h) arithmetic showing where full human diff review collapses and where sampled review still hits single-reviewer capacity as daily change volume rises across order-of-magnitude scales.
- **Data:** illustrative (grounded in spine validation-bound arithmetic; no repository counts or observed fleet measurements; exact formula hours = changes * 0.25 * h assuming 15 min per full diff review, excluding check maintenance: h = 1.00 gives 0.25, 2.5, 25, 250, 2,500 h at 1, 10, 100, 1,000, 10,000 changes/day; h = 0.10 gives 0.25, 2.5, 25, 250 h at 10, 100, 1,000, 10,000 changes/day; h = 0.01 gives 0.025, 0.25, 2.5, 25 h at 10, 100, 1,000, 10,000 changes/day; crosses the 8 h reviewer-day line at exactly 32, 320, and 3,200 changes/day).
- **Elements:** Header naming title, formula, and illustrative non-fleet status above a solid ink rule; horizontal y-axis label Reviewer-hours per day (log scale); log-10 x-axis from 1 to 10,000 labeled Changes per day (log scale) with major ticks at 1, 10, 100, 1,000, and 10,000 and four light muted decade brackets underneath (single dev, small team, agent fleet, high-rate fleet; illustrative ranges with no measurement claim); log-10 y-axis from 0.1 to 1,000 with major ticks at 0.1, 1, 10, 100, and 1,000; light-gray major gridlines only; subtle tinted upper field above y = 8 h labeled Over one reviewer-day (opposite Within one reviewer-day below) using zone-matched knockout rectangles over gridlines; horizontal dash-dot reference line at y = 8 h labeled One 8-hour reviewer-day in the right margin; three B&W-distinct upward series lines analytically clipped to the plot bounds, with markers at every in-frame power of ten and direct exit labels: h = 1.00 (100% read) solid black with filled circles (top exit marked 1,000 h at 4,000/day), h = 0.10 (10% tiered/sampled) dashed 6.0,3.0 accent teal with hollow white-filled accent-outlined squares (ending at 250 h/day), and h = 0.01 (1% sample only) dotted 2.0,2.5 dark gray with filled dark-gray ink-outlined upward triangles (ending at 25 h/day); three vertical tick drop-marks on the y = 8 h line labeled 32, 320, and 3,200; framed opaque white top-left legend box pairing symmetric line swatches and marker glyphs; compact readout table beneath the x-axis reporting exact daily reviewer-hours at 10, 100, 1,000, and 10,000 changes/day (flagging 0.025 h and 2,500 h as outside the plotted y range) alongside a shaded Hits 8 h at column (32/day, 320/day, 3,200/day); two-line footer restating illustrative arithmetic at 15 min per diff review excluding check maintenance, illustrative scale bands, and the off-range footnote.
- **The one thing to see:** Reading every diff exhausts one reviewer-day at 32 changes/day, and even a 1% sample hits the same wall at 3,200 changes/day unless the human fraction shrinks further.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch11_review_hours.py`. Do not redraw or relabel; change the generator.
"""

HOURS_PER_REVIEW = 0.25  # 15 minutes per full diff read
REVIEWER_DAY_HOURS = 8.0
X_MIN, X_MAX = 1.0, 10000.0
Y_MIN, Y_MAX = 0.1, 1000.0
X_TICKS = (1, 10, 100, 1000, 10000)
Y_TICKS = (0.1, 1.0, 10.0, 100.0, 1000.0)
TABLE_VOLUMES = (10, 100, 1000, 10000)
SCALE_BANDS = (
    (1.0, 10.0, "single dev"),
    (10.0, 100.0, "small team"),
    (100.0, 1000.0, "agent fleet"),
    (1000.0, 10000.0, "high-rate fleet"),
)

assert '"' not in ALT and "{" not in ALT and "}" not in ALT, "Alt text must not contain double quotes or braces"
for _field_name, _field_val in (("TITLE", TITLE), ("SUBTITLE", SUBTITLE), ("CAPTION", CAPTION), ("ALT", ALT), ("SPEC", SPEC)):
    assert "\u2014" not in _field_val, f"Em dash found in {_field_name}"


def review_hours(changes: float, h: float) -> float:
    return changes * HOURS_PER_REVIEW * h


def crossing_changes(h: float, limit_hours: float = REVIEWER_DAY_HOURS) -> float:
    return limit_hours / (HOURS_PER_REVIEW * h)


def clipped_endpoints(h: float) -> tuple[tuple[float, float], tuple[float, float]]:
    """Return exact (changes, hours) entry and exit points inside [X_MIN, X_MAX] x [Y_MIN, Y_MAX]."""
    x_start = max(X_MIN, Y_MIN / (HOURS_PER_REVIEW * h))
    x_end = min(X_MAX, Y_MAX / (HOURS_PER_REVIEW * h))
    return (x_start, review_hours(x_start, h)), (x_end, review_hours(x_end, h))


def fmt_y_tick(val: float) -> str:
    return "0.1" if val < 1.0 else f"{int(val):,}"


def fmt_hours_cell(val: float) -> str:
    if val >= 10.0:
        return f"{int(round(val)):,} h"
    if val >= 1.0:
        return f"{val:.1f} h"
    if val >= 0.1:
        return f"{val:.2f} h"
    return f"{val:.3f} h"


def draw_marker(cx: float, cy: float, kind: str, scale: float = 1.0) -> str:
    """Draw B&W-distinct point markers (filled circle, hollow square, filled triangle)."""
    if kind == "circle":
        r = 2.85 * scale
        return f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{INK}" stroke="none"/>'
    if kind == "square":
        side = 5.2 * scale
        half = side / 2.0
        return rect(cx - half, cy - half, side, side, fill=PAPER, stroke=ACCENT, sw=1.30)
    # Upward filled triangle outlined in black ink for crisp separation in grayscale print
    top_y = cy - 3.35 * scale
    bot_y = cy + 2.45 * scale
    half_w = 3.25 * scale
    pts = f"{cx:.2f},{top_y:.2f} {cx + half_w:.2f},{bot_y:.2f} {cx - half_w:.2f},{bot_y:.2f}"
    return f'<polygon points="{pts}" fill="{GRAY_DARK}" stroke="{INK}" stroke-width="0.85" stroke-linejoin="round"/>'


def draw() -> str:
    W = TEXT_WIDTH_IN * PT_PER_IN  # 367.2 pt (5.10 in printed text width)
    H = 406.0  # 5.64 in (<= 545.0 pt; fits one 7 x 10 in page with caption)
    mx = 6.0
    right = W - mx  # 361.2 pt
    body: list[str] = []

    # Opaque paper backdrop (required for KDP print compliance)
    body.append(rect(0.0, 0.0, W, H, fill=PAPER, stroke="none", sw=0))

    # Header block
    body.append(text(mx, 15.6, TITLE, size=10.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(mx, 27.3, SUBTITLE, size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(line(mx, 34.0, right, 34.0, stroke=INK, sw=0.88))

    # Plot geometry: 4 log decades on each axis (67.0 pt/decade x, 50.0 pt/decade y)
    px0, px1 = 36.0, 304.0
    py0, py1 = 62.0, 262.0
    plot_w = px1 - px0  # 268.0 pt
    plot_h = py1 - py0  # 200.0 pt
    log_x0, log_x_span = math.log10(X_MIN), math.log10(X_MAX) - math.log10(X_MIN)
    log_y0, log_y_span = math.log10(Y_MIN), math.log10(Y_MAX) - math.log10(Y_MIN)

    def sx(changes: float) -> float:
        return px0 + ((math.log10(changes) - log_x0) / log_x_span) * plot_w

    def sy(hours: float) -> float:
        return py1 - ((math.log10(hours) - log_y0) / log_y_span) * plot_h

    y_ref = sy(REVIEWER_DAY_HOURS)  # 166.85 pt (4.85 pt cleanly below y = 10 gridline at 162.00 pt)

    # Horizontal y-axis title above the left edge (zero rotated labels)
    body.append(
        text(mx, 50.8, "Reviewer-hours per day (log scale)", size=8.1, weight="bold", fill=INK, anchor="start")
    )

    # Subtle tinted region above one 8-hour reviewer-day (redundant with dash-dot line + label)
    body.append(rect(px0, py0, plot_w, y_ref - py0, fill=TINT, stroke="none", sw=0))

    # Major power-of-ten gridlines only (sw = 0.84 pt clears 0.80 pt after PDF/SVG conversion)
    for xv in X_TICKS[1:]:
        gx = sx(float(xv))
        body.append(line(gx, py0, gx, py1, stroke=GRAY_LIGHT, sw=0.84))
    for yv in Y_TICKS[1:]:
        gy = sy(yv)
        body.append(line(px0, gy, px1, gy, stroke=GRAY_LIGHT, sw=0.84))

    # Quiet zone annotations with zone-matched knockout rects breaking underlying gridlines
    body.append(rect(px0 + 5.5, 143.0, 82.0, 11.4, fill=TINT, stroke="none", sw=0))
    body.append(
        text(px0 + 7.5, 151.4, "Over one reviewer-day", size=8.0, style="italic", fill=GRAY_DARK, anchor="start")
    )
    body.append(rect(px1 - 92.5, 243.4, 87.0, 11.4, fill=PAPER, stroke="none", sw=0))
    body.append(
        text(px1 - 7.5, 251.8, "Within one reviewer-day", size=8.0, style="italic", fill=GRAY_DARK, anchor="end")
    )

    # Bottom and left axes
    body.append(line(px0, py0, px0, py1, stroke=INK, sw=1.10))
    body.append(line(px0, py1, px1, py1, stroke=INK, sw=1.10))

    # Y-axis major ticks and labels
    for yv in Y_TICKS:
        ty = sy(yv)
        body.append(line(px0 - 3.8, ty, px0, ty, stroke=INK, sw=0.88))
        body.append(text(px0 - 6.0, ty + 2.7, fmt_y_tick(yv), size=8.0, fill=INK, anchor="end"))

    # X-axis major ticks and labels
    for xv in X_TICKS:
        tx = sx(float(xv))
        body.append(line(tx, py1, tx, py1 + 4.0, stroke=INK, sw=0.88))
        body.append(text(tx, py1 + 13.6, f"{xv:,}", size=8.0, fill=INK, anchor="middle"))

    # Horizontal dash-dot reference line at y = 8 h
    body.append(line(px0, y_ref, px1 + 3.5, y_ref, stroke=GRAY_DARK, sw=1.15, dash="6.5,2.5,1.8,2.5"))
    body.append(text(px1 + 7.0, y_ref - 1.4, "One 8-hour", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(px1 + 7.0, y_ref + 8.4, "reviewer-day", size=8.0, weight="bold", fill=INK, anchor="start"))

    # Three illustrative review-fraction curves (drawn back-to-front)
    series_specs = (
        (0.01, "triangle", GRAY_DARK, 1.70, "2.0,2.5"),
        (0.10, "square", ACCENT, 1.70, "6.0,3.0"),
        (1.00, "circle", INK, 1.75, ""),
    )
    for h, marker_kind, stroke_col, sw, dash in series_specs:
        (x0, y0), (x1, y1) = clipped_endpoints(h)
        body.append(line(sx(x0), sy(y0), sx(x1), sy(y1), stroke=stroke_col, sw=sw, dash=dash))

    # Markers at each in-frame power of ten
    for h, marker_kind, _col, _sw, _dash in series_specs:
        for xv in X_TICKS:
            yv = review_hours(float(xv), h)
            if Y_MIN <= yv <= Y_MAX:
                body.append(draw_marker(sx(float(xv)), sy(yv), marker_kind))

    # Direct series endpoint labels outside plot frame
    x_exit_full = sx(4000.0)  # 277.34 pt where h = 1.00 exits y = 1,000
    body.append(line(x_exit_full, py0 - 4.0, x_exit_full, py0, stroke=INK, sw=0.95))
    body.append(
        text(x_exit_full, py0 - 7.0, "h = 1.00  (1,000 h at 4,000/day)", size=8.0, weight="bold", fill=INK, anchor="middle")
    )

    y_end_10 = sy(review_hours(10000.0, 0.10))  # 250 h
    body.append(text(px1 + 7.0, y_end_10 - 1.5, "h = 0.10", size=8.0, weight="bold", fill=ACCENT, anchor="start"))
    body.append(text(px1 + 7.0, y_end_10 + 8.3, "250 h/day", size=8.0, fill=GRAY_DARK, anchor="start"))

    y_end_01 = sy(review_hours(10000.0, 0.01))  # 25 h
    body.append(text(px1 + 7.0, y_end_01 - 1.5, "h = 0.01", size=8.0, weight="bold", fill=GRAY_DARK, anchor="start"))
    body.append(text(px1 + 7.0, y_end_01 + 8.3, "25 h/day", size=8.0, fill=GRAY_DARK, anchor="start"))

    # Three vertical tick drop-marks on y = 8 h at 32, 320, and 3,200 changes/day
    crossings = (
        (1.00, "32", INK, 16.0),
        (0.10, "320", ACCENT, 21.0),
        (0.01, "3,200", GRAY_DARK, 27.0),
    )
    for h, lbl, tick_col, halo_w in crossings:
        cx = sx(crossing_changes(h))
        # Short crosshair spur cleanly marks the exact intersection without hitting the y = 10 gridline
        body.append(line(cx, y_ref - 2.3, cx, y_ref + 10.8, stroke=tick_col, sw=1.25))
        body.append(rect(cx - halo_w / 2.0, y_ref + 12.2, halo_w, 10.6, fill=PAPER, stroke="none", sw=0))
        body.append(text(cx, y_ref + 20.4, lbl, size=8.0, weight="bold", fill=INK, anchor="middle"))

    # Top-left opaque framed legend box (clears h = 1.00 curve by > 12 pt)
    lx, ly, lw, lh = px0 + 7.0, py0 + 7.0, 144.0, 48.0
    body.append(rect(lx, ly, lw, lh, fill=PAPER, stroke=GRAY_LIGHT, sw=0.90))
    sw_x0, sw_w = lx + 7.0, 24.0
    sw_mid = sw_x0 + sw_w / 2.0
    lbl_x = sw_x0 + sw_w + 5.5

    # Row 1: h = 1.00 solid ink + filled circle
    ry1 = ly + 10.5
    body.append(line(sw_x0, ry1, sw_x0 + sw_w, ry1, stroke=INK, sw=1.75))
    body.append(draw_marker(sw_mid, ry1, "circle", scale=0.96))
    body.append(text(lbl_x, ry1 + 2.7, "h = 1.00 (100% read)", size=8.0, fill=INK, anchor="start"))

    # Row 2: h = 0.10 symmetric explicit dashes + hollow square
    ry2 = ly + 24.0
    d_dash = (
        f"M{sw_x0:.2f},{ry2:.2f} L{sw_x0 + 6.0:.2f},{ry2:.2f} "
        f"M{sw_x0 + 9.0:.2f},{ry2:.2f} L{sw_x0 + 15.0:.2f},{ry2:.2f} "
        f"M{sw_x0 + 18.0:.2f},{ry2:.2f} L{sw_x0 + 24.0:.2f},{ry2:.2f}"
    )
    body.append(path(d_dash, stroke=ACCENT, sw=1.70))
    body.append(draw_marker(sw_mid, ry2, "square", scale=0.96))
    body.append(text(lbl_x, ry2 + 2.7, "h = 0.10 (10% tiered/sampled)", size=8.0, fill=INK, anchor="start"))

    # Row 3: h = 0.01 symmetric explicit dots + filled upward triangle
    ry3 = ly + 37.5
    dot_starts = (0.0, 4.4, 8.8, 13.2, 17.6, 22.0)
    d_dots = " ".join(f"M{sw_x0 + dx:.2f},{ry3:.2f} L{sw_x0 + dx + 2.0:.2f},{ry3:.2f}" for dx in dot_starts)
    body.append(path(d_dots, stroke=GRAY_DARK, sw=1.70))
    body.append(draw_marker(sw_mid, ry3, "triangle", scale=0.96))
    body.append(text(lbl_x, ry3 + 2.7, "h = 0.01 (1% sample only)", size=8.0, fill=INK, anchor="start"))

    # Muted order-of-magnitude scale brackets beneath x-axis ticks (illustrative, no measurement claim)
    br_top, br_bot = py1 + 17.8, py1 + 21.2
    for d0, d1, band_lbl in SCALE_BANDS:
        bx0 = sx(d0) + 3.2
        bx1 = sx(d1) - 3.2
        d_br = f"M{bx0:.2f},{br_top:.2f} L{bx0:.2f},{br_bot:.2f} L{bx1:.2f},{br_bot:.2f} L{bx1:.2f},{br_top:.2f}"
        body.append(path(d_br, stroke=GRAY_LIGHT, sw=0.85))
        body.append(
            text((bx0 + bx1) / 2.0, br_bot + 9.4, band_lbl, size=8.0, style="italic", fill=GRAY_DARK, anchor="middle")
        )

    # X-axis title
    body.append(
        text((px0 + px1) / 2.0, py1 + 43.8, "Changes per day (log scale)", size=8.1, weight="bold", fill=INK, anchor="middle")
    )

    # Compact exact-hours readout table (includes values outside the plotted 0.1 to 1,000 h range)
    tbl_top = 316.0
    row_h = 15.0
    tbl_w = right - mx  # 355.2 pt
    col_x = (150.0, 190.0, 229.0, 271.0, 315.0, right)  # boundaries for 4 volume cols + Hits 8 h col
    hit_x0, hit_w = col_x[4], col_x[5] - col_x[4]

    # Header tint strip and shaded 8-hour crossing column
    body.append(rect(mx, tbl_top, tbl_w, row_h, fill=TINT, stroke="none", sw=0))
    body.append(rect(hit_x0, tbl_top + row_h, hit_w, row_h * 3.0, fill=TINT, stroke="none", sw=0))

    # Table rules
    body.append(line(mx, tbl_top, right, tbl_top, stroke=INK, sw=0.90))
    body.append(line(mx, tbl_top + row_h, right, tbl_top + row_h, stroke=INK, sw=0.85))
    body.append(line(mx, tbl_top + row_h * 2.0, right, tbl_top + row_h * 2.0, stroke=GRAY_LIGHT, sw=0.84))
    body.append(line(mx, tbl_top + row_h * 3.0, right, tbl_top + row_h * 3.0, stroke=GRAY_LIGHT, sw=0.84))
    body.append(line(mx, tbl_top + row_h * 4.0, right, tbl_top + row_h * 4.0, stroke=INK, sw=0.90))
    body.append(line(hit_x0, tbl_top, hit_x0, tbl_top + row_h * 4.0, stroke=GRAY_LIGHT, sw=0.84))

    hdr_y = tbl_top + 10.3
    body.append(text(mx + 4.0, hdr_y, "Review fraction", size=8.0, weight="bold", fill=INK, anchor="start"))
    for i, vol in enumerate(TABLE_VOLUMES):
        cx = (col_x[i] + col_x[i + 1]) / 2.0
        body.append(text(cx, hdr_y, f"{vol:,}/day", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text(hit_x0 + hit_w / 2.0, hdr_y, "Hits 8 h", size=8.0, weight="bold", fill=INK, anchor="middle"))

    table_rows = (
        (1.00, "circle", "h = 1.00 (100% read)", "32/day"),
        (0.10, "square", "h = 0.10 (10% tiered/sampled)", "320/day"),
        (0.01, "triangle", "h = 0.01 (1% sample only)", "3,200/day"),
    )
    for r_idx, (h, marker_kind, row_lbl, hit_lbl) in enumerate(table_rows, start=1):
        ry_top = tbl_top + r_idx * row_h
        ry_mid = ry_top + row_h / 2.0
        ry_txt = ry_top + 10.4
        body.append(draw_marker(mx + 7.5, ry_mid, marker_kind, scale=0.84))
        body.append(text(mx + 14.5, ry_txt, row_lbl, size=8.0, fill=INK, anchor="start"))
        for i, vol in enumerate(TABLE_VOLUMES):
            val = review_hours(float(vol), h)
            suffix = "*" if (val < Y_MIN or val > Y_MAX) else ""
            cx = (col_x[i] + col_x[i + 1]) / 2.0
            body.append(text(cx, ry_txt, fmt_hours_cell(val) + suffix, size=8.0, fill=INK, anchor="middle"))
        hit_col = ACCENT if h == 0.10 else INK
        body.append(text(hit_x0 + hit_w / 2.0, ry_txt, hit_lbl, size=8.0, weight="bold", fill=hit_col, anchor="middle"))

    # Footer notes
    foot_y = tbl_top + row_h * 4.0 + 12.2  # 388.2 pt
    body.append(
        text(
            mx,
            foot_y,
            "Illustrative arithmetic at 15 min per diff review; excludes check maintenance.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(
        text(
            mx,
            foot_y + 10.6,
            "Scale bands are illustrative ranges, not measured claims. *Outside plotted 0.1 to 1,000 h range.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    return svg(W, H, body, TITLE, ALT)


def main() -> int:
    # Verify exact illustrative arithmetic prior to rendering
    assert [review_hours(v, 1.00) for v in TABLE_VOLUMES] == [2.5, 25.0, 250.0, 2500.0]
    assert [review_hours(v, 0.10) for v in TABLE_VOLUMES] == [0.25, 2.5, 25.0, 250.0]
    assert [round(review_hours(v, 0.01), 6) for v in TABLE_VOLUMES] == [0.025, 0.25, 2.5, 25.0]
    assert [int(round(crossing_changes(h))) for h in (1.00, 0.10, 0.01)] == [32, 320, 3200]

    dest = FIGURES / "ch11" / SLUG
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    src_text = draw()
    assert "\u2014" not in src_text, "Em dash found in source SVG"
    src.write_text(src_text, encoding="utf-8")
    finish(src)
    dest.with_name(dest.name + ".spec.md").write_text(
        SPEC.format(fig_id=FIG_ID, title=TITLE, caption=CAPTION, alt=ALT),
        encoding="utf-8",
    )
    print(f"ch11_review_hours: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
