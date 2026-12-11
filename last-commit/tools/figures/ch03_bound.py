#!/usr/bin/env python3
"""Draw Figure 3-2: The validation bound with three overheads.

Chapter 3 formula chart (Section 3.3.1), illustrative arithmetic rather than
empirical data, built strictly with tools/figures/theme.py in pure SVG math
coordinates (no matplotlib, no raster images):
- Log-log axes ticked at each power of ten: horizontal human-serial fraction h
  falling from 1 at the left to 10^-6 (one millionth) at the right; vertical
  leverage from 1 to 1,000,000, extending down to 0.6 below tick 1 so the
  o = 0.1 curve at h = 1 (1 / 1.1 = 0.91) clears the bottom spine cleanly.
- Ceiling 1/h as a solid black diagonal with the unreachable region above it
  tinted and analytically hatched with perpendicular vector line segments.
- Three realized-leverage curves 1/(h + o) for overhead shares o = 0.001, 0.01,
  and 0.1 using accent and the two theme grays with distinct dash patterns and
  knee markers at h = o (half of each plateau), labeled at plateaus 1,000, 100,
  and 10.
- Two lever annotations showing the chapter's point: lower h to raise 1/h, and
  trim overhead o to approach 1/h. No rung names appear on this chart.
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

FIG_ID = "fig-03-2"
TITLE = "The validation bound with three overheads"
CAPTION = (
    "Figure 3-2. The validation bound and three illustrative overheads: "
    "leverage cannot exceed one divided by h, and overhead caps it sooner."
)
ALT = (
    "A chart with logarithmic axes. The horizontal axis shows h, the share of each "
    "order's baseline attention that a person cannot hand off, falling from 1 at the "
    "left to one millionth at the right. The vertical axis shows leverage, ticked at "
    "each power of ten from 1 to 1,000,000 and starting at 0.6 slightly below tick 1 "
    "so the lowest curve begins inside the frame at 0.91. A straight solid black line "
    "marks the ceiling, 1 divided by h, and the shaded hatched area above it is labeled "
    "not reachable. Three curves with distinct colors, dash patterns, and bend markers "
    "at h equals o show realized leverage, 1 divided by the sum of h and an overhead "
    "share, for overhead shares of one tenth, one hundredth, and one thousandth. Each "
    "follows the ceiling while h is large and flattens at 10, 100, and 1,000. Two "
    "arrows show the two levers: lower h to raise 1 divided by h, and trim overhead o "
    "to approach 1 divided by h. A note reads: Illustrative arithmetic, not data; "
    "assumes a fixed class of work and a fixed h."
)

SPEC = """# Figure 3-2: {title}

- **Figure ID:** {fig_id} (Figure 3-2)
- **Title:** {title}
- **Kind:** log-log formula chart
- **Section:** 3.3.1 The Human-Serial Fraction
- **Purpose:** show the validation bound 1/h alongside three illustrative overhead-limited curves 1/(h + o), illustrating why lowering h expands realized leverage only after overhead o is smaller still
- **Data:** illustrative; formulas only, 1/h and 1/(h + o) for o = 0.1, 0.01, and 0.001
- **Elements:** header naming the title, plotted formulas, and illustrative status; horizontal single-row legend pairing line styles and bend-marker shapes for the ceiling 1/h, o = 0.001, o = 0.01, o = 0.1, and the shaded unreachable swatch; horizontal y-axis label for leverage (T ÷ A); log-log plot area with h falling left to right across six decades (1 to 10^-6, ticked at each power of ten) and leverage spanning six decades (1 to 1,000,000, ticked at each power of ten) with the bottom axis placed at 0.6 below tick 1 so o = 0.1 at h = 1 (leverage 0.91) starts strictly inside the frame; power-of-ten gridlines drawn in the reachable region; tinted upper-left half-plane above 1/h filled with analytically clipped diagonal vector hatching and a white knockout box labeled not reachable (leverage exceeds 1/h); solid black ceiling line 1/h; three realized-leverage curves 1/(h + o) encoded redundantly without relying on color alone — o = 0.001 in accent long-dash with a circular marker at h = 0.001 (leverage 500), o = 0.01 in dark-gray short-dash with a square marker at h = 0.01 (leverage 50), and o = 0.1 in a dark-edged light-gray dash-dot ribbon with a diamond marker at h = 0.1 (leverage 5) — each directly labeled beneath its flat plateau (1,000, 100, and 10) using white knockout halos over gridlines; a leader callout identifying the bend at h = o (half of plateau); two lever arrows (lower h to raise 1/h parallel to the ceiling, and trim overhead o to approach 1/h vertically from the o = 0.001 plateau toward the ceiling); no rung names; footer noting illustrative arithmetic for a fixed class of work and fixed h, plus the 0.6 lower axis bound for leverage 0.91 at h = 1
- **The one thing to see:** A smaller h raises the ceiling only once overhead is smaller still, which shows the two levers of Section 3.3.1 in one picture.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch03_bound.py`. Do not redraw or relabel; change the generator.
"""

assert '"' not in ALT and "{" not in ALT and "}" not in ALT, "Alt text must not contain double quotes or braces"


def curve_path(xs: list[float], ys: list[float]) -> str:
    """Build an SVG polyline path from matched coordinate sequences."""
    parts = [f"M{xs[0]:.2f},{ys[0]:.2f}"]
    parts.extend(f"L{x:.2f},{y:.2f}" for x, y in zip(xs[1:], ys[1:]))
    return " ".join(parts)


def unreachable_hatch(
    px0: float,
    py0: float,
    plot_w: float,
    span_y: float,
    step: float = 8.5,
    stroke: str = GRAY_LIGHT,
    sw: float = 0.8,
) -> list[str]:
    """Emit analytically clipped diagonal (\\) hatch segments above the 1/h diagonal.

    The diagonal joins (px0, py0 + span_y) to (px0 + plot_w, py0).
    In local offsets u = x - px0 and v = y - py0, the unreachable triangle is:
        0 <= u <= plot_w,  0 <= v <= span_y,  u / plot_w + v / span_y <= 1.
    """
    out: list[str] = []
    inv_sum = (1.0 / plot_w) + (1.0 / span_y)
    c = -span_y + step * 0.5
    while c < plot_w:
        u_min = max(0.0, c)
        u_diag = (1.0 + c / span_y) / inv_sum
        u_max = min(plot_w, c + span_y, u_diag)
        if u_max - u_min > 0.8:
            x1, y1 = px0 + u_min, py0 + (u_min - c)
            x2, y2 = px0 + u_max, py0 + (u_max - c)
            out.append(line(x1, y1, x2, y2, stroke=stroke, sw=sw))
        c += step
    return out


def marker_glyph(cx: float, cy: float, kind: str) -> str:
    """Draw a distinct high-contrast shape marker for monochrome separation."""
    if kind == "circle":
        return f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="2.55" fill="{ACCENT}" stroke="{INK}" stroke-width="0.8"/>'
    if kind == "square":
        s = 4.6
        return rect(cx - s / 2.0, cy - s / 2.0, s, s, fill=GRAY_DARK, stroke=INK, sw=0.8)
    # diamond
    r = 3.2
    pts = f"{cx:.2f},{cy - r:.2f} {cx + r:.2f},{cy:.2f} {cx:.2f},{cy + r:.2f} {cx - r:.2f},{cy:.2f}"
    return f'<polygon points="{pts}" fill="{GRAY_LIGHT}" stroke="{INK}" stroke-width="0.8"/>'


def draw_series_stroke(d: str, kind: str) -> list[str]:
    """Stroke a realized-leverage series with B&W-safe redundant encoding."""
    if kind == "o_001":
        return [path(d, stroke=ACCENT, sw=1.8, dash="8,2.8")]
    if kind == "o_01":
        return [path(d, stroke=GRAY_DARK, sw=1.7, dash="3,2.4")]
    # Dark-edged light-gray dash-dot ribbon keeps light-gray identity with crisp KDP contrast.
    return [
        path(d, stroke=GRAY_DARK, sw=2.45, dash="9.5,2.8,2.2,2.8"),
        path(d, stroke=GRAY_LIGHT, sw=1.15, dash="9.5,2.8,2.2,2.8"),
    ]


def draw() -> str:
    W = TEXT_WIDTH_IN * PT_PER_IN  # 367.2 pt (5.10 in)
    H = 384.0  # 5.33 in (fits cleanly with caption on one printed page)
    mx = 6.0
    right = W - mx
    body: list[str] = []

    # Opaque paper backdrop
    body.append(rect(0, 0, W, H, fill=PAPER, stroke="none", sw=0))

    # ── Header ───────────────────────────────────────────────────────────────
    body.append(text(mx, 16.0, TITLE, size=10.5, weight="bold", fill=INK, anchor="start"))
    body.append(
        text(
            mx,
            28.2,
            "Ceiling 1/h and realized leverage 1/(h + o)  ·  Illustrative arithmetic, not data",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(line(mx, 35.2, right, 35.2, stroke=INK, sw=0.8))

    # ── Compact horizontal legend ────────────────────────────────────────────
    leg_y = 48.0
    # 1. Ceiling 1/h
    body.append(line(mx, leg_y, mx + 20.0, leg_y, stroke=INK, sw=2.0))
    body.append(text(mx + 24.0, leg_y + 2.8, "Ceiling 1/h", size=8.0, fill=INK, anchor="start"))

    # 2. o = 0.001 (symmetric 3 long dashes around circular bend marker)
    lx2 = 78.0
    d_leg1 = (
        f"M{lx2:.2f},{leg_y:.2f} L{lx2 + 7.2:.2f},{leg_y:.2f} "
        f"M{lx2 + 9.8:.2f},{leg_y:.2f} L{lx2 + 17.0:.2f},{leg_y:.2f} "
        f"M{lx2 + 19.6:.2f},{leg_y:.2f} L{lx2 + 26.8:.2f},{leg_y:.2f}"
    )
    body.append(path(d_leg1, stroke=ACCENT, sw=1.8))
    body.append(marker_glyph(lx2 + 13.4, leg_y, "circle"))
    body.append(text(lx2 + 30.8, leg_y + 2.8, "o = 0.001", size=8.0, fill=INK, anchor="start"))

    # 3. o = 0.01 (symmetric 5 short dashes around square bend marker)
    lx3 = 154.0
    d_leg2 = " ".join(
        f"M{lx3 + i * 5.4:.2f},{leg_y:.2f} L{lx3 + i * 5.4 + 3.0:.2f},{leg_y:.2f}"
        for i in range(5)
    )
    body.append(path(d_leg2, stroke=GRAY_DARK, sw=1.7))
    body.append(marker_glyph(lx3 + 12.3, leg_y, "square"))
    body.append(text(lx3 + 28.6, leg_y + 2.8, "o = 0.01", size=8.0, fill=INK, anchor="start"))

    # 4. o = 0.1 (symmetric dot–dash–dot light-gray ribbon with diamond centered on dash)
    lx4 = 223.0
    d_leg3 = (
        f"M{lx4:.2f},{leg_y:.2f} L{lx4 + 2.2:.2f},{leg_y:.2f} "
        f"M{lx4 + 5.0:.2f},{leg_y:.2f} L{lx4 + 16.0:.2f},{leg_y:.2f} "
        f"M{lx4 + 18.8:.2f},{leg_y:.2f} L{lx4 + 21.0:.2f},{leg_y:.2f}"
    )
    body.append(path(d_leg3, stroke=GRAY_DARK, sw=2.45))
    body.append(path(d_leg3, stroke=GRAY_LIGHT, sw=1.15))
    body.append(marker_glyph(lx4 + 10.5, leg_y, "diamond"))
    body.append(text(lx4 + 25.0, leg_y + 2.8, "o = 0.1", size=8.0, fill=INK, anchor="start"))

    # 5. Not reachable swatch
    lx5 = 290.0
    sw_w, sw_h = 12.0, 8.0
    sw_y = leg_y - sw_h / 2.0
    body.append(rect(lx5, sw_y, sw_w, sw_h, fill=TINT, stroke=GRAY_DARK, sw=0.8))
    body.append(line(lx5 + 1.0, sw_y + 3.2, lx5 + 5.6, sw_y + 7.8, stroke=GRAY_LIGHT, sw=0.8))
    body.append(line(lx5 + 4.4, sw_y + 0.2, lx5 + 11.6, sw_y + 7.4, stroke=GRAY_LIGHT, sw=0.8))
    body.append(rect(lx5, sw_y, sw_w, sw_h, fill="none", stroke=GRAY_DARK, sw=0.8))
    body.append(text(lx5 + sw_w + 4.5, leg_y + 2.8, "Not reachable", size=8.0, fill=INK, anchor="start"))

    # ── Horizontal y-axis title ──────────────────────────────────────────────
    body.append(
        text(
            mx,
            68.0,
            "Leverage, T ÷ A (orders per baseline hour of attention)",
            size=8.1,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )

    # ── Plot frame coordinates (6 log decades on each axis; y starts at 0.6) ─
    px0 = 52.0
    px1 = 352.0
    plot_w = px1 - px0  # 300.0 pt (50.0 pt per decade)
    py0 = 80.0
    dec_y = 36.0
    span_y = 6.0 * dec_y  # 216.0 pt (1 to 1,000,000)
    py_one = py0 + span_y  # 296.0 pt
    y_min = 0.6
    py1 = py_one - math.log10(y_min) * dec_y  # 303.99 pt (clears 1/(1+0.1)=0.909 at 297.49 pt)

    def hx(h: float) -> float:
        return px0 + (-math.log10(h) / 6.0) * plot_w

    def py(lev: float) -> float:
        return py_one - math.log10(lev) * dec_y

    # Plot background
    body.append(rect(px0, py0, plot_w, py1 - py0, fill=PAPER, stroke="none", sw=0))

    # ── Unreachable region above 1/h ─────────────────────────────────────────
    tri_d = f"M{px0:.2f},{py_one:.2f} L{px0:.2f},{py0:.2f} L{px1:.2f},{py0:.2f} Z"
    body.append(path(tri_d, stroke="none", sw=0, fill=TINT))
    body.extend(unreachable_hatch(px0, py0, plot_w, span_y, step=8.5, stroke=GRAY_LIGHT, sw=0.8))

    # ── Reachable-region power-of-ten gridlines ──────────────────────────────
    for k in range(1, 6):
        gx = hx(10.0 ** (-k))
        gy_top = py(10.0**k)
        body.append(line(gx, gy_top, gx, py1, stroke=GRAY_LIGHT, sw=0.8))

    for m in range(0, 6):
        gy = py(10.0**m)
        gx_left = hx(10.0 ** (-m))
        body.append(line(gx_left, gy, px1, gy, stroke=GRAY_LIGHT, sw=0.8))

    # ── Realized-leverage curves 1/(h + o), exact log-spaced coordinates ─────
    n_pts = 240
    hs = [10.0 ** (-6.0 * i / n_pts) for i in range(n_pts + 1)]
    series = [
        ("o_1", 0.1, "diamond", "o = 0.1  (plateau 10)"),
        ("o_01", 0.01, "square", "o = 0.01  (plateau 100)"),
        ("o_001", 0.001, "circle", "o = 0.001  (plateau 1,000)"),
    ]

    curve_paths: list[tuple[str, float, str, str, str]] = []
    for kind, o_val, mk, lbl in series:
        xs = [hx(h) for h in hs]
        ys = [py(1.0 / (h + o_val)) for h in hs]
        d = curve_path(xs, ys)
        curve_paths.append((kind, o_val, mk, lbl, d))

    # Break underlying gridlines beneath each curve where separated from the ceiling
    for _, o_val, _, _, _ in curve_paths:
        sep_pts = [(hx(h), py(1.0 / (h + o_val))) for h in hs if h <= 2.5 * o_val]
        if len(sep_pts) >= 2:
            d_halo = curve_path([p[0] for p in sep_pts], [p[1] for p in sep_pts])
            body.append(path(d_halo, stroke=PAPER, sw=3.2))

    # Draw dashed curves behind the solid ceiling so coincidence at large h stays crisp
    for kind, _, _, _, d in curve_paths:
        body.extend(draw_series_stroke(d, kind))

    # Solid black validation-bound ceiling 1/h (inset slightly so butt caps sit flush in frame)
    body.append(line(px0 + 0.35, py_one - 0.25, px1 - 0.55, py0 + 0.40, stroke=INK, sw=2.0))

    # Knee markers at h = o, where 1/(h + o) = 1/(2o) (half of plateau)
    for _, o_val, mk, _, _ in curve_paths:
        body.append(marker_glyph(hx(o_val), py(1.0 / (2.0 * o_val)), mk))

    # ── Outer plot frame & power-of-ten ticks ────────────────────────────────
    body.append(line(px0, py0, px1, py0, stroke=GRAY_DARK, sw=0.8))
    body.append(line(px1, py0, px1, py1, stroke=GRAY_DARK, sw=0.8))
    body.append(line(px0, py0, px0, py1, stroke=INK, sw=1.0))
    body.append(line(px0, py1, px1, py1, stroke=INK, sw=1.0))

    y_labels = ["1", "10", "100", "1,000", "10,000", "100,000", "1,000,000"]
    for m, ylbl in enumerate(y_labels):
        ty = py(10.0**m)
        body.append(line(px0 - 3.8, ty, px0, ty, stroke=INK, sw=0.85))
        body.append(text(px0 - 6.5, ty + 2.8, ylbl, size=8.0, fill=INK, anchor="end"))

    x_labels = ["1", "10⁻¹", "10⁻²", "10⁻³", "10⁻⁴", "10⁻⁵", "10⁻⁶"]
    for k, xlbl in enumerate(x_labels):
        tx = hx(10.0 ** (-k))
        body.append(line(tx, py1, tx, py1 + 3.8, stroke=INK, sw=0.85))
        body.append(text(tx, py1 + 14.0, xlbl, size=8.1, fill=INK, anchor="middle"))

    # ── In-plot annotations (all horizontal, with opaque knockout halos) ─────
    # 1. Unreachable region box
    nr_x, nr_y, nr_w, nr_h = 79.0, 126.0, 88.0, 27.0
    body.append(rect(nr_x, nr_y, nr_w, nr_h, fill=PAPER, stroke=GRAY_LIGHT, sw=0.8, rx=1.5))
    body.append(text(nr_x + nr_w / 2.0, nr_y + 11.6, "Not reachable", size=8.6, weight="bold", fill=INK))
    body.append(text(nr_x + nr_w / 2.0, nr_y + 22.0, "leverage exceeds 1/h", size=8.0, fill=GRAY_DARK))

    # 2. Ceiling direct label with short leader stopping cleanly above stroke
    cl_x, cl_y, cl_w, cl_h = 71.0, 213.0, 54.0, 14.5
    body.append(rect(cl_x, cl_y, cl_w, cl_h, fill=PAPER, stroke=GRAY_LIGHT, sw=0.8, rx=1.2))
    body.append(text(cl_x + cl_w / 2.0, cl_y + 10.0, "Ceiling: 1/h", size=8.0, weight="bold", fill=INK))
    body.append(line(115.0, cl_y + cl_h, 126.0, 240.3, stroke=INK, sw=0.8))

    # 3. Lever 1 arrow: lower h to raise 1/h (parallel above the diagonal ceiling)
    def ceil_y(x_pos: float) -> float:
        return py0 + span_y * (1.0 - (x_pos - px0) / plot_w)

    body.append(line(224.0, ceil_y(224.0) - 7.5, 270.0, ceil_y(270.0) - 7.5, stroke=INK, sw=1.0, marker="arrow"))
    l1_x, l1_y, l1_w, l1_h = 179.0, 121.0, 62.0, 23.0
    body.append(rect(l1_x, l1_y, l1_w, l1_h, fill=PAPER, stroke=GRAY_LIGHT, sw=0.8, rx=1.2))
    body.append(text(l1_x + l1_w / 2.0, l1_y + 9.8, "Lower h", size=8.0, weight="bold", fill=INK))
    body.append(text(l1_x + l1_w / 2.0, l1_y + 19.2, "to raise 1/h", size=8.0, fill=INK))

    # 4. Lever 2 arrow: trim overhead o to approach 1/h (vertical in open right bay)
    ax_x = 277.0
    ay_bot = py(1.0 / (10.0 ** (-4.5) + 0.001)) - 3.0
    ay_top = ceil_y(ax_x) + 3.0
    body.append(line(ax_x, ay_bot, ax_x, ay_top, stroke=ACCENT, sw=1.0, marker="arrow-accent"))
    l2_x, l2_y, l2_w, l2_h = 282.5, 148.5, 65.5, 23.0
    body.append(rect(l2_x, l2_y, l2_w, l2_h, fill=PAPER, stroke="none", sw=0, rx=1.0))
    body.append(text(l2_x + 2.0, l2_y + 9.8, "Trim overhead o", size=8.0, weight="bold", fill=ACCENT, anchor="start"))
    body.append(text(l2_x + 2.0, l2_y + 19.2, "to approach 1/h", size=8.0, fill=INK, anchor="start"))

    # 5. Direct plateau labels cleanly tucked beneath each flattened curve
    plateau_specs = [
        (0.001, "o = 0.001  (plateau 1,000)", 88.0, ACCENT, "bold"),
        (0.01, "o = 0.01  (plateau 100)", 77.0, INK, "bold"),
        (0.1, "o = 0.1  (plateau 10)", 70.0, INK, "bold"),
    ]
    lbl_rx = px1 - 6.0  # 346.0 pt
    for o_val, lbl, halo_w, col, wt in plateau_specs:
        ly = py(1.0 / o_val) + 12.2
        body.append(rect(lbl_rx - halo_w, ly - 8.4, halo_w + 2.5, 11.2, fill=PAPER, stroke="none", sw=0))
        body.append(text(lbl_rx, ly, lbl, size=8.0, weight=wt, fill=col, anchor="end"))

    # 6. Callout explaining the bend markers at h = o (half of plateau)
    kn_x, kn_y, kn_w, kn_h = 119.5, 273.0, 62.0, 20.5
    body.append(rect(kn_x, kn_y, kn_w, kn_h, fill=PAPER, stroke="none", sw=0))
    body.append(text(kn_x + 2.0, kn_y + 8.6, "Bend at h = o", size=8.0, weight="bold", fill=GRAY_DARK, anchor="start"))
    body.append(text(kn_x + 2.0, kn_y + 17.8, "half of plateau", size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(line(kn_x, kn_y + 8.0, hx(0.1) + 3.8, py(5.0) + 1.9, stroke=GRAY_DARK, sw=0.8))

    # ── X-axis title and direction cue ───────────────────────────────────────
    body.append(
        text(
            (px0 + px1) / 2.0,
            py1 + 29.0,
            "Human-serial fraction, h (share of baseline attention kept by a person)",
            size=8.1,
            weight="bold",
            fill=INK,
            anchor="middle",
        )
    )
    dir_y = py1 + 40.5
    body.append(text(px0, dir_y, "h = 1: none handed off", size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(text(px1 - 21.0, dir_y, "smaller h, falling right", size=8.0, fill=GRAY_DARK, anchor="end"))
    body.append(line(px1 - 17.5, dir_y - 2.6, px1 - 0.5, dir_y - 2.6, stroke=GRAY_DARK, sw=0.8, marker="arrow-gray"))

    # ── Footer notes ─────────────────────────────────────────────────────────
    foot_rule_y = py1 + 49.0  # 353.0 pt
    body.append(line(mx, foot_rule_y, right, foot_rule_y, stroke=GRAY_LIGHT, sw=0.8))
    body.append(
        text(
            mx,
            foot_rule_y + 11.8,
            "Note: Illustrative arithmetic, not data; assumes a fixed class of work and a fixed h.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(
        text(
            mx,
            foot_rule_y + 22.3,
            "Vertical axis starts at 0.6 (below tick 1) so the o = 0.1 curve begins cleanly at h = 1, leverage 0.91.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    return svg(W, H, body, TITLE, ALT)


def main() -> int:
    dest = FIGURES / "ch03" / "fig-03-2-validation-bound"
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    src.write_text(draw())
    finish(src)
    dest.with_name(dest.name + ".spec.md").write_text(
        SPEC.format(fig_id=FIG_ID, title=TITLE, caption=CAPTION, alt=ALT)
    )
    print(f"ch03_bound: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
