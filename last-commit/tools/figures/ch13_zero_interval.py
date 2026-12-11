#!/usr/bin/env python3
"""Draw Figure 13-3: Paired score difference between DOPE v3 and ARF, with 95% interval crossing zero.

Chapter 13 (Section 13.5, When the Interval Includes Zero) pure-vector
point-and-interval dot plot built strictly with tools/figures/theme.py
(zero matplotlib, zero raster images, zero em dashes, every drawn stroke
>= 0.85 pt, every label >= 8.0 pt in Linux Biolinum O).

Verified real-data inputs (DOPE repository revision 3808969b45fa, read
December 10, 2026; ledger entries listed in caption and spec Data line only):
- Point difference (DOPE v3 minus ARF, 4x synthetic sampling, development
  report splits): +10.8 points.
- 95% confidence interval: -3.5 to +29.5 points (crosses zero; neither
  McNemar's test, Newcombe method-10, nor Efron's bootstrap is attached).
- Scope disclosure: 29 of 33 status-file rows carry selection_exposed_validation;
  dataset count is not stated on that README row; sealed confirmation panel is
  not run; scientific status remains HOLD under the frozen v4 bar (on the six-
  panel v4 scoreboard, two development panels read PROMOTE under the
  scoreboard's own rule and four read HOLD, and no panel meets the frozen v4
  bar); no formal differential privacy and not HIPAA de-identification.

Standalone arm means (87.9 and 77.2) are intentionally omitted here to keep
this exhibit strictly on the verbatim paired-difference row without implying
an unconfirmed rounding reconciliation, and the unitless roadmap delta (-0.37)
is omitted per plan.

    python3 tools/figures/ch13_zero_interval.py
"""

from __future__ import annotations

import math
import re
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

MINUS = "\u2212"

FIG_ID = "fig-13-3"
TITLE = "Paired score difference between DOPE v3 and ARF, with 95% interval crossing zero"
DISPLAY_TITLE = "Paired score difference: DOPE v3 minus ARF"
DISPLAY_SUBTITLE = "Development report splits, 4x sampling  \u00b7  95% confidence interval (points)"

# Verified verbatim paired-difference statistics (R-DP-03)
POINT_DIFF = 10.8
CI_LOW = -3.5
CI_HIGH = 29.5
X_MIN = -10.0
X_MAX = 35.0
X_TICKS = (-10, -5, 0, 5, 10, 15, 20, 25, 30, 35)

CAPTION = (
    "Figure 13-3. Paired score difference between DOPE v3 and ARF on "
    "selection-exposed development splits, with its 95% interval crossing zero "
    "(R-DP-03, R-DP-07, R-DP-08, DOPE repository read December 10, 2026)."
)

ALT = (
    "A horizontal point-and-interval dot plot spanning minus 10 to plus 35 points, "
    "titled Paired score difference, DOPE v3 minus ARF, with a dark STATUS HOLD badge "
    "at the top right and an axis labeled Paired score difference, DOPE v3 minus ARF, "
    "in points. A compact legend marks four symbols: a filled diamond for point "
    "difference, a capped bar for the 95 percent interval, a dashed vertical line for "
    "the null line at zero, and a diagonally hatched rectangle for the zero-crossing "
    "portion. The plot splits at a thick dashed vertical line at zero, labeled No "
    "difference (0) above the frame. To the left of zero, a light tinted region with "
    "upward-sloping diagonal hatching is headed ARF ahead (less than 0). To the right "
    "of zero, a white region with light vertical gridlines every 5 points is headed "
    "DOPE v3 ahead (greater than 0). A single horizontal 95 percent interval bar with "
    "tall dark vertical end caps runs from minus 3.5 to plus 29.5 points, with a "
    "filled teal, black-rimmed diamond at plus 10.8 points; labels aligned above the "
    "marks read Lower 95 percent minus 3.5, Point difference plus 10.8 points, and "
    "Upper 95 percent plus 29.5. The overlapping span from minus 3.5 to 0 is framed "
    "and filled with opposing downward-sloping diagonal hatching, and an angled arrow "
    "connects it to a bordered callout box reading Interval crosses zero: lead not "
    "established, compatible with loss, zero, or gain, not equivalence. Below the axis, "
    "a bordered, left-striped scope box states four facts: development splits with 29 "
    "of 33 rows tagged selection_exposed_validation, 4x synthetic sampling with dataset "
    "count not stated in README, status HOLD under the frozen v4 bar with sealed "
    "confirmation panel not run, and no formal differential privacy and not HIPAA "
    "de-identification. A footer line directs readers to see the sources in the caption."
)

SPEC = """# Figure 13-3: {title}

- **Figure ID:** {fig_id} (Figure 13-3)
- **Title:** {title}
- **Kind:** Horizontal point-and-interval dot plot (real data; signed difference anchored on a vertical dashed null line at zero)
- **Section:** 13.5 Statistics for Engineers (13.5.4 When the Interval Includes Zero; cross-referenced from Failure File and 13.10.3)
- **Purpose:** Show that a positive point difference (+10.8 points) remains statistically unestablished when its 95% confidence interval (-3.5 to +29.5 points) crosses zero, and model complete chart-level scope, status, and privacy disclosure without attaching an unstated interval estimator.
- **Data:** Real repository measurements from the DOPE repository (revision `3808969b45fa`, read December 10, 2026): `R-DP-03` (`README.md`, dated November 25, 2026: paired score difference versus ARF at 4x sampling is `+10.8 points`, 95% CI `-3.5` to `+29.5`, interval includes zero; no formal differential privacy mechanism and not HIPAA de-identification; dataset count N not stated on that README row); `R-DP-07` (`STATUS.md`, last changed October 16, 2026: 29 of 33 listed status rows tagged `selection_exposed_validation` and historical evidence, TDL unqualified); `R-DP-08` (`bench/real-world/results/scoreboard/v4.0.0/README.md`: of six displayed panels, two development panels read PROMOTE under the scoreboard's own rule and four read HOLD, the official actuarial split was already exposed and is diagnostic only, and no panel meets the stricter frozen v4 bar, leaving overall status HOLD under the frozen v4 bar; companion sealed confirmation panel `E-8` not run). Standalone development arm scores (`R-DP-02`) are intentionally omitted here, and the unitless roadmap neural-tier delta (`R-DP-05`, `-0.37`) and non-checkable `R-DP-09` row are excluded. Neither McNemar's test, Newcombe method-10, nor Efron's bootstrap is attributed to the `R-DP-03` interval.
- **Elements:** Opaque white `367.2 x 304.0 pt` backdrop; header carrying bold display title `Paired score difference: DOPE v3 minus ARF`, subtitle stating development report splits, 4x sampling, and units (points), an inverted black `STATUS: HOLD` pill badge on the top right, and a `0.95 pt` horizontal ink rule; four-item horizontal legend pairing shape, stroke weight, dash style, and hatch direction (`Point difference`, `95% interval`, `Null line (0)`, `Zero-crossing portion`); bold `No difference (0)` header centered directly over the vertical dashed null line (`1.50 pt` ink, dash `4.4,2.8`); split zone header row dividing `ARF ahead (< 0)` (light tinted fill) from `DOPE v3 ahead (> 0)` (white fill); plot panel spanning `-10` to `+35` points (`7.36 pt` per point) with upward-sloping pure-vector diagonal hatching (`step = 6.8 pt`, `sw = 0.85 pt`, light gray over tint) across `x < 0`, white fill across `x > 0`, and solid light-gray `0.85 pt` vertical gridlines at non-zero 5-point ticks; single solid horizontal accent 95% interval bar (`2.60 pt`) running seamlessly from `-3.5` to `+29.5` points between `15.6 pt` tall ink vertical end caps (`1.60 pt`) and a filled ink-rimmed accent diamond (`r = 5.2 pt`, rim `1.25 pt`) with white halo at `+10.8` points; three top-aligned white-haloed callout labels (`Lower 95% / -3.5`, `Point difference / +10.8 points`, `Upper 95% / +29.5`); opposing downward-sloping diagonal hatch box (`step = 5.2 pt`, `sw = 0.85 pt`, dark gray on white, `0.85 pt` ink border) highlighting the negative interval overlap from `-3.5` to `0`, paired with a `−3.5 to 0` label and a right-angled ink arrow (white knockout halo where crossing the dashed null line, visible bare shafts well above `12 pt`, stopping `0.8 pt` clear of box borders) pointing from a bordered two-line white callout box (`Interval crosses zero: lead not established` / `Compatible with loss, zero, or gain; not equivalence`); ink bottom axis with ticks every 5 points (true minus signs on negative ticks, taller bold tick at `0`) and bold horizontal axis title `Paired score difference, DOPE v3 minus ARF (points)`; bordered monochrome scope box with tint fill and solid `3.2 pt` black left anchor bar listing four plain-text rows (`Scope`, `Sampling`, `Status`, `Privacy`) with no ledger ID codes; italic footer reading `See the sources in the caption.`
- **The one thing to see:** The filled diamond sits well right of zero at +10.8 points, yet its 95% confidence interval extends left across the zero line to -3.5 points, so a lead over ARF is not established and status stays HOLD.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch13_zero_interval.py`. Do not redraw or relabel; change the generator.
"""

assert '"' not in ALT and "\u201c" not in ALT and "\u201d" not in ALT, "Alt text must not contain double quotes"
assert "{" not in ALT and "}" not in ALT, "Alt text must not contain braces"
assert "\u2014" not in TITLE and "\u2014" not in CAPTION and "\u2014" not in ALT, "No em dashes allowed"


def fmt_tick(v: int) -> str:
    if v < 0:
        return f"{MINUS}{abs(v)}"
    if v > 0:
        return f"+{v}"
    return "0"


def fmt_val(v: float) -> str:
    if v < 0:
        return f"{MINUS}{abs(v):.1f}"
    if v > 0:
        return f"+{v:.1f}"
    return "0.0"


def clip_diag_hatch(
    x: float,
    y: float,
    w: float,
    h: float,
    step: float = 6.0,
    slope: int = 1,
    stroke: str = GRAY_LIGHT,
    sw: float = 0.85,
) -> list[str]:
    """Emit analytically clipped pure-vector diagonal hatch segments inside (x, y, w, h).

    slope=1 draws bottom-left to top-right (/); slope=-1 draws top-left to bottom-right (\\).
    """
    assert step >= 5.0, "Hatch step must be >= 5.0 pt for clean KDP print"
    assert sw >= 0.80, "Hatch stroke width must be >= 0.80 pt"
    out: list[str] = []
    if w <= 1.0 or h <= 1.0:
        return out
    if slope == 1:
        c = step * 0.5
        while c < w + h:
            x1 = max(0.0, c - h)
            y1 = c - x1
            x2 = min(w, c)
            y2 = c - x2
            if math.hypot(x2 - x1, y2 - y1) >= 1.2:
                out.append(line(x + x1, y + y1, x + x2, y + y2, stroke=stroke, sw=sw))
            c += step
    else:
        c = -h + step * 0.5
        while c < w:
            x1 = max(0.0, c)
            y1 = x1 - c
            x2 = min(w, c + h)
            y2 = x2 - c
            if math.hypot(x2 - x1, y2 - y1) >= 1.2:
                out.append(line(x + x1, y + y1, x + x2, y + y2, stroke=stroke, sw=sw))
            c += step
    return out


def diamond(cx: float, cy: float, r: float, fill: str = ACCENT, stroke: str = INK, sw: float = 1.25) -> str:
    d = (
        f"M{cx:.2f},{cy - r:.2f} "
        f"L{cx + r:.2f},{cy:.2f} "
        f"L{cx:.2f},{cy + r:.2f} "
        f"L{cx - r:.2f},{cy:.2f} Z"
    )
    return path(d, stroke=stroke, sw=sw if stroke != "none" else 0.0, fill=fill)


def halo_box(cx: float, top: float, w: float, h: float, fill: str = PAPER, stroke: str = "none", sw: float = 0.0) -> str:
    return rect(cx - w / 2.0, top, w, h, fill=fill, stroke=stroke, sw=sw)


def draw() -> str:
    W = TEXT_WIDTH_IN * PT_PER_IN  # 367.2 pt (5.10 in)
    H = 304.0  # 4.22 in (<= 545.0 pt; fits comfortably on one 7 x 10 in page with caption)
    mx = 8.6
    right = W - mx  # 358.6 pt
    content_w = right - mx  # 350.0 pt
    body: list[str] = []

    # Opaque paper backdrop (required for KDP print compliance; zero stroke)
    body.append(rect(0.0, 0.0, W, H, fill=PAPER, stroke="none", sw=0))

    # Header: bold title, muted subtitle, inverted monochrome STATUS: HOLD badge, ink divider
    body.append(text(mx, 16.5, DISPLAY_TITLE, size=10.0, weight="bold", fill=INK, anchor="start"))
    badge_w, badge_h = 74.0, 14.4
    badge_x, badge_y = right - badge_w, 6.4
    body.append(rect(badge_x, badge_y, badge_w, badge_h, fill=INK, stroke=INK, sw=0.90))
    body.append(text(badge_x + badge_w / 2.0, badge_y + 10.0, "STATUS: HOLD", size=8.0, weight="bold", fill=PAPER, anchor="middle"))

    body.append(text(mx, 28.8, DISPLAY_SUBTITLE, size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(line(mx, 35.2, right, 35.2, stroke=INK, sw=0.95))

    # Single-row legend pairing color with distinct shapes, dashes, and hatch orientation
    leg_cy = 45.4
    leg_ty = 48.2

    # 1. Point difference diamond
    lx1 = mx + 4.4
    body.append(diamond(lx1, leg_cy, r=3.7, fill=ACCENT, stroke=INK, sw=1.05))
    body.append(text(lx1 + 7.2, leg_ty, "Point difference", size=8.0, fill=INK, anchor="start"))

    # 2. Capped 95% interval whisker
    lx2 = 100.5
    body.append(line(lx2, leg_cy, lx2 + 20.0, leg_cy, stroke=ACCENT, sw=2.50))
    body.append(line(lx2, leg_cy - 3.6, lx2, leg_cy + 3.6, stroke=INK, sw=1.25))
    body.append(line(lx2 + 20.0, leg_cy - 3.6, lx2 + 20.0, leg_cy + 3.6, stroke=INK, sw=1.25))
    body.append(text(lx2 + 24.5, leg_ty, "95% interval", size=8.0, fill=INK, anchor="start"))

    # 3. Dashed vertical null line
    lx3 = 194.0
    body.append(line(lx3, leg_cy - 4.8, lx3, leg_cy + 4.8, stroke=INK, sw=1.45, dash="3.0,1.9"))
    body.append(text(lx3 + 5.8, leg_ty, "Null line (0)", size=8.0, fill=INK, anchor="start"))

    # 4. Opposing-hatch zero-crossing span
    lx4, sw_w, sw_h = 266.5, 12.6, 8.8
    body.append(rect(lx4, leg_cy - sw_h / 2.0, sw_w, sw_h, fill=PAPER, stroke="none", sw=0))
    body.extend(clip_diag_hatch(lx4, leg_cy - sw_h / 2.0, sw_w, sw_h, step=5.0, slope=-1, stroke=GRAY_DARK, sw=0.85))
    body.append(rect(lx4, leg_cy - sw_h / 2.0, sw_w, sw_h, fill="none", stroke=INK, sw=0.85))
    body.append(text(lx4 + sw_w + 4.6, leg_ty, "Zero-crossing portion", size=8.0, fill=INK, anchor="start"))

    # Plot coordinate mapping: domain [-10, +35] -> [18.0, 349.2] (331.2 pt; 7.36 pt per point)
    px0, px1 = 18.0, 349.2
    plot_w = px1 - px0  # 331.2 pt
    py_hdr = 73.0
    hdr_h = 16.5
    py0 = py_hdr + hdr_h  # 89.5 pt
    py1 = 187.0
    plot_h = py1 - py0  # 97.5 pt

    def sx(val: float) -> float:
        return px0 + ((val - X_MIN) / (X_MAX - X_MIN)) * plot_w

    x_zero = sx(0.0)        # 91.60 pt
    x_low = sx(CI_LOW)      # 65.84 pt
    x_pt = sx(POINT_DIFF)   # 171.09 pt
    x_high = sx(CI_HIGH)    # 308.72 pt
    neg_w = x_zero - px0    # 73.60 pt
    pos_w = px1 - x_zero    # 257.60 pt

    # Top null-line heading centered directly over the vertical dashed zero line
    body.append(text(x_zero, 67.2, "No difference (0)", size=8.0, weight="bold", fill=INK, anchor="middle"))

    # Half-plane zone headers (shaded + '< 0' left of zero; open white + '> 0' right of zero)
    body.append(rect(px0, py_hdr, neg_w, hdr_h, fill=TINT, stroke=GRAY_DARK, sw=0.85))
    body.append(text(px0 + neg_w / 2.0, py_hdr + 11.1, "ARF ahead (< 0)", size=8.0, weight="bold", fill=INK, anchor="middle"))

    body.append(rect(x_zero, py_hdr, pos_w, hdr_h, fill=PAPER, stroke=GRAY_DARK, sw=0.85))
    body.append(text(x_zero + pos_w / 2.0, py_hdr + 11.1, "DOPE v3 ahead (> 0)", size=8.0, weight="bold", fill=ACCENT, anchor="middle"))

    # Plot interior half-planes: tinted + upward diagonal hatch (/) for x < 0, crisp white for x > 0
    body.append(rect(px0, py0, neg_w, plot_h, fill=TINT, stroke="none", sw=0))
    body.extend(clip_diag_hatch(px0, py0, neg_w, plot_h, step=6.8, slope=1, stroke=GRAY_LIGHT, sw=0.85))
    body.append(rect(x_zero, py0, pos_w, plot_h, fill=PAPER, stroke="none", sw=0))

    # Subtle solid light-gray vertical gridlines at interior non-zero 5-point ticks
    for tv in X_TICKS:
        if tv in (int(X_MIN), 0, int(X_MAX)):
            continue
        gx = sx(float(tv))
        body.append(line(gx, py0, gx, py1, stroke=GRAY_LIGHT, sw=0.85))

    # Interval vertical center and highlighted negative overlap band [CI_LOW, 0]
    cy = 131.0
    ov_h = 15.6
    ov_top = cy - ov_h / 2.0  # 123.2 pt
    ov_bot = cy + ov_h / 2.0  # 138.8 pt
    ov_w = x_zero - x_low     # 25.76 pt
    ov_cx = (x_low + x_zero) / 2.0  # 78.72 pt

    body.append(rect(x_low, ov_top, ov_w, ov_h, fill=PAPER, stroke="none", sw=0))
    body.extend(clip_diag_hatch(x_low, ov_top, ov_w, ov_h, step=5.2, slope=-1, stroke=GRAY_DARK, sw=0.85))
    body.append(rect(x_low, ov_top, ov_w, ov_h, fill="none", stroke=INK, sw=0.85))

    # Outer frame sides and top (heavy ink bottom axis drawn separately below)
    body.append(rect(px0, py0, plot_w, plot_h, fill="none", stroke=GRAY_DARK, sw=0.85))

    # Crisp full-height dashed vertical null line at x = 0 with subtle white backing over hatching
    body.append(line(x_zero, py_hdr + 0.5, x_zero, py1 - 0.5, stroke=PAPER, sw=2.80))
    body.append(line(x_zero, py_hdr, x_zero, py1, stroke=INK, sw=1.50, dash="4.4,2.8"))

    # Horizontal 95% confidence interval whisker locked flush into both tall dark vertical end caps
    cap_half = ov_h / 2.0  # 7.8 pt (matches overlap box height cleanly with zero corner break)
    body.append(line(x_low + 0.6, cy, x_zero - 2.0, cy, stroke=PAPER, sw=4.60))
    body.append(line(x_zero + 2.0, cy, x_high, cy, stroke=PAPER, sw=4.60))
    body.append(line(x_low, cy, x_high, cy, stroke=ACCENT, sw=2.60))

    # End caps drawn cleanly atop whisker ends so no white seam separates bar from cap
    for cx_cap in (x_low, x_high):
        body.append(line(cx_cap, cy - cap_half, cx_cap, cy + cap_half, stroke=INK, sw=1.60))

    # Point-difference filled diamond marker at +10.8 with white knockout halo and dark ink rim
    body.append(diamond(x_pt, cy, r=6.9, fill=PAPER, stroke="none", sw=0))
    body.append(diamond(x_pt, cy, r=5.2, fill=ACCENT, stroke=INK, sw=1.25))

    # Top-aligned direct readout labels with opaque white knockout pills
    lbl_top_y = 104.2
    lbl_val_y = 114.6
    pill_top, pill_h = 94.8, 22.8

    # Lower bound (-3.5)
    body.append(halo_box(x_low, pill_top, 43.0, pill_h, fill=PAPER))
    body.append(text(x_low, lbl_top_y, "Lower 95%", size=8.0, fill=GRAY_DARK, anchor="middle"))
    body.append(text(x_low, lbl_val_y, fmt_val(CI_LOW), size=8.4, weight="bold", fill=INK, anchor="middle"))

    # Point difference (+10.8 points)
    body.append(halo_box(x_pt, pill_top, 70.0, pill_h, fill=PAPER))
    body.append(text(x_pt, lbl_top_y, "Point difference", size=8.0, fill=GRAY_DARK, anchor="middle"))
    body.append(text(x_pt, lbl_val_y, f"{fmt_val(POINT_DIFF)} points", size=8.6, weight="bold", fill=INK, anchor="middle"))

    # Upper bound (+29.5)
    body.append(halo_box(x_high, pill_top, 43.0, pill_h, fill=PAPER))
    body.append(text(x_high, lbl_top_y, "Upper 95%", size=8.0, fill=GRAY_DARK, anchor="middle"))
    body.append(text(x_high, lbl_val_y, fmt_val(CI_HIGH), size=8.4, weight="bold", fill=INK, anchor="middle"))

    # Compact span label centered vertically beside the vertical arrow shaft over the negative zone
    span_cx = 47.4
    span_cy = 152.0
    body.append(halo_box(span_cx, span_cy - 6.8, 43.0, 12.6, fill=PAPER))
    body.append(text(span_cx, span_cy + 2.4, f"{fmt_val(CI_LOW)} to 0", size=8.0, weight="bold", fill=INK, anchor="middle"))

    # Framed callout explaining the zero-crossing overlap, linked by a crisp right-angled arrow
    cb_x, cb_y, cb_w, cb_h = 112.0, 150.5, 220.0, 27.6
    cb_cx = cb_x + cb_w / 2.0  # 222.0 pt
    cb_mid_y = cb_y + cb_h / 2.0  # 164.3 pt

    # Arrow path: stops 0.8 pt clear of callout left edge (112.0) and overlap box bottom (140.0)
    arr_start_x = cb_x - 0.8  # 111.2 pt (horizontal leg = 32.48 pt)
    arr_end_y = ov_bot + 0.8  # 140.8 pt (vertical leg = 23.50 pt; bare shaft ~17.2 pt >= 12 pt)
    arr_d = f"M{arr_start_x:.2f},{cb_mid_y:.2f} L{ov_cx:.2f},{cb_mid_y:.2f} L{ov_cx:.2f},{arr_end_y:.2f}"
    # White knockout collar where arrow clears the dashed zero line and diagonal hatch
    body.append(path(arr_d, stroke=PAPER, sw=3.20))
    body.append(path(arr_d, stroke=INK, sw=1.10, marker="arrow"))

    body.append(rect(cb_x, cb_y, cb_w, cb_h, fill=PAPER, stroke=INK, sw=1.00))
    body.append(
        text(
            cb_cx,
            cb_y + 11.4,
            "Interval crosses zero: lead not established",
            size=8.2,
            weight="bold",
            fill=INK,
            anchor="middle",
        )
    )
    body.append(
        text(
            cb_cx,
            cb_y + 22.4,
            "Compatible with loss, zero, or gain; not equivalence",
            size=8.0,
            fill=GRAY_DARK,
            anchor="middle",
        )
    )

    # Bottom x-axis rule, uniform 5-point ticks, numeric labels, and axis title
    body.append(line(px0, py1, px1, py1, stroke=INK, sw=1.20))
    for tv in X_TICKS:
        tx = sx(float(tv))
        is_zero = tv == 0
        t_len = 5.6 if is_zero else 4.2
        t_sw = 1.45 if is_zero else 0.90
        body.append(line(tx, py1, tx, py1 + t_len, stroke=INK, sw=t_sw))
        body.append(
            text(
                tx,
                py1 + 15.2,
                fmt_tick(tv),
                size=8.2,
                weight="bold" if is_zero else "normal",
                fill=INK,
                anchor="middle",
            )
        )

    body.append(
        text(
            (px0 + px1) / 2.0,
            217.2,
            "Paired score difference, DOPE v3 minus ARF (points)",
            size=8.4,
            weight="bold",
            fill=INK,
            anchor="middle",
        )
    )

    # Bordered monochrome scope and disclosure strip (zero ledger IDs inside SVG)
    sb_x, sb_y, sb_w, sb_h = mx, 227.0, content_w, 56.0
    body.append(rect(sb_x, sb_y, sb_w, sb_h, fill=TINT, stroke=GRAY_DARK, sw=0.90))
    body.append(rect(sb_x, sb_y, 3.2, sb_h, fill=INK, stroke="none", sw=0))

    scope_rows = (
        ("Scope:", "Development splits (29 of 33 rows: selection_exposed_validation)."),
        ("Sampling:", "4x synthetic sampling; dataset count not stated in README."),
        ("Status:", "HOLD under frozen v4 bar; sealed confirmation panel not run."),
        ("Privacy:", "No formal differential privacy; not HIPAA de-identification."),
    )
    lbl_x = sb_x + 9.4
    val_x = sb_x + 54.4
    row_y0 = sb_y + 12.6
    row_step = 11.8
    for idx, (k, v) in enumerate(scope_rows):
        ry = row_y0 + idx * row_step
        body.append(text(lbl_x, ry, k, size=8.0, weight="bold", fill=INK, anchor="start"))
        body.append(text(val_x, ry, v, size=8.0, fill=INK, anchor="start"))

    # Footer directing ledger references strictly to the caption
    body.append(
        text(
            mx,
            296.5,
            "See the sources in the caption.",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    return svg(W, H, body, TITLE, ALT)


def main() -> int:
    assert CI_LOW < 0.0 < POINT_DIFF < CI_HIGH, "Interval ordering mismatch"
    assert X_MIN < CI_LOW and CI_HIGH < X_MAX, "Interval must sit strictly inside axis range"

    dest = FIGURES / "ch13" / "fig-13-3-interval-includes-zero"
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    src_text = draw()
    assert "\u2014" not in src_text, "Em dash found in source SVG"
    assert not re.search(r"\b[RXL]-[A-Z0-9-]+\b", src_text), "Ledger ID leaked into source SVG"
    src.write_text(src_text, encoding="utf-8")
    finish(src)
    dest.with_name(dest.name + ".spec.md").write_text(
        SPEC.format(fig_id=FIG_ID, title=TITLE, caption=CAPTION, alt=ALT),
        encoding="utf-8",
    )
    print(f"ch13_zero_interval: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
