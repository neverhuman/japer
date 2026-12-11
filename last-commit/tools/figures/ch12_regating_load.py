#!/usr/bin/env python3
"""Draw Figure 12-2: Illustrative daily gate runs on one shared base branch.

Chapter 12 deterministic illustrative chart (Section 12.3, paired with Run the
Numbers), built strictly with tools/figures/theme.py in pure vector SVG
coordinates (no matplotlib, no raster images, zero observed fleet data):

- Aligns both series to the same vertical unit (total gate runs per day,
  initial checks plus re-gates) starting from zero on both axes, avoiding the
  inverted m = 1 crossover that occurs when mixing re-gates only with total
  batch runs:
    * Series 1: sequential exact-head total, m(m + 1) / 2 (solid accent curve
      through every integer m = 1..40, with filled ink-outlined circle markers
      at m = 1, 4, 10, 16, 20, 30, 40 -> 1, 10, 55, 136, 210, 465, 820).
    * Series 2: idealized zero-failure batch-of-four bound, ceil(m / 4)
      (dashed dark-gray line with open white-filled square markers at the same
      seven counts -> 1, 1, 3, 4, 5, 8, 10).
- Embedded zoom inset for m = 1 to 10 (y = 0 to 60) in the open upper-left bay
  shows both series tied at 1 run for m = 1 and separating cleanly by m = 4
  (10 vs. 1) and m = 10 (55 vs. 3).
- Compact bottom table reports exact plotted daily counts for all seven values
  of m, separating total serial runs m(m + 1) / 2, the discarded re-gate subset
  m(m - 1) / 2 (0, 6, 45, 120, 190, 435, 780), and the batch-of-four bound
  ceil(m / 4), together with tenfold growth multipliers from m = 4 to m = 40
  (82x total, 130x re-gates, 10x batch of 4).

    python3 tools/figures/ch12_regating_load.py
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

FIG_ID = "fig-12-2"
TITLE = "Illustrative daily gate runs on one shared base branch"
SUBTITLE = "Serial exact-head total vs. batch-of-4 bound  \u00b7  Illustrative arithmetic, not fleet data"
CAPTION = (
    "Figure 12-2. Illustrative daily gate runs under sequential exact-head gating "
    "as open changes on one base grow, beside a zero-failure batch-of-four bound."
)
ALT = (
    "Line chart starting at zero on both axes, with open changes on one shared base "
    "branch from 0 to 40 on the horizontal axis and total gate runs per day, counting "
    "initial runs plus re-gates, from 0 to 1,000 on the vertical axis. Both series "
    "are illustrative arithmetic assuming zero failures. A solid teal curve with "
    "filled circle markers shows sequential exact-head total runs using m times m "
    "plus 1 divided by 2, rising sharply from 1 at 1, 10 at 4, 55 at 10, 136 at 16, "
    "210 at 20, and 465 at 30 to 820 at 40. A callout at 40 notes 820 total runs, "
    "comprising 780 re-gates plus 40 initial runs, a 130-fold increase in re-gates "
    "compared with 6 at 4. A dashed gray line with open white square markers near "
    "the bottom shows an idealized zero-failure batch-of-four lower bound using the "
    "ceiling of m divided by 4, rising from 1 at 1 and 1 at 4 to 3 at 10, 4 at 16, "
    "5 at 20, 8 at 30, and 10 at 40. An inset panel in the upper-left area enlarges "
    "m from 0 to 10 and runs from 0 to 60, showing both series starting tied at 1 run "
    "for m equals 1, diverging to 10 versus 1 at m equals 4, and reaching 55 versus 3 "
    "at m equals 10. Below the axes, a compact table lists all seven plotted counts "
    "for serial total runs, the re-gate subset m times m minus 1 divided by 2 from 0 "
    "to 780, and the batch-of-four bound, plus multipliers from 4 to 40 of 82x for "
    "serial total, 130x for re-gates, and 10x for batch of four. Footer notes label "
    "the figure illustrative arithmetic, not observed fleet data, state that both "
    "series include initial runs on one shared base with zero failures, and note that "
    "failed batches split and add retry runs."
)

SPEC = """# Figure 12-2: {title}

- **Figure ID:** {fig_id} (Figure 12-2)
- **Title:** {title}
- **Kind:** Two-series line chart with discrete markers, low-count zoom inset, and plotted-value readout strip (deterministic illustrative model)
- **Section:** 12.3 What Breaks at Agent Scale (12.3.2 to 12.3.3; paired with Run the Numbers)
- **Purpose:** Visualize why growing concurrent open changes on one shared base branch drives quadratic gate load under sequential exact-head gating, beside the idealized zero-failure lower bound of batch-of-four gating, using one aligned vertical unit (total daily gate runs, resolving the mixed-unit m = 1 crossover noted in review item M4).
- **Data:** illustrative (deterministic arithmetic only, no repository or observed fleet data; evaluated at m = 1, 4, 10, 16, 20, 30, 40 approved changes opening together on one base branch with zero failures: sequential exact-head total runs m(m + 1) / 2 = 1, 10, 55, 136, 210, 465, 820; sequential discarded re-gate subset m(m - 1) / 2 = 0, 6, 45, 120, 190, 435, 780; idealized zero-failure batch-of-four total runs ceil(m / 4) = 1, 1, 3, 4, 5, 8, 10).
- **Elements:** Header naming title, compared formulas, and illustrative non-fleet status above a solid ink rule; single-row horizontal legend pairing line style and marker glyph for serial exact-head total and the batch-of-four zero-failure bound; horizontal y-axis label for total gate runs per day (initial runs plus re-gates); Cartesian main plot starting at (0, 0) with x-axis from 0 to 40 (ticks at 0, 4, 10, 20, 30, 40) and y-axis from 0 to 1,000 (uniform horizontal light-gray gridlines at 200, 400, 600, 800, 1,000); solid accent curve (2.0 pt) plotted across integer m = 1..40 with filled ink-outlined circles at the seven anchor values; dashed dark-gray trend segments (1.45 pt, dash 5.0,3.0) connecting open white ink-outlined square markers at exact ceil(m / 4) values (with square drawn beneath the slightly smaller circle at (1, 1) so the tie stays legible); vertical dotted comparison guide at m = 40 from 10 to 820; direct series annotations with white knockout halos, a callout at m = 20 (210 total, 190 re-gates), and a framed peak callout at m = 40 (820 total runs, 780 re-gates plus 40 initial, 130x re-gates vs. m = 4 from 6 to 780); upper-left framed zoom inset covering m = 0 to 10 and y = 0 to 60 joined by a dashed box and vertical guide showing both series equal at 1 run for m = 1, 10 vs. 1 at m = 4, and 55 vs. 3 at m = 10; compact seven-column milestone table below the x-axis reporting exact serial total, re-gate subset, and batch-of-four values alongside a shaded 4-to-40 multiplier column (82x, 130x, 10x); two-line footer restating illustrative arithmetic, same base branch, zero failures, inclusion of initial runs in both series, and splitting/retries for failed batches.
- **The one thing to see:** Raising concurrent open changes tenfold from 4 to 40 on one shared base branch multiplies sequential exact-head total gate runs by 82 (10 to 820) and discarded re-gates by 130 (6 to 780), while a zero-failure batch-of-four bound rises only tenfold (1 to 10).
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch12_regating_load.py`. Do not redraw or relabel; change the generator.
"""

SAMPLE_MS = (1, 4, 10, 16, 20, 30, 40)
X_TICKS = (0, 4, 10, 20, 30, 40)
Y_TICKS = (0, 200, 400, 600, 800, 1000)

assert '"' not in ALT and "{" not in ALT and "}" not in ALT, "Alt text must not contain double quotes or braces"
assert "\u2014" not in TITLE and "\u2014" not in CAPTION and "\u2014" not in ALT, "No em dashes allowed"


def serial_total(m: int) -> int:
    return m * (m + 1) // 2


def serial_regates(m: int) -> int:
    return m * (m - 1) // 2


def batch_four(m: int) -> int:
    return math.ceil(m / 4)


def curve_path(pts: list[tuple[float, float]]) -> str:
    head = f"M{pts[0][0]:.2f},{pts[0][1]:.2f}"
    tail = " ".join(f"L{x:.2f},{y:.2f}" for x, y in pts[1:])
    return f"{head} {tail}" if tail else head


def serial_marker(cx: float, cy: float, r: float = 2.65) -> str:
    return f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{ACCENT}" stroke="{INK}" stroke-width="0.85"/>'


def batch_marker(cx: float, cy: float, side: float = 5.2) -> str:
    half = side / 2.0
    return rect(cx - half, cy - half, side, side, fill=PAPER, stroke=INK, sw=0.9)


def draw() -> str:
    W = TEXT_WIDTH_IN * PT_PER_IN  # 367.2 pt (5.10 in)
    H = 425.0  # 5.90 in (<= 545.0 pt; fits one 7 x 10 in page with caption)
    mx = 6.0
    right = W - mx  # 361.2 pt
    body: list[str] = []

    # Opaque paper backdrop (required for KDP print compliance)
    body.append(rect(0, 0, W, H, fill=PAPER, stroke="none", sw=0))

    # Header
    body.append(text(mx, 15.8, TITLE, size=10.2, weight="bold", fill=INK, anchor="start"))
    body.append(text(mx, 27.6, SUBTITLE, size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(line(mx, 34.4, right, 34.4, stroke=INK, sw=0.85))

    # Single-row horizontal legend with redundant color + stroke + marker encodings
    leg_y = 47.6
    # Series 1 swatch
    lx1 = mx
    body.append(line(lx1, leg_y, lx1 + 25.0, leg_y, stroke=ACCENT, sw=2.0))
    body.append(serial_marker(lx1 + 12.5, leg_y, r=2.6))
    body.append(text(lx1 + 29.5, leg_y + 2.7, "Serial exact-head total, m(m + 1) / 2", size=8.0, fill=INK, anchor="start"))

    # Series 2 swatch (symmetric explicit dashes framing open square)
    lx2 = 184.0
    d_leg2 = (
        f"M{lx2:.2f},{leg_y:.2f} L{lx2 + 5.2:.2f},{leg_y:.2f} "
        f"M{lx2 + 8.0:.2f},{leg_y:.2f} L{lx2 + 17.0:.2f},{leg_y:.2f} "
        f"M{lx2 + 19.8:.2f},{leg_y:.2f} L{lx2 + 25.0:.2f},{leg_y:.2f}"
    )
    body.append(path(d_leg2, stroke=GRAY_DARK, sw=1.45))
    body.append(batch_marker(lx2 + 12.5, leg_y, side=5.0))
    body.append(text(lx2 + 29.5, leg_y + 2.7, "Batch of 4, zero-failure bound, ceil(m / 4)", size=8.0, fill=INK, anchor="start"))

    # Horizontal y-axis title (no rotated axis text)
    body.append(
        text(
            mx,
            66.8,
            "Total gate runs per day (initial runs plus re-gates)",
            size=8.1,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )

    # Main Cartesian plot frame (both axes start at 0)
    px0, px1 = 42.0, 348.0
    py0, py1 = 78.0, 278.0
    plot_w = px1 - px0  # 306.0 pt (7.65 pt per open change)
    plot_h = py1 - py0  # 200.0 pt (0.20 pt per gate run)
    x_max = 40.0
    y_max = 1000.0

    def sx(m: float) -> float:
        return px0 + (m / x_max) * plot_w

    def sy(runs: float) -> float:
        return py1 - (runs / y_max) * plot_h

    # Plot interior backdrop
    body.append(rect(px0, py0, plot_w, plot_h, fill=PAPER, stroke="none", sw=0))

    # Horizontal major gridlines (sw = 0.82 pt clears 0.80 pt even after PDF/SVG matrix scaling)
    for yv in Y_TICKS[1:]:
        gy = sy(yv)
        body.append(line(px0, gy, px1, gy, stroke=GRAY_LIGHT, sw=0.82))

    # Subtle vertical dotted guide at m = 40 connecting the two series endpoints
    body.append(line(sx(40), sy(serial_total(40)) + 3.6, sx(40), sy(batch_four(40)) - 3.6, stroke=GRAY_LIGHT, sw=0.85, dash="1.8,2.4"))

    # Subtle highlight box around low-count zoom domain (m = 0 to 10.9, y = 0 to 82)
    zx0, zx1 = px0 + 1.4, sx(10.9)
    zy0, zy1 = sy(82.0), py1 - 0.5
    body.append(rect(zx0, zy0, zx1 - zx0, zy1 - zy0, fill=TINT, stroke=GRAY_DARK, sw=0.82, dash="2.2,2.0"))

    # Bottom and left axes drawn beneath curve endpoints so markers read crisply
    body.append(line(px0, py0, px0, py1, stroke=INK, sw=1.0))
    body.append(line(px0, py1, px1 + 1.0, py1, stroke=INK, sw=1.0))

    # Y-axis ticks and labels
    for yv in Y_TICKS:
        ty = sy(yv)
        body.append(line(px0 - 3.8, ty, px0, ty, stroke=INK, sw=0.85))
        body.append(text(px0 - 6.2, ty + 2.7, f"{yv:,}", size=8.0, fill=INK, anchor="end"))

    # X-axis ticks and labels (major ticks 0, 10, 20, 30, 40; minor anchor tick at 4)
    for xv in X_TICKS:
        tx = sx(xv)
        tick_len = 5.0 if xv == 4 else 4.2
        body.append(line(tx, py1, tx, py1 + tick_len, stroke=INK, sw=0.85))
        wt = "bold" if xv in (4, 40) else "normal"
        body.append(text(tx, py1 + 14.8, str(xv), size=8.0, weight=wt, fill=INK, anchor="middle"))

    # Series 2: dashed zero-failure batch-of-four bound across the seven sample points
    batch_pts = [(sx(m), sy(batch_four(m))) for m in SAMPLE_MS]
    body.append(path(curve_path(batch_pts), stroke=GRAY_DARK, sw=1.45, dash="5.0,3.0"))

    # Series 1: opaque halo breaks gridlines cleanly behind the solid parabola
    serial_curve_pts = [(sx(m), sy(serial_total(m))) for m in range(1, 41)]
    d_serial = curve_path(serial_curve_pts)
    sep_pts = [(sx(m), sy(serial_total(m))) for m in range(12, 41)]
    body.append(path(curve_path(sep_pts), stroke=PAPER, sw=3.6))
    body.append(path(d_serial, stroke=ACCENT, sw=2.0))

    # Discrete markers: draw open white squares first so the smaller circle centers inside at m = 1 tie
    for m in SAMPLE_MS:
        side = 5.8 if m == 1 else 5.2
        body.append(batch_marker(sx(m), sy(batch_four(m)), side=side))
    for m in SAMPLE_MS:
        r = 1.85 if m == 1 else 2.65
        body.append(serial_marker(sx(m), sy(serial_total(m)), r=r))

    # Vertical dashed guide connecting main-plot zoom window straight up to inset frame
    ic_x, ic_y, ic_w, ic_h = 52.0, 86.0, 134.0, 106.0
    conn_x = (zx0 + zx1) / 2.0
    body.append(line(conn_x, zy0, conn_x, ic_y + ic_h, stroke=GRAY_DARK, sw=0.82, dash="2.2,2.0"))

    # Framed zoom inset: m = 0 to 10, total runs = 0 to 60 (all text >= 8.0 pt)
    body.append(rect(ic_x, ic_y, ic_w, ic_h, fill=PAPER, stroke=GRAY_DARK, sw=0.85, rx=0))
    hdr_h = 15.5
    body.append(rect(ic_x, ic_y, ic_w, hdr_h, fill=TINT, stroke=GRAY_DARK, sw=0.85, rx=0))
    body.append(text(ic_x + 5.5, ic_y + 10.6, "Zoom: m = 1 to 10 (low counts)", size=8.0, weight="bold", fill=INK, anchor="start"))

    ix0, ix1 = ic_x + 22.0, ic_x + ic_w - 11.0  # 74.0 .. 175.0 (101.0 pt)
    iy0, iy1 = ic_y + hdr_h + 10.5, ic_y + ic_h - 18.0  # 112.0 .. 174.0 (62.0 pt)

    def ix(m: float) -> float:
        return ix0 + (m / 10.0) * (ix1 - ix0)

    def iy(runs: float) -> float:
        return iy1 - (runs / 60.0) * (iy1 - iy0)

    for yv in (30, 60):
        gy = iy(yv)
        body.append(line(ix0, gy, ix1, gy, stroke=GRAY_LIGHT, sw=0.82))

    body.append(line(ix0, iy0, ix0, iy1, stroke=INK, sw=0.85))
    body.append(line(ix0, iy1, ix1 + 0.8, iy1, stroke=INK, sw=0.85))

    for yv in (0, 30, 60):
        ty = iy(yv)
        body.append(line(ix0 - 3.0, ty, ix0, ty, stroke=INK, sw=0.82))
        body.append(text(ix0 - 4.8, ty + 2.7, str(yv), size=8.0, fill=INK, anchor="end"))

    for xv in (0, 4, 10):
        tx = ix(xv)
        body.append(line(tx, iy1, tx, iy1 + 3.2, stroke=INK, sw=0.82))
        wt = "bold" if xv == 4 else "normal"
        body.append(text(tx, iy1 + 12.6, str(xv), size=8.0, weight=wt, fill=INK, anchor="middle"))

    inset_ms = (1, 4, 10)
    body.append(path(curve_path([(ix(m), iy(batch_four(m))) for m in inset_ms]), stroke=GRAY_DARK, sw=1.35, dash="4.4,2.6"))
    body.append(path(curve_path([(ix(m), iy(serial_total(m))) for m in range(1, 11)]), stroke=ACCENT, sw=1.8))

    for m in inset_ms:
        side = 5.6 if m == 1 else 4.8
        body.append(batch_marker(ix(m), iy(batch_four(m)), side=side))
    for m in inset_ms:
        r = 1.75 if m == 1 else 2.45
        body.append(serial_marker(ix(m), iy(serial_total(m)), r=r))

    # Inset point labels sized cleanly so the y = 30 horizontal gridline stays continuous
    body.append(text(ix0 + 4.5, iy(44.5), "m = 1: both 1", size=8.0, fill=INK, anchor="start"))
    body.append(line(ix(1), iy(41.2), ix(1), iy(1) - 3.8, stroke=GRAY_DARK, sw=0.82))

    # m = 4: 10 serial (tucked cleanly below y = 30 gridline)
    body.append(text(ix(4), iy(20.8), "m = 4: 10", size=8.0, weight="bold", fill=ACCENT, anchor="middle"))
    body.append(line(ix(4), iy(18.2), ix(4), iy(10) - 3.5, stroke=ACCENT, sw=0.82))

    # m = 10: 55 serial, 3 batch
    body.append(text(ix(10) - 6.0, iy(55) + 2.6, "55", size=8.0, weight="bold", fill=ACCENT, anchor="end"))
    body.append(text(ix(10) - 5.2, iy(9.2), "3", size=8.0, fill=GRAY_DARK, anchor="end"))

    # Main-plot annotations (all horizontal, opaque knockout halos over gridlines)
    # 1. Framed peak callout at m = 40 (820 total = 780 re-gates + 40 initial)
    pk_x, pk_y, pk_w, pk_h = 199.0, 82.0, 129.0, 39.5
    body.append(rect(pk_x, pk_y, pk_w, pk_h, fill=PAPER, stroke=ACCENT, sw=1.1, rx=0))
    body.append(text(pk_x + 6.5, pk_y + 11.8, "m = 40: 820 total runs", size=8.2, weight="bold", fill=ACCENT, anchor="start"))
    body.append(text(pk_x + 6.5, pk_y + 22.4, "780 re-gates plus 40 initial", size=8.0, fill=INK, anchor="start"))
    body.append(text(pk_x + 6.5, pk_y + 33.0, "130\u00d7 re-gates vs. m = 4 (6 to 780)", size=8.0, weight="bold", fill=INK, anchor="start"))
    # Clean horizontal leader from callout edge to m = 40 marker (stopping clear of marker outline)
    body.append(line(pk_x + pk_w, sy(820), sx(40) - 3.8, sy(820), stroke=ACCENT, sw=0.95))

    # 2. Direct curve label beside the upper rise around m = 30 (465 total)
    s1_x, s1_y, s1_w, s1_h = 197.0, 165.0, 63.0, 21.5
    body.append(rect(s1_x, s1_y, s1_w, s1_h, fill=PAPER, stroke="none", sw=0))
    body.append(text(s1_x + s1_w - 2.0, s1_y + 9.0, "Serial total", size=8.0, weight="bold", fill=ACCENT, anchor="end"))
    body.append(text(s1_x + s1_w - 2.0, s1_y + 18.8, "m(m + 1) / 2", size=8.0, fill=INK, anchor="end"))
    body.append(text(sx(30) + 5.5, sy(465) + 5.0, "465", size=8.0, fill=ACCENT, anchor="start"))

    # 3. Direct anchor callout at m = 20 (matches Section 12.3.2 20-diff example)
    m20_x, m20_y, m20_w, m20_h = 123.0, 206.5, 62.0, 20.5
    body.append(rect(m20_x, m20_y, m20_w, m20_h, fill=PAPER, stroke="none", sw=0))
    body.append(text(m20_x + m20_w - 2.0, m20_y + 8.6, "m = 20: 210", size=8.0, weight="bold", fill=INK, anchor="end"))
    body.append(text(m20_x + m20_w - 2.0, m20_y + 18.0, "(190 re-gates)", size=8.0, fill=GRAY_DARK, anchor="end"))
    body.append(line(m20_x + m20_w - 1.5, m20_y + m20_h - 3.5, sx(20) - 2.8, sy(210) - 2.8, stroke=GRAY_DARK, sw=0.82))

    # 4. Direct series label for zero-failure batch-of-four bound near m = 40
    b4_x, b4_y, b4_w, b4_h = 225.0, 241.5, 118.0, 21.5
    body.append(rect(b4_x, b4_y, b4_w, b4_h, fill=PAPER, stroke="none", sw=0))
    body.append(text(b4_x + b4_w - 1.5, b4_y + 8.8, "Batch of 4, zero-failure bound", size=8.0, weight="bold", fill=INK, anchor="end"))
    body.append(text(b4_x + b4_w - 1.5, b4_y + 18.6, "10 runs at m = 40 (82\u00d7 below serial)", size=8.0, fill=GRAY_DARK, anchor="end"))
    body.append(line(sx(40) - 8.5, b4_y + b4_h - 0.5, sx(40) - 2.4, sy(10) - 3.8, stroke=GRAY_DARK, sw=0.82))

    # X-axis title
    body.append(
        text(
            (px0 + px1) / 2.0,
            py1 + 28.8,
            "Open changes on one shared base branch (m)",
            size=8.2,
            weight="bold",
            fill=INK,
            anchor="middle",
        )
    )

    # Compact readout strip summarizing all seven plotted anchor counts
    tbl_top = 328.0
    row_h = 15.8
    lbl_w = 122.0
    num_w = 27.4
    ratio_w = (right - mx) - lbl_w - len(SAMPLE_MS) * num_w  # 41.4 pt
    ratio_x = mx + lbl_w + len(SAMPLE_MS) * num_w

    body.append(
        text(
            mx,
            tbl_top - 4.8,
            "Plotted daily gate counts and 4-to-40 growth factor",
            size=8.0,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )

    # Header band and shaded summary column
    body.append(rect(mx, tbl_top, right - mx, row_h, fill=TINT, stroke="none", sw=0))
    body.append(rect(ratio_x, tbl_top + row_h, ratio_w, row_h * 3.0, fill=TINT, stroke="none", sw=0))

    # Horizontal rules
    body.append(line(mx, tbl_top, right, tbl_top, stroke=INK, sw=1.0))
    body.append(line(mx, tbl_top + row_h, right, tbl_top + row_h, stroke=INK, sw=0.85))
    body.append(line(mx, tbl_top + row_h * 2.0, right, tbl_top + row_h * 2.0, stroke=GRAY_LIGHT, sw=0.82))
    body.append(line(mx, tbl_top + row_h * 3.0, right, tbl_top + row_h * 3.0, stroke=GRAY_LIGHT, sw=0.82))
    body.append(line(mx, tbl_top + row_h * 4.0, right, tbl_top + row_h * 4.0, stroke=INK, sw=1.0))

    # Vertical rule separating the 4-to-40 ratio column
    body.append(line(ratio_x, tbl_top, ratio_x, tbl_top + row_h * 4.0, stroke=GRAY_DARK, sw=0.85))

    def col_cx(idx: int) -> float:
        return mx + lbl_w + (idx + 0.5) * num_w

    hy = tbl_top + 10.7
    body.append(text(mx + 4.0, hy, "Open changes (m)", size=8.0, weight="bold", fill=INK, anchor="start"))
    for i, m in enumerate(SAMPLE_MS):
        wt = "bold" if m in (4, 40) else "normal"
        body.append(text(col_cx(i), hy, str(m), size=8.0, weight=wt, fill=INK, anchor="middle"))
    body.append(text(ratio_x + ratio_w / 2.0, hy, "4 to 40", size=8.0, weight="bold", fill=INK, anchor="middle"))

    rows: list[tuple[str, str, list[int], str, str, str]] = [
        ("serial", "Serial total, m(m + 1) / 2", [serial_total(m) for m in SAMPLE_MS], "82\u00d7", INK, "normal"),
        ("sub", "Re-gate subset, m(m \u2212 1) / 2", [serial_regates(m) for m in SAMPLE_MS], "130\u00d7", ACCENT, "italic"),
        ("batch", "Batch of 4, ceil(m / 4)", [batch_four(m) for m in SAMPLE_MS], "10\u00d7", INK, "normal"),
    ]
    for r_idx, (kind, label, vals, ratio_lbl, ratio_col, lbl_style) in enumerate(rows, start=1):
        ry_mid = tbl_top + r_idx * row_h + row_h / 2.0
        ry_txt = tbl_top + r_idx * row_h + 10.7
        if kind == "serial":
            body.append(serial_marker(mx + 8.0, ry_mid, r=2.3))
        elif kind == "batch":
            body.append(batch_marker(mx + 8.0, ry_mid, side=4.5))
        body.append(
            text(
                mx + 14.5,
                ry_txt,
                label,
                size=8.0,
                fill=GRAY_DARK if kind == "sub" else INK,
                style=lbl_style,
                anchor="start",
            )
        )
        for i, val in enumerate(vals):
            m = SAMPLE_MS[i]
            wt = "bold" if m in (4, 40) else "normal"
            col = ACCENT if (kind == "sub" and m in (4, 40)) else (GRAY_DARK if kind == "sub" else INK)
            body.append(text(col_cx(i), ry_txt, str(val), size=8.0, weight=wt, fill=col, anchor="middle"))
        body.append(text(ratio_x + ratio_w / 2.0, ry_txt, ratio_lbl, size=8.0, weight="bold", fill=ratio_col, anchor="middle"))

    # Footer notes
    foot_y = tbl_top + row_h * 4.0 + 12.2  # 398.4 pt
    body.append(
        text(
            mx,
            foot_y,
            "Note: Illustrative arithmetic, not observed fleet data. Same base, zero failures.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(
        text(
            mx,
            foot_y + 10.8,
            "Both series count initial gate runs. Failed batches split and add retry runs.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    return svg(W, H, body, TITLE, ALT)


def main() -> int:
    # Sanity-check illustrative formulas before rendering
    assert [serial_total(m) for m in SAMPLE_MS] == [1, 10, 55, 136, 210, 465, 820]
    assert [serial_regates(m) for m in SAMPLE_MS] == [0, 6, 45, 120, 190, 435, 780]
    assert [batch_four(m) for m in SAMPLE_MS] == [1, 1, 3, 4, 5, 8, 10]
    assert serial_total(40) // serial_total(4) == 82
    assert serial_regates(40) // serial_regates(4) == 130
    assert batch_four(40) // batch_four(4) == 10

    dest = FIGURES / "ch12" / "fig-12-2-regating-load"
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    src_text = draw()
    assert "\u2014" not in src_text, "Em dash found in source SVG"
    src.write_text(src_text)
    finish(src)
    dest.with_name(dest.name + ".spec.md").write_text(
        SPEC.format(fig_id=FIG_ID, title=TITLE, caption=CAPTION, alt=ALT)
    )
    print(f"ch12_regating_load: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
