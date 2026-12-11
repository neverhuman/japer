#!/usr/bin/env python3
"""Draw Figure 18-4: The two walls: compute time and weight-fetch time per step.

Chapter 18 (Section 18.5.3, Where the Power Goes: The Two Walls, Compute and
Weight Fetch) illustrative pure-vector two-panel schematic chart built strictly
with tools/figures/theme.py (no matplotlib, no raster images, no transparency,
zero em dashes, every non-zero stroke >= 0.82 pt, every text element >= 8.0 pt
in Linux Biolinum O, horizontal sentence-case labels throughout).

Panels:
  A. Compute vs. fetch ceiling: conceptual log-like Roofline-inspired balance
     with a sloped dashed weight-fetch bandwidth ceiling meeting a flat solid
     compute ceiling at a circled accent knee dot (balance point: both walls
     bind). Below the curve, pure-vector diagonal hatching marks the
     bandwidth-bound region and a 10% warm-gray tonal fill (#E6E6E2) marks the
     compute-bound region so the two regimes stay distinct in B&W print.
  B. Illustrative step time, zero-based: four grouped horizontal bar pairs
     anchored strictly at 0 (solid ink = compute, diagonally hatched white with
     ink frame = weight fetch, vertical accent clamp with ink-rimmed diamond =
     dominant wall = max(compute, fetch)), normalized to a 1.0-unit balanced
     baseline:
       1. Baseline (balanced):  1.0 compute, 1.0 fetch -> wall 1.0
       2. Halve compute only:   0.5 compute, 1.0 fetch -> wall 1.0
       3. Halve fetch only:     1.0 compute, 0.5 fetch -> wall 1.0
       4. Cut both together:    0.5 compute, 0.5 fetch -> wall 0.5

Illustrative mechanism only; zero measured benchmarks, projected gains, or
device-specific timings are encoded.

    python3 tools/figures/ch18_two_walls.py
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

# 10% warm-gray tonal fill aligned with TINT/GRAY_LIGHT for KDP black-ink legibility
SHADE = "#E6E6E2"

FIG_ID = "fig-18-4"
SLUG = "fig-18-4-two-walls-balance"
TITLE = "The two walls: compute time and weight-fetch time per step"
DISPLAY_TITLE = "The two walls: compute and weight fetch per step"
SUBTITLE = "Conceptual ceilings vs. normalized overlapped step time"
CAPTION = (
    "Figure 18-4. Illustrative two-wall balance showing compute and memory-fetch "
    "ceilings on the left and normalized step time under single-side versus joint "
    "reductions on the right."
)
ALT = (
    "Two side-by-side panels illustrating compute and weight-fetch ceilings. "
    "Panel A on the left plots conceptual arithmetic intensity in ops per byte "
    "horizontally from low through knee to high against conceptual attainable "
    "step rate vertically on a log-like scale with no numeric units. A sloped "
    "dashed dark-gray weight-fetch bandwidth ceiling rises from the lower left "
    "and meets a flat solid black compute ceiling at a circled teal knee dot "
    "labeled balance point where both walls bind, with a vertical dashed teal "
    "drop-line to the knee mark on the horizontal axis. Below the ceilings, a "
    "diagonally hatched region on the left is labeled bandwidth-bound inside a "
    "white knockout box, and a solid light-gray region on the right is labeled "
    "compute-bound. Panel B on the right shows four zero-based horizontal bar "
    "pairs comparing solid black compute bars and diagonally hatched white "
    "weight-fetch bars in normalized illustrative step-time units from 0 to 1.0, "
    "with a vertical teal marker and diamond indicating the dominant wall equal "
    "to the maximum of compute and fetch. At the balanced baseline, both bars "
    "equal 1.0 for a dominant wall of 1.0. Halving compute only lowers compute "
    "to 0.5 while weight fetch stays at 1.0, leaving the wall unchanged at 1.0. "
    "Halving fetch only keeps compute at 1.0 while weight fetch drops to 0.5, "
    "leaving the wall unchanged at 1.0. Cutting both together lowers both bars "
    "to 0.5, shifting the dominant wall left by minus 0.5 to a highlighted badge "
    "reading 0.5 halved. A two-line footer notes that the figure shows "
    "illustrative overlapped ceilings in normalized units rather than a "
    "benchmark, with idealized step time equal to the maximum of compute and "
    "fetch, and that conceptual ceilings do not equal wall energy."
)

# Normalized illustrative scenarios: (label, compute_units, fetch_units, note, highlight)
SCENARIOS: tuple[tuple[str, float, float, str, bool], ...] = (
    ("1. Baseline (balanced)", 1.0, 1.0, "baseline", False),
    ("2. Halve compute only", 0.5, 1.0, "same", False),
    ("3. Halve fetch only", 1.0, 0.5, "same", False),
    ("4. Cut both together", 0.5, 0.5, "halved", True),
)

W = TEXT_WIDTH_IN * PT_PER_IN  # 367.2 pt (5.10 in)
H = 296.0                      # 4.11 in (<= 545.0 pt; fits 7 x 10 in page with caption)

SPEC = """# Figure 18-4: {title}

- **Figure ID:** {fig_id} (Figure 18-4)
- **Title:** {title}
- **Kind:** Illustrative pure-vector two-panel schematic chart (Roofline-inspired two-ceiling balance paired with zero-based grouped horizontal bar chart)
- **Section:** 18.5 Speech Recognition on a Power Budget (18.5.3 Where the Power Goes: The Two Walls, Compute and Weight Fetch)
- **Purpose:** Teach why cutting only arithmetic operations or only memory traffic fails to reduce step latency when compute time and weight-fetch time are nearly equal under overlapped execution.
- **Data:** `illustrative` (mechanism only, conceptual two-ceiling form adapted from Williams et al., 2009; zero measured benchmarks, zero projected gains, and zero device-specific step latencies are encoded; note that throughput ceilings do not equal wall energy). Normalized right-panel pairs `(compute, weight fetch) -> dominant wall = max(compute, weight fetch)`: baseline `(1.0, 1.0) -> 1.0`; halve compute only `(0.5, 1.0) -> 1.0`; halve fetch only `(1.0, 0.5) -> 1.0`; cut both together `(0.5, 0.5) -> 0.5`.
- **Elements:** Opaque white `{width:.1f} x {height:.1f} pt` (`5.10 x {height_in:.2f} in`) backdrop with `Linux Biolinum O` horizontal sentence-case typography (`8.0` to `9.5 pt`), every non-zero stroke `>= 0.85 pt`, zero transparency, zero raster `<image>` nodes, and zero em dashes. Header contains the bold display title, subtitle (`Conceptual ceilings vs. normalized overlapped step time`), an inverted solid black `ILLUSTRATIVE` pill badge at top right, and a `0.95 pt` black rule. Below the header, two equal side-by-side panels (`172.6 pt` wide each, `14.0 pt` gutter with a `0.85 pt` light-gray vertical separator rule) share an aligned bottom axis baseline (`y = 234.0 pt`). **Panel A** (`Compute vs. fetch ceiling`, inverted `A` chip): conceptual axis pair with arrowheads (`Arithmetic intensity (ops per byte)` with `Low`, bold `Knee`, and `High` ticks; horizontal top y-axis title `Attainable step rate` / `(conceptual, log-like scale)` with no numeric units); sloped dashed dark-gray `Weight-fetch bandwidth ceiling` (`2.10 pt`, dash `5.5,3.0`) with leader line meeting flat solid black `Compute ceiling` (`2.20 pt`) at a circled teal knee dot (`r = 5.8 pt` white-filled accent ring over `r = 3.1 pt` accent disc with `0.95 pt` black rim), vertical leader up to `Balance point: both walls bind`, and vertical dashed teal drop-line to the `Knee` tick; pure-vector 45-degree diagonally hatched left region (`step = 6.2 pt`, `sw = 0.85 pt`, light gray over white) labeled `Bandwidth-bound` inside an opaque white knockout box; solid 10% warm-gray (`#E6E6E2`) right region labeled `Compute-bound`. **Panel B** (`Illustrative step time, zero-based`, inverted `B` chip): two-row legend encoding `Compute` (solid black swatch), `Weight fetch` (white swatch with 45-degree dark-gray diagonal hatch, `step = 5.0 pt`, `sw = 0.85 pt`, black frame), and `Dominant wall = max(compute, fetch)` (capped vertical `2.10 pt` teal bar with `0.85 pt` black-rimmed teal diamond); zero-anchored horizontal axis (`0`, `0.5`, `1.0` ticks and `0.85 pt` dashed vertical gridlines at `0.5` and `1.0`, solid `1.15 pt` black axis baseline at `0`) labeled `Normalized step time (units)`; four grouped pairs of `8.6 pt` horizontal bars (`0` to `1.0` mapped linearly to `120.0 pt`) for `1. Baseline (balanced)` (`1.0 / 1.0`, readout `1.0 baseline`), `2. Halve compute only` (`0.5 / 1.0`, readout `1.0 same`), `3. Halve fetch only` (`1.0 / 0.5`, readout `1.0 same`), and subtly highlighted `4. Cut both together` (`0.5 / 0.5`, leftward teal arrow from `1.0` to `0.5` labeled `-0.5`, and solid teal black-bordered badge reading `0.5 halved`). A `0.85 pt` light-gray footer rule sits above a two-line note disclosing illustrative overlapped ceilings, normalized units (not a benchmark), the idealized `max(compute, fetch)` rule, and the distinction from wall energy.
- **The one thing to see:** At the balance knee, halving either compute or weight fetch alone leaves the slower wall in charge; step time drops only when both shrink.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch18_two_walls.py`. Do not redraw or relabel; change the generator.
"""

# Import-time guardrails for text hygiene
for forbidden in ('"', "\u201c", "\u201d", "{", "}", "[", "]"):
    assert forbidden not in ALT, f"Forbidden character {forbidden!r} in Alt text"
for label_name, value in (
    ("TITLE", TITLE),
    ("DISPLAY_TITLE", DISPLAY_TITLE),
    ("SUBTITLE", SUBTITLE),
    ("CAPTION", CAPTION),
    ("ALT", ALT),
):
    assert "\u2014" not in value, f"Em dash found in {label_name}"


def fill_rect(x: float, y: float, w: float, h: float, fill: str, rx: float = 0.0) -> str:
    """Emit a pure fill rectangle with zero stroke."""
    rx_attr = f' rx="{rx:.2f}"' if rx > 0.0 else ""
    return f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}"{rx_attr} fill="{fill}" stroke="none"/>'


def polygon(pts: list[tuple[float, float]], fill: str, stroke: str = "none", sw: float = 0.0) -> str:
    """Emit a closed pure-vector polygon path."""
    head = f"M{pts[0][0]:.2f},{pts[0][1]:.2f}"
    tail = " ".join(f"L{x:.2f},{y:.2f}" for x, y in pts[1:])
    if stroke == "none" or sw == 0.0:
        return f'<path d="{head} {tail} Z" fill="{fill}" stroke="none"/>'
    assert sw >= 0.80, f"stroke below 0.80 pt: {sw}"
    return f'<path d="{head} {tail} Z" fill="{fill}" stroke="{stroke}" stroke-width="{sw:.2f}"/>'


def circle(cx: float, cy: float, r: float, fill: str, stroke: str = "none", sw: float = 0.0) -> str:
    """Emit a pure-vector circle."""
    if stroke == "none" or sw == 0.0:
        return f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{fill}" stroke="none"/>'
    assert sw >= 0.80, f"stroke below 0.80 pt: {sw}"
    return f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw:.2f}"/>'


def diamond(cx: float, cy: float, half: float, fill: str, stroke: str, sw: float) -> str:
    """Emit an upright diamond marker centered at (cx, cy)."""
    pts = [(cx, cy - half), (cx + half, cy), (cx, cy + half), (cx - half, cy)]
    return polygon(pts, fill=fill, stroke=stroke, sw=sw)


def diag_hatch_poly(
    poly: list[tuple[float, float]],
    step: float,
    stroke: str,
    sw: float,
    phase: float = 0.50,
) -> str:
    """Clip 45-degree upward-right lines (x + y = c) cleanly to a convex polygon."""
    assert step >= 5.0 and sw >= 0.80, f"KDP hatch floor violated: step={step}, sw={sw}"
    sums = [x + y for x, y in poly]
    c_min, c_max = min(sums), max(sums)
    dc = step * math.sqrt(2.0)
    c = c_min + dc * phase
    n = len(poly)
    segs: list[str] = []
    while c < c_max:
        hits: list[tuple[float, float]] = []
        for i in range(n):
            x1, y1 = poly[i]
            x2, y2 = poly[(i + 1) % n]
            f1 = x1 + y1 - c
            f2 = x2 + y2 - c
            if abs(f1) < 1e-9:
                hits.append((x1, y1))
            elif (f1 < 0.0 < f2) or (f2 < 0.0 < f1):
                t = -f1 / (f2 - f1)
                hits.append((x1 + t * (x2 - x1), y1 + t * (y2 - y1)))
        uniq: list[tuple[float, float]] = []
        for px, py in hits:
            if not any(math.hypot(px - qx, py - qy) < 1e-3 for qx, qy in uniq):
                uniq.append((px, py))
        if len(uniq) == 2:
            (ax, ay), (bx, by) = sorted(uniq)
            if math.hypot(bx - ax, by - ay) >= 1.2:
                segs.append(f"M{ax:.2f},{ay:.2f} L{bx:.2f},{by:.2f}")
        c += dc
    if not segs:
        return ""
    return f'<path d="{" ".join(segs)}" fill="none" stroke="{stroke}" stroke-width="{sw:.2f}" stroke-linecap="butt"/>'


def diag_hatch_rect(
    x0: float,
    y0: float,
    w: float,
    h: float,
    step: float,
    stroke: str,
    sw: float,
    inset: float = 0.45,
    phase: float = 0.50,
) -> str:
    """Clip 45-degree upward-right hatch segments directly inside a rectangle."""
    ix0, iy0 = x0 + inset, y0 + inset
    ix1, iy1 = x0 + w - inset, y0 + h - inset
    return diag_hatch_poly([(ix0, iy0), (ix1, iy0), (ix1, iy1), (ix0, iy1)], step, stroke, sw, phase=phase)


def wall_clamp(x: float, y_top: float, y_bot: float) -> list[str]:
    """Draw the vertical accent dominant-wall marker with an ink-rimmed center diamond."""
    ym = 0.5 * (y_top + y_bot)
    return [
        # Subtle white vertical backing improves monochrome separation against the 1.0 bar edge
        line(x, y_top, x, y_bot, stroke=PAPER, sw=3.60),
        line(x, y_top, x, y_bot, stroke=ACCENT, sw=2.15),
        line(x - 2.6, y_top, x + 2.6, y_top, stroke=ACCENT, sw=1.15),
        line(x - 2.6, y_bot, x + 2.6, y_bot, stroke=ACCENT, sw=1.15),
        diamond(x, ym, half=2.85, fill=ACCENT, stroke=INK, sw=0.85),
    ]


def draw() -> str:
    """Build and return the complete source SVG string for Figure 18-4."""
    mx = 4.0
    right = W - mx  # 363.2 pt
    mid_x = W / 2.0  # 183.6 pt
    left_x0, left_x1 = mx, mid_x - 7.0    # 4.0 .. 176.6 (172.6 pt)
    right_x0, right_x1 = mid_x + 7.0, right  # 190.6 .. 363.2 (172.6 pt)

    body: list[str] = []

    # Opaque paper backdrop for KDP print compliance
    body.append(rect(0.0, 0.0, W, H, fill=PAPER, stroke="none", sw=0))

    # ------------------------------------------------------------------
    # Header block with inverted monochrome ILLUSTRATIVE badge
    # ------------------------------------------------------------------
    body.append(text(mx, 14.8, DISPLAY_TITLE, size=9.5, weight="bold", fill=INK, anchor="start"))
    badge_w, badge_h = 68.0, 13.8
    badge_x, badge_y = right - badge_w, 5.0
    body.append(fill_rect(badge_x, badge_y, badge_w, badge_h, fill=INK, rx=1.8))
    body.append(
        text(
            badge_x + badge_w / 2.0,
            badge_y + 9.6,
            "ILLUSTRATIVE",
            size=8.0,
            weight="bold",
            fill=PAPER,
            anchor="middle",
        )
    )
    body.append(text(mx, 26.8, SUBTITLE, size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(line(mx, 33.4, right, 33.4, stroke=INK, sw=0.95))

    # Center gutter separator rule between Panels A and B
    body.append(line(mid_x, 41.0, mid_x, 260.5, stroke=GRAY_LIGHT, sw=0.85))

    # Shared axis baseline across both panels
    ax_y0 = 234.0

    # ==================================================================
    # PANEL A: Compute vs. fetch ceiling (conceptual Roofline balance)
    # ==================================================================
    chip = 12.0
    chip_y = 41.2
    body.append(fill_rect(left_x0, chip_y, chip, chip, fill=INK, rx=1.4))
    body.append(text(left_x0 + chip / 2.0, chip_y + 8.9, "A", size=8.0, weight="bold", fill=PAPER, anchor="middle"))
    body.append(
        text(left_x0 + chip + 4.2, chip_y + 8.9, "Compute vs. fetch ceiling", size=8.4, weight="bold", fill=INK, anchor="start")
    )

    # Horizontal y-axis title placed directly above y-axis arrow
    body.append(text(left_x0, 66.2, "Attainable step rate", size=8.0, fill=INK, anchor="start"))
    body.append(text(left_x0, 76.0, "(conceptual, log-like scale)", size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))

    ax_x0 = 14.0
    ax_x1 = 172.0
    ceil_x1 = 163.5  # End ceiling and shaded region cleanly left of the x-axis arrowhead
    ax_y_top = 86.0
    knee_x = 94.5
    knee_y = 132.0
    slope_y0 = 213.0  # Starts above origin so conceptual log-like curve implies no literal linear zero

    def slope_y(x: float) -> float:
        return slope_y0 + (knee_y - slope_y0) * (x - ax_x0) / (knee_x - ax_x0)

    # Shaded feasible regimes beneath the two ceilings (B&W-distinct: diagonal hatch vs. solid 10% warm gray)
    bw_poly = [(ax_x0, slope_y0), (knee_x, knee_y), (knee_x, ax_y0), (ax_x0, ax_y0)]
    bw_hatch_poly = [
        (ax_x0 + 0.7, slope_y(ax_x0 + 0.7) + 0.7),
        (knee_x - 0.6, slope_y(knee_x - 0.6) + 0.7),
        (knee_x - 0.6, ax_y0 - 0.6),
        (ax_x0 + 0.7, ax_y0 - 0.6),
    ]
    body.append(polygon(bw_poly, fill=PAPER))
    body.append(diag_hatch_poly(bw_hatch_poly, step=6.2, stroke=GRAY_LIGHT, sw=0.85, phase=0.42))
    body.append(fill_rect(knee_x, knee_y, ceil_x1 - knee_x, ax_y0 - knee_y, fill=SHADE))

    # Vertical dashed drop-line separating the two regimes at the balance knee
    body.append(line(knee_x, knee_y, knee_x, ax_y0, stroke=ACCENT, sw=1.05, dash="3.2,2.4"))

    # Axes with arrowheads (bare shafts > 135 pt, far above the 12 pt minimum)
    body.append(line(ax_x0, ax_y0, ax_x0, ax_y_top, stroke=INK, sw=1.05, marker="arrow"))
    body.append(line(ax_x0, ax_y0, ax_x1, ax_y0, stroke=INK, sw=1.05, marker="arrow"))

    # Knee tick on horizontal axis and qualitative scale labels
    body.append(line(knee_x, ax_y0, knee_x, ax_y0 + 3.6, stroke=INK, sw=0.95))
    body.append(text(ax_x0 + 1.0, 246.4, "Low", size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(text(knee_x, 246.4, "Knee", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text(ceil_x1, 246.4, "High", size=8.0, fill=GRAY_DARK, anchor="end"))
    body.append(
        text(0.5 * (ax_x0 + ceil_x1), 258.4, "Arithmetic intensity (ops per byte)", size=8.0, fill=INK, anchor="middle")
    )

    # Active ceiling segments: sloped dashed dark gray (weight fetch) + flat solid black (compute)
    body.append(line(ax_x0, slope_y0, knee_x, knee_y, stroke=GRAY_DARK, sw=2.10, dash="5.5,3.0"))
    body.append(line(knee_x, knee_y, ceil_x1, knee_y, stroke=INK, sw=2.20))

    # Circled accent knee marker (redundant target bullseye geometry for B&W print)
    halo_r = 5.8
    body.append(circle(knee_x, knee_y, r=halo_r, fill=PAPER, stroke=ACCENT, sw=1.25))
    body.append(circle(knee_x, knee_y, r=3.1, fill=ACCENT, stroke=INK, sw=0.95))

    # Direct annotation for the balance knee (vertical non-arrow leader clearing halo ring)
    body.append(text(knee_x, 96.8, "Balance point:", size=8.0, weight="bold", fill=ACCENT, anchor="middle"))
    body.append(text(knee_x, 106.4, "both walls bind", size=8.0, fill=INK, anchor="middle"))
    body.append(line(knee_x, 109.4, knee_x, knee_y - halo_r - 1.5, stroke=ACCENT, sw=0.95))

    # Direct ceiling labels positioned outside/above their curves
    wf_x = 18.5
    body.append(text(wf_x, 132.0, "Weight-fetch", size=8.0, weight="bold", fill=GRAY_DARK, anchor="start"))
    body.append(text(wf_x, 141.4, "bandwidth", size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(text(wf_x, 150.8, "ceiling", size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(line(44.5, 152.4, 55.2, slope_y(55.2) - 3.4, stroke=GRAY_DARK, sw=0.85))

    body.append(text(ceil_x1 + 2.0, knee_y - 6.0, "Compute ceiling", size=8.0, weight="bold", fill=INK, anchor="end"))

    # Interior regime labels aligned horizontally across the knee drop-line
    ko_x, ko_y, ko_w, ko_h = 39.0, 196.4, 51.6, 23.0
    bw_cx = ko_x + ko_w / 2.0
    assert ko_y > slope_y(ko_x) + 4.0, "Bandwidth-bound knockout box too close to sloped ceiling"
    body.append(fill_rect(ko_x, ko_y, ko_w, ko_h, fill=PAPER, rx=1.5))
    body.append(text(bw_cx, 206.0, "Bandwidth-", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text(bw_cx, 215.4, "bound", size=8.0, weight="bold", fill=INK, anchor="middle"))

    cp_cx = 0.5 * (knee_x + ceil_x1)  # 129.0 pt
    body.append(text(cp_cx, 206.0, "Compute-", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text(cp_cx, 215.4, "bound", size=8.0, weight="bold", fill=INK, anchor="middle"))

    # ==================================================================
    # PANEL B: Illustrative step time, zero-based (4 grouped bar pairs)
    # ==================================================================
    body.append(fill_rect(right_x0, chip_y, chip, chip, fill=INK, rx=1.4))
    body.append(text(right_x0 + chip / 2.0, chip_y + 8.9, "B", size=8.0, weight="bold", fill=PAPER, anchor="middle"))
    body.append(
        text(
            right_x0 + chip + 4.2,
            chip_y + 8.9,
            "Illustrative step time, zero-based",
            size=8.4,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )

    # Two-row legend with redundant fill, hatch, border, and clamp/diamond glyph cues
    leg1_y = 58.8
    sw_w, sw_h = 13.0, 8.2
    body.append(rect(right_x0, leg1_y, sw_w, sw_h, fill=INK, stroke=INK, sw=0.85))
    body.append(text(right_x0 + sw_w + 3.6, leg1_y + 6.7, "Compute", size=8.0, fill=INK, anchor="start"))

    leg_f_x = right_x0 + 62.0
    body.append(fill_rect(leg_f_x, leg1_y, sw_w, sw_h, fill=PAPER))
    body.append(diag_hatch_rect(leg_f_x, leg1_y, sw_w, sw_h, step=5.0, stroke=GRAY_DARK, sw=0.85, inset=0.45, phase=0.56))
    body.append(rect(leg_f_x, leg1_y, sw_w, sw_h, fill="none", stroke=INK, sw=0.85))
    body.append(text(leg_f_x + sw_w + 3.6, leg1_y + 6.7, "Weight fetch", size=8.0, fill=INK, anchor="start"))

    leg2_x = right_x0 + 6.5
    leg2_top, leg2_bot = 69.8, 79.6
    body.append(line(leg2_x, leg2_top, leg2_x, leg2_bot, stroke=ACCENT, sw=2.10))
    body.append(line(leg2_x - 2.3, leg2_top, leg2_x + 2.3, leg2_top, stroke=ACCENT, sw=1.05))
    body.append(line(leg2_x - 2.3, leg2_bot, leg2_x + 2.3, leg2_bot, stroke=ACCENT, sw=1.05))
    body.append(diamond(leg2_x, 0.5 * (leg2_top + leg2_bot), half=2.55, fill=ACCENT, stroke=INK, sw=0.85))
    body.append(
        text(right_x0 + sw_w + 3.6, 77.3, "Dominant wall = max(compute, fetch)", size=8.0, fill=INK, anchor="start")
    )

    # Linear zero-based x-scale: 0.0 -> bx0, 1.0 -> bx1
    bx0 = 193.2
    bar_span = 119.0
    bx1 = bx0 + bar_span  # 312.2 pt

    def bx(val: float) -> float:
        return bx0 + val * bar_span

    grid_top = 86.0
    g0_y = 87.8
    pitch = 36.2
    bar_h = 8.6
    bar_gap = 1.4
    readout_cx = 342.4

    # Highlight band drawn beneath Scenario 4 so vertical gridlines and white-filled hatched bar sit cleanly on top
    s4_top = g0_y + 3.0 * pitch - 2.2
    body.append(fill_rect(right_x0 - 0.6, s4_top, right_x1 - right_x0 + 0.6, 35.8, fill=TINT, rx=2.0))

    # Dashed light-gray reference gridlines at 0.5 and 1.0
    for tick_val in (0.5, 1.0):
        tx = bx(tick_val)
        body.append(line(tx, grid_top, tx, ax_y0, stroke=GRAY_LIGHT, sw=0.85, dash="2.8,2.4"))

    # Four scenario groups
    for idx, (label, comp_v, fetch_v, note, highlight) in enumerate(SCENARIOS):
        g_top = g0_y + idx * pitch
        lbl_y = g_top + 6.8
        c_y = g_top + 12.0
        f_y = c_y + bar_h + bar_gap
        wall_v = max(comp_v, fetch_v)
        wx = bx(wall_v)

        # Scenario title above bar pair (opaque white/tint backing clears dashed gridlines crossed by text)
        bg = TINT if highlight else PAPER
        body.append(fill_rect(bx0 + 0.8, g_top - 0.2, 121.0, 9.2, fill=bg))
        body.append(
            text(
                bx0 + 1.0,
                lbl_y,
                label,
                size=8.0,
                weight="bold" if highlight else "normal",
                fill=INK,
                anchor="start",
            )
        )

        # Compute bar (solid ink, anchored strictly at 0)
        cw = bx(comp_v) - bx0
        body.append(rect(bx0, c_y, cw, bar_h, fill=INK, stroke=INK, sw=0.85))
        if comp_v < 1.0 and not highlight:
            body.append(text(bx(comp_v) + 4.2, c_y + 7.0, f"{comp_v:.1f}", size=8.0, fill=INK, anchor="start"))

        # Weight-fetch bar (white interior + clipped 45-degree dark-gray hatch + ink outline, anchored at 0)
        fw = bx(fetch_v) - bx0
        body.append(fill_rect(bx0, f_y, fw, bar_h, fill=PAPER))
        body.append(diag_hatch_rect(bx0, f_y, fw, bar_h, step=5.2, stroke=GRAY_DARK, sw=0.90, inset=0.45, phase=0.50))
        body.append(rect(bx0, f_y, fw, bar_h, fill="none", stroke=INK, sw=0.85))
        if fetch_v < 1.0 and not highlight:
            body.append(text(bx(fetch_v) + 4.2, f_y + 7.0, f"{fetch_v:.1f}", size=8.0, fill=INK, anchor="start"))

        # Dominant-wall clamp indicator spanning both bars
        body.extend(wall_clamp(wx, c_y - 1.6, f_y + bar_h + 1.6))

        # Scenario 4 leftward shift arrow from the 1.0 baseline reference to the new 0.5 dominant wall
        if highlight:
            arr_x1 = bx(1.0) - 0.8
            arr_x2 = wx + 3.8
            assert (arr_x1 - arr_x2) - 7.0 >= 12.0, "Reduction arrow bare shaft below 12 pt"
            arr_y = f_y + 3.6
            body.append(text(0.5 * (arr_x1 + arr_x2), c_y + 7.2, "\u22120.5", size=8.0, weight="bold", fill=ACCENT, anchor="middle"))
            body.append(line(arr_x1, arr_y, arr_x2, arr_y, stroke=ACCENT, sw=1.35, marker="arrow-accent"))

            # Highlighted solid accent badge with black outline for monochrome salience
            pill_w, pill_h = 41.2, 22.0
            pill_x = right_x1 - pill_w - 0.4
            pill_y = c_y - 1.6
            body.append(rect(pill_x, pill_y, pill_w, pill_h, fill=ACCENT, stroke=INK, sw=0.90, rx=2.0))
            pcx = pill_x + pill_w / 2.0
            body.append(text(pcx, pill_y + 9.4, f"{wall_v:.1f}", size=8.3, weight="bold", fill=PAPER, anchor="middle"))
            body.append(text(pcx, pill_y + 18.6, note, size=8.0, fill=PAPER, anchor="middle"))
        else:
            body.append(text(readout_cx, c_y + 7.8, f"{wall_v:.1f}", size=8.3, weight="bold", fill=INK, anchor="middle"))
            body.append(text(readout_cx, f_y + 7.2, note, size=8.0, fill=GRAY_DARK, anchor="middle"))

    # Zero baseline vertical spine and bottom horizontal axis
    body.append(line(bx0, grid_top, bx0, ax_y0 + 3.6, stroke=INK, sw=1.15))
    body.append(line(bx0, ax_y0, bx1 + 2.0, ax_y0, stroke=INK, sw=1.00))
    for tick_val, tick_lbl in ((0.0, "0"), (0.5, "0.5"), (1.0, "1.0")):
        tx = bx(tick_val)
        body.append(line(tx, ax_y0, tx, ax_y0 + 3.6, stroke=INK, sw=0.95))
        body.append(text(tx, 246.4, tick_lbl, size=8.0, fill=INK, anchor="middle"))
    body.append(text(0.5 * (bx0 + bx1), 258.4, "Normalized step time (units)", size=8.0, fill=INK, anchor="middle"))

    # ------------------------------------------------------------------
    # Footer rule and concise two-line illustrative scope disclosure
    # ------------------------------------------------------------------
    body.append(line(mx, 266.6, right, 266.6, stroke=GRAY_LIGHT, sw=0.85))
    body.append(
        text(
            mx,
            277.8,
            "Note: Illustrative overlapped ceilings; normalized units, not a benchmark.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(
        text(
            mx,
            288.0,
            "Step time shown as max(compute, fetch); conceptual ceilings, not wall energy.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    return svg(W, H, body, TITLE, ALT)


def main() -> int:
    """Generate source SVG, PDF, outlined SVG, and spec Markdown for Figure 18-4."""
    expected_walls = [1.0, 1.0, 1.0, 0.5]
    for (_, comp_v, fetch_v, _, _), exp_w in zip(SCENARIOS, expected_walls):
        assert math.isclose(max(comp_v, fetch_v), exp_w, abs_tol=1e-12)

    dest = FIGURES / "ch18" / SLUG
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    src_text = draw()
    assert "\u2014" not in src_text, "Em dash found in source SVG"
    assert "<image" not in src_text, "Raster image tag found in source SVG"
    src.write_text(src_text, encoding="utf-8")
    finish(src)

    spec_text = SPEC.format(
        fig_id=FIG_ID,
        title=TITLE,
        width=W,
        height=H,
        height_in=H / PT_PER_IN,
        caption=CAPTION,
        alt=ALT,
    )
    assert "\u2014" not in spec_text, "Em dash found in spec Markdown"
    dest.with_name(dest.name + ".spec.md").write_text(spec_text, encoding="utf-8")
    print(f"ch18_two_walls: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
