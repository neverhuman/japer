#!/usr/bin/env python3
"""Draw Figure 13-2: Turning finished work into visible and hidden eval splits.

Chapter 13 architecture flow diagram (Section 13.3, placed after 13.3.3,
s03-building-an-eval-suite-from-your-own-work.md) for *The Last Commit*,
built using tools/figures/theme.py.

Two-tier vector pipeline:
  - Stage 1 (Intake and packaging, left to right): stacked Completed work orders
    and Escaped defects merge into a fail-closed Rights and schema screen (with
    a downward hollow-circle drop / hold refuse stop) and into a structured
    Frozen eval case packet (Input snapshot, Isolated environment, pinned Grader).
  - Inter-stage routing channel: curator pipeline routes frozen cases left to an
    external intake spine with family-disjoint split assignment (zero crossings).
  - Stage 2 (Access-controlled splits and rotation):
      * Worker-visible zone (upper): shaded Visible dev split ([V] badge) with a
        dashed retirement path (saturated or obsolete) to a dotted, hatched-rail
        Retired archive.
      * Access boundary wall (center): diagonally hatched strip framed by heavy
        dashed ink rails and solid end-caps, carrying a double-bordered padlock
        pill ("Access boundary: worker cannot read or edit") and a downward
        worker read-or-edit attempt stopped by a flat rail bar and prohibited
        symbol ("blocked by barrier").
      * Sealed custody zone (lower left): dashed perimeter isolating the hero
        Hidden sealed split ([H] inverted accent badge, white interior, heavy
        double border combining outer accent and inset ink keyline).
      * Verdict digest (lower right, outside sealed custody): receives only a
        verdict summary ("verdict only / never fixtures").
      * One-way leak rotation: vertical dashed upward arrow crossing the wall
        from Hidden sealed split to Visible dev split ("on suspected leak:
        demote (one way)"), paired with a bottom dashed replenishment inflow
        from the screened curator spine ("fresh work orders replenish split").

Illustrative generic architecture (zero empirical counts, zero Lab numbers,
zero named products, zero ledger IDs inside the SVG).

Amazon KDP paperback compliance:
  - Width 367.2 pt exact (5.10 in printed text block); height 480.0 pt (<= 545.0 pt).
  - Opaque white PAPER backdrop rect (stroke="none", stroke-width="0").
  - Pure vector paths (explicit filled arrowheads, analytically clipped 45-degree
    diagonal hatching with step >= 5.0 pt); zero raster <image> tags.
  - Linux Biolinum O typeface only; every <text> >= 8.0 pt; horizontal labels only.
  - Zero em dashes anywhere in visible figure text, SVG source, or alt text.
  - Every non-zero stroke-width >= 0.85 pt (clearing >= 0.80 pt and KDP's 0.75 pt).
  - B&W-safe redundant encodings (fill tone, polarity, double borders, dash and
    dot styles, square corner badges, diagonal vector hatching, and symbols).
  - Every arrow bare shaft >= 12.0 pt, stopping 0.7 pt clear of box borders.
"""

from __future__ import annotations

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

FIG_ID = "fig-13-2"
TITLE = "Turning finished work into visible and hidden eval splits"
SUBTITLE = "Separate custody blocks worker read access; leaked hidden cases demote one way"

CAPTION = (
    "Figure 13-2. Flow from completed work orders to visible development splits "
    "and access-controlled hidden splits."
)

# NOTE: Zero double quotes, curly braces, or em dashes in ALT (also used as SVG <desc>).
ALT = (
    "A two-tier architecture flow diagram converting finished work into visible "
    "development and hidden sealed evaluation splits. "
    "Stage 1 across the top shows intake and packaging left to right, pinned at "
    "the parent commit before splitting. On the left, two stacked boxes labeled "
    "Completed work orders, noting contract, inputs, traces, and pinned parent "
    "commit, and Escaped defects, noting production incident and minimal verified "
    "fix, merge via a bracketed solid arrow into a fail-closed gate box labeled "
    "Rights and schema screen, which checks rights, redacts private fields, and "
    "strips post-start git history, with a downward stub ending in a hollow circle "
    "stop labeled drop or hold. A solid arrow leads right into a packet box with "
    "an inverted black header labeled Frozen eval case containing three rows: "
    "Input snapshot, Isolated environment, and Grader, pinned. "
    "A solid routing line exits the bottom of Frozen eval case, runs left across "
    "a middle channel labeled assign frozen cases by disjoint task family with a "
    "leftward directional chevron, and descends down a curator intake spine along "
    "the left margin. "
    "Stage 2 fills the lower region with access-controlled splits and rotation. "
    "An upper perimeter labeled Worker-visible zone contains a shaded box with a "
    "gray top band and a square V corner badge labeled Visible dev split, noting "
    "debugging and iteration in development and that the worker can read cases so "
    "the split is selection-exposed. A dashed arrow labeled saturated or obsolete "
    "runs right to a dotted-border box with a diagonally hatched left rail labeled "
    "Retired archive, kept for audit and no longer scored. "
    "Beneath the worker-visible zone spans a thick diagonally hatched horizontal "
    "wall bordered by heavy dashed black rails and solid end-caps. On the left of "
    "the wall sits a double-bordered white pill with an inverted black padlock "
    "icon labeled Access boundary: worker cannot read or edit. On the right, a "
    "solid probe descends from the worker-visible zone onto a flat stop bar behind "
    "a prohibited circle-slash symbol labeled worker read or edit blocked by "
    "barrier. "
    "Below the barrier on the left, a dashed perimeter labeled Sealed custody "
    "encloses a white box outlined by a heavy double solid border in accent teal "
    "and inner black keyline with an inverted square H corner badge, labeled "
    "Hidden sealed split. It notes separate repo and credential custody, promotion "
    "checks only on disjoint families, and outputs verdict digest, never fixtures. "
    "A dashed arrow runs straight upward from Hidden sealed split across the "
    "barrier to Visible dev split through a dashed white pill labeled on suspected "
    "leak: demote, one way. "
    "To the right of the sealed custody perimeter and labeled outside sealed "
    "custody sits a box labeled Verdict digest with a solid accent left stripe, "
    "receiving an arrow labeled verdict only and never fixtures and noting pass or "
    "fail summary, never raw fixtures. "
    "Below the sealed custody box, a dashed replenishment inflow branches from the "
    "screened curator intake spine, runs right beneath a label reading fresh work "
    "orders replenish split, and turns upward into the bottom of Hidden sealed "
    "split. "
    "A single-row legend at the bottom defines solid case flow, dashed lifecycle "
    "move, double-bordered hidden sealed split, hatched barrier or archive, and "
    "hollow-circle refuse stop, followed by a two-line note stating that the "
    "diagram is an illustrative generic architecture with zero counts in which "
    "demoted cases move one way to the visible split and never return to the "
    "hidden promotion gate, while fresh screened work orders replace them."
)

SPEC = """# Figure 13-2: {title}

- **Figure ID:** {fig_id} (Figure 13-2; `figures/ch13/fig-13-2-eval-from-work.svg`)
- **Title:** {title}
- **Kind:** Two-tier architecture flow diagram (exhibit: an eval suite built from finished work)
- **Section:** 13.3 (`s03-building-an-eval-suite-from-your-own-work.md`, placed after 13.3.3)
- **Purpose:** Show the intake, rights-and-schema screening, frozen packaging, curator-controlled access-boundary split, verdict-only export, and one-way leak-rotation loop that convert completed work orders, traces, and escaped defects into a dual-split evaluation suite separating worker-visible development fixtures from a hidden sealed promotion split behind a barrier blocking worker read or edit access.
- **Data:** illustrative (generic architecture; zero counts, zero Lab numbers, zero named products, and zero ledger IDs)
- **Elements:** Pure-vector diagram on an opaque white backdrop sized at {width:.1f} pt wide by {height:.1f} pt tall ({width_in:.2f} in by {height_in:.2f} in, leaving ample vertical margin below the 545.0 pt ceiling so figure and caption fit together on one 7.00 x 10.00 in Amazon KDP paperback page). Header band displaying bold title, right-aligned tinted `Illustrative` tag pill, concise subtitle (`Separate custody blocks worker read access; leaked hidden cases demote one way`), and full-width `0.95 pt` black rule. Stage 1 (`Intake and packaging`, right italic note `pinned at parent commit before splitting`): left column stacking two left-railed solid-bordered source boxes, `Completed work orders` (`contract, inputs, traces, pinned parent commit`) and `Escaped defects` (`production incident, minimal verified fix`), merged via an orthogonal bracket and solid arrow (`13.5 pt` bare shaft stopping `0.7 pt` clear) into `Rights and schema screen` (topped by a `GRAY_LIGHT` `Fail-closed gate` band; sublabels `check rights, redact, strip post-start git`; downward `12.6 pt` refuse stub terminating in a hollow white circle stop labeled `drop / hold`), which feeds a solid arrow (`13.3 pt` bare shaft) into `Frozen eval case` (inverted solid black top header with white bold text and three separated rows: `Input snapshot`, `Isolated environment`, and `Grader (pinned)`). Routing channel: unbroken solid black path leaving the bottom center of `Frozen eval case`, running left across an unobstructed lane bearing a leftward chevron and opaque white knockout label `assign frozen cases by disjoint task family`, and dropping down an external curator intake spine (`x = 16.0 pt`) to feed `Visible dev split` (solid black branch, `17.8 pt` bare shaft) and `Hidden sealed split` (solid accent branch from the junction dot, `17.8 pt` bare shaft). Stage 2 (`Access-controlled splits and rotation`): upper frame labeled `Worker-visible zone` holding `Visible dev split` (tinted `#F1F1EE` interior, `1.05 pt` solid dark-gray outline, `GRAY_LIGHT` header stripe, crisp white square corner badge `V`, sublabels `Debugging and iteration in development` and `Worker can read; selection-exposed`) connected by a dashed dark-gray arrow (`45.7 pt` bare shaft, `saturated` above / `or obsolete` below) to `Retired archive` (`1.15 pt` dotted dark-gray outline, `7.0 pt` analytically clipped 45-degree diagonal vector-hatched left rail at `5.0 pt` step and `0.85 pt` stroke, sublabels `kept for audit, no longer scored`). Central horizontal `Access boundary` wall (`12.0 pt` tall strip with pure-vector 45-degree diagonal hatching at `5.0 pt` step and `0.85 pt` stroke, top and bottom heavy `1.65 pt` dashed black rails, solid `1.65 pt` vertical end-caps) displaying a left double-bordered opaque white pill with an inverted black padlock vector badge reading `Access boundary: worker cannot read or edit`, and on the right a downward solid probe dropping from `Worker-visible zone` (`17.2 pt` bare shaft above badge) onto a `1.70 pt` flat horizontal stop bar behind a circle-slash prohibited glyph labeled `worker read or edit blocked by barrier`. Lower-left dashed perimeter (`0.95 pt` dashed dark-gray) labeled `Sealed custody` enclosing `Hidden sealed split` (opaque white fill, heavy double solid border pairing `1.90 pt` accent outer frame with `0.90 pt` black inner keyline inset `2.7 pt`, inverted white-on-accent square corner badge `H` bordered in black, horizontal divider, and three sublabels: `Separate repo and credential custody`, `Promotion checks only (disjoint families)`, and `Outputs verdict digest, never fixtures`). Straight vertical dashed black one-way demotion arrow rising from `Hidden sealed split` across the barrier into `Visible dev split` (`20.2 pt` bare upper shaft, `25.8 pt` bare lower shaft), carrying a dashed-border opaque white knockout pill reading `on suspected leak: demote (one way)`. Lower-right box positioned strictly outside the `Sealed custody` perimeter (captioned `outside sealed custody` above), `Verdict digest` (`4.4 pt` solid accent left stripe, `1.10 pt` solid black border, sublabels `pass/fail summary, never raw fixtures`), receiving a solid accent output arrow (`47.7 pt` bare shaft, `verdict only` / `never fixtures`). Bottom dashed accent replenishment arrow branching from the screened curator intake spine, running right across an opaque white knockout halo reading `fresh work orders replenish split`, and turning upward into the bottom of `Hidden sealed split` (`17.8 pt` bare vertical shaft). Single-row bottom legend above a `0.85 pt` light-gray divider decoding `Case flow`, `Lifecycle move`, `Hidden sealed`, `Barrier / archive`, and `Refuse`, followed by a two-line illustrative footer note confirming generic zero-count architecture and permanent one-way demotion.
- **The one thing to see:** A leaked hidden case moves one way into the visible split and is replaced by fresh screened work orders rather than remaining in the promotion gate, while the access boundary blocks worker read or edit access to sealed fixtures.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch13_eval_splits.py`. Do not redraw or relabel; change the generator.
"""

assert '"' not in ALT and "{" not in ALT and "}" not in ALT, (
    "Alt text must not contain double quotes or braces"
)
assert "\u2014" not in ALT and "\u2014" not in TITLE and "\u2014" not in CAPTION, (
    "Metadata must not contain em dashes"
)

W = TEXT_WIDTH_IN * PT_PER_IN  # 367.2 pt exact (5.10 in)
H = 480.0  # <= 545.0 pt KDP single-page ceiling (with caption room)
ML = 8.0
MR = 8.0
RX_EDGE = W - MR  # 359.2 pt
GAP = 0.7  # exact standoff from box borders
MIN_SW = 0.85  # clears >= 0.80 pt (and KDP 0.75 pt floor) with rounding margin


def filled_poly(pts: list[tuple[float, float]], fill: str) -> str:
    """Emit an unstroked closed filled vector polygon."""
    head = f"M{pts[0][0]:.2f},{pts[0][1]:.2f}"
    rest = " ".join(f"L{x:.2f},{y:.2f}" for x, y in pts[1:])
    return f'<path d="{head} {rest} Z" fill="{fill}" stroke="none"/>'


def arrow_h(
    x1: float,
    x2: float,
    y: float,
    stroke: str = INK,
    sw: float = 1.15,
    dash: str = "",
    head_len: float = 5.5,
    head_w: float = 4.6,
) -> list[str]:
    """Horizontal arrow from x1 to exact tip x2 using a filled triangular head."""
    assert sw >= MIN_SW, f"stroke below {MIN_SW}: {sw}"
    bare = abs(x2 - x1) - head_len
    assert bare >= 12.0, f"horizontal arrow bare shaft too short: {bare:.2f} pt"
    hw = head_w / 2.0
    if x2 > x1:
        bx = x2 - head_len
        sx = bx + (0.8 if not dash else 0.3)
        tri = [(bx, y - hw), (bx, y + hw), (x2, y)]
    else:
        bx = x2 + head_len
        sx = bx - (0.8 if not dash else 0.3)
        tri = [(bx, y - hw), (bx, y + hw), (x2, y)]
    return [line(x1, y, sx, y, stroke=stroke, sw=sw, dash=dash), filled_poly(tri, stroke)]


def arrow_v(
    x: float,
    y1: float,
    y2: float,
    stroke: str = INK,
    sw: float = 1.15,
    dash: str = "",
    head_len: float = 5.5,
    head_w: float = 4.6,
) -> list[str]:
    """Vertical arrow from y1 to exact tip y2 using a filled triangular head."""
    assert sw >= MIN_SW, f"stroke below {MIN_SW}: {sw}"
    bare = abs(y2 - y1) - head_len
    assert bare >= 12.0, f"vertical arrow bare shaft too short: {bare:.2f} pt"
    hw = head_w / 2.0
    if y2 > y1:
        by = y2 - head_len
        sy = by + (0.8 if not dash else 0.3)
        tri = [(x - hw, by), (x + hw, by), (x, y2)]
    else:
        by = y2 + head_len
        sy = by - (0.8 if not dash else 0.3)
        tri = [(x - hw, by), (x + hw, by), (x, y2)]
    return [line(x, y1, x, sy, stroke=stroke, sw=sw, dash=dash), filled_poly(tri, stroke)]


def diag_hatch_rect(
    x: float,
    y: float,
    w: float,
    h: float,
    step: float = 5.0,
    stroke: str = GRAY_DARK,
    sw: float = 0.85,
    inset: float = 0.35,
) -> list[str]:
    """Pure-vector 45-degree up-right diagonal hatch clipped analytically to a rectangle."""
    assert step >= 5.0, f"hatch step below 5.0 pt: {step}"
    assert sw >= MIN_SW, f"hatch stroke below {MIN_SW} pt: {sw}"
    ix, iy = x + inset, y + inset
    iw, ih = w - 2.0 * inset, h - 2.0 * inset
    if iw <= 0 or ih <= 0:
        return []
    out: list[str] = []
    # Lines u + v = c for u in [0, iw], v in [0, ih] (positive slope on screen y-down).
    c = step * 0.5
    limit = iw + ih
    while c < limit:
        u1 = max(0.0, c - ih)
        u2 = min(iw, c)
        if u2 - u1 > 0.4:
            v1 = c - u1
            v2 = c - u2
            out.append(line(ix + u1, iy + v1, ix + u2, iy + v2, stroke=stroke, sw=sw))
        c += step
    return out


def padlock_badge(x: float, y: float, w: float, h: float) -> list[str]:
    """Inverted solid-INK rounded square containing a crisp pure-vector white padlock."""
    cx = x + w / 2.0
    cy = y + h / 2.0
    body_w = 9.0
    body_h = 6.6
    bx = cx - body_w / 2.0
    by = cy - 0.6
    sh_r = 2.7
    sh_top = by - 3.6
    shackle = (
        f"M{cx - sh_r:.2f},{by + 0.4:.2f} "
        f"L{cx - sh_r:.2f},{sh_top + sh_r:.2f} "
        f"A{sh_r:.2f},{sh_r:.2f} 0 0 1 {cx + sh_r:.2f},{sh_top + sh_r:.2f} "
        f"L{cx + sh_r:.2f},{by + 0.4:.2f}"
    )
    return [
        rect(x, y, w, h, fill=INK, stroke="none", sw=0, rx=1.6),
        path(shackle, stroke=PAPER, sw=1.35, fill="none"),
        rect(bx, by, body_w, body_h, fill=PAPER, stroke="none", sw=0, rx=1.0),
        f'<circle cx="{cx:.2f}" cy="{by + 2.5:.2f}" r="1.15" fill="{INK}"/>',
        line(cx, by + 3.1, cx, by + 5.1, stroke=INK, sw=0.95),
    ]


def prohibited_glyph(cx: float, cy: float, r: float = 4.6) -> list[str]:
    """Monochrome-safe ISO circle-slash blocked marker."""
    d = r * 0.70
    return [
        f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{PAPER}" stroke="{INK}" stroke-width="1.30"/>',
        line(cx - d, cy - d, cx + d, cy + d, stroke=INK, sw=1.25),
    ]


def knockout_rect(x: float, y: float, w: float, h: float, rx: float = 1.5) -> str:
    """Opaque PAPER knockout halo behind text or line crossings."""
    return rect(x, y, w, h, fill=PAPER, stroke="none", sw=0, rx=rx)


def top_band_fill(x: float, y: float, w: float, h: float, r: float, fill: str) -> str:
    """Unstroked rectangle rounded only on its top two corners (flush inside bordered card)."""
    d = (
        f"M{x:.2f},{y + r:.2f} A{r:.2f},{r:.2f} 0 0 1 {x + r:.2f},{y:.2f} "
        f"L{x + w - r:.2f},{y:.2f} A{r:.2f},{r:.2f} 0 0 1 {x + w:.2f},{y + r:.2f} "
        f"L{x + w:.2f},{y + h:.2f} L{x:.2f},{y + h:.2f} Z"
    )
    return f'<path d="{d}" fill="{fill}" stroke="none"/>'


def left_rail_fill(x: float, y: float, w: float, h: float, r: float, fill: str) -> str:
    """Unstroked rectangle rounded only on its left two corners (flush inside bordered card)."""
    d = (
        f"M{x + w:.2f},{y:.2f} L{x + r:.2f},{y:.2f} "
        f"A{r:.2f},{r:.2f} 0 0 0 {x:.2f},{y + r:.2f} "
        f"L{x:.2f},{y + h - r:.2f} A{r:.2f},{r:.2f} 0 0 0 {x + r:.2f},{y + h:.2f} "
        f"L{x + w:.2f},{y + h:.2f} Z"
    )
    return f'<path d="{d}" fill="{fill}" stroke="none"/>'


def draw() -> str:
    body: list[str] = []

    # ── 0. Opaque white paper backdrop ─────────────────────────────────────────
    body.append(rect(0.0, 0.0, W, H, fill=PAPER, stroke="none", sw=0))

    # ── 1. Header band ─────────────────────────────────────────────────────────
    body.append(text(ML, 18.0, TITLE, size=10.2, weight="bold", fill=INK, anchor="start"))

    tag_w, tag_h = 49.0, 14.4
    tag_x, tag_y = RX_EDGE - tag_w, 7.2
    body.append(rect(tag_x, tag_y, tag_w, tag_h, fill=TINT, stroke=GRAY_DARK, sw=0.85, rx=2.0))
    body.append(text(tag_x + tag_w / 2.0, tag_y + 9.9, "Illustrative", size=8.0, fill=GRAY_DARK, anchor="middle"))

    body.append(text(ML, 31.0, SUBTITLE, size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(line(ML, 38.8, RX_EDGE, 38.8, stroke=INK, sw=0.95))

    # ── 2. Stage 1: Intake and packaging (left to right) ───────────────────────
    body.append(text(ML, 52.0, "Stage 1: Intake and packaging", size=8.2, weight="bold", fill=INK, anchor="start"))
    body.append(
        text(
            RX_EDGE,
            52.0,
            "pinned at parent commit before splitting",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="end",
        )
    )

    # Column 1: Two stacked source boxes
    s_x, s_w = ML, 112.0  # 8.0 .. 120.0
    rail_w = 4.6
    s_tx = s_x + rail_w + 5.6

    # Top source: Completed work orders
    s1_y, s1_h = 60.5, 39.0  # 60.5 .. 99.5 (mid 80.0)
    s1_mid = s1_y + s1_h / 2.0
    body.append(rect(s_x, s1_y, s_w, s1_h, fill=PAPER, stroke="none", sw=0, rx=1.6))
    body.append(left_rail_fill(s_x, s1_y, rail_w, s1_h, 1.6, GRAY_LIGHT))
    body.append(line(s_x + rail_w, s1_y, s_x + rail_w, s1_y + s1_h, stroke=INK, sw=0.85))
    body.append(rect(s_x, s1_y, s_w, s1_h, fill="none", stroke=INK, sw=1.05, rx=1.6))
    body.append(text(s_tx, s1_y + 13.0, "Completed work orders", size=8.3, weight="bold", fill=INK, anchor="start"))
    body.append(text(s_tx, s1_y + 23.4, "contract, inputs, traces,", size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(text(s_tx, s1_y + 32.8, "pinned parent commit", size=8.0, fill=GRAY_DARK, anchor="start"))

    # Bottom source: Escaped defects
    s2_y, s2_h = 106.5, 38.0  # 106.5 .. 144.5 (mid 125.5)
    s2_mid = s2_y + s2_h / 2.0
    body.append(rect(s_x, s2_y, s_w, s2_h, fill=PAPER, stroke="none", sw=0, rx=1.6))
    body.append(left_rail_fill(s_x, s2_y, rail_w, s2_h, 1.6, GRAY_LIGHT))
    body.append(line(s_x + rail_w, s2_y, s_x + rail_w, s2_y + s2_h, stroke=INK, sw=0.85))
    body.append(rect(s_x, s2_y, s_w, s2_h, fill="none", stroke=INK, sw=1.05, rx=1.6))
    body.append(text(s_tx, s2_y + 12.8, "Escaped defects", size=8.3, weight="bold", fill=INK, anchor="start"))
    body.append(text(s_tx, s2_y + 23.2, "production incident,", size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(text(s_tx, s2_y + 32.6, "minimal verified fix", size=8.0, fill=GRAY_DARK, anchor="start"))

    # Merge bracket + solid horizontal arrow into screening gate
    stage1_mid = 102.5
    bus_x = 127.0
    g_x, g_w = 146.5, 89.0  # 146.5 .. 235.5
    g_cx = g_x + g_w / 2.0
    body.append(
        path(
            f"M{s_x + s_w + GAP:.2f},{s1_mid:.2f} L{bus_x:.2f},{s1_mid:.2f} "
            f"L{bus_x:.2f},{s2_mid:.2f} L{s_x + s_w + GAP:.2f},{s2_mid:.2f}",
            stroke=INK,
            sw=1.15,
            fill="none",
        )
    )
    body.extend(arrow_h(bus_x, g_x - GAP, stage1_mid, stroke=INK, sw=1.15, head_len=5.3, head_w=4.4))

    # Column 2: Rights and schema screen (fail-closed gate)
    g_y, g_h = 69.5, 66.0  # 69.5 .. 135.5 (mid 102.5)
    g_hdr_h = 13.8
    body.append(rect(g_x, g_y, g_w, g_h, fill=PAPER, stroke="none", sw=0, rx=1.8))
    body.append(top_band_fill(g_x, g_y, g_w, g_hdr_h, 1.8, GRAY_LIGHT))
    body.append(line(g_x, g_y + g_hdr_h, g_x + g_w, g_y + g_hdr_h, stroke=INK, sw=0.85))
    body.append(rect(g_x, g_y, g_w, g_h, fill="none", stroke=INK, sw=1.15, rx=1.8))
    body.append(text(g_cx, g_y + 9.7, "Fail-closed gate", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text(g_cx, g_y + 26.2, "Rights and schema", size=8.2, weight="bold", fill=INK, anchor="middle"))
    body.append(text(g_cx, g_y + 35.8, "screen", size=8.2, weight="bold", fill=INK, anchor="middle"))
    body.append(text(g_cx, g_y + 48.0, "check rights, redact,", size=8.0, fill=GRAY_DARK, anchor="middle"))
    body.append(text(g_cx, g_y + 57.6, "strip post-start git", size=8.0, fill=GRAY_DARK, anchor="middle"))

    # Refuse exit stub (drop / hold)
    ref_y1 = g_y + g_h + GAP  # 136.2
    ref_shaft = 12.6
    ref_y2 = ref_y1 + ref_shaft  # 148.8
    ref_r = 2.9
    ref_cy = ref_y2 + ref_r  # 151.7 (bottom 154.6)
    body.append(line(g_cx, ref_y1, g_cx, ref_y2, stroke=GRAY_DARK, sw=0.95))
    body.append(
        f'<circle cx="{g_cx:.2f}" cy="{ref_cy:.2f}" r="{ref_r:.2f}" '
        f'fill="{PAPER}" stroke="{INK}" stroke-width="1.20"/>'
    )
    body.append(text(g_cx + ref_r + 3.8, ref_cy + 2.6, "drop / hold", size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))

    # Arrow from gate to Frozen eval case
    f_x = 255.5
    f_w = RX_EDGE - f_x  # 103.7 pt (255.5 .. 359.2)
    f_cx = f_x + f_w / 2.0
    body.extend(arrow_h(g_x + g_w + GAP, f_x - GAP, stage1_mid, stroke=INK, sw=1.15, head_len=5.3, head_w=4.4))

    # Column 3: Frozen eval case (inverted-header structured packet)
    f_y, f_h = 66.5, 72.0  # 66.5 .. 138.5 (mid 102.5)
    f_hdr_h = 17.0
    body.append(rect(f_x, f_y, f_w, f_h, fill=PAPER, stroke="none", sw=0, rx=1.8))
    body.append(top_band_fill(f_x, f_y, f_w, f_hdr_h, 1.8, INK))
    body.append(rect(f_x, f_y, f_w, f_h, fill="none", stroke=INK, sw=1.20, rx=1.8))
    body.append(text(f_cx, f_y + 11.4, "Frozen eval case", size=8.4, weight="bold", fill=PAPER, anchor="middle"))

    row_h = (f_h - f_hdr_h) / 3.0  # 18.33 pt
    fields = ["Input snapshot", "Isolated environment", "Grader (pinned)"]
    for idx, label in enumerate(fields):
        ry = f_y + f_hdr_h + idx * row_h
        if idx > 0:
            body.append(line(f_x + 5.5, ry, f_x + f_w - 5.5, ry, stroke=GRAY_LIGHT, sw=0.85))
        body.append(rect(f_x + 8.0, ry + row_h / 2.0 - 1.5, 3.0, 3.0, fill=INK, stroke="none", sw=0))
        body.append(text(f_x + 15.2, ry + row_h / 2.0 + 2.7, label, size=8.0, fill=INK, anchor="start"))

    # ── 3. Inter-stage routing lane and external curator spine ─────────────────
    spine_x = 16.0
    route_y = 169.5  # clears drop/hold circle bottom (154.6) by 14.9 pt (halo by 8.7 pt)
    vis_x, vis_w = 40.0, 180.0  # 40.0 .. 220.0
    vis_y, vis_h = 207.5, 46.5  # 207.5 .. 254.0 (mid 230.75)
    vis_mid = vis_y + vis_h / 2.0

    hid_x, hid_w = 40.0, 180.0  # 40.0 .. 220.0
    hid_y, hid_h = 334.0, 61.5  # 334.0 .. 395.5 (mid 364.75)
    hid_mid = hid_y + hid_h / 2.0

    # Upper zone frame (Worker-visible zone)
    wz_x, wz_y = 34.0, 198.5
    wz_w, wz_h = RX_EDGE - wz_x, 61.5  # 198.5 .. 260.0
    body.append(rect(wz_x, wz_y, wz_w, wz_h, fill="none", stroke=GRAY_LIGHT, sw=0.95, rx=2.4))
    body.append(knockout_rect(wz_x + 6.5, wz_y - 5.2, 81.5, 10.4, rx=1.0))
    body.append(text(wz_x + 10.0, wz_y + 2.6, "Worker-visible zone", size=8.0, weight="bold", fill=GRAY_DARK, anchor="start"))

    # Lower-left zone frame (Sealed custody; excludes Verdict digest on the right)
    sz_x, sz_y = 34.0, 325.0
    sz_w, sz_h = 192.0, 76.5  # 34.0 .. 226.0, 325.0 .. 401.5
    body.append(rect(sz_x, sz_y, sz_w, sz_h, fill="none", stroke=GRAY_DARK, sw=0.95, rx=2.4, dash="3.6,2.4"))
    body.append(knockout_rect(sz_x + 6.5, sz_y - 5.2, 61.5, 10.4, rx=1.0))
    body.append(text(sz_x + 10.0, sz_y + 2.6, "Sealed custody", size=8.0, weight="bold", fill=INK, anchor="start"))

    # Knockouts on zone borders where intake, leak, verdict, and refill arrows cross cleanly
    body.append(knockout_rect(wz_x - 2.0, vis_mid - 2.6, 4.0, 5.2, rx=0))
    body.append(knockout_rect(sz_x - 2.0, hid_mid - 2.6, 4.0, 5.2, rx=0))
    body.append(knockout_rect(sz_x + sz_w - 2.0, hid_mid - 2.6, 4.0, 5.2, rx=0))

    demote_x = 207.0
    body.append(knockout_rect(demote_x - 2.8, wz_y + wz_h - 2.0, 5.6, 4.0, rx=0))
    body.append(knockout_rect(demote_x - 2.8, sz_y - 2.0, 5.6, 4.0, rx=0))
    body.append(knockout_rect(demote_x - 2.8, sz_y + sz_h - 2.0, 5.6, 4.0, rx=0))

    # Solid INK routing path from Frozen eval case to spine and into Visible dev split
    body.append(
        path(
            f"M{f_cx:.2f},{f_y + f_h + GAP:.2f} L{f_cx:.2f},{route_y:.2f} "
            f"L{spine_x:.2f},{route_y:.2f} L{spine_x:.2f},{vis_mid:.2f}",
            stroke=INK,
            sw=1.20,
            fill="none",
        )
    )
    # Leftward directional chevron on the routing channel
    chev_x = 58.0
    body.append(filled_poly([(chev_x + 5.6, route_y - 2.4), (chev_x + 5.6, route_y + 2.4), (chev_x, route_y)], INK))

    # Routing channel knockout label
    rc_cx = 178.0
    rc_w, rc_h = 148.0, 12.4
    body.append(knockout_rect(rc_cx - rc_w / 2.0, route_y - rc_h / 2.0, rc_w, rc_h, rx=1.5))
    body.append(
        text(
            rc_cx,
            route_y + 2.6,
            "assign frozen cases by disjoint task family",
            size=8.0,
            style="italic",
            fill=INK,
            anchor="middle",
        )
    )

    # Branch right into Visible dev split (17.8 pt bare shaft)
    body.extend(arrow_h(spine_x, vis_x - GAP, vis_mid, stroke=INK, sw=1.20, head_len=5.5, head_w=4.6))

    # Solid ACCENT curator spine continuing down to Hidden sealed split (17.8 pt bare shaft)
    body.append(line(spine_x, vis_mid, spine_x, hid_mid, stroke=ACCENT, sw=1.35))
    body.extend(arrow_h(spine_x, hid_x - GAP, hid_mid, stroke=ACCENT, sw=1.35, head_len=5.5, head_w=4.6))
    # Junction dot at the split fork
    body.append(f'<circle cx="{spine_x:.2f}" cy="{vis_mid:.2f}" r="2.6" fill="{INK}"/>')

    # ── 4. Stage 2: Eyebrow and upper worker-visible boxes ─────────────────────
    body.append(
        text(
            wz_x,
            187.5,
            "Stage 2: Access-controlled splits and rotation",
            size=8.2,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        text(
            RX_EDGE,
            187.5,
            "curator assigns; worker reads top zone",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="end",
        )
    )

    # Visible dev split (shaded TINT + GRAY_LIGHT top stripe + square [V] badge)
    v_hdr_h = 16.2
    body.append(rect(vis_x, vis_y, vis_w, vis_h, fill=TINT, stroke="none", sw=0, rx=1.8))
    body.append(top_band_fill(vis_x, vis_y, vis_w, v_hdr_h, 1.8, GRAY_LIGHT))
    body.append(line(vis_x, vis_y + v_hdr_h, vis_x + vis_w, vis_y + v_hdr_h, stroke=GRAY_DARK, sw=0.85))
    body.append(rect(vis_x, vis_y, vis_w, vis_h, fill="none", stroke=GRAY_DARK, sw=1.10, rx=1.8))
    body.append(text(vis_x + 9.0, vis_y + 11.1, "Visible dev split", size=8.6, weight="bold", fill=INK, anchor="start"))

    vb_s = 11.8
    vb_x, vb_y = vis_x + vis_w - vb_s - 5.2, vis_y + (v_hdr_h - vb_s) / 2.0
    body.append(rect(vb_x, vb_y, vb_s, vb_s, fill=PAPER, stroke=INK, sw=0.95, rx=1.2))
    body.append(text(vb_x + vb_s / 2.0, vb_y + 8.7, "V", size=8.0, weight="bold", fill=INK, anchor="middle"))

    body.append(
        text(
            vis_x + 9.0,
            vis_y + 27.9,
            "Debugging and iteration in development",
            size=8.0,
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        text(
            vis_x + 9.0,
            vis_y + 38.4,
            "Worker can read; selection-exposed",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    # Dashed arrow: Visible dev split -> Retired archive
    ret_x = 272.5
    ret_w = RX_EDGE - 6.0 - ret_x  # 80.7 pt (272.5 .. 353.2)
    ret_h = 44.5
    ret_y = vis_mid - ret_h / 2.0  # 208.5 .. 253.0
    ret_arrow_cx = (vis_x + vis_w + ret_x) / 2.0  # 247.25
    body.extend(arrow_h(vis_x + vis_w + GAP, ret_x - GAP, vis_mid, stroke=GRAY_DARK, sw=1.10, dash="4.2,2.4", head_len=5.4, head_w=4.4))
    body.append(text(ret_arrow_cx, vis_mid - 5.0, "saturated", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"))
    body.append(text(ret_arrow_cx, vis_mid + 9.8, "or obsolete", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"))

    # Retired archive (dotted border + diagonally hatched pure-vector left rail)
    r_rail = 7.0
    r_tcx = ret_x + r_rail + (ret_w - r_rail) / 2.0
    body.append(rect(ret_x, ret_y, ret_w, ret_h, fill=PAPER, stroke="none", sw=0, rx=1.4))
    body.extend(diag_hatch_rect(ret_x, ret_y, r_rail, ret_h, step=5.0, stroke=GRAY_DARK, sw=0.85, inset=0.4))
    body.append(line(ret_x + r_rail, ret_y, ret_x + r_rail, ret_y + ret_h, stroke=GRAY_DARK, sw=0.85))
    body.append(rect(ret_x, ret_y, ret_w, ret_h, fill="none", stroke=GRAY_DARK, sw=1.15, rx=1.4, dash="1.6,2.2"))
    body.append(text(r_tcx, ret_y + 14.3, "Retired archive", size=8.1, weight="bold", fill=INK, anchor="middle"))
    body.append(text(r_tcx, ret_y + 25.4, "kept for audit,", size=8.0, fill=GRAY_DARK, anchor="middle"))
    body.append(text(r_tcx, ret_y + 35.4, "no longer scored", size=8.0, fill=GRAY_DARK, anchor="middle"))

    # ── 5. Central Access boundary wall, padlock pill, and blocked probe ───────
    wall_x1, wall_x2 = 23.0, RX_EDGE
    wall_y1, wall_y2 = 288.0, 300.0  # h = 12.0 pt, center 294.0
    wall_mid = (wall_y1 + wall_y2) / 2.0
    body.append(rect(wall_x1, wall_y1, wall_x2 - wall_x1, wall_y2 - wall_y1, fill=PAPER, stroke="none", sw=0))
    body.extend(
        diag_hatch_rect(
            wall_x1,
            wall_y1,
            wall_x2 - wall_x1,
            wall_y2 - wall_y1,
            step=5.0,
            stroke=GRAY_DARK,
            sw=0.85,
            inset=0.4,
        )
    )
    body.append(line(wall_x1, wall_y1, wall_x2, wall_y1, stroke=INK, sw=1.65, dash="6.0,2.9"))
    body.append(line(wall_x1, wall_y2, wall_x2, wall_y2, stroke=INK, sw=1.65, dash="6.0,2.9"))
    # Solid vertical anchor end-caps
    body.append(line(wall_x1, wall_y1 - 2.4, wall_x1, wall_y2 + 2.4, stroke=INK, sw=1.65))
    body.append(line(wall_x2, wall_y1 - 2.4, wall_x2, wall_y2 + 2.4, stroke=INK, sw=1.65))

    # Left pill: double-bordered Access boundary banner with inverted padlock icon
    ab_x, ab_w, ab_h = 35.0, 123.5, 28.0  # 35.0 .. 158.5 (leaves 9.8 pt hatched wing at left)
    ab_y = wall_mid - ab_h / 2.0  # 280.0 .. 308.0
    body.append(knockout_rect(ab_x - 2.0, ab_y - 2.0, ab_w + 4.0, ab_h + 4.0, rx=3.6))
    body.append(rect(ab_x, ab_y, ab_w, ab_h, fill=PAPER, stroke=INK, sw=1.45, rx=3.0))
    body.append(rect(ab_x + 2.2, ab_y + 2.2, ab_w - 4.4, ab_h - 4.4, fill="none", stroke=INK, sw=0.85, rx=1.6))
    body.extend(padlock_badge(ab_x + 5.0, ab_y + 5.2, 17.6, 17.6))
    body.append(text(ab_x + 26.8, ab_y + 11.7, "Access boundary:", size=8.2, weight="bold", fill=INK, anchor="start"))
    body.append(text(ab_x + 26.8, ab_y + 22.1, "worker cannot read or edit", size=8.0, fill=INK, anchor="start"))

    # Right probe: worker read or edit attempt blocked directly at the barrier rail
    blk_x = 274.0
    blk_y1 = wz_y + wz_h + GAP  # 260.7
    blk_r = 4.6
    blk_cy = wall_y1 - 5.5  # 282.5 (17.2 pt bare vertical shaft above circle)
    assert (blk_cy - blk_r) - blk_y1 >= 12.0, "blocked probe stub too short"
    body.append(line(blk_x, blk_y1, blk_x, wall_y1, stroke=INK, sw=1.15))
    body.append(line(blk_x - 8.0, wall_y1, blk_x + 8.0, wall_y1, stroke=INK, sw=1.70))
    body.extend(prohibited_glyph(blk_x, blk_cy, r=blk_r))
    body.append(text(blk_x + 9.2, 271.5, "worker read or edit", size=8.0, fill=INK, anchor="start"))
    body.append(text(blk_x + 9.2, 281.3, "blocked by barrier", size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))

    # ── 6. Lower Sealed custody split and outside Verdict digest ───────────────
    # Hero box: Hidden sealed split (heavy double border: outer ACCENT + inner INK + [H] badge)
    body.append(rect(hid_x, hid_y, hid_w, hid_h, fill=PAPER, stroke=ACCENT, sw=1.90, rx=2.0))
    body.append(rect(hid_x + 2.7, hid_y + 2.7, hid_w - 5.4, hid_h - 5.4, fill="none", stroke=INK, sw=0.90, rx=1.0))
    body.append(text(hid_x + 9.5, hid_y + 15.2, "Hidden sealed split", size=8.8, weight="bold", fill=INK, anchor="start"))

    hb_s = 12.8
    hb_x, hb_y = hid_x + hid_w - hb_s - 6.2, hid_y + 5.8
    body.append(rect(hb_x, hb_y, hb_s, hb_s, fill=ACCENT, stroke=INK, sw=0.90, rx=1.2))
    body.append(text(hb_x + hb_s / 2.0, hb_y + 9.3, "H", size=8.2, weight="bold", fill=PAPER, anchor="middle"))

    body.append(line(hid_x + 9.0, hid_y + 21.8, hid_x + hid_w - 6.2, hid_y + 21.8, stroke=GRAY_LIGHT, sw=0.85))
    body.append(
        text(
            hid_x + 9.5,
            hid_y + 32.3,
            "Separate repo and credential custody",
            size=8.0,
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        text(
            hid_x + 9.5,
            hid_y + 42.5,
            "Promotion checks only (disjoint families)",
            size=8.0,
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        text(
            hid_x + 9.5,
            hid_y + 52.6,
            "Outputs verdict digest, never fixtures",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    # Solid ACCENT arrow exiting Sealed custody to Verdict digest
    vd_x = 274.5
    vd_w = RX_EDGE - vd_x  # 84.7 pt (274.5 .. 359.2)
    vd_h = 44.5
    vd_y = hid_mid - vd_h / 2.0  # 342.5 .. 387.0
    vd_lbl_cx = (sz_x + sz_w + vd_x) / 2.0  # 251.25 (centered between dashed wall 228.0 and box 274.5)
    body.extend(arrow_h(hid_x + hid_w + GAP, vd_x - GAP, hid_mid, stroke=ACCENT, sw=1.25, head_len=5.4, head_w=4.6))
    body.append(knockout_rect(vd_lbl_cx - 20.0, hid_mid - 11.8, 40.0, 9.2, rx=0.8))
    body.append(text(vd_lbl_cx, hid_mid - 4.9, "verdict only", size=8.0, style="italic", fill=INK, anchor="middle"))
    body.append(knockout_rect(vd_lbl_cx - 22.4, hid_mid + 3.0, 44.8, 9.2, rx=0.8))
    body.append(text(vd_lbl_cx, hid_mid + 9.9, "never fixtures", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"))

    # Verdict digest box (positioned strictly outside Sealed custody perimeter)
    body.append(
        text(
            vd_x + vd_w / 2.0,
            vd_y - 5.2,
            "outside sealed custody",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="middle",
        )
    )
    v_rail = 4.4
    vd_tcx = vd_x + v_rail + (vd_w - v_rail) / 2.0
    body.append(rect(vd_x, vd_y, vd_w, vd_h, fill=PAPER, stroke="none", sw=0, rx=1.6))
    body.append(left_rail_fill(vd_x, vd_y, v_rail, vd_h, 1.6, ACCENT))
    body.append(line(vd_x + v_rail, vd_y, vd_x + v_rail, vd_y + vd_h, stroke=INK, sw=0.85))
    body.append(rect(vd_x, vd_y, vd_w, vd_h, fill="none", stroke=INK, sw=1.10, rx=1.6))
    body.append(text(vd_tcx, vd_y + 14.3, "Verdict digest", size=8.2, weight="bold", fill=INK, anchor="middle"))
    body.append(text(vd_tcx, vd_y + 25.4, "pass/fail summary,", size=8.0, fill=GRAY_DARK, anchor="middle"))
    body.append(text(vd_tcx, vd_y + 35.4, "never raw fixtures", size=8.0, fill=GRAY_DARK, anchor="middle"))

    # ── 7. One-way leak demotion upward arrow across the Access boundary ───────
    # Drawn after the wall and splits so knockout floats cleanly over hatching.
    body.extend(arrow_v(demote_x, hid_y - GAP, vis_y + vis_h + GAP, stroke=INK, sw=1.30, dash="4.4,2.4", head_len=5.6, head_w=4.8))
    dp_w, dp_h = 78.0, 27.0
    dp_x = demote_x - dp_w / 2.0  # 167.0 .. 245.0 (10.0 pt clear of Access boundary pill at 157.0)
    dp_y = wall_mid - dp_h / 2.0  # 280.5 .. 307.5
    body.append(knockout_rect(dp_x - 2.0, dp_y - 1.8, dp_w + 4.0, dp_h + 3.6, rx=3.2))
    body.append(rect(dp_x, dp_y, dp_w, dp_h, fill=PAPER, stroke=INK, sw=0.95, rx=2.6, dash="3.4,2.0"))
    body.append(text(demote_x, dp_y + 11.2, "on suspected leak:", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text(demote_x, dp_y + 21.5, "demote (one way)", size=8.0, fill=INK, anchor="middle"))

    # ── 8. Dashed replenishment inflow from screened curator intake spine ──────
    rep_y = 419.5
    body.append(
        path(
            f"M{spine_x:.2f},{hid_mid:.2f} L{spine_x:.2f},{rep_y:.2f} L{demote_x:.2f},{rep_y:.2f}",
            stroke=ACCENT,
            sw=1.20,
            dash="4.4,2.4",
            fill="none",
        )
    )
    body.extend(arrow_v(demote_x, rep_y, hid_y + hid_h + GAP, stroke=ACCENT, sw=1.20, dash="4.4,2.4", head_len=5.5, head_w=4.6))
    # Junction dot where replenishment leaves the screened curator spine
    body.append(f'<circle cx="{spine_x:.2f}" cy="{hid_mid:.2f}" r="2.6" fill="{ACCENT}" stroke="{INK}" stroke-width="0.85"/>')

    rp_cx = (spine_x + demote_x) / 2.0  # 111.0
    rp_w, rp_h = 112.0, 12.0
    body.append(knockout_rect(rp_cx - rp_w / 2.0, rep_y - rp_h / 2.0, rp_w, rp_h, rx=1.4))
    body.append(
        text(
            rp_cx,
            rep_y + 2.6,
            "fresh work orders replenish split",
            size=8.0,
            style="italic",
            fill=INK,
            anchor="middle",
        )
    )

    # ── 9. Single-row monochrome-safe legend and illustrative footer ───────────
    body.append(line(ML, 434.5, RX_EDGE, 434.5, stroke=GRAY_LIGHT, sw=0.85))
    ly = 446.2
    lbl_y = ly + 2.6

    # 1. Case flow (bare shaft 12.6 pt)
    lx = 8.0
    body.extend(arrow_h(lx, lx + 17.4, ly, stroke=INK, sw=1.15, head_len=4.8, head_w=4.0))
    body.append(text(lx + 21.0, lbl_y, "Case flow", size=8.0, fill=INK, anchor="start"))

    # 2. Lifecycle move (bare shaft 12.6 pt)
    lx = 75.5
    body.extend(arrow_h(lx, lx + 17.4, ly, stroke=INK, sw=1.15, dash="3.4,2.0", head_len=4.8, head_w=4.0))
    body.append(text(lx + 21.0, lbl_y, "Lifecycle move", size=8.0, fill=INK, anchor="start"))

    # 3. Hidden sealed (double solid swatch)
    lx = 160.5
    body.append(rect(lx, ly - 4.2, 12.4, 8.4, fill=PAPER, stroke=ACCENT, sw=1.55))
    body.append(rect(lx + 2.2, ly - 2.0, 8.0, 4.0, fill="none", stroke=INK, sw=0.85))
    body.append(text(lx + 16.0, lbl_y, "Hidden sealed", size=8.0, fill=INK, anchor="start"))

    # 4. Barrier / archive (hatched pure-vector swatch)
    lx = 236.5
    body.append(rect(lx, ly - 4.2, 11.2, 8.4, fill=PAPER, stroke="none", sw=0))
    body.extend(diag_hatch_rect(lx, ly - 4.2, 11.2, 8.4, step=5.0, stroke=GRAY_DARK, sw=0.85, inset=0.3))
    body.append(rect(lx, ly - 4.2, 11.2, 8.4, fill="none", stroke=INK, sw=0.90, dash="2.6,1.6"))
    body.append(text(lx + 14.8, lbl_y, "Barrier / archive", size=8.0, fill=INK, anchor="start"))

    # 5. Refuse (hollow circle stop)
    lx = 317.0
    body.append(line(lx, ly, lx + 12.0, ly, stroke=GRAY_DARK, sw=0.95))
    body.append(f'<circle cx="{lx + 14.8:.2f}" cy="{ly:.2f}" r="2.7" fill="{PAPER}" stroke="{INK}" stroke-width="1.15"/>')
    body.append(text(lx + 20.4, lbl_y, "Refuse", size=8.0, fill=INK, anchor="start"))

    # Two-line illustrative footer note
    body.append(
        text(
            ML,
            461.4,
            "Illustrative architecture (generic, zero counts). Demoted cases move one way to the visible split",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(
        text(
            ML,
            471.4,
            "and never return to the hidden promotion gate; fresh screened work orders replace them.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    out = svg(W, H, body, TITLE, ALT)
    assert "\u2014" not in out, "Generated SVG must contain zero em dashes"
    return out


def main() -> int:
    dest = FIGURES / "ch13" / "fig-13-2-eval-from-work"
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    src.write_text(draw(), encoding="utf-8")
    finish(src)
    dest.with_name(dest.name + ".spec.md").write_text(
        SPEC.format(
            fig_id=FIG_ID,
            title=TITLE,
            alt=ALT,
            caption=CAPTION,
            width=W,
            height=H,
            width_in=W / PT_PER_IN,
            height_in=H / PT_PER_IN,
        ),
        encoding="utf-8",
    )
    print(f"ch13_eval_splits: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
