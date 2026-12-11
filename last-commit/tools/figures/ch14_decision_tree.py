#!/usr/bin/env python3
"""Draw Figure 14-2: Context, harness, or open-weight model tuning decision tree.

Chapter 14 diagram (Section 14.3, s03-when-tuning-wins.md, placed after 14.3.1)
built using tools/figures/theme.py:
- Pure left-to-right four-gate decision tree with orthogonal branches and opaque
  PAPER knockout halos on every Yes and No tag:
  - Phase 1 (Diagnosis: cheaper layers first):
    - G1 (Context): Missing repo fact or rule?
      - Yes (solid ink drop) -> [1] Fix context (docs, examples, retrieval)
      - No (dashed gray right) -> G2
    - G2 (Harness): Tool contract, check, or stop rule flawed?
      - Yes (solid ink drop) -> [2] Fix harness (tools, lint, routing)
      - No (dashed gray right) -> G3
  - Phase 2 (Readiness: earn the tuning trial):
    - G3 (Data): Enough rights-cleared traces and eval split?
      - No (dashed gray drop) -> [H] Hold (collect traces and clear rights)
      - Yes (solid bold accent right) -> G4
    - G4 (Payoff): High volume, stable canon, or privacy need?
      - No (dashed gray drop) -> [3] Stay on hosted tier (skip upkeep)
      - Yes (solid bold accent orthogonal right rail) -> [4] Trial weight tuning
        (run E-4; hypothesis, not run)
- Monochrome-safe redundant encoding across every node class and edge type so
  Amazon KDP black-ink printing keeps full meaning without relying on hue:
  - Chamfered white gates (1.10 pt solid ink border, inverted G-badge header)
  - Rectangular shaded early exits [1], [2], [3] (#E4E4E0, >= 10% tonal contrast,
    0.90 pt solid dark-gray border, corner badge)
  - Rectangular dashed hold leaf [H] (white body, diagonally hatched top band
    with step 5.5 pt and stroke 0.85 pt, 1.10 pt dashed dark-gray border)
  - Wide inverted terminal card [4] (solid accent fill, double frame with 1.65 pt
    solid ink outer border and 0.85 pt white inset frame, white bold text, [4] badge)
  - Solid ink arrows (1.15 pt) for Yes early exits, thicker solid accent arrows
    (1.50 pt) for Yes readiness advance, dashed dark-gray arrows (0.95 pt) for No.
- Every arrow preserves >= 13.0 pt visible bare shaft and stops 0.70 pt clear of
  destination outer border ink.

Qualitative decision framework (Data: none; zero counts, zero measured rates,
and zero training results; E-4 is not run).
Complies with Amazon KDP paperback rules: 367.2 pt wide (5.10 in), 385.0 pt tall
(<= 545.0 pt ceiling), pure vector with opaque PAPER backdrop, Linux Biolinum O
>= 8.0 pt everywhere, every non-zero stroke >= 0.85 pt, and zero em dashes.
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

W = round(TEXT_WIDTH_IN * PT_PER_IN, 1)  # 367.2 pt (5.10 in printed text block)
H = 385.0  # 5.35 in; comfortably <= 545.0 pt page+caption budget

# Warm neutral fill matching chapter palette with >= 10% tonal contrast on white for KDP B&W.
LEAF_FILL = "#E4E4E0"

# Clear margin between arrowhead tip and destination outer stroke ink edge.
TIP_CLEAR = 0.70

# Shared column layout: symmetric 6.5 pt outer margins around 4 gates + right-hand Yes rail.
MX = 6.5
X_MAX = W - MX  # 360.7 pt
GW = 67.2
GAP = 21.4
COL_X = [MX + i * (GW + GAP) for i in range(4)]  # 6.5, 95.1, 183.7, 272.3
COL_CX = [x + GW / 2.0 for x in COL_X]
X_RAIL = X_MAX  # 360.7 pt orthogonal routing spine for G4 -> [4]

# Vertical geometry bands.
GY = 94.5
GH = 60.0
GY_MID = GY + GH / 2.0  # 124.5 pt
GY_BOT = GY + GH  # 154.5 pt
G_SW = 1.10

LY = 197.5
LH = 58.0
L_SW = 0.90
H_SW = 1.10

TY = 270.0
TH = 50.0
TY_MID = TY + TH / 2.0  # 295.0 pt
T_SW = 1.65

TITLE = "Context, harness, or open-weight model tuning: a decision tree"
SUBTITLE = "Escalation order when held-out eval misses: exhaust cheaper edits before tuning weights"
CAPTION = (
    "Figure 14-2. Decision tree choosing among context updates, "
    "harness changes, and open-weight model tuning."
)

# Zero double quotes, curly quotes, braces, brackets, or em dashes.
ALT = (
    "A left-to-right decision tree with four chamfered gates arranged in two grouped phases, "
    "beginning from a top-left pill labeled Start: eval miss pointing down into gate one while "
    "an upper guide arrow notes that reversal cost and upkeep rise left to right. "
    "Phase one, labeled Diagnosis: cheaper layers first, contains gates one and two. "
    "Gate one, Context, asks whether a repository fact or rule is missing; a solid downward "
    "yes arrow leads to shaded rectangular leaf one, Fix context, covering docs, examples, "
    "and retrieval, and a dashed rightward no arrow advances to gate two. "
    "Gate two, Harness, asks whether a tool contract, check, or stop rule is flawed; a solid "
    "downward yes arrow leads to shaded rectangular leaf two, Fix harness, covering tools, "
    "lint, and routing, and a dashed rightward no arrow advances to gate three. "
    "Phase two, labeled Readiness: earn the tuning trial, contains gates three and four. "
    "Gate three, Data, asks whether enough rights-cleared traces and an eval split exist; a "
    "dashed downward no arrow leads to a white dashed rectangular hold box with a diagonally "
    "hatched top strip labeled leaf H, Hold, collect traces and clear rights, and a thicker "
    "solid rightward yes arrow advances to gate four. "
    "Gate four, Payoff, asks whether high volume, a stable canon, or a privacy need holds; a "
    "dashed downward no arrow leads to shaded rectangular leaf three, Stay on hosted tier, "
    "skip upkeep, and a thicker solid yes arrow exits rightward to an orthogonal vertical rail "
    "with a downward direction chevron and enters the right side of a dark, double-framed "
    "terminal box labeled leaf four, Trial weight tuning, run E-4, hypothesis not run, last "
    "exit after all four gates pass. "
    "Every yes and no label sits over an opaque white knockout halo. "
    "To the left of leaf four sits a quiet callout note titled Why lower exits come first, "
    "explaining that tuned weights freeze one canon and tool snapshot and that live repository "
    "contracts and gates always outrank weights. "
    "A two-row monochrome-safe legend at the bottom decodes the four node styles and three "
    "branch arrow styles above a footer noting that this is a qualitative decision tree with "
    "no measured results and that E-4 is a pre-registered, unrun trial."
)

SPEC = """# Figure 14-2: {title}

- **Figure ID:** fig-14-2 (Figure 14-2; `figures/ch14/fig-14-2-context-harness-weights.svg`)
- **Title:** {title}
- **Kind:** Left-to-right four-gate decision tree (horizontal sentence-case labels throughout, `docs/04-format.md`, Figures)
- **Section:** 14.3 (`s03-when-tuning-wins.md`, placed after 14.3.1)
- **Purpose:** Operationalize the escalation order: fix context first, harden the harness second, and enter an open-weight tuning trial only when lower rungs fail to lift held-out pass rates and data rights, evaluation splitting, volume, stability, or privacy conditions hold.
- **Data:** none (qualitative teaching decision framework; zero counts, zero measured rates, zero training results, and zero ledger IDs; protocol E-4 is not run)
- **Elements:** Pure-vector diagram on an opaque white (`#FFFFFF`) backdrop sized at `367.2 x 385.0 pt` (`5.10 x 5.35 in`, fitting comfortably with its caption on one `7.00 x 10.00 in` Amazon KDP paperback page beneath the `545.0 pt` ceiling), set solely in `Linux Biolinum O` at `8.0-10.0 pt` with every non-zero stroke `0.85-1.65 pt` and zero em dashes. Header band holds the bold `10.0 pt` title, a right-aligned tinted bordered `Illustrative` tag pill, the one-line subtitle, and a full-width `0.95 pt` black rule. Two square-shouldered phase brackets organize the four columns (`1. Diagnosis: cheaper layers first` in `0.85 pt` dark gray spanning `G1-G2`; `2. Readiness: earn the tuning trial` in `1.15 pt` accent spanning `G3-G4`), with opaque white knockout halos behind both labels. Directly above `G1`, a rounded `Start: eval miss` pill drops a solid black vertical arrow (`13.6 pt` visible bare shaft) into `G1`, paired across `G2-G4` with an unobtrusive rightward escalation arrow broken by the white-haloed italic label `Reversal cost and upkeep rise left to right`. Four equal chamfered-octagon decision gates (`67.2 x 60.0 pt`, `4.8 pt` corner chamfer, white fill, `1.10 pt` solid black border, subtle tinted top band housing an inverted dark badge and domain label) run strictly left to right: `G1` (`Context`: `Missing repo fact or rule?`), `G2` (`Harness`: `Tool contract, check, or stop rule flawed?`), `G3` (`Data`: `Enough rights-cleared traces and eval split?`), and `G4` (`Payoff`: `High volume, stable canon, or privacy need?`). Clean orthogonal inter-gate branches carry bold `8.0 pt` `Yes` and `No` tags backed by opaque white knockout halos seated clearly above uninterrupted shafts (`14.0-14.2 pt` ink-to-ink bare shafts stopping `0.70 pt` clear of destination border edges): dashed dark gray (`0.95 pt`) `No` arrows advance `G1 -> G2` and `G2 -> G3`, and a thicker solid accent (`1.50 pt`) `Yes` arrow advances `G3 -> G4`. Straight downward vertical drops (`43.0 pt` nominal span; centered opaque white knockout `Yes`/`No` halos leaving `12.6-12.7 pt` bare shaft on each side, `25.2-25.4 pt` total visible shaft) terminate `0.70 pt` clear of four aligned rectangular early-exit cards (`67.2 x 58.0 pt`): `[1] Fix context` (`Low cost`; `docs, examples, retrieval`), `[2] Fix harness` (`Shared`; `tools, lint, routing`), `[H] Hold` (`Wait`; white interior, `1.10 pt` dashed dark-gray border, diagonally hatched top band with `5.5 pt` perpendicular spacing and `0.85 pt` gray lines, white-haloed `[H]` and `Wait` tags; `collect traces and clear rights`), and `[3] Stay on hosted tier` (`No tune`; `skip upkeep`). Leaves `[1]`, `[2]`, and `[3]` use warm neutral fill (`#E4E4E0`, greater than 10 percent tonal contrast against white for KDP black-ink printing), `0.90 pt` solid dark-gray borders, and white framed corner badges. From the right edge of `G4`, the final `1.50 pt` solid accent `Yes` branch (with white-haloed `Yes` label above its exit stub) travels orthogonally right to the outer spine (`x = 360.7 pt`), descends past `[3]` with an inline downward accent chevron, and turns left (`13.3 pt` visible return bare shaft, stopping `0.70 pt` clear of the outer stroke) into the right edge of wide terminal card `[4]` (`155.8 x 50.0 pt`, aligned beneath `[H]` and `[3]`). Terminal card `[4]` is filled solid `#16697A` with a double heavy frame (`1.65 pt` solid black outer border plus `0.85 pt` white inset border), an opaque white black-bordered `[4]` badge, and bold/regular white text reading `Trial weight tuning`, `Run E-4 (hypothesis, not run)`, and `Last exit; all four gates pass`. Balanced flush beneath `[1]` and `[2]`, a quiet white callout panel bordered in light gray with a left dark-gray vertical accent stripe explains `Why lower exits come first` (tuned weights freeze one canon and tool snapshot; live repo contracts and gates always outrank weights). Beneath a light-gray divider sits a two-row monochrome-safe legend (four node swatches in row one; three `19.5 pt` directional path swatches in row two, each with `>= 13.9 pt` bare shaft) above a one-line footer stating that the figure is a qualitative decision tree with no measured results and that E-4 is a pre-registered, unrun trial.
- **The one thing to see:** Weight tuning is the last exit after context, harness, data-rights, and volume-stability gates are all cleared.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch14_decision_tree.py`. Do not redraw or relabel; change the generator.
"""


def no_stroke_rect(x: float, y: float, w: float, h: float, fill: str, rx: float = 0.0) -> str:
    """Emit a filled rectangle with zero stroke so no sub-threshold stroke-width appears."""
    rx_attr = f' rx="{rx:.2f}"' if rx > 0 else ""
    return f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}"{rx_attr} fill="{fill}" stroke="none"/>'


def chamfer_points(x: float, y: float, w: float, h: float, c: float) -> str:
    """Return SVG path data for an octagon chamfered equally by c at all four corners."""
    pts = [
        (x + c, y),
        (x + w - c, y),
        (x + w, y + c),
        (x + w, y + h - c),
        (x + w - c, y + h),
        (x + c, y + h),
        (x, y + h - c),
        (x, y + c),
    ]
    cmds = [f"M{pts[0][0]:.2f},{pts[0][1]:.2f}"] + [f"L{px:.2f},{py:.2f}" for px, py in pts[1:]]
    return " ".join(cmds) + " Z"


def top_chamfer_band(x: float, y: float, w: float, band_h: float, c: float) -> str:
    """Return SVG path data for the upper trapezoid inside a chamfered box."""
    pts = [
        (x + c, y),
        (x + w - c, y),
        (x + w, y + c),
        (x + w, y + band_h),
        (x, y + band_h),
        (x, y + c),
    ]
    cmds = [f"M{pts[0][0]:.2f},{pts[0][1]:.2f}"] + [f"L{px:.2f},{py:.2f}" for px, py in pts[1:]]
    return " ".join(cmds) + " Z"


def diag_hatch_rect(
    x: float,
    y: float,
    w: float,
    h: float,
    perp_step: float = 5.5,
    stroke: str = GRAY_LIGHT,
    sw: float = 0.85,
    inset: float = 0.6,
) -> list[str]:
    """Generate 45-degree NE-SW hatch lines analytically clipped inside a rectangle."""
    assert perp_step >= 5.0, "diagonal hatch perpendicular step must be >= 5.0 pt"
    assert sw >= 0.80, "diagonal hatch stroke-width must be >= 0.80 pt"
    x0, y0 = x + inset, y + inset
    x1, y1 = x + w - inset, y + h - inset
    if x1 <= x0 or y1 <= y0:
        return []
    diag_step = perp_step * math.sqrt(2.0)
    s_min = x0 + y0
    s_max = x1 + y1
    out: list[str] = []
    k = 1
    while s_min + k * diag_step < s_max - 0.8:
        s = s_min + k * diag_step
        # Intersect u + v = s with [x0, x1] x [y0, y1].
        u_lo = max(x0, s - y1)
        u_hi = min(x1, s - y0)
        if u_hi - u_lo > 1.2:
            v_lo = s - u_lo
            v_hi = s - u_hi
            out.append(
                f'<line x1="{u_lo:.2f}" y1="{v_lo:.2f}" x2="{u_hi:.2f}" y2="{v_hi:.2f}" '
                f'stroke="{stroke}" stroke-width="{sw:.2f}" stroke-linecap="butt"/>'
            )
        k += 1
    return out


def arrowhead(tip_x: float, tip_y: float, direction: str, length: float, half_w: float, fill: str) -> str:
    """Return a crisp filled triangular arrowhead with stroke='none'."""
    if direction == "right":
        d = f"M{tip_x:.2f},{tip_y:.2f} L{tip_x - length:.2f},{tip_y - half_w:.2f} L{tip_x - length:.2f},{tip_y + half_w:.2f} Z"
    elif direction == "left":
        d = f"M{tip_x:.2f},{tip_y:.2f} L{tip_x + length:.2f},{tip_y - half_w:.2f} L{tip_x + length:.2f},{tip_y + half_w:.2f} Z"
    elif direction == "down":
        d = f"M{tip_x:.2f},{tip_y:.2f} L{tip_x - half_w:.2f},{tip_y - length:.2f} L{tip_x + half_w:.2f},{tip_y - length:.2f} Z"
    else:
        raise ValueError(f"unsupported direction: {direction}")
    return f'<path d="{d}" fill="{fill}" stroke="none"/>'


def h_arrow(
    x_start: float,
    x_tip: float,
    y: float,
    stroke: str,
    sw: float,
    head_len: float = 5.4,
    head_hw: float = 2.75,
    dash: str = "",
) -> list[str]:
    """Draw a rightward horizontal arrow ending exactly at x_tip with explicit bare shaft."""
    x_base = x_tip - head_len
    bare = x_base - x_start
    assert bare >= 12.0, f"horizontal arrow bare shaft too short: {bare:.2f} pt"
    return [
        line(x_start, y, x_base + 0.35, y, stroke=stroke, sw=sw, dash=dash),
        arrowhead(x_tip, y, "right", head_len, head_hw, stroke),
    ]


def v_arrow_with_halo_tag(
    x: float,
    y_start: float,
    y_tip: float,
    label: str,
    halo_w: float,
    stroke: str,
    sw: float,
    head_len: float = 5.4,
    head_hw: float = 2.75,
    dash: str = "",
) -> list[str]:
    """Draw a downward arrow with a centered opaque PAPER halo holding label."""
    y_base = y_tip - head_len
    halo_h = 10.6
    total_shaft = y_base - y_start
    seg_each = (total_shaft - halo_h) / 2.0
    assert seg_each >= 12.0, f"vertical bare shaft segment too short for {label!r}: {seg_each:.2f} pt"
    y_mid = (y_start + y_base) / 2.0
    return [
        line(x, y_start, x, y_base + 0.35, stroke=stroke, sw=sw, dash=dash),
        arrowhead(x, y_tip, "down", head_len, head_hw, stroke),
        no_stroke_rect(x - halo_w / 2.0, y_mid - halo_h / 2.0, halo_w, halo_h, PAPER, rx=2.0),
        text(x, y_mid + 2.65, label, size=8.0, weight="bold", fill=stroke, anchor="middle"),
    ]


def halo_label(
    cx: float,
    cy: float,
    label: str,
    halo_w: float,
    halo_h: float = 10.2,
    size: float = 8.0,
    weight: str = "bold",
    style: str = "normal",
    fill: str = INK,
    rx: float = 1.8,
) -> list[str]:
    """Place centered horizontal text backed by an opaque PAPER knockout rectangle."""
    return [
        no_stroke_rect(cx - halo_w / 2.0, cy - halo_h / 2.0, halo_w, halo_h, PAPER, rx=rx),
        text(cx, cy + size * 0.33, label, size=size, weight=weight, style=style, fill=fill, anchor="middle"),
    ]


def draw_phase_bracket(x0: float, x1: float, y: float, label: str, halo_w: float, stroke: str, sw: float, text_fill: str) -> list[str]:
    """Draw a quiet square-shouldered top grouping bracket with knocked-out horizontal label."""
    drop = 4.0
    d = f"M{x0:.2f},{y + drop:.2f} L{x0:.2f},{y:.2f} L{x1:.2f},{y:.2f} L{x1:.2f},{y + drop:.2f}"
    cx = (x0 + x1) / 2.0
    return [
        path(d, stroke=stroke, sw=sw, fill="none"),
        *halo_label(cx, y, label, halo_w=halo_w, halo_h=10.6, size=8.0, weight="bold", fill=text_fill),
    ]


def draw_gate(x: float, code: str, domain: str, domain_w: float, lines_txt: list[str]) -> list[str]:
    """Draw one chamfered gate box with tinted top header bar, inverted code badge, and prompt."""
    c = 4.8
    band_h = 16.5
    out: list[str] = []
    # Main white chamfered shape and subtle tinted header fill.
    out.append(f'<path d="{chamfer_points(x, GY, GW, GH, c)}" fill="{PAPER}" stroke="none"/>')
    out.append(f'<path d="{top_chamfer_band(x, GY, GW, band_h, c)}" fill="{TINT}" stroke="none"/>')
    out.append(line(x + 0.5, GY + band_h, x + GW - 0.5, GY + band_h, stroke=GRAY_LIGHT, sw=0.85))
    # Outer solid ink chamfer border on top so edge joins are clean.
    out.append(f'<path d="{chamfer_points(x, GY, GW, GH, c)}" fill="none" stroke="{INK}" stroke-width="{G_SW:.2f}" stroke-linejoin="miter"/>')

    # Centered [Gx] dark pill + bold domain tag inside the top header strip.
    pill_w, pill_h = 15.8, 10.8
    inner_gap = 3.8
    group_w = pill_w + inner_gap + domain_w
    gx0 = x + (GW - group_w) / 2.0
    py0 = GY + (band_h - pill_h) / 2.0 + 0.3
    out.append(no_stroke_rect(gx0, py0, pill_w, pill_h, INK, rx=1.4))
    out.append(text(gx0 + pill_w / 2.0, py0 + 8.1, code, size=8.0, weight="bold", fill=PAPER, anchor="middle"))
    out.append(text(gx0 + pill_w + inner_gap, py0 + 8.1, domain, size=8.0, weight="bold", fill=INK, anchor="start"))

    # Centered multi-line question prompt inside remaining gate body.
    body_cy = GY + band_h + (GH - band_h) / 2.0
    line_h = 10.4
    start_y = body_cy - (len(lines_txt) - 1) * line_h / 2.0 + 2.65
    cx = x + GW / 2.0
    for idx, ln in enumerate(lines_txt):
        out.append(text(cx, start_y + idx * line_h, ln, size=8.0, weight="normal", fill=INK, anchor="middle"))
    return out


def draw_exit_leaf(
    x: float,
    tag: str,
    cue: str,
    heading_lines: list[str],
    detail_lines: list[str],
) -> list[str]:
    """Draw a shaded rectangular lower-exit leaf card ([1], [2], or [3])."""
    out: list[str] = [
        rect(x, LY, GW, LH, fill=LEAF_FILL, stroke=GRAY_DARK, sw=L_SW, rx=1.8),
    ]
    # Top row: framed white corner badge + right-aligned italic status cue.
    badge_w, badge_h = 16.5, 11.4
    bx, by = x + 4.4, LY + 4.2
    out.append(rect(bx, by, badge_w, badge_h, fill=PAPER, stroke=GRAY_DARK, sw=0.85, rx=1.3))
    out.append(text(bx + badge_w / 2.0, by + 8.35, tag, size=8.0, weight="bold", fill=INK, anchor="middle"))
    out.append(text(x + GW - 4.4, by + 8.2, cue, size=8.0, style="italic", fill=GRAY_DARK, anchor="end"))

    cx = x + GW / 2.0
    if len(heading_lines) == 1:
        out.append(text(cx, LY + 28.0, heading_lines[0], size=8.2, weight="bold", fill=INK, anchor="middle"))
        out.append(line(x + 6.5, LY + 33.4, x + GW - 6.5, LY + 33.4, stroke=GRAY_LIGHT, sw=0.85))
        d_start = LY + 43.2
    else:
        out.append(text(cx, LY + 26.2, heading_lines[0], size=8.2, weight="bold", fill=INK, anchor="middle"))
        out.append(text(cx, LY + 35.6, heading_lines[1], size=8.2, weight="bold", fill=INK, anchor="middle"))
        out.append(line(x + 6.5, LY + 40.6, x + GW - 6.5, LY + 40.6, stroke=GRAY_LIGHT, sw=0.85))
        d_start = LY + 50.4

    for idx, ln in enumerate(detail_lines):
        out.append(text(cx, d_start + idx * 9.8, ln, size=8.0, fill=INK, anchor="middle"))
    return out


def draw_hold_leaf(x: float) -> list[str]:
    """Draw the dashed white Hold leaf [H] with an analytically hatched top header strip."""
    band_h = 18.2
    out: list[str] = [
        no_stroke_rect(x, LY, GW, LH, PAPER, rx=1.8),
        *diag_hatch_rect(x, LY, GW, band_h, perp_step=5.5, stroke=GRAY_LIGHT, sw=0.85, inset=0.8),
        line(x + 0.6, LY + band_h, x + GW - 0.6, LY + band_h, stroke=GRAY_DARK, sw=0.85, dash="3.2,2.1"),
        rect(x, LY, GW, LH, fill="none", stroke=GRAY_DARK, sw=H_SW, rx=1.8, dash="4.0,2.4"),
    ]
    badge_w, badge_h = 18.2, 11.4
    bx, by = x + 4.4, LY + 3.6
    out.append(rect(bx, by, badge_w, badge_h, fill=PAPER, stroke=GRAY_DARK, sw=0.85, rx=1.3))
    out.append(text(bx + badge_w / 2.0, by + 8.35, "[H]", size=8.0, weight="bold", fill=INK, anchor="middle"))
    # Opaque PAPER knockout behind the italic Wait tag sitting over the hatch band.
    wait_w = 21.0
    out.append(no_stroke_rect(x + GW - 3.6 - wait_w, by + 0.6, wait_w, 10.2, PAPER, rx=1.4))
    out.append(text(x + GW - 4.8, by + 8.2, "Wait", size=8.0, style="italic", fill=GRAY_DARK, anchor="end"))

    cx = x + GW / 2.0
    out.append(text(cx, LY + 29.5, "Hold", size=8.2, weight="bold", fill=INK, anchor="middle"))
    out.append(text(cx, LY + 40.8, "collect traces", size=8.0, fill=INK, anchor="middle"))
    out.append(text(cx, LY + 50.6, "and clear rights", size=8.0, fill=INK, anchor="middle"))
    return out


def draw_terminal_card(x: float, w: float) -> list[str]:
    """Draw the inverted, double-framed terminal box [4] Trial weight tuning."""
    inset = 2.6
    out: list[str] = [
        rect(x, TY, w, TH, fill=ACCENT, stroke=INK, sw=T_SW, rx=2.2),
        rect(x + inset, TY + inset, w - 2.0 * inset, TH - 2.0 * inset, fill="none", stroke=PAPER, sw=0.85, rx=1.2),
    ]
    # Prominent white corner/left badge for monochrome clarity.
    bw, bh = 19.6, 14.2
    bx = x + 8.8
    by = TY + (TH - bh) / 2.0
    out.append(rect(bx, by, bw, bh, fill=PAPER, stroke=INK, sw=0.85, rx=1.5))
    out.append(text(bx + bw / 2.0, by + 9.9, "[4]", size=8.2, weight="bold", fill=INK, anchor="middle"))

    tx = bx + bw + 8.0
    out.append(text(tx, TY + 18.0, "Trial weight tuning", size=9.0, weight="bold", fill=PAPER, anchor="start"))
    out.append(text(tx, TY + 29.6, "Run E-4 (hypothesis, not run)", size=8.0, weight="bold", fill=PAPER, anchor="start"))
    out.append(text(tx, TY + 40.4, "Last exit; all four gates pass", size=8.0, weight="normal", fill=PAPER, anchor="start"))
    return out


def draw_policy_callout(x: float, w: float) -> list[str]:
    """Draw a restrained left-rail reminder card aligned beside terminal card [4]."""
    out: list[str] = [
        rect(x, TY + 1.0, w, TH - 2.0, fill=PAPER, stroke=GRAY_LIGHT, sw=0.85, rx=1.6),
        no_stroke_rect(x + 0.5, TY + 1.5, 2.8, TH - 3.0, GRAY_DARK),
    ]
    tx = x + 9.2
    out.append(text(tx, TY + 13.0, "Why lower exits come first", size=8.0, weight="bold", fill=INK, anchor="start"))
    out.append(text(tx, TY + 23.8, "Tuned weights freeze one canon and", size=8.0, fill=GRAY_DARK, anchor="start"))
    out.append(text(tx, TY + 33.4, "tool snapshot. Live repo contracts", size=8.0, fill=GRAY_DARK, anchor="start"))
    out.append(text(tx, TY + 43.0, "and gates always outrank weights.", size=8.0, fill=GRAY_DARK, anchor="start"))
    return out


def draw_legend_and_footer() -> list[str]:
    """Draw a two-row monochrome-safe legend and concise one-line qualitative footer."""
    y_rule = 331.5
    row1_y = 345.0
    row2_y = 360.5
    sw_w, sw_h = 14.0, 9.4
    out: list[str] = [
        line(MX, y_rule, X_MAX, y_rule, stroke=GRAY_LIGHT, sw=0.85),
    ]

    # Row 1: Node encodings.
    out.append(text(MX, row1_y + 2.7, "Nodes:", size=8.0, weight="bold", fill=INK, anchor="start"))
    sy = row1_y - sw_h / 2.0

    nx1 = 41.5
    out.append(f'<path d="{chamfer_points(nx1, sy, sw_w, sw_h, 2.0)}" fill="{PAPER}" stroke="{INK}" stroke-width="1.05"/>')
    out.append(text(nx1 + sw_w + 4.2, row1_y + 2.7, "Gate", size=8.0, fill=INK, anchor="start"))

    nx2 = 88.5
    out.append(rect(nx2, sy, sw_w, sw_h, fill=LEAF_FILL, stroke=GRAY_DARK, sw=0.90, rx=1.2))
    out.append(text(nx2 + sw_w + 4.2, row1_y + 2.7, "Exit [1], [2], [3]", size=8.0, fill=INK, anchor="start"))

    nx3 = 175.5
    out.append(no_stroke_rect(nx3, sy, sw_w, sw_h, PAPER, rx=1.2))
    out.extend(diag_hatch_rect(nx3, sy, sw_w, sw_h, perp_step=5.0, stroke=GRAY_LIGHT, sw=0.85, inset=0.6))
    out.append(rect(nx3, sy, sw_w, sw_h, fill="none", stroke=GRAY_DARK, sw=1.00, rx=1.2, dash="3.0,1.8"))
    out.append(text(nx3 + sw_w + 4.2, row1_y + 2.7, "Hold [H]", size=8.0, fill=INK, anchor="start"))

    nx4 = 243.5
    out.append(rect(nx4, sy, sw_w, sw_h, fill=ACCENT, stroke=INK, sw=1.40, rx=1.2))
    out.append(rect(nx4 + 2.1, sy + 2.1, sw_w - 4.2, sw_h - 4.2, fill="none", stroke=PAPER, sw=0.80, rx=0.5))
    out.append(text(nx4 + sw_w + 4.2, row1_y + 2.7, "Trial [4] (last exit)", size=8.0, fill=INK, anchor="start"))

    # Row 2: Branch arrow encodings (each mini-arrow keeps >= 13.8 pt bare shaft).
    out.append(text(MX, row2_y + 2.7, "Paths:", size=8.0, weight="bold", fill=INK, anchor="start"))
    aw = 19.5

    px1 = 41.5
    out.extend(h_arrow(px1, px1 + aw, row2_y, stroke=INK, sw=1.15, head_len=5.2, head_hw=2.55))
    out.append(text(px1 + aw + 4.2, row2_y + 2.7, "Yes: early fix exit", size=8.0, fill=INK, anchor="start"))

    px2 = 139.0
    out.extend(h_arrow(px2, px2 + aw, row2_y, stroke=ACCENT, sw=1.50, head_len=5.4, head_hw=2.75))
    out.append(text(px2 + aw + 4.2, row2_y + 2.7, "Yes: advance to trial", size=8.0, fill=INK, anchor="start"))

    px3 = 246.5
    out.extend(h_arrow(px3, px3 + aw, row2_y, stroke=GRAY_DARK, sw=0.95, head_len=5.2, head_hw=2.55, dash="3.6,2.2"))
    out.append(text(px3 + aw + 4.2, row2_y + 2.7, "No: skip, hold, or stay", size=8.0, fill=INK, anchor="start"))

    # Qualitative scope footer.
    out.append(
        text(
            MX,
            376.5,
            "Qualitative decision tree (no measured results; E-4 is a pre-registered, unrun trial).",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    return out


def draw() -> str:
    """Assemble the complete pure-vector SVG markup for Figure 14-2."""
    body: list[str] = [
        # Opaque white backdrop required for KDP paperback flattening (zero stroke).
        no_stroke_rect(0.0, 0.0, W, H, PAPER),
    ]

    # Header band: bold title, right-aligned bordered Illustrative pill, subtitle, bottom rule.
    body.append(text(MX, 17.4, TITLE, size=10.0, weight="bold", fill=INK, anchor="start"))
    tag_w, tag_h = 46.8, 13.0
    tag_x, tag_y = X_MAX - tag_w, 7.6
    body.append(rect(tag_x, tag_y, tag_w, tag_h, fill=TINT, stroke=GRAY_DARK, sw=0.85, rx=2.2))
    body.append(text(tag_x + tag_w / 2.0, tag_y + 9.15, "Illustrative", size=8.0, fill=INK, anchor="middle"))
    body.append(text(MX, 29.6, SUBTITLE, size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(line(MX, 36.2, X_MAX, 36.2, stroke=INK, sw=0.95))

    # Top phase grouping brackets separating diagnosis gates from readiness gates.
    body.extend(
        draw_phase_bracket(
            COL_X[0],
            COL_X[1] + GW,
            48.2,
            "1. Diagnosis: cheaper layers first",
            halo_w=120.5,
            stroke=GRAY_DARK,
            sw=0.85,
            text_fill=INK,
        )
    )
    body.extend(
        draw_phase_bracket(
            COL_X[2],
            COL_X[3] + GW,
            48.2,
            "2. Readiness: earn the tuning trial",
            halo_w=128.0,
            stroke=ACCENT,
            sw=1.15,
            text_fill=ACCENT,
        )
    )

    # Entry pill directly above G1 + unobstructed vertical entry arrow.
    sp_y, sp_h = 59.5, 14.8
    body.append(rect(COL_X[0], sp_y, GW, sp_h, fill=PAPER, stroke=INK, sw=1.15, rx=4.2))
    body.append(text(COL_CX[0], sp_y + 10.1, "Start: eval miss", size=8.0, weight="bold", fill=INK, anchor="middle"))
    entry_start = sp_y + sp_h + 1.15 / 2.0
    entry_tip = GY - G_SW / 2.0 - TIP_CLEAR
    entry_base = entry_tip - 5.2
    assert entry_base - entry_start >= 12.0, f"entry arrow bare shaft too short: {entry_base - entry_start:.2f} pt"
    body.append(line(COL_CX[0], entry_start, COL_CX[0], entry_base + 0.35, stroke=INK, sw=1.10))
    body.append(arrowhead(COL_CX[0], entry_tip, "down", 5.2, 2.65, INK))

    # Rightward quiet escalation arrow aligned beside Start pill across G2-G4.
    esc_y = sp_y + sp_h / 2.0
    esc_x0, esc_x1 = COL_X[1], COL_X[3] + GW
    body.extend(h_arrow(esc_x0, esc_x1, esc_y, stroke=GRAY_LIGHT, sw=0.95, head_len=5.2, head_hw=2.6))
    body.extend(
        halo_label(
            (esc_x0 + esc_x1 - 5.2) / 2.0,
            esc_y,
            "Reversal cost and upkeep rise left to right",
            halo_w=138.0,
            halo_h=10.4,
            size=8.0,
            weight="normal",
            style="italic",
            fill=GRAY_DARK,
        )
    )

    # Four chamfered decision gates arranged strictly left to right.
    gates = [
        (COL_X[0], "G1", "Context", 29.0, ["Missing repo", "fact or rule?"]),
        (COL_X[1], "G2", "Harness", 29.2, ["Tool contract,", "check, or stop", "rule flawed?"]),
        (COL_X[2], "G3", "Data", 17.2, ["Enough rights-", "cleared traces", "and eval split?"]),
        (COL_X[3], "G4", "Payoff", 23.6, ["High volume,", "stable canon,", "or privacy need?"]),
    ]
    for gx, code, domain, dw, q_lines in gates:
        body.extend(draw_gate(gx, code, domain, dw, q_lines))

    # Horizontal advancing arrows between gates (unbroken bare shafts with PAPER-haloed tags above).
    h_specs = [
        (0, "No", 14.8, GRAY_DARK, 0.95, 5.4, 2.75, "3.6,2.2"),
        (1, "No", 14.8, GRAY_DARK, 0.95, 5.4, 2.75, "3.6,2.2"),
        (2, "Yes", 17.0, ACCENT, 1.50, 5.6, 2.95, ""),
    ]
    tag_above_y = GY_MID - 7.1
    for i, lbl, hw, col, sw, hlen, hhw, dash in h_specs:
        xs = COL_X[i] + GW + G_SW / 2.0
        xt = COL_X[i + 1] - G_SW / 2.0 - TIP_CLEAR
        body.extend(h_arrow(xs, xt, GY_MID, stroke=col, sw=sw, head_len=hlen, head_hw=hhw, dash=dash))
        gap_cx = (COL_X[i] + GW + COL_X[i + 1]) / 2.0
        body.extend(halo_label(gap_cx, tag_above_y, lbl, halo_w=hw, halo_h=9.8, size=8.0, weight="bold", fill=col))

    # Straight vertical exit drops from G1-G4 to [1], [2], [H], [3] (centered PAPER halos on shafts).
    v_specs = [
        (0, "Yes", 18.4, INK, 1.15, L_SW, ""),
        (1, "Yes", 18.4, INK, 1.15, L_SW, ""),
        (2, "No", 16.4, GRAY_DARK, 0.95, H_SW, "3.6,2.2"),
        (3, "No", 16.4, GRAY_DARK, 0.95, L_SW, "3.6,2.2"),
    ]
    for i, lbl, hw, col, sw, dest_sw, dash in v_specs:
        ys = GY_BOT + G_SW / 2.0
        yt = LY - dest_sw / 2.0 - TIP_CLEAR
        body.extend(v_arrow_with_halo_tag(COL_CX[i], ys, yt, lbl, halo_w=hw, stroke=col, sw=sw, dash=dash))

    # Early-exit leaf row: [1], [2], [H], [3].
    body.extend(draw_exit_leaf(COL_X[0], "[1]", "Low cost", ["Fix context"], ["docs, examples,", "retrieval"]))
    body.extend(draw_exit_leaf(COL_X[1], "[2]", "Shared", ["Fix harness"], ["tools, lint,", "routing"]))
    body.extend(draw_hold_leaf(COL_X[2]))
    body.extend(draw_exit_leaf(COL_X[3], "[3]", "No tune", ["Stay on", "hosted tier"], ["skip upkeep"]))

    # Final orthogonal Yes branch routing from G4 right edge down X_RAIL into terminal box [4].
    t_x = COL_X[2]
    t_w = (COL_X[3] + GW) - COL_X[2]  # 155.8 pt, aligned flush with G3/[H] and G4/[3]
    rail_start_x = COL_X[3] + GW + G_SW / 2.0
    rail_tip_x = t_x + t_w + T_SW / 2.0 + TIP_CLEAR
    rail_head_len = 5.6
    rail_base_x = rail_tip_x + rail_head_len
    return_bare = (X_RAIL - 1.50 / 2.0) - rail_base_x
    assert return_bare >= 12.0, f"terminal return leg bare shaft too short: {return_bare:.2f} pt"
    rail_d = (
        f"M{rail_start_x:.2f},{GY_MID:.2f} "
        f"L{X_RAIL:.2f},{GY_MID:.2f} "
        f"L{X_RAIL:.2f},{TY_MID:.2f} "
        f"L{rail_base_x - 0.35:.2f},{TY_MID:.2f}"
    )
    body.append(
        f'<path d="{rail_d}" fill="none" stroke="{ACCENT}" stroke-width="1.50" '
        f'stroke-linejoin="miter" stroke-linecap="butt"/>'
    )
    # Inline downward direction arrowhead midway beside the leaf row to reinforce vertical flow.
    body.append(arrowhead(X_RAIL, LY + LH / 2.0 + 2.8, "down", 5.6, 2.95, ACCENT))
    body.append(arrowhead(rail_tip_x, TY_MID, "left", rail_head_len, 2.95, ACCENT))
    stub_cx = (COL_X[3] + GW + X_RAIL) / 2.0
    body.extend(halo_label(stub_cx, tag_above_y, "Yes", halo_w=17.0, halo_h=9.8, size=8.0, weight="bold", fill=ACCENT))

    # Bottom row: restrained policy reminder on the left, inverted double-framed trial card [4] on right.
    body.extend(draw_policy_callout(COL_X[0], (COL_X[1] + GW) - COL_X[0]))
    body.extend(draw_terminal_card(t_x, t_w))

    # Monochrome-safe two-row legend and single-line footer.
    body.extend(draw_legend_and_footer())

    out = svg(W, H, body, TITLE, ALT)
    assert FONT in out, "expected Linux Biolinum O typeface"
    return out


def main() -> int:
    """Write .src.svg, compiled .svg and .pdf via theme.finish, and .spec.md."""
    dest = FIGURES / "ch14" / "fig-14-2-context-harness-weights"
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    content = draw()
    assert "\u2014" not in content, "SVG source must not contain Unicode em dashes"
    assert not any(ch in ALT for ch in ('"', "\u201c", "\u201d", "{", "}", "[", "]")), (
        "Alt text must not contain double quotes, curly quotes, braces, or brackets"
    )
    src.write_text(content, encoding="utf-8")
    finish(src)
    spec_text = SPEC.format(title=TITLE, caption=CAPTION, alt=ALT)
    assert "\u2014" not in spec_text, "Spec markdown must not contain Unicode em dashes"
    dest.with_name(dest.name + ".spec.md").write_text(spec_text, encoding="utf-8")
    print(f"ch14_decision_tree: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
