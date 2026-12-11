#!/usr/bin/env python3
"""Draw Figure 16-3: Two non-pooled computational screen campaigns versus equal-budget random control.

Chapter 16 (Section 16.3.2, Two lanes, two answers; placed before Run the
Numbers) pure-vector two-panel small-multiple chart built strictly with
tools/figures/theme.py (zero matplotlib, zero raster images, zero em dashes,
every non-zero stroke >= 0.85 pt, every label >= 8.0 pt in Linux Biolinum O).

Verified primary-source recount (recorded in records/experiments/repaired-screen-control.md
with pinned aggregate receipts listed strictly in the caption and spec Data line,
December 11, 2026; exact binomial sign-test probabilities recomputed directly via math.comb):
- Panel A (Campaign 1: de novo search vs. equal-budget random control):
  8 of 8 registered seed pairs won (8 wins, 0 ties, 0 losses) at 768,384
  evaluations per arm per seed. The evaluator ranked feasible outcomes ahead
  of infeasible ones, then compared fitness for feasible outcomes or constraint
  violation for infeasible ones. Exact Binomial(n = 8, p = 0.5) sign test:
  one-sided p = 1/256 (0.00390625 -> 0.0039); two-sided sensitivity 2/256
  (1/128 = 0.0078125 -> 0.0078).
- Panel B (Campaign 2: repaired screen vs. equal-budget random control):
  0 of 10 paired seeds won (0 wins, 0 ties, 10 losses; lost 10 of 10 vs.
  random control) at 450 evaluations per arm per seed; final best screen score
  mean paired difference = -0.805 score units (-0.804948 exact).
- Explicit non-pooling barrier: different seed rosters (n = 8 vs. n = 10),
  budgets (768,384 vs. 450 evaluations per arm per seed), and endpoints;
  computational screens only.

    SOURCE_DATE_EPOCH=1765411200 python3 tools/figures/ch16_two_lanes.py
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
    rect,
    svg,
    text,
)

FIG_ID = "fig-16-3"
TITLE = "Two non-pooled computational screen campaigns versus equal-budget random control"
DISPLAY_TITLE = "Two screen campaigns vs. equal-budget random"
DISPLAY_SUBTITLE = "Verified primary-source recount  \u00b7  Two separate computational screen campaigns"

# Campaign 1 (Panel A): verified recount constants
C1_SEEDS = 8
C1_WINS = 8
C1_EVALS = 768_384
DENOM = 2**C1_SEEDS  # 256
BINOM_NUMS = tuple(math.comb(C1_SEEDS, k) for k in range(C1_SEEDS + 1))
BINOM_PROBS = tuple(num / DENOM for num in BINOM_NUMS)
Y_MAX = 0.30
Y_TICKS = (0.00, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30)

# Campaign 2 (Panel B): verified recount constants
C2_SEEDS = 10
C2_WINS = 0
C2_LOSSES = 10
C2_EVALS = 450
C2_MEAN_DIFF = -0.804948
C2_X_MIN = -1.0
C2_X_MAX = 0.2
C2_X_TICKS = (-1.0, -0.8, -0.6, -0.4, -0.2, 0.0, 0.2)

BARRIER_LINE_1 = "Do NOT pool: different seed rosters, budgets (768,384 vs. 450),"
BARRIER_LINE_2 = "and endpoints; computational screens only."

CAPTION = (
    "Figure 16-3. Two non-pooled computational screen campaigns versus equal-budget "
    "random control (Campaign 1: 8 of 8 registered pairs at 768,384 evaluations per "
    "arm per seed, exact sign test p = 1/256 one-sided, 2/256 two-sided; Campaign 2: "
    "0 of 10 paired seeds at 450 evaluations per arm per seed, mean difference "
    "-0.805 score units), screen tier only, December 11, 2026 (R-OT-05)."
)

ALT = (
    "A two-panel stacked pure-vector chart separated by a full-width hatched non-pooling "
    "barrier banner above a bottom scope strip, titled Two screen campaigns vs. equal-budget "
    "random, with an inverted black SCREEN TIER ONLY badge at the top right. "
    "Panel A at the top, headed A. Campaign 1: De novo search vs. equal-budget random "
    "with an inverted black 8/8 wins badge, summarizes 8 registered seed pairs at 768,384 "
    "evaluations per arm per seed under a feasible-first rank endpoint. Its left card has a "
    "solid heavy black border, a filled teal header reading Registered pairs (n = 8) with a "
    "black 8 of 8 pill, eight filled teal black-rimmed circles containing white checkmarks "
    "numbered 1 through 8, a bold line reading 8 of 8 registered pairs won, and rows stating "
    "budget 768,384 evals per arm per seed, endpoint feasible ahead of infeasible then "
    "fitness or constraint violation, one-sided sign test p = 1/256, and two-sided "
    "sensitivity 2/256. To the right in Panel A sits the exact Binomial(n = 8, p = 0.5) "
    "sign-test null vertical bar chart starting strictly at 0.00 up to 0.30 probability "
    "across k = 0 through 8 wins with exact numerators 1, 8, 28, 56, 70, 56, 28, 8, and 1 "
    "over 256 below the axis, peaking at k = 4 labeled 70/256 (0.273). True-to-scale tail "
    "bars at k = 0 (white) and k = 8 (filled teal) are linked by vertical arrows to framed "
    "callouts: the dashed left callout with a hatched top bar reads k = 0 or 8, 2/256 exact, "
    "p = 0.0078, two-sided; the solid right callout with a teal cross-hatched top bar reads "
    "k = 8 (8/8), 1/256 exact, p = 0.0039, one-sided. "
    "Across the full middle width between Panel A and Panel B sits a bold double-bordered "
    "barrier banner edged top and bottom by diagonally hatched black-and-white guard rails "
    "reading Do NOT pool: different seed rosters, budgets (768,384 vs. 450), and endpoints; "
    "computational screens only. "
    "Panel B below the barrier, headed B. Campaign 2: Repaired screen vs. equal-budget "
    "random with a hollow dashed 0/10 wins badge, summarizes 10 paired seeds at 450 "
    "evaluations per arm per seed under the final best screen score endpoint. Its left card "
    "has a dashed dark-gray border, a light tinted header reading Paired seeds (n = 10) with "
    "a hollow dashed 0 of 10 pill, ten hollow white black-rimmed squares carrying crisp X "
    "marks numbered 1 through 10, a bold line reading 0 of 10 won (lost 10 of 10), and rows "
    "stating budget 450 evals per arm per seed, endpoint final best screen score, and mean "
    "difference -0.805 (-0.804948). To the right in Panel B sits a zero-anchored horizontal "
    "bar chart for mean paired score difference (search minus random) spanning -1.0 to +0.2 "
    "score units with a bold vertical zero tie line, direction labels Worse than random to "
    "the left and Better to the right, and a diagonally hatched black-bordered bar extending "
    "strictly from 0.0 left to -0.804948 with a white knockout label reading -0.805 score "
    "units, above notes reading Exact mean: -0.804948 (10 of 10 lost) and Mean only; "
    "per-seed scores not in receipt. "
    "At the bottom, a bordered tinted strip with a solid black left bar lists Scope "
    "(computational screens only; nothing built or tested in water), Unit (Campaign 1 with "
    "n = 8 and Campaign 2 with n = 10 stay separate; never pool), and Source (verified "
    "primary-source recount from pinned receipts; sign test recomputed), followed by an "
    "italic footer reading See the sources in the caption."
)

SPEC = """# Figure 16-3: {title}

- **Figure ID:** {fig_id} (Figure 16-3)
- **Title:** {title}
- **Kind:** Two-panel stacked small-multiple chart separated by an explicit full-width non-pooling barrier banner (Panel A pairs Campaign 1 directional outcomes with the exact discrete Binomial sign-test null bar chart; Panel B pairs Campaign 2 directional loss outcomes with a zero-anchored horizontal mean paired score difference bar chart)
- **Section:** 16.3 Designs That Exist Only in Simulation (16.3.2 Two lanes, two answers; placed before Run the Numbers.)
- **Purpose:** Present the verified primary-source recount of both computational screen campaigns without pooling across incompatible seed rosters, evaluation budgets, or endpoints, keeping Campaign 1's exact eight-seed sign test and Campaign 2's ten-seed paired score loss strictly inside their respective panels.
- **Data:** `R-OT-05` (verified primary-source recount in `records/experiments/repaired-screen-control.md` with pinned aggregate receipts `evidence/experiments/winning-screen-control.json` and `evidence/experiments/repaired-screen-control.json`; paired narrative scene `S-29`, December 11, 2026). **Campaign 1 (de novo search vs. equal-budget random control):** `8 of 8` registered seed pairs won (`8` wins, `0` ties, `0` losses) at `768,384` evaluations per arm per seed; evaluator ranked feasible outcomes ahead of infeasible ones, then compared fitness for feasible outcomes or constraint violation for infeasible ones; exact `Binomial(n = 8, p = 0.5)` sign-test null probabilities recomputed directly via `C(8, k) / 256` for `k = 0..8` (`1, 8, 28, 56, 70, 56, 28, 8, 1` over `256`), yielding registered one-sided `p = 1/256 = 0.0039` (`0.00390625`) and two-sided sensitivity `2/256 = 1/128 = 0.0078` (`0.0078125`). **Campaign 2 (repaired screen vs. equal-budget random control):** `0 of 10` paired seeds won (`0` wins, `0` ties, `10` losses; final best screen score lower than random in all `10` paired seeds) at `450` evaluations per arm per seed; mean paired difference `-0.805` score units (`-0.804948` exact; aggregate receipt reports paired counts and mean difference without per-seed deltas). Non-pooling rule: distinct seed rosters (`n = 8` vs. `n = 10`), evaluation budgets (`768,384` vs. `450` per arm per seed), and endpoints; computational screens only, nothing tested in water.
- **Elements:** Opaque white `367.2 x 514.0 pt` backdrop (`stroke="none"`, `sw = 0`); top header with bold `10.0 pt` display title `Two screen campaigns vs. equal-budget random`, inverted monochrome `INK` top-right pill `SCREEN TIER ONLY`, `8.0 pt` subtitle, and `0.95 pt` horizontal ink divider. **Panel A (`A. Campaign 1: De novo search vs. equal-budget random`, inverted `8/8 wins` badge, `8 registered seed pairs · 768,384 evals/arm/seed · Feasible-first rank`):** left `152.0 pt` solid-framed (`1.20 pt` ink) card with filled accent header, inverted `8 of 8` pill, eight filled accent black-rimmed circle-check tokens (`r = 6.1 pt`, white checkmarks `sw = 1.45 pt`) numbered `1` to `8`, bold summary `8 of 8 registered pairs won`, structured metadata (`Budget: 768,384 evals/arm/seed`, `Endpoint (feasible-first rank): Feasible ahead of infeasible, then fitness or violation`, `One-sided sign test: p = 1/256`, `Two-sided sensitivity: 2/256`), and italic note `Direction only; no score magnitude.`; right `188.0 pt` exact `Binomial(n = 8, p = 0.5)` vertical bar chart starting strictly at `0.00` through `0.30` with `0.85 pt` horizontal gridlines, solid gray black-rimmed bars (`k = 1..7`), white-haloed peak `70/256 (0.273)`, true-to-scale `1/256` (`1.46 pt`) tail bars at `k = 0` (white) and `k = 8` (accent), exact numerators `/256` beneath `k = 0..8`, and white-haloed vertical arrows (`35.3 pt` bare shafts) from dashed hatched left callout (`k = 0 or 8: 2/256 exact, p = 0.0078, two-sided`) and solid accent cross-hatched right callout (`k = 8 (8/8), 1/256 exact, p = 0.0039, one-sided`). **Full-width non-pooling barrier banner (`352.0 x 38.0 pt`):** framed in `1.15 pt` ink with top and bottom `5.0 pt` pure-vector diagonally hatched guard rails (`step = 5.6 pt`, `sw = 0.85 pt`), solid black left and right anchor stripes inside a white central lane reading verbatim `Do NOT pool: different seed rosters, budgets (768,384 vs. 450), and endpoints; computational screens only.` **Panel B (`B. Campaign 2: Repaired screen vs. equal-budget random`, hollow dashed `0/10 wins` badge, `10 paired seeds · 450 evals/arm/seed · Final best screen score`):** left `152.0 pt` dashed dark-gray card (`sw = 1.00 pt`, dash `4.6,2.6`) with light tinted header, hollow dashed `0 of 10` pill, ten hollow white black-rimmed square-X tokens (`10.0 x 10.0 pt`, `sw = 0.95 pt`, X `sw = 1.25 pt`) numbered `1` to `10`, bold summary `0 of 10 won (lost 10 of 10)`, and metadata (`Budget: 450 evals/arm/seed`, `Endpoint: Final best screen score`, `Mean diff: -0.805 (-0.804948)`); right `188.0 pt` zero-anchored horizontal bar chart spanning `-1.0` to `+0.2` score units with bold `1.35 pt` zero tie line, `Worse than random` arrow and `Better` cue, diagonally hatched black-bordered horizontal bar (`step = 5.6 pt`, `sw = 0.85 pt`) extending strictly from `0.0` to `-0.804948` with white knockout label `-0.805 score units`, and notes `Exact mean: -0.804948 (10 of 10 lost)` and `Mean only; per-seed scores not in receipt.` Full-width bottom tinted scope strip (`0.90 pt` ink border, `3.4 pt` black left stripe) with three rows (`Scope`, `Unit`, `Source`) carrying zero ledger IDs, plus italic footer `See the sources in the caption.` All labels use horizontal sentence-case `Linux Biolinum O` (`8.0–10.0 pt`), zero em dashes, and all non-zero strokes are `>= 0.85 pt`.
- **The one thing to see:** Campaign 1's 8-of-8 directional win (p = 1/256 one-sided at 768,384 evals/arm/seed) and Campaign 2's 0-of-10 loss (mean -0.805 score units at 450 evals/arm/seed) come from incompatible rosters, budgets, and endpoints and cannot be pooled, and both remain computational screens only.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch16_two_lanes.py`. Do not redraw or relabel; change the generator.
"""

assert '"' not in ALT and "\u201c" not in ALT and "\u201d" not in ALT, "Alt text must not contain double quotes"
assert "{" not in ALT and "}" not in ALT, "Alt text must not contain braces"
assert "\u2014" not in TITLE and "\u2014" not in CAPTION and "\u2014" not in ALT, "No em dashes allowed"


def circle_check(cx: float, cy: float, r: float) -> list[str]:
    """Return an accent-filled, ink-rimmed circle containing a crisp white checkmark."""
    circ = (
        f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" '
        f'fill="{ACCENT}" stroke="{INK}" stroke-width="1.05"/>'
    )
    chk_d = (
        f"M{cx - 2.75:.2f},{cy + 0.15:.2f} "
        f"L{cx - 0.70:.2f},{cy + 2.20:.2f} "
        f"L{cx + 2.95:.2f},{cy - 2.05:.2f}"
    )
    chk = (
        f'<path d="{chk_d}" fill="none" stroke="{PAPER}" stroke-width="1.45" '
        f'stroke-linecap="round" stroke-linejoin="round"/>'
    )
    return [circ, chk]


def square_cross(cx: float, cy: float, half: float) -> list[str]:
    """Return a hollow white, ink-rimmed square containing a crisp ink X mark."""
    box = rect(cx - half, cy - half, 2.0 * half, 2.0 * half, fill=PAPER, stroke=INK, sw=0.95)
    arm = half * 0.50
    x_d = (
        f"M{cx - arm:.2f},{cy - arm:.2f} L{cx + arm:.2f},{cy + arm:.2f} "
        f"M{cx - arm:.2f},{cy + arm:.2f} L{cx + arm:.2f},{cy - arm:.2f}"
    )
    cross = (
        f'<path d="{x_d}" fill="none" stroke="{INK}" stroke-width="1.25" '
        f'stroke-linecap="round" stroke-linejoin="round"/>'
    )
    return [box, cross]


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

    Explicit clipped line segments avoid SVG <pattern> tags that some PDF
    converters rasterize. slope=1 runs bottom-left to top-right (/); slope=-1
    runs top-left to bottom-right (\\).
    """
    assert step >= 5.0, "Hatch step must be >= 5.0 pt for clean KDP print"
    assert sw >= 0.85, "Hatch stroke width must be >= 0.85 pt"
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
    H = 514.0  # 7.14 in (<= 545.0 pt; fits comfortably on one 7 x 10 in page with caption)
    mx = 7.6
    right = W - mx  # 359.6 pt
    content_w = right - mx  # 352.0 pt
    body: list[str] = []

    # Opaque paper backdrop (KDP print compliance; zero stroke)
    body.append(rect(0.0, 0.0, W, H, fill=PAPER, stroke="none", sw=0))

    # =========================================================================
    # Header bar: display title, inverted monochrome tier badge, subtitle, rule
    # =========================================================================
    body.append(text(mx, 16.0, DISPLAY_TITLE, size=10.0, weight="bold", fill=INK, anchor="start"))

    badge_w, badge_h = 90.0, 14.6
    badge_x, badge_y = right - badge_w, 5.8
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

    body.append(text(mx, 28.6, DISPLAY_SUBTITLE, size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(line(mx, 35.0, right, 35.0, stroke=INK, sw=0.95))

    # Shared two-column horizontal split inside both Panel A and Panel B
    lp_x0 = mx  # 7.6 pt
    lp_w = 152.0
    lp_x1 = lp_x0 + lp_w  # 159.6 pt
    lp_cx = lp_x0 + lp_w / 2.0  # 83.6 pt

    rp_x0 = 171.6  # 12.0 pt clean white gutter after left column (159.6)
    rp_x1 = right  # 359.6 pt (188.0 pt wide)

    # =========================================================================
    # Panel A (top): Campaign 1 (De novo search vs. equal-budget random control)
    # =========================================================================
    body.append(
        text(
            mx,
            49.0,
            "A. Campaign 1: De novo search vs. equal-budget random",
            size=8.8,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )
    pa_badge_w, pa_badge_h = 54.0, 13.0
    pa_badge_x, pa_badge_y = right - pa_badge_w, 39.8
    body.append(rect(pa_badge_x, pa_badge_y, pa_badge_w, pa_badge_h, fill=INK, stroke=INK, sw=0.90))
    body.append(
        text(
            pa_badge_x + pa_badge_w / 2.0,
            pa_badge_y + 9.2,
            "8/8 wins",
            size=8.0,
            weight="bold",
            fill=PAPER,
            anchor="middle",
        )
    )
    body.append(
        text(
            mx,
            60.0,
            "8 registered seed pairs  \u00b7  768,384 evals/arm/seed  \u00b7  Feasible-first rank",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(line(mx, 65.0, right, 65.0, stroke=INK, sw=0.90))

    # Panel A Left: Campaign 1 card (solid heavy ink frame + accent header + 8 checked circles)
    ca_y, ca_h, ca_hdr_h = 72.0, 152.0, 17.6
    body.append(rect(lp_x0, ca_y, lp_w, ca_h, fill=PAPER, stroke=INK, sw=1.20))
    body.append(rect(lp_x0, ca_y, lp_w, ca_hdr_h, fill=ACCENT, stroke=INK, sw=1.20))
    body.append(
        text(lp_x0 + 5.4, ca_y + 11.6, "Registered pairs (n = 8)", size=8.0, weight="bold", fill=PAPER, anchor="start")
    )

    pill_a_w, pill_a_h = 41.6, 12.0
    pill_a_x, pill_a_y = lp_x1 - pill_a_w - 4.4, ca_y + 2.8
    body.append(rect(pill_a_x, pill_a_y, pill_a_w, pill_a_h, fill=INK, stroke=PAPER, sw=0.85))
    body.append(
        text(
            pill_a_x + pill_a_w / 2.0,
            pill_a_y + 8.7,
            "8 of 8",
            size=8.0,
            weight="bold",
            fill=PAPER,
            anchor="middle",
        )
    )

    # 8 filled circle-check tokens for the 8 registered seed pairs won
    tok_pitch = 17.2
    tok_x0 = lp_cx - 3.5 * tok_pitch  # 23.4 pt
    tok_cy = ca_y + 33.5  # 105.5 pt
    tok_r = 6.1
    for i in range(C1_SEEDS):
        tcx = tok_x0 + i * tok_pitch
        body.extend(circle_check(tcx, tok_cy, tok_r))
        body.append(text(tcx, tok_cy + 16.0, str(i + 1), size=8.0, fill=GRAY_DARK, anchor="middle"))

    body.append(
        text(
            lp_cx,
            ca_y + 62.8,
            "8 of 8 registered pairs won",
            size=8.0,
            weight="bold",
            fill=INK,
            anchor="middle",
        )
    )
    body.append(line(lp_x0 + 6.0, ca_y + 69.6, lp_x1 - 6.0, ca_y + 69.6, stroke=GRAY_LIGHT, sw=0.85))

    # Campaign 1 structured metadata rows (distinct budget and feasible-first rank endpoint)
    meta_x = lp_x0 + 6.0
    body.append(text(meta_x, ca_y + 80.6, "Budget:", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(meta_x + 34.0, ca_y + 80.6, "768,384 evals/arm/seed", size=8.0, fill=INK, anchor="start"))
    body.append(
        text(meta_x, ca_y + 92.4, "Endpoint (feasible-first rank):", size=8.0, weight="bold", fill=INK, anchor="start")
    )
    body.append(text(meta_x, ca_y + 102.8, "Feasible ahead of infeasible,", size=8.0, fill=INK, anchor="start"))
    body.append(text(meta_x, ca_y + 113.0, "then fitness or violation", size=8.0, fill=INK, anchor="start"))

    body.append(line(lp_x0 + 6.0, ca_y + 119.8, lp_x1 - 6.0, ca_y + 119.8, stroke=GRAY_LIGHT, sw=0.85))
    body.append(
        text(meta_x, ca_y + 131.2, "One-sided sign test: p = 1/256", size=8.0, weight="bold", fill=INK, anchor="start")
    )
    body.append(
        text(meta_x, ca_y + 142.4, "Two-sided sensitivity: 2/256", size=8.0, fill=GRAY_DARK, anchor="start")
    )

    body.append(
        text(
            lp_cx,
            238.2,
            "Direction only; no score magnitude.",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="middle",
        )
    )

    # Panel A Right: Exact sign-test null distribution Binomial(n = 8, p = 0.5)
    body.append(
        text(rp_x0, 76.2, "Exact null: Binomial(n = 8, p = 0.5)", size=8.0, weight="bold", fill=INK, anchor="start")
    )
    body.append(text(rp_x0, 87.2, "Probability", size=8.0, weight="bold", fill=INK, anchor="start"))

    leg_x, leg_y = 313.0, 80.6
    body.append(rect(leg_x, leg_y, 10.2, 7.6, fill=GRAY_LIGHT, stroke=INK, sw=0.85))
    body.append(text(leg_x + 13.0, 87.2, "k = 1 to 7", size=8.0, fill=GRAY_DARK, anchor="start"))

    ax_x0 = 191.6
    ax_x1 = rp_x1  # 359.6 pt (plot_w = 168.0 pt)
    ax_y0 = 94.0  # probability 0.30
    ax_y1 = 206.0  # probability 0.00 (strict zero baseline)
    plot_h = ax_y1 - ax_y0  # 112.0 pt

    def sy(prob: float) -> float:
        return ax_y1 - (prob / Y_MAX) * plot_h

    for tv in Y_TICKS:
        yy = sy(tv)
        if tv > 0.0:
            body.append(line(ax_x0, yy, ax_x1, yy, stroke=GRAY_LIGHT, sw=0.85))
        body.append(line(ax_x0 - 3.6, yy, ax_x0, yy, stroke=INK, sw=0.90))
        body.append(text(ax_x0 - 5.4, yy + 2.7, f"{tv:.2f}", size=8.0, fill=INK, anchor="end"))

    slot = 17.4
    bar_w = 11.4
    span = C1_SEEDS * slot + bar_w  # 150.6 pt
    bx0 = ax_x0 + ((ax_x1 - ax_x0) - span) / 2.0  # 200.3 pt

    def bar_left(k: int) -> float:
        return bx0 + k * slot

    def bar_cx(k: int) -> float:
        return bar_left(k) + bar_w / 2.0

    # Interior bars k = 1..7 starting strictly at 0.00
    for k in range(1, C1_SEEDS):
        top = sy(BINOM_PROBS[k])
        bh = ax_y1 - top
        body.append(rect(bar_left(k), top, bar_w, bh, fill=GRAY_LIGHT, stroke=INK, sw=0.85))

    # Axes spines
    body.append(line(ax_x0, ax_y0, ax_x0, ax_y1, stroke=INK, sw=1.10))
    body.append(line(ax_x0, ax_y1, ax_x1, ax_y1, stroke=INK, sw=1.10))

    # True-to-scale tail bars k = 0 and k = 8 (1/256 -> 1.46 pt tall; zero exaggeration)
    tail_top = sy(BINOM_PROBS[0])  # 204.54 pt
    tail_h = ax_y1 - tail_top  # 1.46 pt
    body.append(rect(bar_left(0), tail_top, bar_w, tail_h, fill=PAPER, stroke=INK, sw=0.85))
    body.append(rect(bar_left(C1_SEEDS), tail_top, bar_w, tail_h, fill=ACCENT, stroke=INK, sw=0.85))

    # Peak label centered above k = 4 with white knockout halo over 0.30 gridline
    peak_cx = bar_cx(4)
    body.append(rect(peak_cx - 25.0, 90.2, 50.0, 10.6, fill=PAPER, stroke="none", sw=0))
    body.append(text(peak_cx, 98.4, "70/256 (0.273)", size=8.0, weight="bold", fill=INK, anchor="middle"))

    # Tail callout arrows with PAPER knockout halos crossing gridlines (bare shaft >= 12 pt)
    cb_y, cb_h, sw_h = 110.5, 49.5, 7.4
    arr_y0 = cb_y + cb_h + 0.8  # 160.8 pt
    arr_y1 = tail_top - 1.4  # 203.14 pt
    assert (arr_y1 - arr_y0) - 7.0 >= 12.0, "Visible arrow bare shaft must be >= 12 pt"

    cx0 = bar_cx(0)
    body.append(line(cx0, arr_y0, cx0, arr_y1, stroke=PAPER, sw=3.00))
    body.append(line(cx0, arr_y0, cx0, arr_y1, stroke=GRAY_DARK, sw=1.00, dash="3.4,2.2", marker="arrow-gray"))

    cx8 = bar_cx(C1_SEEDS)
    body.append(line(cx8, arr_y0, cx8, arr_y1, stroke=PAPER, sw=3.00))
    body.append(line(cx8, arr_y0, cx8, arr_y1, stroke=INK, sw=1.10, marker="arrow"))

    # Left tail callout box (two-sided sensitivity: k = 0 or 8, 2/256 = 0.0078)
    lc_x, lc_w = 194.2, 54.0  # right edge 248.2 (4.3 pt clear left of k = 3 bar at 252.5)
    lc_cx = lc_x + lc_w / 2.0
    body.append(rect(lc_x, cb_y, lc_w, cb_h, fill=PAPER, stroke="none", sw=0))
    body.extend(clip_diag_hatch(lc_x, cb_y, lc_w, sw_h, step=5.2, slope=1, stroke=GRAY_DARK, sw=0.85))
    body.append(line(lc_x, cb_y + sw_h, lc_x + lc_w, cb_y + sw_h, stroke=INK, sw=0.85))
    body.append(rect(lc_x, cb_y, lc_w, cb_h, fill="none", stroke=INK, sw=0.90, dash="3.6,2.2"))
    body.append(text(lc_cx, cb_y + 16.5, "k = 0 or 8:", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text(lc_cx, cb_y + 26.1, "2/256 exact", size=8.0, fill=GRAY_DARK, anchor="middle"))
    body.append(text(lc_cx, cb_y + 35.7, "p = 0.0078", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text(lc_cx, cb_y + 45.3, "(two-sided)", size=8.0, fill=GRAY_DARK, anchor="middle"))

    # Right tail callout box (observed Campaign 1: k = 8, 1/256 = 0.0039 one-sided)
    rc_x, rc_w = 303.2, 55.6  # left edge 303.2 (4.5 pt clear right of k = 5 bar at 298.7)
    rc_cx = rc_x + rc_w / 2.0
    body.append(rect(rc_x, cb_y, rc_w, cb_h, fill=PAPER, stroke="none", sw=0))
    body.append(rect(rc_x, cb_y, rc_w, sw_h, fill=ACCENT, stroke="none", sw=0))
    body.extend(clip_diag_hatch(rc_x, cb_y, rc_w, sw_h, step=5.2, slope=1, stroke=INK, sw=0.85))
    body.extend(clip_diag_hatch(rc_x, cb_y, rc_w, sw_h, step=5.2, slope=-1, stroke=INK, sw=0.85))
    body.append(line(rc_x, cb_y + sw_h, rc_x + rc_w, cb_y + sw_h, stroke=INK, sw=1.00))
    body.append(rect(rc_x, cb_y, rc_w, cb_h, fill="none", stroke=INK, sw=1.15))
    body.append(text(rc_cx, cb_y + 16.5, "k = 8 (8/8)", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text(rc_cx, cb_y + 26.1, "1/256 exact", size=8.0, fill=GRAY_DARK, anchor="middle"))
    body.append(text(rc_cx, cb_y + 35.7, "p = 0.0039", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text(rc_cx, cb_y + 45.3, "(one-sided)", size=8.0, fill=GRAY_DARK, anchor="middle"))

    # X-axis ticks, k labels (0..8), exact numerators (/256), and axis title
    # Note: upright bold "k" avoids Linux Libertine Bold Italic fallback; >= 9.5 pt below 0.00
    body.append(text(ax_x0 - 5.4, 218.2, "k", size=8.0, weight="bold", fill=INK, anchor="end"))
    body.append(text(ax_x0 - 5.4, 227.8, "/256", size=8.0, fill=GRAY_DARK, anchor="end"))
    for k, num in enumerate(BINOM_NUMS):
        cx = bar_cx(k)
        is_tail = k in (0, C1_SEEDS)
        body.append(line(cx, ax_y1, cx, ax_y1 + 3.4, stroke=INK, sw=1.05 if is_tail else 0.85))
        body.append(
            text(cx, 218.2, str(k), size=8.0, weight="bold" if is_tail else "normal", fill=INK, anchor="middle")
        )
        body.append(
            text(cx, 227.8, str(num), size=8.0, weight="bold" if is_tail else "normal", fill=GRAY_DARK, anchor="middle")
        )

    body.append(
        text(
            bar_cx(4),
            238.2,
            "Seed wins vs. random control (k)",
            size=8.0,
            weight="bold",
            fill=INK,
            anchor="middle",
        )
    )

    # =========================================================================
    # Explicit Full-Width Non-Pooling Barrier Banner (between Panel A and Panel B)
    # =========================================================================
    bn_y = 248.0
    bn_rail = 5.0
    bn_lane = 28.0
    bn_h = 2.0 * bn_rail + bn_lane  # 38.0 pt (bottom at 286.0)

    # Top and bottom diagonally hatched guard rails
    body.append(rect(mx, bn_y, content_w, bn_rail, fill=TINT, stroke="none", sw=0))
    body.extend(clip_diag_hatch(mx, bn_y, content_w, bn_rail, step=5.6, slope=1, stroke=INK, sw=0.85))
    body.append(rect(mx, bn_y + bn_rail, content_w, bn_lane, fill=PAPER, stroke="none", sw=0))
    body.append(rect(mx, bn_y + bn_rail + bn_lane, content_w, bn_rail, fill=TINT, stroke="none", sw=0))
    body.extend(
        clip_diag_hatch(mx, bn_y + bn_rail + bn_lane, content_w, bn_rail, step=5.6, slope=1, stroke=INK, sw=0.85)
    )

    # Symmetric black end-anchors inside the white text lane
    body.append(rect(mx, bn_y + bn_rail, 4.0, bn_lane, fill=INK, stroke="none", sw=0))
    body.append(rect(right - 4.0, bn_y + bn_rail, 4.0, bn_lane, fill=INK, stroke="none", sw=0))

    # Inner rails and outer solid frame
    body.append(line(mx, bn_y + bn_rail, right, bn_y + bn_rail, stroke=INK, sw=0.95))
    body.append(line(mx, bn_y + bn_rail + bn_lane, right, bn_y + bn_rail + bn_lane, stroke=INK, sw=0.95))
    body.append(rect(mx, bn_y, content_w, bn_h, fill="none", stroke=INK, sw=1.15))

    body.append(text(W / 2.0, bn_y + 16.4, BARRIER_LINE_1, size=8.2, weight="bold", fill=INK, anchor="middle"))
    body.append(text(W / 2.0, bn_y + 27.6, BARRIER_LINE_2, size=8.2, weight="bold", fill=INK, anchor="middle"))

    # =========================================================================
    # Panel B (bottom): Campaign 2 (Repaired screen vs. equal-budget random control)
    # =========================================================================
    body.append(
        text(
            mx,
            303.5,
            "B. Campaign 2: Repaired screen vs. equal-budget random",
            size=8.8,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )
    pb_badge_w, pb_badge_h = 56.0, 13.0
    pb_badge_x, pb_badge_y = right - pb_badge_w, 294.3
    body.append(
        rect(pb_badge_x, pb_badge_y, pb_badge_w, pb_badge_h, fill=PAPER, stroke=INK, sw=0.90, dash="2.8,1.8")
    )
    body.append(
        text(
            pb_badge_x + pb_badge_w / 2.0,
            pb_badge_y + 9.2,
            "0/10 wins",
            size=8.0,
            weight="bold",
            fill=INK,
            anchor="middle",
        )
    )
    body.append(
        text(
            mx,
            314.5,
            "10 paired seeds  \u00b7  450 evals/arm/seed  \u00b7  Final best screen score",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(line(mx, 319.5, right, 319.5, stroke=GRAY_DARK, sw=0.90, dash="4.4,2.4"))

    # Panel B Left: Campaign 2 card (contrasting dashed frame + light header + 10 hollow X squares)
    cb2_y, cb2_h, cb2_hdr_h = 326.5, 112.0, 17.6
    body.append(rect(lp_x0, cb2_y, lp_w, cb2_h, fill=PAPER, stroke="none", sw=0))
    body.append(rect(lp_x0, cb2_y, lp_w, cb2_hdr_h, fill=TINT, stroke="none", sw=0))
    body.append(line(lp_x0, cb2_y + cb2_hdr_h, lp_x1, cb2_y + cb2_hdr_h, stroke=GRAY_DARK, sw=0.85, dash="4.0,2.2"))
    body.append(rect(lp_x0, cb2_y, lp_w, cb2_h, fill="none", stroke=GRAY_DARK, sw=1.00, dash="4.6,2.6"))

    body.append(
        text(lp_x0 + 5.4, cb2_y + 11.6, "Paired seeds (n = 10)", size=8.0, weight="bold", fill=INK, anchor="start")
    )
    pill_b_w, pill_b_h = 44.6, 12.0
    pill_b_x, pill_b_y = lp_x1 - pill_b_w - 4.4, cb2_y + 2.8
    body.append(rect(pill_b_x, pill_b_y, pill_b_w, pill_b_h, fill=PAPER, stroke=INK, sw=0.85, dash="2.6,1.6"))
    body.append(
        text(
            pill_b_x + pill_b_w / 2.0,
            pill_b_y + 8.7,
            "0 of 10",
            size=8.0,
            weight="bold",
            fill=INK,
            anchor="middle",
        )
    )

    # 10 hollow white black-rimmed X-squares representing 10 of 10 paired losses
    tok2_pitch = 14.0
    tok2_x0 = lp_cx - 4.5 * tok2_pitch  # 20.6 pt
    tok2_cy = cb2_y + 32.0  # 358.5 pt
    tok2_half = 5.0
    for i in range(C2_SEEDS):
        tcx = tok2_x0 + i * tok2_pitch
        body.extend(square_cross(tcx, tok2_cy, tok2_half))
        body.append(text(tcx, tok2_cy + 15.3, str(i + 1), size=8.0, fill=GRAY_DARK, anchor="middle"))

    body.append(
        text(
            lp_cx,
            cb2_y + 61.0,
            "0 of 10 won (lost 10 of 10)",
            size=8.0,
            weight="bold",
            fill=INK,
            anchor="middle",
        )
    )
    body.append(line(lp_x0 + 6.0, cb2_y + 67.7, lp_x1 - 6.0, cb2_y + 67.7, stroke=GRAY_LIGHT, sw=0.85))

    # Campaign 2 structured metadata rows
    body.append(text(meta_x, cb2_y + 79.0, "Budget:", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(meta_x + 43.0, cb2_y + 79.0, "450 evals/arm/seed", size=8.0, fill=INK, anchor="start"))
    body.append(text(meta_x, cb2_y + 90.3, "Endpoint:", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(meta_x + 43.0, cb2_y + 90.3, "Final best screen score", size=8.0, fill=INK, anchor="start"))
    body.append(text(meta_x, cb2_y + 101.6, "Mean diff:", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(meta_x + 43.0, cb2_y + 101.6, "-0.805 (-0.804948)", size=8.0, fill=INK, anchor="start"))

    # Panel B Right: Zero-anchored horizontal mean paired score difference chart
    body.append(
        text(rp_x0, 334.5, "Mean paired score difference", size=8.0, weight="bold", fill=INK, anchor="start")
    )
    body.append(
        text(rp_x1, 334.5, "search minus random", size=8.0, style="italic", fill=GRAY_DARK, anchor="end")
    )

    px0 = 176.0
    px1 = 350.0  # plot_w = 174.0 pt across [-1.0, +0.2]; keeps +0.2 strictly inside right=359.6
    plot_w2 = px1 - px0

    def sx2(val: float) -> float:
        return px0 + ((val - C2_X_MIN) / (C2_X_MAX - C2_X_MIN)) * plot_w2

    x_zero = sx2(0.0)
    x_mean = sx2(C2_MEAN_DIFF)
    assert x_mean < x_zero, "Campaign 2 mean difference must be negative"

    # Direction cues flanking zero reference line (bare arrow shaft >= 12 pt)
    arr2_x0 = x_zero - 3.3
    arr2_x1 = x_zero - 23.3  # 20.0 pt arrow -> 13.0 pt bare shaft
    assert (arr2_x0 - arr2_x1) - 7.0 >= 12.0, "Direction arrow bare shaft must be >= 12 pt"
    body.append(line(arr2_x0, 344.8, arr2_x1, 344.8, stroke=GRAY_DARK, sw=0.95, marker="arrow-gray"))
    body.append(
        text(arr2_x1 - 3.2, 347.5, "Worse than random", size=8.0, style="italic", fill=GRAY_DARK, anchor="end")
    )
    body.append(text(x_zero + 4.2, 347.5, "Better", size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))

    py0, py1 = 354.0, 394.0  # 40.0 pt tall plot band
    for xv in C2_X_TICKS:
        xx = sx2(xv)
        if abs(xv) > 1e-9:
            body.append(line(xx, py0, xx, py1, stroke=GRAY_LIGHT, sw=0.85))
        body.append(line(xx, py1, xx, py1 + 3.4, stroke=INK, sw=1.10 if abs(xv) < 1e-9 else 0.85))
        lbl = "0.0" if abs(xv) < 1e-9 else (f"+{xv:.1f}" if xv > 0 else f"{xv:.1f}")
        body.append(
            text(
                xx,
                py1 + 12.4,
                lbl,
                size=8.0,
                weight="bold" if abs(xv) < 1e-9 else "normal",
                fill=INK,
                anchor="middle",
            )
        )

    # Zero-anchored horizontal bar extending strictly from 0.0 left to -0.804948
    hbar_y, hbar_h = 362.0, 24.0
    hbar_w = x_zero - x_mean
    body.append(rect(x_mean, hbar_y, hbar_w, hbar_h, fill=TINT, stroke="none", sw=0))
    body.extend(clip_diag_hatch(x_mean, hbar_y, hbar_w, hbar_h, step=5.6, slope=1, stroke=GRAY_DARK, sw=0.85))
    body.append(rect(x_mean, hbar_y, hbar_w, hbar_h, fill="none", stroke=INK, sw=1.15))

    # White knockout plate inside hatched bar for crisp B&W legibility
    hbar_cx = x_mean + hbar_w / 2.0
    kp_w, kp_h = 72.0, 13.6
    body.append(rect(hbar_cx - kp_w / 2.0, hbar_y + (hbar_h - kp_h) / 2.0, kp_w, kp_h, fill=PAPER, stroke="none", sw=0))
    body.append(
        text(hbar_cx, hbar_y + 14.8, "-0.805 score units", size=8.0, weight="bold", fill=INK, anchor="middle")
    )

    # Bold zero tie spine and horizontal axis spine (drawn cleanly over bar right edge)
    body.append(line(x_zero, py0 - 2.0, x_zero, py1, stroke=INK, sw=1.35))
    body.append(line(px0, py1, px1, py1, stroke=INK, sw=1.05))

    # Axis title and honest aggregate receipt notes
    ax2_cx = (px0 + px1) / 2.0
    body.append(
        text(
            ax2_cx,
            418.2,
            "Score units (0.0 = tie with random)",
            size=8.0,
            weight="bold",
            fill=INK,
            anchor="middle",
        )
    )
    body.append(
        text(
            ax2_cx,
            429.6,
            "Exact mean: -0.804948 (10 of 10 lost)",
            size=8.0,
            fill=INK,
            anchor="middle",
        )
    )
    body.append(
        text(
            ax2_cx,
            439.8,
            "Mean only; per-seed scores not in receipt.",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="middle",
        )
    )

    # =========================================================================
    # Full-width bottom warning / scope strip (zero ledger IDs inside SVG)
    # =========================================================================
    sb_x, sb_y, sb_w, sb_h = mx, 451.0, content_w, 44.0
    body.append(rect(sb_x, sb_y, sb_w, sb_h, fill=TINT, stroke=INK, sw=0.90))
    body.append(rect(sb_x, sb_y, 3.4, sb_h, fill=INK, stroke="none", sw=0))

    scope_rows = (
        ("Scope:", "Computational screens only; nothing built or tested in water."),
        ("Unit:", "Campaign 1 (n = 8) and Campaign 2 (n = 10) stay separate; never pool."),
        ("Source:", "Verified primary-source recount from pinned receipts; sign test recomputed."),
    )
    lbl_x = sb_x + 9.4
    val_x = sb_x + 44.4
    row_y0 = sb_y + 12.6
    row_step = 11.8
    for idx, (label, value) in enumerate(scope_rows):
        ry = row_y0 + idx * row_step
        body.append(text(lbl_x, ry, label, size=8.0, weight="bold", fill=INK, anchor="start"))
        body.append(text(val_x, ry, value, size=8.0, fill=INK, anchor="start"))

    # Footer directing ledger references strictly to the caption
    body.append(
        text(
            mx,
            507.0,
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
    assert C1_SEEDS == C1_WINS == 8 and C1_EVALS == 768_384
    assert C2_SEEDS == C2_LOSSES == 10 and C2_WINS == 0 and C2_EVALS == 450
    assert abs(C2_MEAN_DIFF - (-0.804948)) < 1e-9

    dest = FIGURES / "ch16" / "fig-16-3-two-lanes-control"
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    src_text = draw()
    assert "\u2014" not in src_text, "Em dash found in source SVG"
    assert not re.search(r"\b[RXLS]-[A-Z0-9-]+\b", src_text), "Ledger ID leaked into source SVG"
    src.write_text(src_text, encoding="utf-8")
    finish(src)
    spec_text = SPEC.format(fig_id=FIG_ID, title=TITLE, caption=CAPTION, alt=ALT)
    assert "\u2014" not in spec_text, "Em dash found in spec markdown"
    dest.with_name(dest.name + ".spec.md").write_text(spec_text, encoding="utf-8")
    print(f"ch16_two_lanes: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
