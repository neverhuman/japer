#!/usr/bin/env python3
"""Draw Figure 9-2: Harness responsibility map beside a context manifest.

Chapter 9 signature exhibit (section 9.1.2, back-referenced in 9.3.1 and 9.4.2)
for *The Last Commit*, rendered as pure vector art via tools/figures/theme.py:

- Left panel ("Harness responsibilities (outside the model)"): three vertically
  stacked phase cards spanning the execution lifecycle around a model call,
  linked downward by solid arrows with >= 12 pt visible bare shafts:
    1. Before the model acts (TINT fill, solid GRAY_DARK left rail, 1.00 pt
       solid INK border, GRAY_LIGHT header bar, square tag "setup").
    2. During execution (PAPER fill, heavy 1.80 pt solid ACCENT outer border
       with inset 0.80 pt INK double frame, inverted white-on-ACCENT header bar,
       bordered "hooks" badge, recessed dotted "Model" turn inset representing
       action proposals inside the weights, and a dashed repeat-turn loop arrow
       along the left lane with a horizontal "turns" knockout label).
    3. After the worker stops (TINT fill, 5.3 pt analytically clipped diagonal
       hatch left rail at step 5.0 pt / sw 0.80 pt, 1.00 pt dashed GRAY_DARK
       border, PAPER header bar with dashed divider, dashed tag "verdict").
- Center gutter (30.0 pt wide): three horizontal bridge arrows stopping >= 1.0 pt
  clear of outer ink edges with >= 14 pt visible bare shafts ("pins" rightward
  into Group 1, "reads" / "logs" bidirectional on Group 2, "stamps" dashed
  leftward from the digest chip into Phase 3).
- Right panel ("Pinned record (illustrative)"): dog-eared "Context manifest"
  document card carrying a 3.0 pt ACCENT top bar, left-edge rails paired in
  monochrome with Phases 1 through 3, all seven illustrative key-value rows for
  one generic date-parser leaf order (keeping order W-17 inside the Lab box),
  and a hashed digest footer strip ("sha256:9d3e...").
- Bottom two-row legend and single-line illustrative footer note (zero ledger
  IDs, zero em dashes, zero real paths, credentials, or vendor/model names).

Print specifications: exact 367.2 pt (5.10 in) printed text width, height
491.0 pt (<= 545.0 pt so figure and caption fit one 7 x 10 in KDP page),
opaque PAPER backdrop, Linux Biolinum O only (>= 8.0 pt), every non-zero
stroke >= 0.80 pt (clearing KDP's 0.75 pt floor), zero raster images, and
B&W-safe redundant encodings throughout.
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

FIG_ID = "fig-09-2"
TITLE = "Harness responsibility map beside a context manifest for one work order"
CAPTION = (
    "Figure 9-2. Harness responsibilities before, during, and after execution "
    "beside an illustrative context manifest for one order."
)
ALT = (
    "Two-panel architectural diagram titled Harness responsibility map beside a "
    "context manifest for one work order. The left panel, headed Harness "
    "responsibilities, outside the model, stacks three numbered horizontal phase "
    "cards aligned top to bottom and linked downward by solid arrows labeled "
    "launch worker and exit or cap hit. Card 1, Before the model acts, has light "
    "gray shading, a solid dark-gray left rail, a thin solid black border, a "
    "shaded header strip, and a setup tag. It lists four duties: pin checkout "
    "and baseline commit; load contract excerpt, owner map, and test map; bind "
    "narrow tool list and authority grant; and record turn cap and manifest "
    "digest. Card 2, During execution, is outlined more heavily with a double "
    "border in the accent color and black, carries an inverted dark header strip "
    "with bold white text and a bordered hooks badge, and encloses a recessed "
    "dotted strip labeled Model, inside weights: proposes next action. Below "
    "that inner strip it lists four duties: gate every tool call with "
    "deterministic hooks; enforce sandbox boundary and exit revocation; track "
    "turn count, token budget, and window cuts; and persist failing command, "
    "tail, and uncertain effects. A dashed loop arrow labeled turns climbs along "
    "the left margin of Card 2 back to the Model strip to show repeated turns. "
    "Card 3, After the worker stops, has light gray shading, a diagonally hatched "
    "left rail, a dashed gray border, and a verdict tag. It lists four duties: "
    "record worker exit status verbatim; run independent check outside worker "
    "write path; emit trace with observed provider identity; and write handoff "
    "note if failed or interrupted. Three horizontal arrows cross the center "
    "gutter to a clipped-corner document card on the right titled Context "
    "manifest for a generic leaf order, whose left-edge rails match Cards 1, 2, "
    "and 3. A solid arrow labeled pins connects Card 1 to Group 1, pinned at "
    "launch, holding five rows: Order, leaf-04 date parser; Baseline, commit "
    "8a4f2c1; Contract, excerpt v2 pinned; Maps, owner map, test map; and Visible "
    "tests, unit suite A read-only. A heavier bidirectional accent arrow labeled "
    "reads and logs connects Card 2 to Group 2, bound at start and live, holding "
    "two rows: Grant and tools, worktree edit, test run; and Budget and cuts, "
    "40-turn cap and 0 cuts. A dashed leftward arrow labeled stamps links Group "
    "3, digest for trace, showing a boxed illustrative hash sha256:9d3e..., back "
    "into Card 3. A two-row legend beneath the panels decodes the three phase "
    "styles, the dotted inside-model strip, and the dashed repeat-turn arrow."
)

assert '"' not in ALT and "{" not in ALT and "}" not in ALT, (
    "Alt text must not contain double quotes or braces"
)
assert "\u2014" not in TITLE and "\u2014" not in ALT, (
    "Title and alt text must not contain em dashes"
)

W = TEXT_WIDTH_IN * PT_PER_IN  # 367.2 pt exact (5.10 in printed text block)
H = 491.0  # <= 545.0 pt ceiling so figure + caption fit one 7 x 10 in KDP page

SPEC = """# Figure 9-2: {title}

- **Figure ID:** {fig_id} (Figure 9-2)
- **Title:** {title}
- **Kind:** two-panel architectural diagram, Chapter 9 signature exhibit (docs/04-format.md, Figures)
- **Section:** 9.1.2 (`s01-the-loop-at-the-center.md`, What the Harness Is Responsible For; back-referenced in 9.3.1 and 9.4.2)
- **Purpose:** Show every core responsibility a single-worker harness owns across the three phases around a model call, mapped directly onto the fields and digest of one pinned context manifest so a reader can audit any harness.
- **Data:** illustrative (structural diagram beside one generic date-parser leaf work order, keeping order W-17 inside the labeled Lab box; specified in `records/ch09.plan-agy.md`, lines 242-260; chapter conceptual context draws on `R-AD-09`, `R-AD-16`, `R-AD-22`, and `L-69`, with zero empirical claims made by the graphic).
- **Elements:** Pure-vector two-panel diagram on an opaque white backdrop sized at 367.2 pt wide by {height:.1f} pt tall (5.10 in by {height_in:.2f} in), set entirely in Linux Biolinum O at 8.0 pt to 9.4 pt with every non-zero stroke at least 0.80 pt and zero em dashes in visible text. A top header gives the title and a one-line subtitle framing control outside the model weights beside a pinned record. The left panel (`Harness responsibilities (outside the model)`) stacks three aligned numbered phase cards separated by 24.0 pt vertical channels holding solid downward transition arrows (`launch worker` and `exit or cap hit`, each with a 14.4 pt visible bare shaft stopping 1.1 pt clear of outer stroke edges): (1) `Before the model acts` (`TINT` fill, 4.2 pt solid `GRAY_DARK` left rail, 1.00 pt solid `INK` border, `GRAY_LIGHT` header strip, white bordered badge `1`, `setup` tag, filled-square bullets for checkout/baseline pin, contract/owner/test maps, tool list and authority grant, and turn cap plus manifest digest); (2) `During execution` (focal card with `PAPER` fill, 1.80 pt solid `ACCENT` outer frame plus inset 0.80 pt solid `INK` double border, inverted white-on-`ACCENT` header bar, badge `2`, bordered bold `hooks` pill tag, a recessed dotted-border `Model` inset reading `Inside weights: proposes next action`, solid-diamond bullets for deterministic hook gating, sandbox boundary and exit revocation, turn/token/cut tracking, and persisting failing command, tail, and uncertain effects, plus a dashed left-margin `ACCENT` repeat-turn loop arrow returning to the `Model` strip with a horizontal italic `turns` label on an opaque white knockout halo); and (3) `After the worker stops` (`TINT` fill, 5.3 pt diagonally hatched `INK` left rail at 5.0 pt spacing and 0.80 pt stroke, 1.00 pt dashed `GRAY_DARK` border, `PAPER` header strip with dashed bottom rule, dashed badge `3`, dashed `verdict` tag, open-square bullets for verbatim worker exit status, independent check outside worker write path, execution trace with observed provider identity, and handoff note on failure or interruption). Across a 30.0 pt center gutter, three horizontal bridge arrows stop at least 1.0 pt clear of outer stroke edges: a solid `INK` rightward arrow labeled `pins` (20.8 pt bare shaft) linking Card 1 to Group 1; a 1.35 pt solid `ACCENT` bidirectional arrow labeled `reads` above and `logs` below (15.2 pt bare shaft) linking Card 2 to Group 2; and a dashed `GRAY_DARK` leftward arrow labeled `stamps` (20.8 pt bare shaft) linking the Group 3 digest strip back into Card 3 beside the trace line. The right panel (`Pinned record (illustrative)`) renders a dog-eared `Context manifest` document card (`1.10 pt` solid `INK` outline, 12.0 pt folded top-right flap, 3.0 pt `ACCENT` top rule, subtitle `Generic leaf order`) matched top and bottom with the left panel and partitioned into three left-rail-encoded zones mirroring Cards 1 through 3: Group 1 (`1. Pinned at launch`, solid `GRAY_DARK` rail, `TINT` fill) with rows `Order: leaf-04 (date parser)`, `Baseline: commit 8a4f2c1`, `Contract: excerpt v2 (pinned)`, `Maps: owner map, test map`, and `Visible tests: unit suite A (read-only)`; Group 2 (`2. Bound at start; live`, double `ACCENT`/`INK` rail, inverted `ACCENT` sub-bar, `PAPER` fill) with rows `Grant and tools: worktree edit, test run` and `Budget and cuts: 40-turn cap; 0 cuts`; and Group 3 (`3. Digest for trace`, diagonally hatched `INK` rail, dashed divider, `TINT` fill) holding a framed hash chip reading `sha256:9d3e...` with note `Illustrative hash; links pinned world to trace.` Below the panels sit a compact two-row grayscale-safe legend (decoding the three phase styles, the dotted inside-model strip, and a 15.6 pt bare-shaft dashed repeat-turn arrow) and a single-line footer noting that the example is an illustrative generic leaf order with no real paths, credentials, or model names shown.
- **The one thing to see:** The model proposes actions inside one turn; the harness controls the world before, the rules during, and the verdict record after, tied together by one manifest digest.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch09_harness_map.py`. Do not redraw or relabel; change the generator.
"""


def filled_triangle(pts: list[tuple[float, float]], fill: str) -> str:
    """Emit a pure filled vector arrowhead with zero stroke."""
    p0, p1, p2 = pts
    d = f"M{p0[0]:.2f},{p0[1]:.2f} L{p1[0]:.2f},{p1[1]:.2f} L{p2[0]:.2f},{p2[1]:.2f} Z"
    return f'<path d="{d}" fill="{fill}" stroke="none"/>'


def filled_diamond(cx: float, cy: float, r: float, fill: str) -> str:
    """Emit a crisp filled diamond bullet marker with zero stroke."""
    d = (
        f"M{cx:.2f},{cy - r:.2f} "
        f"L{cx + r:.2f},{cy:.2f} "
        f"L{cx:.2f},{cy + r:.2f} "
        f"L{cx - r:.2f},{cy:.2f} Z"
    )
    return f'<path d="{d}" fill="{fill}" stroke="none"/>'


def clip_diag_hatch(
    x: float,
    y: float,
    w: float,
    h: float,
    step: float = 5.0,
    stroke: str = INK,
    sw: float = 0.80,
) -> list[str]:
    """Emit analytically clipped 45-degree diagonal hatch segments inside (x, y, w, h)."""
    out: list[str] = []
    if w <= 0.5 or h <= 0.5:
        return out
    c = step * 0.55
    while c < w + h:
        x1 = max(0.0, c - h)
        y1 = c - x1
        x2 = min(w, c)
        y2 = c - x2
        if abs(x2 - x1) >= 0.8 and abs(y2 - y1) >= 0.8:
            out.append(line(x + x1, y + y1, x + x2, y + y2, stroke=stroke, sw=sw))
        c += step
    return out


def arrow_down(
    x: float,
    y1: float,
    y2: float,
    stroke: str = INK,
    sw: float = 1.25,
    head_len: float = 6.0,
    head_w: float = 5.4,
) -> list[str]:
    """Draw a vertical downward arrow from y1 to y2 with an explicit filled triangle head."""
    bare = (y2 - y1) - head_len
    assert bare >= 12.0, f"downward arrow bare shaft below 12 pt: {bare:.2f}"
    base_y = y2 - head_len
    hw = head_w / 2.0
    return [
        line(x, y1, x, base_y + 1.0, stroke=stroke, sw=sw),
        filled_triangle([(x - hw, base_y), (x + hw, base_y), (x, y2)], stroke),
    ]


def arrow_horiz(
    x1: float,
    x2: float,
    y: float,
    stroke: str = INK,
    sw: float = 1.10,
    dash: str = "",
    both: bool = False,
    head_len: float = 6.0,
    head_w: float = 5.2,
) -> list[str]:
    """Draw a horizontal single- or double-headed arrow from x1 to x2 with bare shaft >= 12 pt."""
    dist = abs(x2 - x1)
    bare = dist - (2.0 * head_len if both else head_len)
    assert bare >= 12.0, f"horizontal arrow bare shaft below 12 pt: {bare:.2f}"
    hw = head_w / 2.0
    tuck = 1.0 if not dash else 0.0
    elems: list[str] = []

    if both:
        xl, xr = min(x1, x2), max(x1, x2)
        bl, br = xl + head_len, xr - head_len
        elems.append(line(bl - tuck, y, br + tuck, y, stroke=stroke, sw=sw, dash=dash))
        elems.append(filled_triangle([(bl, y - hw), (bl, y + hw), (xl, y)], stroke))
        elems.append(filled_triangle([(br, y - hw), (br, y + hw), (xr, y)], stroke))
    elif x2 > x1:
        base_x = x2 - head_len
        elems.append(line(x1, y, base_x + tuck, y, stroke=stroke, sw=sw, dash=dash))
        elems.append(filled_triangle([(base_x, y - hw), (base_x, y + hw), (x2, y)], stroke))
    else:
        base_x = x2 + head_len
        elems.append(line(x1, y, base_x - tuck, y, stroke=stroke, sw=sw, dash=dash))
        elems.append(filled_triangle([(base_x, y - hw), (base_x, y + hw), (x2, y)], stroke))
    return elems


def draw_bullets(
    items: list[list[str]],
    x_marker: float,
    x_text: float,
    y_first_bl: float,
    line_h: float,
    item_gap: float,
    kind: str,
) -> list[str]:
    """Render stacked multi-line 8.0 pt bullet entries with monochrome-distinct markers."""
    elems: list[str] = []
    y_bl = y_first_bl
    for lines in items:
        cy = y_bl - 2.65
        if kind == "square":
            s = 2.9
            elems.append(rect(x_marker - s / 2.0, cy - s / 2.0, s, s, fill=INK, stroke="none", sw=0))
        elif kind == "diamond":
            elems.append(filled_diamond(x_marker, cy, 2.25, ACCENT))
        elif kind == "open_square":
            s = 2.9
            elems.append(rect(x_marker - s / 2.0, cy - s / 2.0, s, s, fill=PAPER, stroke=INK, sw=0.80))
        else:
            raise ValueError(f"unknown bullet kind: {kind!r}")

        for ln in lines:
            elems.append(text(x_text, y_bl, ln, size=8.0, fill=INK, anchor="start"))
            y_bl += line_h
        y_bl += item_gap
    return elems


def draw() -> str:
    body: list[str] = []

    # ── Opaque white paper backdrop (required for clean print/screen rendering) ──
    body.append(rect(0.0, 0.0, W, H, fill=PAPER, stroke="none", sw=0))

    # ── Shared horizontal geometry ───────────────────────────────────────────────
    mx = 3.6
    right_edge = W - mx  # 363.6 pt

    bx = 26.5            # Left phase card edge (leaves 0..25.6 for repeat loop)
    lp_r = 212.5         # Left phase card right edge
    bw = lp_r - bx       # 186.0 pt
    mid_bx = (bx + lp_r) / 2.0  # 119.5 pt

    rp_x = 242.5         # Right manifest card left edge (30.0 pt center gutter)
    rp_r = right_edge    # 363.6 pt
    rp_w = rp_r - rp_x   # 121.1 pt
    mid_g = (lp_r + rp_x) / 2.0  # 227.5 pt

    # ── Shared vertical geometry (both panels align top=53.0 and bottom=427.0) ───
    y_top = 53.0
    p1_top, p1_bot = y_top, 150.0        # h = 97.0 pt
    p2_top, p2_bot = 174.0, 306.0        # h = 132.0 pt (24.0 pt channel above)
    p3_top, p3_bot = 330.0, 427.0        # h = 97.0 pt  (24.0 pt channel above)
    y_bot = p3_bot

    # ── Header block ─────────────────────────────────────────────────────────────
    body.append(text(mx, 14.8, TITLE, size=9.4, weight="bold", fill=INK, anchor="start"))
    body.append(
        text(
            mx,
            26.0,
            "Outside the weights (left) mapped to one illustrative pinned record (right).",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(line(mx, 32.2, right_edge, 32.2, stroke=GRAY_LIGHT, sw=0.85))

    # ── Panel column kickers ─────────────────────────────────────────────────────
    body.append(
        text(
            bx,
            46.0,
            "Harness responsibilities (outside the model)",
            size=8.3,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        text(
            rp_x,
            46.0,
            "Pinned record (illustrative)",
            size=8.3,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )

    # =============================================================================
    # LEFT PANEL: THREE STACKED HARNESS PHASE CARDS
    # =============================================================================

    # ── Phase 1: Before the model acts (solid INK frame, TINT body, GRAY_DARK rail)
    p1_rail_w = 4.2
    p1_hdr_h = 20.0
    body.append(rect(bx, p1_top, bw, p1_bot - p1_top, fill=TINT, stroke="none", sw=0))
    body.append(rect(bx, p1_top, p1_rail_w, p1_bot - p1_top, fill=GRAY_DARK, stroke="none", sw=0))
    body.append(rect(bx + p1_rail_w, p1_top, bw - p1_rail_w, p1_hdr_h, fill=GRAY_LIGHT, stroke="none", sw=0))
    body.append(line(bx + p1_rail_w, p1_top, bx + p1_rail_w, p1_bot, stroke=INK, sw=0.80))
    body.append(line(bx + p1_rail_w, p1_top + p1_hdr_h, lp_r, p1_top + p1_hdr_h, stroke=INK, sw=0.85))
    body.append(rect(bx, p1_top, bw, p1_bot - p1_top, fill="none", stroke=INK, sw=1.00))

    # Phase 1 header badge, title, and tag
    b1_x, b1_y, b_sz = bx + 9.2, p1_top + 4.4, 11.2
    body.append(rect(b1_x, b1_y, b_sz, b_sz, fill=PAPER, stroke=INK, sw=0.85))
    body.append(text(b1_x + b_sz / 2.0, b1_y + 8.3, "1", size=8.0, weight="bold", fill=INK))
    body.append(text(b1_x + b_sz + 5.0, p1_top + 12.8, "Before the model acts", size=8.3, weight="bold", fill=INK, anchor="start"))
    body.append(rect(lp_r - 31.8, p1_top + 3.8, 26.8, 12.4, fill=PAPER, stroke=GRAY_DARK, sw=0.80, rx=1.5))
    body.append(text(lp_r - 18.4, p1_top + 12.6, "setup", size=8.0, fill=INK))

    # Phase 1 bullets
    p1_items = [
        ["Pin checkout and baseline commit"],
        ["Load contract excerpt, owner map,", "and test map"],
        ["Bind narrow tool list and authority grant"],
        ["Record turn cap and manifest digest"],
    ]
    body.extend(draw_bullets(p1_items, bx + 11.2, bx + 16.4, p1_top + 33.8, line_h=10.0, item_gap=4.6, kind="square"))

    # ── Vertical arrow 1 -> 2 (outer ink bottom 150.5 to outer ink top 173.1) ────
    body.extend(arrow_down(mid_bx, p1_bot + 1.6, p2_top - 2.0, stroke=INK, sw=1.25))
    body.append(text(mid_bx + 7.2, (p1_bot + p2_top) / 2.0 + 2.5, "launch worker", size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))

    # ── Phase 2: During execution (heavy ACCENT + inset INK double frame, focal) ─
    inset = 2.7
    p2_ix, p2_iy = bx + inset, p2_top + inset
    p2_iw, p2_ih = bw - 2.0 * inset, (p2_bot - p2_top) - 2.0 * inset
    p2_hdr_h = 20.5

    body.append(rect(bx, p2_top, bw, p2_bot - p2_top, fill=PAPER, stroke=ACCENT, sw=1.80))
    body.append(rect(p2_ix, p2_iy, p2_iw, p2_hdr_h, fill=ACCENT, stroke="none", sw=0))
    body.append(line(p2_ix, p2_iy + p2_hdr_h, p2_ix + p2_iw, p2_iy + p2_hdr_h, stroke=INK, sw=0.85))
    body.append(rect(p2_ix, p2_iy, p2_iw, p2_ih, fill="none", stroke=INK, sw=0.80))

    # Phase 2 header badge, inverted title, and bordered "hooks" badge
    b2_x, b2_y = p2_ix + 5.2, p2_iy + 4.6
    body.append(rect(b2_x, b2_y, b_sz, b_sz, fill=PAPER, stroke=INK, sw=0.85))
    body.append(text(b2_x + b_sz / 2.0, b2_y + 8.3, "2", size=8.0, weight="bold", fill=INK))
    body.append(text(b2_x + b_sz + 5.0, p2_iy + 13.0, "During execution", size=8.3, weight="bold", fill=PAPER, anchor="start"))
    hk_w, hk_h = 30.0, 12.6
    hk_x, hk_y = p2_ix + p2_iw - hk_w - 4.6, p2_iy + 4.0
    body.append(rect(hk_x, hk_y, hk_w, hk_h, fill=PAPER, stroke=INK, sw=0.85, rx=2.0))
    body.append(text(hk_x + hk_w / 2.0, hk_y + 8.9, "hooks", size=8.0, weight="bold", fill=INK))

    # Recessed dotted inset representing the single model call inside weights
    mod_x, mod_y = p2_ix + 5.2, p2_iy + p2_hdr_h + 6.0
    mod_w, mod_h = p2_iw - 10.4, 18.2
    mod_cy = mod_y + mod_h / 2.0
    body.append(rect(mod_x, mod_y, mod_w, mod_h, fill=TINT, stroke=INK, sw=0.90, rx=2.0, dash="1.8,2.0"))
    body.append(rect(mod_x + 3.8, mod_y + 3.0, 30.0, 12.2, fill=PAPER, stroke=INK, sw=0.80, rx=1.4))
    body.append(text(mod_x + 18.8, mod_y + 11.7, "Model", size=8.0, weight="bold", fill=INK))
    body.append(
        text(
            mod_x + 38.6,
            mod_y + 11.8,
            "Inside weights: proposes next action",
            size=8.0,
            style="italic",
            fill=INK,
            anchor="start",
        )
    )

    # Phase 2 bullets
    p2_items = [
        ["Gate every tool call with deterministic hooks"],
        ["Enforce sandbox boundary and exit revocation"],
        ["Track turn count, token budget,", "and window cuts"],
        ["Persist failing command, tail,", "and uncertain effects"],
    ]
    body.extend(draw_bullets(p2_items, p2_ix + 7.6, p2_ix + 12.8, mod_y + mod_h + 12.6, line_h=9.6, item_gap=4.2, kind="diamond"))

    # Left-margin dashed repeat-turn loop arrow returning right into the Model inset
    # Outer left ink edge of Phase 2 is bx - 0.90 = 25.60; arrow endpoints stop at 24.40 (1.20 pt clear).
    x_loop = 13.0
    x_edge_clr = bx - 0.90 - 1.20  # 24.40 pt
    y_loop_out = p2_bot - 19.5     # 286.50 pt
    y_loop_in = mod_cy             # 212.30 pt
    r_turn = 3.2
    hl_loop = 5.4
    hw_loop = 2.5
    loop_d = (
        f"M{x_edge_clr:.2f},{y_loop_out:.2f} "
        f"L{x_loop + r_turn:.2f},{y_loop_out:.2f} "
        f"Q{x_loop:.2f},{y_loop_out:.2f} {x_loop:.2f},{y_loop_out - r_turn:.2f} "
        f"L{x_loop:.2f},{y_loop_in + r_turn:.2f} "
        f"Q{x_loop:.2f},{y_loop_in:.2f} {x_loop + r_turn:.2f},{y_loop_in:.2f} "
        f"L{x_edge_clr - hl_loop:.2f},{y_loop_in:.2f}"
    )
    body.append(path(loop_d, stroke=ACCENT, sw=1.15, dash="3.4,2.2"))
    body.append(
        filled_triangle(
            [
                (x_edge_clr - hl_loop, y_loop_in - hw_loop),
                (x_edge_clr - hl_loop, y_loop_in + hw_loop),
                (x_edge_clr, y_loop_in),
            ],
            ACCENT,
        )
    )
    # Opaque PAPER knockout halo behind horizontal "turns" label crossing vertical loop shaft
    halo_w, halo_h = 20.6, 11.4
    y_halo_cy = (y_loop_out + y_loop_in) / 2.0  # 249.40 pt
    body.append(rect(x_loop - halo_w / 2.0, y_halo_cy - halo_h / 2.0, halo_w, halo_h, fill=PAPER, stroke="none", sw=0))
    body.append(text(x_loop, y_halo_cy + 2.6, "turns", size=8.0, style="italic", fill=INK))

    # ── Vertical arrow 2 -> 3 (outer ink bottom 306.9 to outer ink top 329.5) ────
    body.extend(arrow_down(mid_bx, p2_bot + 2.0, p3_top - 1.6, stroke=INK, sw=1.25))
    body.append(text(mid_bx + 7.2, (p2_bot + p3_top) / 2.0 + 2.5, "exit or cap hit", size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))

    # ── Phase 3: After the worker stops (dashed GRAY_DARK border, hatched rail) ──
    p3_rail_w = 5.3
    p3_hdr_h = 20.0
    body.append(rect(bx, p3_top, bw, p3_bot - p3_top, fill=TINT, stroke="none", sw=0))
    body.append(rect(bx, p3_top, p3_rail_w, p3_bot - p3_top, fill=PAPER, stroke="none", sw=0))
    body.extend(clip_diag_hatch(bx, p3_top, p3_rail_w, p3_bot - p3_top, step=5.0, stroke=INK, sw=0.80))
    body.append(rect(bx + p3_rail_w, p3_top, bw - p3_rail_w, p3_hdr_h, fill=PAPER, stroke="none", sw=0))
    body.append(line(bx + p3_rail_w, p3_top, bx + p3_rail_w, p3_bot, stroke=GRAY_DARK, sw=0.80))
    body.append(line(bx + p3_rail_w, p3_top + p3_hdr_h, lp_r, p3_top + p3_hdr_h, stroke=GRAY_DARK, sw=0.85, dash="4.0,2.4"))
    body.append(rect(bx, p3_top, bw, p3_bot - p3_top, fill="none", stroke=GRAY_DARK, sw=1.00, dash="5.0,2.8"))

    # Phase 3 header badge, title, and dashed tag
    b3_x, b3_y = bx + 9.8, p3_top + 4.4
    body.append(rect(b3_x, b3_y, b_sz, b_sz, fill=PAPER, stroke=GRAY_DARK, sw=0.85, dash="2.8,1.6"))
    body.append(text(b3_x + b_sz / 2.0, b3_y + 8.3, "3", size=8.0, weight="bold", fill=INK))
    body.append(text(b3_x + b_sz + 4.8, p3_top + 12.8, "After the worker stops", size=8.3, weight="bold", fill=INK, anchor="start"))
    body.append(rect(lp_r - 35.8, p3_top + 3.8, 30.8, 12.4, fill=TINT, stroke=GRAY_DARK, sw=0.80, rx=1.5, dash="2.8,1.6"))
    body.append(text(lp_r - 20.4, p3_top + 12.6, "verdict", size=8.0, fill=GRAY_DARK))

    # Phase 3 bullets
    p3_items = [
        ["Record worker exit status verbatim"],
        ["Run independent check outside", "worker write path"],
        ["Emit trace with observed provider identity"],
        ["Write handoff note if failed or interrupted"],
    ]
    body.extend(draw_bullets(p3_items, bx + 11.8, bx + 16.8, p3_top + 33.8, line_h=10.0, item_gap=4.6, kind="open_square"))

    # =============================================================================
    # RIGHT PANEL: DOG-EARED CONTEXT MANIFEST CARD (7 ROWS + DIGEST FOOTER)
    # =============================================================================
    fold = 12.0
    card_poly = (
        f"M{rp_x:.2f},{y_top:.2f} "
        f"L{rp_r - fold:.2f},{y_top:.2f} "
        f"L{rp_r:.2f},{y_top + fold:.2f} "
        f"L{rp_r:.2f},{y_bot:.2f} "
        f"L{rp_x:.2f},{y_bot:.2f} Z"
    )
    body.append(f'<path d="{card_poly}" fill="{PAPER}" stroke="none"/>')

    # Vertical zone boundaries inside the document card
    y_card_hdr_bot = 89.5
    y_g1_sub_bot = 105.0
    g1_row_h = 31.2
    y_g1_bot = y_g1_sub_bot + 5.0 * g1_row_h  # 261.0 pt
    y_g2_sub_bot = 276.5
    g2_row_h = 34.0
    y_g2_bot = y_g2_sub_bot + 2.0 * g2_row_h  # 344.5 pt
    y_g3_sub_bot = 360.0                      # digest body 360.0..427.0 (67.0 pt)

    # Top accent bar beneath card roof (stopping cleanly at the dog-ear fold)
    body.append(rect(rp_x, y_top, rp_w - fold, 3.0, fill=ACCENT, stroke="none", sw=0))
    body.append(text(rp_x + 8.2, y_top + 18.2, "Context manifest", size=8.8, weight="bold", fill=INK, anchor="start"))
    body.append(text(rp_x + 8.2, y_top + 29.4, "Generic leaf order", size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))
    body.append(line(rp_x, y_card_hdr_bot, rp_r, y_card_hdr_bot, stroke=INK, sw=0.95))

    # ── Group 1: Pinned at launch (matches Phase 1 solid GRAY_DARK rail & TINT) ──
    body.append(rect(rp_x, y_card_hdr_bot, rp_w, y_g1_bot - y_card_hdr_bot, fill=TINT, stroke="none", sw=0))
    body.append(rect(rp_x, y_card_hdr_bot, p1_rail_w, y_g1_bot - y_card_hdr_bot, fill=GRAY_DARK, stroke="none", sw=0))
    body.append(rect(rp_x + p1_rail_w, y_card_hdr_bot, rp_w - p1_rail_w, y_g1_sub_bot - y_card_hdr_bot, fill=GRAY_LIGHT, stroke="none", sw=0))
    body.append(line(rp_x + p1_rail_w, y_card_hdr_bot, rp_x + p1_rail_w, y_g1_bot, stroke=INK, sw=0.80))
    body.append(line(rp_x + p1_rail_w, y_g1_sub_bot, rp_r, y_g1_sub_bot, stroke=INK, sw=0.80))
    body.append(text(rp_x + 9.8, y_card_hdr_bot + 10.6, "1. Pinned at launch", size=8.0, weight="bold", fill=INK, anchor="start"))

    g1_rows = [
        ("Order", "leaf-04 (date parser)"),
        ("Baseline", "commit 8a4f2c1"),
        ("Contract", "excerpt v2 (pinned)"),
        ("Maps", "owner map, test map"),
        ("Visible tests", "unit suite A (read-only)"),
    ]
    tx_m = rp_x + 10.2
    for idx, (k, v) in enumerate(g1_rows):
        ry = y_g1_sub_bot + idx * g1_row_h
        if idx > 0:
            body.append(line(rp_x + p1_rail_w, ry, rp_r, ry, stroke=GRAY_LIGHT, sw=0.80))
        body.append(text(tx_m, ry + 12.1, k, size=8.0, weight="bold", fill=GRAY_DARK, anchor="start"))
        body.append(text(tx_m, ry + 22.8, v, size=8.0, fill=INK, anchor="start"))

    # ── Group 2: Bound at start; live (matches Phase 2 double ACCENT/INK rail) ───
    g2_rail_w = 5.0
    body.append(rect(rp_x, y_g1_bot, rp_w, y_g2_bot - y_g1_bot, fill=PAPER, stroke="none", sw=0))
    body.append(rect(rp_x, y_g1_bot, 2.9, y_g2_bot - y_g1_bot, fill=ACCENT, stroke="none", sw=0))
    body.append(line(rp_x + g2_rail_w, y_g1_bot, rp_x + g2_rail_w, y_g2_bot, stroke=INK, sw=0.80))
    body.append(rect(rp_x + g2_rail_w, y_g1_bot, rp_w - g2_rail_w, y_g2_sub_bot - y_g1_bot, fill=ACCENT, stroke="none", sw=0))
    body.append(line(rp_x, y_g1_bot, rp_r, y_g1_bot, stroke=INK, sw=0.95))
    body.append(line(rp_x + g2_rail_w, y_g2_sub_bot, rp_r, y_g2_sub_bot, stroke=INK, sw=0.80))
    body.append(text(rp_x + 9.8, y_g1_bot + 10.6, "2. Bound at start; live", size=8.0, weight="bold", fill=PAPER, anchor="start"))

    g2_rows = [
        ("Grant and tools", "worktree edit, test run"),
        ("Budget and cuts", "40-turn cap; 0 cuts"),
    ]
    for idx, (k, v) in enumerate(g2_rows):
        ry = y_g2_sub_bot + idx * g2_row_h
        if idx > 0:
            body.append(line(rp_x + g2_rail_w, ry, rp_r, ry, stroke=GRAY_LIGHT, sw=0.80))
        body.append(text(tx_m, ry + 13.2, k, size=8.0, weight="bold", fill=INK, anchor="start"))
        body.append(text(tx_m, ry + 24.2, v, size=8.0, fill=INK, anchor="start"))

    # ── Group 3: Digest footer strip (matches Phase 3 hatched rail & dashed rule)
    body.append(rect(rp_x, y_g2_bot, rp_w, y_bot - y_g2_bot, fill=TINT, stroke="none", sw=0))
    body.append(rect(rp_x, y_g2_bot, p3_rail_w, y_bot - y_g2_bot, fill=PAPER, stroke="none", sw=0))
    body.extend(clip_diag_hatch(rp_x, y_g2_bot, p3_rail_w, y_bot - y_g2_bot, step=5.0, stroke=INK, sw=0.80))
    body.append(rect(rp_x + p3_rail_w, y_g2_bot, rp_w - p3_rail_w, y_g3_sub_bot - y_g2_bot, fill=PAPER, stroke="none", sw=0))
    body.append(line(rp_x + p3_rail_w, y_g2_bot, rp_x + p3_rail_w, y_bot, stroke=GRAY_DARK, sw=0.80))
    body.append(line(rp_x, y_g2_bot, rp_r, y_g2_bot, stroke=INK, sw=1.00, dash="4.4,2.4"))
    body.append(line(rp_x + p3_rail_w, y_g3_sub_bot, rp_r, y_g3_sub_bot, stroke=GRAY_DARK, sw=0.80, dash="3.8,2.2"))
    body.append(text(rp_x + 9.8, y_g2_bot + 10.6, "3. Digest for trace", size=8.0, weight="bold", fill=INK, anchor="start"))

    body.append(text(tx_m, y_g3_sub_bot + 14.2, "Digest", size=8.0, weight="bold", fill=INK, anchor="start"))
    chip_x, chip_y = tx_m, y_g3_sub_bot + 19.4
    chip_w, chip_h = rp_r - tx_m - 8.2, 17.2
    chip_cy = chip_y + chip_h / 2.0  # 388.0 pt
    body.append(rect(chip_x, chip_y, chip_w, chip_h, fill=PAPER, stroke=INK, sw=0.90, rx=1.8))
    body.append(text(chip_x + chip_w / 2.0, chip_y + 11.4, "sha256:9d3e...", size=8.0, weight="bold", fill=INK))
    body.append(text(tx_m, chip_y + chip_h + 12.2, "Illustrative hash; links", size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))
    body.append(text(tx_m, chip_y + chip_h + 22.0, "pinned world to trace.", size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))

    # Outer manifest card border + folded dog-ear flap drawn last for crisp joins
    body.append(path(card_poly, stroke=INK, sw=1.10, fill="none"))
    flap_d = (
        f"M{rp_r - fold:.2f},{y_top:.2f} "
        f"L{rp_r - fold:.2f},{y_top + fold:.2f} "
        f"L{rp_r:.2f},{y_top + fold:.2f} Z"
    )
    body.append(path(flap_d, stroke=INK, sw=0.90, fill=GRAY_LIGHT))

    # =============================================================================
    # CENTER GUTTER: THREE HORIZONTAL BRIDGE ARROWS (ALL STOPPING >= 1.0 PT CLEAR)
    # =============================================================================
    # Left outer ink edges: P1/P3 = 212.5 + 0.5 = 213.0; P2 = 212.5 + 0.9 = 213.4
    # Right outer ink edge: manifest = 242.5 - 0.55 = 241.95
    gx_r = rp_x - 0.55 - 1.05  # 240.90 pt (1.05 pt clear of manifest ink edge)
    gx_l13 = lp_r + 0.50 + 1.10  # 214.10 pt (1.10 pt clear of P1/P3 ink edge)
    gx_l2 = lp_r + 0.90 + 1.10   # 214.50 pt (1.10 pt clear of P2 ink edge)

    # Connector 1: Before -> Group 1 pinned inputs (bare shaft = 20.8 pt)
    y_c1 = 121.0
    body.extend(arrow_horiz(gx_l13, gx_r, y_c1, stroke=INK, sw=1.05, head_len=6.0, head_w=5.0))
    body.append(text(mid_g, y_c1 - 5.2, "pins", size=8.0, fill=INK))

    # Connector 2: During <-> Group 2 grant, tools, budget, and cuts (bare shaft = 15.2 pt)
    y_c2 = 292.0
    body.extend(arrow_horiz(gx_l2, gx_r, y_c2, stroke=ACCENT, sw=1.35, both=True, head_len=5.6, head_w=5.0))
    body.append(text(mid_g, y_c2 - 5.4, "reads", size=8.0, fill=INK))
    body.append(text(mid_g, y_c2 + 10.2, "logs", size=8.0, fill=INK))

    # Connector 3: Group 3 digest chip -> After trace emission (bare shaft = 20.8 pt)
    y_c3 = chip_cy  # 388.0 pt
    body.extend(arrow_horiz(gx_r, gx_l13, y_c3, stroke=GRAY_DARK, sw=1.05, dash="3.2,2.1", head_len=6.0, head_w=5.0))
    body.append(text(mid_g, y_c3 - 5.2, "stamps", size=8.0, fill=INK))

    # =============================================================================
    # BOTTOM TWO-ROW LEGEND & ILLUSTRATIVE FOOTER NOTE
    # =============================================================================
    y_leg_rule = y_bot + 10.5  # 437.5 pt
    body.append(line(mx, y_leg_rule, right_edge, y_leg_rule, stroke=GRAY_LIGHT, sw=0.80))

    # Row 1: three phase encodings
    r1_cy = y_leg_rule + 10.8  # 448.3 pt
    r1_bl = r1_cy + 2.7
    sw_h = 8.4

    sx1 = mx
    body.append(rect(sx1, r1_cy - sw_h / 2.0, 11.0, sw_h, fill=TINT, stroke="none", sw=0))
    body.append(rect(sx1, r1_cy - sw_h / 2.0, 3.0, sw_h, fill=GRAY_DARK, stroke="none", sw=0))
    body.append(rect(sx1, r1_cy - sw_h / 2.0, 11.0, sw_h, fill="none", stroke=INK, sw=0.95))
    body.append(text(sx1 + 15.0, r1_bl, "Before: pin inputs", size=8.0, fill=INK, anchor="start"))

    sx2 = 112.0
    body.append(rect(sx2, r1_cy - sw_h / 2.0, 11.6, sw_h, fill=PAPER, stroke=ACCENT, sw=1.55))
    body.append(rect(sx2 + 2.1, r1_cy - sw_h / 2.0 + 2.1, 7.4, sw_h - 4.2, fill="none", stroke=INK, sw=0.80))
    body.append(text(sx2 + 15.8, r1_bl, "During: active hooks loop", size=8.0, fill=INK, anchor="start"))

    sx3 = 244.0
    body.append(rect(sx3, r1_cy - sw_h / 2.0, 11.0, sw_h, fill=PAPER, stroke="none", sw=0))
    body.extend(clip_diag_hatch(sx3, r1_cy - sw_h / 2.0, 11.0, sw_h, step=5.0, stroke=INK, sw=0.80))
    body.append(rect(sx3, r1_cy - sw_h / 2.0, 11.0, sw_h, fill="none", stroke=GRAY_DARK, sw=0.85, dash="3.0,1.6"))
    body.append(text(sx3 + 15.0, r1_bl, "After: trace and verdict", size=8.0, fill=INK, anchor="start"))

    # Row 2: dotted inside-model inset and dashed repeat-turn arrow (bare shaft = 15.6 pt)
    r2_cy = r1_cy + 14.5  # 462.8 pt
    r2_bl = r2_cy + 2.7

    sx4 = mx
    body.append(rect(sx4, r2_cy - sw_h / 2.0, 11.0, sw_h, fill=TINT, stroke=INK, sw=0.85, rx=1.4, dash="1.8,1.8"))
    body.append(text(sx4 + 15.0, r2_bl, "Inside model weights (one turn)", size=8.0, fill=INK, anchor="start"))

    sx5 = 152.0
    body.extend(arrow_horiz(sx5, sx5 + 21.0, r2_cy, stroke=ACCENT, sw=1.10, dash="3.4,2.0", head_len=5.4, head_w=4.6))
    body.append(text(sx5 + 25.4, r2_bl, "Repeated observe, decide, act, check turns", size=8.0, fill=INK, anchor="start"))

    # Single-line footer rule and illustrative disclaimer (zero ledger IDs, zero em dashes)
    y_foot_rule = r2_cy + 9.2  # 472.0 pt
    body.append(line(mx, y_foot_rule, right_edge, y_foot_rule, stroke=GRAY_LIGHT, sw=0.80))
    body.append(
        text(
            mx,
            y_foot_rule + 11.2,
            "Illustrative generic leaf order; no real paths, credentials, or model names are shown.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    out = svg(W, H, body, TITLE, ALT)
    assert "\u2014" not in out, "Generated SVG contains an em dash"
    return out


def main() -> int:
    dest = FIGURES / "ch09" / "fig-09-2-harness-map-manifest"
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    src.write_text(draw(), encoding="utf-8")
    finish(src)
    dest.with_name(dest.name + ".spec.md").write_text(
        SPEC.format(
            fig_id=FIG_ID,
            title=TITLE,
            height=H,
            height_in=H / PT_PER_IN,
            caption=CAPTION,
            alt=ALT,
        ),
        encoding="utf-8",
    )
    print(f"ch09_harness_map: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
