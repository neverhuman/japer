#!/usr/bin/env python3
"""Draw Figure 16-3: Two search lanes versus equal-budget random control and exact sign-test null.

Chapter 16 (Section 16.3.2, Two lanes, two answers; placed before Run the
Numbers) pure-vector two-panel small-multiple chart built strictly with
tools/figures/theme.py (zero matplotlib, zero raster images, zero em dashes,
every non-zero stroke >= 0.85 pt, every label >= 8.0 pt in Linux Biolinum O).

Verified inputs (fluid-screen campaign; carried source row from ledger entry
listed strictly in the caption and spec Data line, December 11, 2026; exact
binomial sign-test probabilities recomputed directly via math.comb):
- Lane A (search lane): beat equal-budget random search on 8 of 8 seeds.
- Lane B (repaired original lane): did not beat equal-budget random search
  (exact seed count is not recorded in the ledger, so no seed tokens or
  counts are fabricated).
- Exact null distribution under p = 0.5 per independent paired seed (n = 8):
  P(X = k) = C(8, k) / 256 for k = 0..8 -> 1, 8, 28, 56, 70, 56, 28, 8, 1
  over 256 (0.0039, 0.0313, 0.1094, 0.2188, 0.2734, 0.2188, 0.1094, 0.0313,
  0.0039). One-sided tail P(k = 8) = 1/256 = 0.0039; two-sided tail
  P(k = 0 or k = 8) = 2/256 = 1/128 = 0.0078.
- Scope boundary: screen tier only; nothing tested in water; eight seeds of
  one lane are not eight campaigns; source row is carried (dagger); sign test
  evaluates direction only without per-seed effect magnitudes.

    python3 tools/figures/ch16_two_lanes.py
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

FIG_ID = "fig-16-3"
TITLE = "Two search lanes versus equal-budget random control and exact sign-test null"
DISPLAY_TITLE = "Two search lanes vs. equal-budget random control"
DISPLAY_SUBTITLE = "Fluid-screen campaign  \u00b7  Both lanes reported beside the exact eight-seed sign-test null"

N_SEEDS = 8
DENOM = 2**N_SEEDS  # 256
BINOM_NUMS = tuple(math.comb(N_SEEDS, k) for k in range(N_SEEDS + 1))
BINOM_PROBS = tuple(num / DENOM for num in BINOM_NUMS)
Y_MAX = 0.30
Y_TICKS = (0.00, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30)

CAPTION = (
    "Figure 16-3. Both fluid-screen search lanes against equal-budget random search "
    "and the exact eight-seed null binomial distribution, screen tier only, "
    "December 11, 2026 (R-OT-05)."
)

ALT = (
    "A two-panel pure-vector chart separated by white space above a full-width "
    "bordered scope strip, titled Two search lanes vs. equal-budget random control, "
    "with an inverted black SCREEN TIER ONLY badge at the top right. "
    "Panel A on the left, headed A. Two fluid-screen lanes against equal-budget "
    "random control, stacks two contrasting cards. The upper card, Lane A: search "
    "lane, has a solid heavy black frame, a filled teal header bar with a black "
    "8/8 wins pill, a row of eight filled teal black-rimmed circles carrying white "
    "checkmarks numbered 1 through 8, and a bold line reading All 8 of 8 seeds "
    "beat random. The lower card, Lane B, has a dashed gray outer frame, a light "
    "tinted header with a hollow dashed Did not beat pill, the subheading Repaired "
    "original lane, and an open diagonally hatched dashed band with no seed circles "
    "stating Did not beat random and Exact seed count not in ledger. A note beneath "
    "Panel A reads Same problem; both lanes reported. "
    "Panel B on the right, headed B. Exact sign-test null for Binomial(n = 8, "
    "p = 0.5), is a vertical bar chart starting strictly at 0.00 and running to "
    "0.30 probability with horizontal ticks every 0.05 and x-axis counts k from 0 "
    "through 8, with exact numerators 1, 8, 28, 56, 70, 56, 28, 8, and 1 out of 256 "
    "printed directly below the k labels. Interior bars k = 1 through 7 are solid "
    "light gray with black borders, peaking at k = 4 labeled 70/256 (0.273). The "
    "extreme bars at k = 0 and k = 8 are drawn strictly to scale near 0.0039 "
    "(1/256): k = 0 is white with a black border and k = 8 is filled teal with a "
    "black border. Two vertical arrows point straight down to those tail bars from "
    "framed callout boxes: the left dashed box has a white diagonally hatched top "
    "swatch and reads k = 0: 1/256, k = 0 or 8:, p = 0.0078, (two-sided); the right "
    "solid heavy box has a teal cross-hatched top swatch and reads Lane A: k = 8, "
    "1/256 exact, p = 0.0039, (one-sided). "
    "Below both panels, a tinted box with a solid black left anchor stripe lists "
    "three lines: Scope stating screen tier only and nothing tested in water; Unit "
    "stating eight seeds of one lane are not eight campaigns and sign test checks "
    "direction only; and Source stating carried source row (dagger) with exact "
    "binomial probabilities recomputed. An italic footer reads See the sources in "
    "the caption."
)

SPEC = """# Figure 16-3: {title}

- **Figure ID:** {fig_id} (Figure 16-3)
- **Title:** {title}
- **Kind:** Two-panel small-multiple chart (qualitative/count lane outcome comparison paired with an exact discrete probability bar chart)
- **Section:** 16.3 Designs That Exist Only in Simulation (16.3.2 Two lanes, two answers; placed before Run the Numbers.)
- **Purpose:** Fulfill the chapter's comparison of bounded search against its equal-budget random control without inventing per-seed continuous scores or an unrecorded seed count for the losing lane, pairing both fluid-screen lanes beside the exact Binomial(n = 8, p = 0.5) sign-test null distribution.
- **Data:** `R-OT-05` (dagger, carried fluid-screen campaign record; paired narrative scene `S-29`, December 11, 2026; automated claim audit noted in record): Lane A beat equal-budget random search on `8 of 8` paired seeds (`n = 8`); the repaired original lane (Lane B) did not beat random search (exact seed count is not recorded in the ledger, so no Lane B token count or denominator is asserted). Exact sign-test null probabilities under `Binomial(n = 8, p = 0.5)` were recomputed directly via binomial coefficients `C(8, k) / 256` for `k = 0..8`: `1/256 (0.0039)`, `8/256 (0.0313)`, `28/256 (0.1094)`, `56/256 (0.2188)`, `70/256 (0.2734)`, `56/256 (0.2188)`, `28/256 (0.1094)`, `8/256 (0.0313)`, and `1/256 (0.0039)`. One-sided upper tail `P(k = 8) = 1/256 = 0.0039` (`0.00390625`); two-sided extreme tail `P(k = 0 or k = 8) = 2/256 = 1/128 = 0.0078` (`0.0078125`).
- **Elements:** Opaque white `367.2 x 320.0 pt` backdrop (`stroke="none"`, `sw = 0`); header carrying bold `10.0 pt` display title `Two search lanes vs. equal-budget random control`, inverted monochrome `INK` top-right pill badge `SCREEN TIER ONLY`, `8.0 pt` muted subtitle, and `0.95 pt` horizontal ink rule. **Panel A (`A. Two fluid-screen lanes`, `148.0 pt` wide, `Equal-budget random control`):** solid-framed (`1.20 pt` ink) Lane A card with filled accent header, inverted black `8/8 wins` pill, eight filled accent black-rimmed circle-check tokens (`r = 6.2 pt`, white checkmark `sw = 1.45 pt`) numbered `1` to `8`, and bold summary `All 8 of 8 seeds beat random`; visually contrasted dashed-framed (`1.00 pt` dark gray, dash `4.6,2.6`) Lane B card with light tinted header, hollow dashed `Did not beat` pill, `Repaired original lane` subheading, and an open dashed diagonally hatched band (`step = 6.0 pt`, `sw = 0.85 pt`, zero fake tokens) around a white knockout plate reading `Did not beat random` and `Exact seed count not in ledger`; italic note `Same problem; both lanes reported.` aligned with Panel B's x-axis title. Separated by `12.0 pt` white space from **Panel B (`B. Exact sign-test null`, `192.0 pt` wide, `Binomial(n = 8, p = 0.5)`):** horizontal `Probability` title, compact `k = 1 to 7` solid gray swatch legend, vertical bar chart whose y-axis starts strictly at `0.00` and extends to `0.30` with solid light-gray `0.85 pt` horizontal gridlines and ticks every `0.05`, x-axis integers `k = 0..8` with exact numerators `/256` (`1, 8, 28, 56, 70, 56, 28, 8, 1`) aligned cleanly beneath them, solid light-gray black-rimmed bars (`0.85 pt` ink stroke) for `k = 1..7`, white-haloed peak label `70/256 (0.273)` centered above `k = 4`, and strictly true-to-scale `1.68 pt` (`1/256`) bars at `k = 0` (white fill, ink border) and `k = 8` (accent fill, ink border); symmetric vertical callout arrows with `PAPER` knockout halos crossing gridlines (total length `50.7 pt`, bare visible shafts `43.7 pt >= 12 pt`, stopping `0.8 pt` clear of callout boxes and `0.9 pt` clear of bar outer stroke edges) linking a dashed left callout box (white diagonally hatched top swatch, `step = 5.2 pt`, `sw = 0.85 pt`: `k = 0: 1/256`, `k = 0 or 8:`, `p = 0.0078`, `(two-sided)`) to `k = 0` and a solid heavy right callout box (accent cross-hatched top swatch, `step = 5.2 pt`, `sw = 0.85 pt`: `Lane A: k = 8`, `1/256 exact`, `p = 0.0039`, `(one-sided)`) to `k = 8`. Full-width bordered tinted warning strip (`0.90 pt` ink border, `3.4 pt` solid black left anchor stripe) carrying three plain-text rows (`Scope`, `Unit`, `Source`) with zero ledger IDs, followed by italic footer `See the sources in the caption.` All labels use horizontal sentence-case `Linux Biolinum O` (`8.0–10.0 pt`), zero em dashes, and all drawn non-zero strokes are `>= 0.85 pt`.
- **The one thing to see:** The small tail probability (1/256 = 0.0039 one-sided; 0.0078 two-sided) tests only direction across eight seeds inside Lane A's screen; it neither erases Lane B's failure to beat equal-budget random search nor certifies performance in water.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch16_two_lanes.py`. Do not redraw or relabel; change the generator.
"""

assert '"' not in ALT and "\u201c" not in ALT and "\u201d" not in ALT, "Alt text must not contain double quotes"
assert "{" not in ALT and "}" not in ALT, "Alt text must not contain braces"
assert "\u2014" not in TITLE and "\u2014" not in CAPTION and "\u2014" not in ALT, "No em dashes allowed"


def circle_check(cx: float, cy: float, r: float) -> list[str]:
    """Return an accent filled, ink-rimmed circle containing a crisp white checkmark."""
    circ = (
        f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" '
        f'fill="{ACCENT}" stroke="{INK}" stroke-width="1.05"/>'
    )
    chk_d = (
        f"M{cx - 2.85:.2f},{cy + 0.15:.2f} "
        f"L{cx - 0.75:.2f},{cy + 2.30:.2f} "
        f"L{cx + 3.05:.2f},{cy - 2.15:.2f}"
    )
    chk = (
        f'<path d="{chk_d}" fill="none" stroke="{PAPER}" stroke-width="1.45" '
        f'stroke-linecap="round" stroke-linejoin="round"/>'
    )
    return [circ, chk]


def clip_diag_hatch(
    x: float,
    y: float,
    w: float,
    h: float,
    step: float = 5.6,
    slope: int = 1,
    stroke: str = GRAY_LIGHT,
    sw: float = 0.85,
) -> list[str]:
    """Emit analytically clipped pure-vector diagonal hatch segments inside (x, y, w, h).

    Using explicit clipped line segments avoids SVG <pattern> tags that some PDF
    converters rasterize. slope=1 runs bottom-left to top-right (/); slope=-1
    runs top-left to bottom-right (\\).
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
            if math.hypot(x2 - x1, y2 - y1) >= 1.5:
                out.append(line(x + x1, y + y1, x + x2, y + y2, stroke=stroke, sw=sw))
            c += step
    else:
        c = -h + step * 0.5
        while c < w:
            x1 = max(0.0, c)
            y1 = x1 - c
            x2 = min(w, c + h)
            y2 = x2 - c
            if math.hypot(x2 - x1, y2 - y1) >= 1.5:
                out.append(line(x + x1, y + y1, x + x2, y + y2, stroke=stroke, sw=sw))
            c += step
    return out


def draw() -> str:
    W = TEXT_WIDTH_IN * PT_PER_IN  # 367.2 pt (5.10 in)
    H = 320.0  # 4.44 in (<= 545.0 pt; fits one 7 x 10 in page comfortably with caption)
    mx = 7.6
    right = W - mx  # 359.6 pt
    content_w = right - mx  # 352.0 pt
    body: list[str] = []

    # Opaque paper backdrop (KDP print compliance; zero stroke)
    body.append(rect(0.0, 0.0, W, H, fill=PAPER, stroke="none", sw=0))

    # Header bar: display title, inverted monochrome tier badge, subtitle, divider rule
    body.append(text(mx, 16.5, DISPLAY_TITLE, size=10.0, weight="bold", fill=INK, anchor="start"))

    badge_w, badge_h = 88.0, 14.6
    badge_x, badge_y = right - badge_w, 6.2
    body.append(rect(badge_x, badge_y, badge_w, badge_h, fill=INK, stroke=INK, sw=0.90))
    body.append(
        text(
            badge_x + badge_w / 2.0,
            badge_y + 10.0,
            "SCREEN TIER ONLY",
            size=8.0,
            weight="bold",
            fill=PAPER,
            anchor="middle",
        )
    )

    body.append(text(mx, 29.0, DISPLAY_SUBTITLE, size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(line(mx, 35.5, right, 35.5, stroke=INK, sw=0.95))

    # =========================================================================
    # Panel A (left): Two fluid-screen lanes vs. equal-budget random control
    # =========================================================================
    lp_x0 = mx  # 7.6 pt
    lp_w = 148.0
    lp_x1 = lp_x0 + lp_w  # 155.6 pt
    lp_cx = lp_x0 + lp_w / 2.0  # 81.6 pt

    body.append(text(lp_x0, 51.0, "A. Two fluid-screen lanes", size=8.6, weight="bold", fill=INK, anchor="start"))
    body.append(text(lp_x0, 61.5, "Equal-budget random control", size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(line(lp_x0, 66.2, lp_x1, 66.2, stroke=INK, sw=0.85))

    # Lane A card: heavy solid ink frame + filled accent header + 8 checked seed tokens
    la_y, la_h, la_hdr_h = 75.5, 72.5, 18.0
    body.append(rect(lp_x0, la_y, lp_w, la_h, fill=PAPER, stroke=INK, sw=1.20))
    body.append(rect(lp_x0, la_y, lp_w, la_hdr_h, fill=ACCENT, stroke=INK, sw=1.20))
    body.append(
        text(lp_x0 + 5.0, la_y + 11.8, "Lane A: search lane", size=8.0, weight="bold", fill=PAPER, anchor="start")
    )

    pill_a_w, pill_a_h = 40.8, 12.2
    pill_a_x, pill_a_y = lp_x1 - pill_a_w - 4.4, la_y + 2.9
    body.append(rect(pill_a_x, pill_a_y, pill_a_w, pill_a_h, fill=INK, stroke=PAPER, sw=0.85))
    body.append(
        text(
            pill_a_x + pill_a_w / 2.0,
            pill_a_y + 8.8,
            "8/8 wins",
            size=8.0,
            weight="bold",
            fill=PAPER,
            anchor="middle",
        )
    )

    # 8 filled circle-check tokens representing the 8 paired seeds in Lane A
    tok_pitch = 17.0
    tok_x0 = lp_cx - 3.5 * tok_pitch  # 22.1 pt (outer left 15.9, >= 8 pt inside border)
    tok_cy = la_y + 35.5  # 111.0 pt
    tok_r = 6.2
    for i in range(N_SEEDS):
        tcx = tok_x0 + i * tok_pitch
        body.extend(circle_check(tcx, tok_cy, tok_r))
        body.append(text(tcx, tok_cy + 16.6, str(i + 1), size=8.0, fill=GRAY_DARK, anchor="middle"))

    body.append(
        text(
            lp_cx,
            la_y + 65.2,
            "All 8 of 8 seeds beat random",
            size=8.0,
            weight="bold",
            fill=INK,
            anchor="middle",
        )
    )

    # Lane B card: dashed gray frame + tinted light header + open hatched dashed band (no fake tokens)
    lb_y, lb_h, lb_hdr_h = 156.5, 76.5, 18.0
    body.append(rect(lp_x0, lb_y, lp_w, lb_h, fill=PAPER, stroke="none", sw=0))
    body.append(rect(lp_x0, lb_y, lp_w, lb_hdr_h, fill=TINT, stroke="none", sw=0))
    body.append(line(lp_x0, lb_y + lb_hdr_h, lp_x1, lb_y + lb_hdr_h, stroke=GRAY_DARK, sw=0.85, dash="4.0,2.2"))
    body.append(rect(lp_x0, lb_y, lp_w, lb_h, fill="none", stroke=GRAY_DARK, sw=1.00, dash="4.6,2.6"))

    body.append(text(lp_x0 + 5.0, lb_y + 11.9, "Lane B", size=8.2, weight="bold", fill=INK, anchor="start"))

    pill_b_w, pill_b_h = 56.4, 12.2
    pill_b_x, pill_b_y = lp_x1 - pill_b_w - 4.4, lb_y + 2.9
    body.append(rect(pill_b_x, pill_b_y, pill_b_w, pill_b_h, fill=PAPER, stroke=INK, sw=0.85, dash="2.6,1.6"))
    body.append(
        text(
            pill_b_x + pill_b_w / 2.0,
            pill_b_y + 8.8,
            "Did not beat",
            size=8.0,
            weight="bold",
            fill=INK,
            anchor="middle",
        )
    )

    body.append(text(lp_cx, lb_y + 29.0, "Repaired original lane", size=8.0, fill=INK, anchor="middle"))

    band_x, band_y, band_w, band_h = lp_x0 + 7.0, lb_y + 35.0, lp_w - 14.0, 34.5
    body.append(rect(band_x, band_y, band_w, band_h, fill=TINT, stroke="none", sw=0))
    body.extend(clip_diag_hatch(band_x, band_y, band_w, band_h, step=6.0, slope=1, stroke=GRAY_LIGHT, sw=0.85))
    plate_mx, plate_my = 6.2, 4.6
    body.append(
        rect(
            band_x + plate_mx,
            band_y + plate_my,
            band_w - 2.0 * plate_mx,
            band_h - 2.0 * plate_my,
            fill=PAPER,
            stroke="none",
            sw=0,
        )
    )
    body.append(rect(band_x, band_y, band_w, band_h, fill="none", stroke=GRAY_DARK, sw=0.90, dash="3.8,2.2"))
    body.append(
        text(lp_cx, band_y + 14.8, "Did not beat random", size=8.0, weight="bold", fill=INK, anchor="middle")
    )
    body.append(
        text(
            lp_cx,
            band_y + 25.4,
            "Exact seed count not in ledger",
            size=8.0,
            fill=GRAY_DARK,
            anchor="middle",
        )
    )

    body.append(
        text(
            lp_cx,
            247.0,
            "Same problem; both lanes reported.",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="middle",
        )
    )

    # =========================================================================
    # Panel B (right): Exact sign-test null distribution Binomial(n = 8, p = 0.5)
    # =========================================================================
    rp_x0 = 167.6  # 12.0 pt clean white gutter after Panel A (155.6)
    rp_x1 = right  # 359.6 pt (192.0 pt wide)

    body.append(text(rp_x0, 51.0, "B. Exact sign-test null", size=8.6, weight="bold", fill=INK, anchor="start"))
    body.append(text(rp_x0, 61.5, "Binomial(n = 8, p = 0.5)", size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(line(rp_x0, 66.2, rp_x1, 66.2, stroke=INK, sw=0.85))

    # Horizontal y-axis title and compact swatch for interior solid-gray bars
    body.append(text(rp_x0, 77.6, "Probability", size=8.0, weight="bold", fill=INK, anchor="start"))
    leg_x, leg_y = 316.0, 71.0
    body.append(rect(leg_x, leg_y, 10.2, 7.6, fill=GRAY_LIGHT, stroke=INK, sw=0.85))
    body.append(text(leg_x + 13.2, 77.6, "k = 1 to 7", size=8.0, fill=GRAY_DARK, anchor="start"))

    ax_x0 = 188.6
    ax_x1 = rp_x1  # 359.6 pt (plot_w = 171.0 pt)
    ax_y0 = 87.0  # probability 0.30
    ax_y1 = 216.0  # probability 0.00 (strict zero baseline)
    plot_h = ax_y1 - ax_y0  # 129.0 pt -> 430.0 pt per unit probability

    def sy(prob: float) -> float:
        return ax_y1 - (prob / Y_MAX) * plot_h

    # Horizontal gridlines and y-axis ticks
    for tv in Y_TICKS:
        yy = sy(tv)
        if tv > 0.0:
            body.append(line(ax_x0, yy, ax_x1, yy, stroke=GRAY_LIGHT, sw=0.85))
        body.append(line(ax_x0 - 3.6, yy, ax_x0, yy, stroke=INK, sw=0.90))
        body.append(text(ax_x0 - 5.4, yy + 2.7, f"{tv:.2f}", size=8.0, fill=INK, anchor="end"))

    # Bar horizontal layout: 9 equal slots centered in [ax_x0, ax_x1]
    slot = 17.8
    bar_w = 11.8
    span = N_SEEDS * slot + bar_w  # 154.2 pt
    bx0 = ax_x0 + ((ax_x1 - ax_x0) - span) / 2.0  # 197.0 pt

    def bar_left(k: int) -> float:
        return bx0 + k * slot

    def bar_cx(k: int) -> float:
        return bar_left(k) + bar_w / 2.0

    # Interior bars k = 1..7 (solid light gray with black border, starting strictly at 0)
    for k in range(1, N_SEEDS):
        top = sy(BINOM_PROBS[k])
        bh = ax_y1 - top
        body.append(rect(bar_left(k), top, bar_w, bh, fill=GRAY_LIGHT, stroke=INK, sw=0.85))

    # Axes spines (drawn before the thin true-to-scale tail bars so zero baseline stays clean)
    body.append(line(ax_x0, ax_y0, ax_x0, ax_y1, stroke=INK, sw=1.10))
    body.append(line(ax_x0, ax_y1, ax_x1, ax_y1, stroke=INK, sw=1.10))

    # True-to-scale tail bars k = 0 and k = 8 (1/256 = 0.00390625 -> 1.68 pt tall; zero exaggeration)
    tail_top = sy(BINOM_PROBS[0])  # 214.32 pt
    tail_h = ax_y1 - tail_top  # 1.68 pt
    body.append(rect(bar_left(0), tail_top, bar_w, tail_h, fill=PAPER, stroke=INK, sw=0.85))
    body.append(rect(bar_left(N_SEEDS), tail_top, bar_w, tail_h, fill=ACCENT, stroke=INK, sw=0.85))

    # Peak label centered cleanly above k = 4 with white knockout halo over the 0.30 gridline
    peak_cx = bar_cx(4)
    body.append(rect(peak_cx - 24.5, 84.4, 49.0, 11.0, fill=PAPER, stroke="none", sw=0))
    body.append(text(peak_cx, 93.0, "70/256 (0.273)", size=8.0, weight="bold", fill=INK, anchor="middle"))

    # Tail callout arrows with PAPER knockout collars clearing gridlines (bare shaft = 43.7 pt >= 12 pt)
    cb_y, cb_h, sw_h = 112.5, 49.0, 7.6
    arr_y0 = cb_y + cb_h + 0.8  # 162.3 pt (0.8 pt clear of callout bottom)
    arr_y1 = tail_top - 1.3  # 213.02 pt (0.9 pt clear of stroked bar top edge at 213.90)
    assert (arr_y1 - arr_y0) - 7.0 >= 12.0, "Visible arrow bare shaft must be >= 12 pt"

    cx0 = bar_cx(0)  # 202.9 pt
    body.append(line(cx0, arr_y0, cx0, arr_y1, stroke=PAPER, sw=3.00))
    body.append(line(cx0, arr_y0, cx0, arr_y1, stroke=GRAY_DARK, sw=1.00, dash="3.4,2.2", marker="arrow-gray"))

    cx8 = bar_cx(N_SEEDS)  # 345.3 pt
    body.append(line(cx8, arr_y0, cx8, arr_y1, stroke=PAPER, sw=3.00))
    body.append(line(cx8, arr_y0, cx8, arr_y1, stroke=INK, sw=1.10, marker="arrow"))

    # Left tail callout box (k = 0 opposite tail; two-sided extreme probability)
    lc_x, lc_w = 191.4, 55.0  # right edge 246.4 (4.0 pt clear left of k = 3 bar at 250.4)
    lc_cx = lc_x + lc_w / 2.0
    body.append(rect(lc_x, cb_y, lc_w, cb_h, fill=PAPER, stroke="none", sw=0))
    body.extend(clip_diag_hatch(lc_x, cb_y, lc_w, sw_h, step=5.2, slope=1, stroke=GRAY_DARK, sw=0.85))
    body.append(line(lc_x, cb_y + sw_h, lc_x + lc_w, cb_y + sw_h, stroke=INK, sw=0.85))
    body.append(rect(lc_x, cb_y, lc_w, cb_h, fill="none", stroke=INK, sw=0.90, dash="3.6,2.2"))
    body.append(text(lc_cx, cb_y + 17.2, "k = 0: 1/256", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text(lc_cx, cb_y + 26.8, "k = 0 or 8:", size=8.0, fill=GRAY_DARK, anchor="middle"))
    body.append(text(lc_cx, cb_y + 36.4, "p = 0.0078", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text(lc_cx, cb_y + 45.4, "(two-sided)", size=8.0, fill=GRAY_DARK, anchor="middle"))

    # Right tail callout box (k = 8 observed Lane A; one-sided upper tail probability)
    rc_x, rc_w = 302.0, 56.8  # left edge 302.0 (4.2 pt clear right of k = 5 bar at 297.8)
    rc_cx = rc_x + rc_w / 2.0
    body.append(rect(rc_x, cb_y, rc_w, cb_h, fill=PAPER, stroke="none", sw=0))
    body.append(rect(rc_x, cb_y, rc_w, sw_h, fill=ACCENT, stroke="none", sw=0))
    body.extend(clip_diag_hatch(rc_x, cb_y, rc_w, sw_h, step=5.2, slope=1, stroke=INK, sw=0.85))
    body.extend(clip_diag_hatch(rc_x, cb_y, rc_w, sw_h, step=5.2, slope=-1, stroke=INK, sw=0.85))
    body.append(line(rc_x, cb_y + sw_h, rc_x + rc_w, cb_y + sw_h, stroke=INK, sw=1.00))
    body.append(rect(rc_x, cb_y, rc_w, cb_h, fill="none", stroke=INK, sw=1.15))
    body.append(text(rc_cx, cb_y + 17.2, "Lane A: k = 8", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text(rc_cx, cb_y + 26.8, "1/256 exact", size=8.0, fill=GRAY_DARK, anchor="middle"))
    body.append(text(rc_cx, cb_y + 36.4, "p = 0.0039", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text(rc_cx, cb_y + 45.4, "(one-sided)", size=8.0, fill=GRAY_DARK, anchor="middle"))

    # X-axis ticks, k labels (0..8), aligned exact numerator row (/256), and axis title
    body.append(text(ax_x0 - 5.4, 227.2, "k", size=8.0, weight="bold", style="italic", fill=INK, anchor="end"))
    body.append(text(ax_x0 - 5.4, 236.8, "/256", size=8.0, fill=GRAY_DARK, anchor="end"))
    for k, num in enumerate(BINOM_NUMS):
        cx = bar_cx(k)
        is_tail = k in (0, N_SEEDS)
        body.append(line(cx, ax_y1, cx, ax_y1 + 3.4, stroke=INK, sw=1.05 if is_tail else 0.85))
        body.append(
            text(cx, 227.2, str(k), size=8.0, weight="bold" if is_tail else "normal", fill=INK, anchor="middle")
        )
        body.append(
            text(cx, 236.8, str(num), size=8.0, weight="bold" if is_tail else "normal", fill=GRAY_DARK, anchor="middle")
        )

    body.append(
        text(
            bar_cx(4),
            247.0,
            "Seed wins vs. random control (k)",
            size=8.0,
            weight="bold",
            fill=INK,
            anchor="middle",
        )
    )

    # =========================================================================
    # Full-width bottom warning / scope strip (zero ledger IDs inside SVG)
    # =========================================================================
    sb_x, sb_y, sb_w, sb_h = mx, 256.5, content_w, 45.5
    body.append(rect(sb_x, sb_y, sb_w, sb_h, fill=TINT, stroke=INK, sw=0.90))
    body.append(rect(sb_x, sb_y, 3.4, sb_h, fill=INK, stroke="none", sw=0))

    scope_rows = (
        ("Scope:", "Screen tier only: nothing tested in water."),
        ("Unit:", "Eight seeds of one lane are not eight campaigns; sign test checks direction only."),
        ("Source:", "Carried source row (dagger); exact binomial probabilities recomputed."),
    )
    lbl_x = sb_x + 9.4
    val_x = sb_x + 42.4
    row_y0 = sb_y + 13.0
    row_step = 12.2
    for idx, (label, value) in enumerate(scope_rows):
        ry = row_y0 + idx * row_step
        body.append(text(lbl_x, ry, label, size=8.0, weight="bold", fill=INK, anchor="start"))
        body.append(text(val_x, ry, value, size=8.0, fill=INK, anchor="start"))

    # Footer directing ledger references strictly to the caption
    body.append(
        text(
            mx,
            313.5,
            "See the sources in the caption.",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    return svg(W, H, body, TITLE, ALT)


def main() -> int:
    assert sum(BINOM_NUMS) == DENOM == 256, "Binomial numerators must sum to 256"
    assert abs(BINOM_PROBS[-1] - 1.0 / 256.0) < 1e-12
    assert abs((BINOM_PROBS[0] + BINOM_PROBS[-1]) - 1.0 / 128.0) < 1e-12
    assert max(BINOM_PROBS) < Y_MAX, "Peak binomial probability must fit inside y-axis range"

    dest = FIGURES / "ch16" / "fig-16-3-two-lanes-control"
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    src_text = draw()
    assert "\u2014" not in src_text, "Em dash found in source SVG"
    assert not re.search(r"\b[RXLS]-[A-Z0-9-]+\b", src_text), "Ledger ID leaked into source SVG"
    src.write_text(src_text, encoding="utf-8")
    finish(src)
    dest.with_name(dest.name + ".spec.md").write_text(
        SPEC.format(fig_id=FIG_ID, title=TITLE, caption=CAPTION, alt=ALT),
        encoding="utf-8",
    )
    print(f"ch16_two_lanes: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
