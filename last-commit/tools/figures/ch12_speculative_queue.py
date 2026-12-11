#!/usr/bin/env python3
"""Draw Figure 12-3: Speculative merge queue.

Two-band conceptual mechanism diagram for Section 12.6 (12.6.2-12.6.3) built
with generic identifiers H0, C1, C2, and C3 (no empirical or repository data)
using tools/figures/theme.py:

  - Step 1: Speculate in parallel atop base head H0 across three gate lanes
    (Lane 1: H0 + C1 passes; Lane 2: H0 + C1 + C2 fails; Lane 3: H0 + C1 +
    C2 + C3 is invalidated by C2's failure).
  - Step 2: Merge, evict, and replay (mainline advances from H0 to H1 = H0 +
    C1; C2 exits downward with its failure receipt; Lane 3 resets and replays
    C3 atop clean H1 as H1 + C3 for exact-head re-gating).

Sized to the 5.10 in (367.2 pt) printed text block and designed for monochrome
Amazon KDP paperback print: Linux Biolinum O only at >= 8.0 pt, every non-zero
stroke >= 0.80 pt, zero raster images or transparency, pure-vector analytically
clipped diagonal hatching (step >= 5.0 pt, sw >= 0.80 pt), visible arrow bare
shafts >= 12.0 pt stopping >= 0.7 pt clear of outer box edges, and redundant
non-color state encoding across borders, fills, hatching, and geometric badges.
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

TITLE = "Speculative merge queue: parallel provisional builds, eviction, and replay"
HEADING = "Speculative merge queue"
SUBTITLE = "Parallel provisional builds, eviction on failure, and exact-head replay"

CAPTION = (
    "Figure 12-3. Speculative merge-queue steps showing provisional parallel checks "
    "atop one base head, eviction of a failing change, and replay."
)

ALT = (
    "Two-band horizontal mechanism diagram illustrating a speculative merge queue "
    "starting from mainline head H0 with queued changes C1, C2, and C3. "
    "The top band, labeled Step 1, speculate in parallel, shows base head H0 on the left "
    "above a queued order box listing C1, C2, and C3. A branching solid arrow labeled "
    "provisional tree from queue controller to gate runner launches three parallel lanes "
    "on the right: Lane 1 tests H0 plus C1 and is marked pass with a dark left bar, "
    "solid dark border, and inverted filled check badge; Lane 2 tests H0 plus C1 plus C2 "
    "and is marked fail with a heavy dashed black border and an X badge; Lane 3 tests "
    "H0 plus C1 plus C2 plus C3 and is shaded with 45-degree diagonal hatching and marked "
    "invalidated with a hollow diamond badge. A short dotted downward arrow links Lane 2 "
    "to Lane 3, labeled C2 fail status, controller marks tainted. "
    "A solid downward arrow between the two bands carries Step 1 outcomes from gate runner "
    "to queue controller. "
    "The bottom band, labeled Step 2, merge, evict, and replay, advances mainline along "
    "the top row from prior H0 via a heavy solid arrow labeled H0 plus C1 tree, controller "
    "advances head, to a double-bordered focal box with a dark inverted header reading "
    "H1, new head, containing H0 plus C1 with C1 merged. "
    "From the output stream leaving H1, a solid forward arrow labeled clean tree from "
    "controller to gate runner keeps C3 and feeds a thick-bordered card labeled Lane 3 "
    "replay showing H1 plus C3 re-gated at exact head, while a vertical dashed downward "
    "arrow forks away for C2, labeled evicted with failure receipt from controller to "
    "submitter, into a heavy dashed-border box reading C2 removed from queue, receipt "
    "sent to submitter. A summary card in the lower left records the queue state after "
    "Step 2: C1 merged, C2 evicted, and C3 replayed. "
    "A horizontal legend beneath the bottom band decodes the four visual encodings: "
    "pass or merged, fail or evicted, invalidated, and re-gated replay."
)

SPEC = """# Figure 12-3: {title}

- **Figure ID:** fig-12-3 (Figure 12-3)
- **Title:** {title}
- **Kind:** two-band conceptual mechanism state diagram (top: speculative fan-out; bottom: merge, eviction, and exact-head replay)
- **Section:** 12.6 (specifically 12.6.2-12.6.3, Batching and Speculation / Failure Isolation)
- **Purpose:** show how a speculative merge queue tests queued changes concurrently atop provisional future heads while maintaining exact-head correctness when a middle entry fails, contrasting base-prefix merge, isolated eviction on failure, and clean replay
- **Data:** none; conceptual mechanism diagram using generic base head `H0` and queued changes `C1`, `C2`, and `C3` (no repository, forge, or Lab `W-17` data; complements `L-80` assume-and-retest credit and `L-81` failure isolation in the chapter text; `records/ch12.plan-agy.md`, lines 241-255)
- **Elements:** opaque white backdrop sized to 367.2 pt wide by 460.0 pt tall (5.10 in by 6.39 in, well inside the 545.0 pt page-with-caption height cap for a 7 x 10 in Amazon KDP paperback); bold heading `Speculative merge queue`, concise subtitle `Parallel provisional builds, eviction on failure, and exact-head replay`, and a 0.90 pt ink divider rule. Below sit two stacked light-tint (`#F1F1EE`) bands framed in 0.85 pt dark gray (`#5E5E5E`), each opened by a 20.0 pt header bar bearing an inverted dark step badge (`Step 1` and `Step 2`), bold clause title, and right-aligned italic qualifier. In Band A (`Step 1: speculate in parallel`), a base card `H0` (`main branch`) stands above a solid-framed `Queued order` card showing tiles `C1`, `C2`, and `C3`; a solid 1.10 pt trunk feeds a vertical distribution bus annotated with payload and owner (`Provisional tree`, `queue controller to gate runner`), sending three parallel horizontal arrows (`Lane 1`, `Lane 2`, `Lane 3`, each with > 52 pt visible bare shaft stopping >= 0.7 pt clear of outer card strokes) into three aligned 194.6 pt x 34.0 pt gate-lane cards: Lane 1 `H0 + C1` (`Clean prefix, ready`) with a solid 5.5 pt accent left rail, 1.40 pt solid ink border, and inverted filled accent `PASS` pill bearing a white checkmark; Lane 2 `H0 + C1 + C2` (`Gate check fails on C2`) with a heavy 1.70 pt dashed ink border and a 1.30 pt ink-outlined white `FAIL` pill bearing a bold `X`; Lane 3 `H0 + C1 + C2 + C3` (`Tainted by C2, discard`) filled with analytically clipped 45-degree pure-vector dark-gray diagonal hatching (step 6.0 pt, stroke 0.80 pt), an opaque white knockout panel behind the label block for legibility, a 1.05 pt dark-gray frame, and an ink-outlined white `Invalidated` pill bearing a hollow diamond. A vertical dotted ink arrow (15.8 pt bare shaft) descends from beneath `C2` in Lane 2 to Lane 3, labeled `C2 fail status` / `controller marks tainted`. Between Band A and Band B, a centered solid downward arrow (15.3 pt bare shaft) conveys `Step 1 outcomes` from `gate runner to queue controller`. In Band B (`Step 2: merge, evict, and replay`), the upper row advances mainline left to right from a receded `Prior H0` box via a heavy 1.65 pt solid accent arrow (`H0 + C1 tree`, `merged head`, `controller advances head`, 59.0 pt bare shaft) into a focal double-bordered `H1: new head` box (1.40 pt outer ink frame, 0.85 pt inner accent frame, inverted accent header bar with white checkmark, body `H0 + C1` and `C1 merged`). Leaving `H1`, a 1.15 pt solid ink stream labeled `Clean tree`, `controller to gate runner` splits cleanly past a junction node: continuing straight forward (`C3 kept`, 35.3 pt post-fork bare shaft) into a thick accent-bordered `Lane 3 replay` card (`H1 + C3`, `Re-gated at exact head`, with a tinted header strip and vector replay loop icon), while branching straight downward via a 1.30 pt dashed ink arrow (57.2 pt bare shaft) annotated `C2 failed in Lane 2` on the left and `Evicted with failure receipt`, `controller to submitter` on the right into an isolated heavy dashed-border `C2 removed from queue` card (`Receipt sent to submitter`) marked with an `X` badge. A compact `After Step 2` summary card in the lower left mirrors Band A's queue card, listing `C1: merged to H1`, `C2: evicted alone`, and `C3: replayed on H1` with matching inline glyphs. Below Band B sits a single-row legend bar decoding all four monochrome-safe states (`Pass / merged`, `Fail / evicted`, `Invalidated`, and `Re-gated replay`, using pure-vector 5.0 pt / 0.80 pt hatch inside the swatch), followed by a one-line footer identifying the figure as a conceptual diagram with generic base `H0` and changes `C1`, `C2`, and `C3` where dashed lines mark failure. Every `<text>` uses `Linux Biolinum O` at >= 8.0 pt, every non-zero stroke is >= 0.80 pt, and zero em dashes or ledger IDs appear inside the SVG.
- **The one thing to see:** When `C2` fails inside a speculative window, `C1` still merges, `C2` exits alone with its receipt, and `C3` discards its tainted run to re-gate atop `H1`.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch12_speculative_queue.py`. Do not redraw or relabel; change the generator.
"""

# theme.markers() sets markerWidth=7, viewBox="0 0 10 10", refX=9:
# arrowhead base lies 6.3 pt behind the path endpoint, and tip extends 0.7 pt past it.
ARROW_TIP_EXT = 0.7
ARROW_BASE_BACK = 6.3
MIN_BARE_SHAFT = 12.0
MIN_EDGE_GAP = 0.7


def checked_arrow(
    x1: float,
    y1: float,
    x2: float,
    y2: float,
    *,
    stroke: str = INK,
    sw: float = 1.1,
    dash: str = "",
    marker: str = "arrow",
    target_outer: float | None = None,
    min_shaft: float = MIN_BARE_SHAFT,
) -> str:
    """Emit a straight arrow line after verifying visible bare shaft and target gap."""
    assert sw >= 0.80, f"stroke below 0.80 pt: {sw}"
    length = math.hypot(x2 - x1, y2 - y1)
    bare_shaft = length - ARROW_BASE_BACK
    assert bare_shaft >= min_shaft, (
        f"arrow bare shaft {bare_shaft:.2f} pt < {min_shaft:.2f} pt "
        f"for ({x1:.2f},{y1:.2f}) -> ({x2:.2f},{y2:.2f})"
    )
    if target_outer is not None:
        if abs(y2 - y1) < 1e-6:
            tip = x2 + ARROW_TIP_EXT if x2 > x1 else x2 - ARROW_TIP_EXT
            gap = abs(target_outer - tip)
        else:
            tip = y2 + ARROW_TIP_EXT if y2 > y1 else y2 - ARROW_TIP_EXT
            gap = abs(target_outer - tip)
        assert gap >= MIN_EDGE_GAP - 1e-6, (
            f"arrow tip gap {gap:.2f} pt < {MIN_EDGE_GAP:.2f} pt "
            f"(tip={tip:.2f}, outer={target_outer:.2f})"
        )
    return line(x1, y1, x2, y2, stroke=stroke, sw=sw, dash=dash, marker=marker)


def clip_diag_hatch(
    x: float,
    y: float,
    w: float,
    h: float,
    step: float = 6.0,
    offset_frac: float = 0.45,
    min_seg: float = 1.8,
    stroke: str = GRAY_DARK,
    sw: float = 0.80,
) -> list[str]:
    """Emit analytically clipped 45-degree (/) vector hatch lines inside (x, y, w, h)."""
    assert step >= 5.0, f"hatch step below 5.0 pt: {step}"
    assert sw >= 0.80, f"hatch stroke below 0.80 pt: {sw}"
    out: list[str] = []
    c = step * offset_frac
    while c < w + h:
        x1 = max(0.0, c - h)
        y1 = c - x1
        x2 = min(w, c)
        y2 = c - x2
        if math.hypot(x2 - x1, y2 - y1) >= min_seg:
            out.append(line(x + x1, y + y1, x + x2, y + y2, stroke=stroke, sw=sw))
        c += step
    return out


def icon_check(cx: float, cy: float, scale: float = 1.0, stroke: str = PAPER, sw: float = 1.45) -> str:
    """Crisp vector checkmark centered near (cx, cy)."""
    assert sw >= 0.80
    d = (
        f"M{cx - 3.2 * scale:.2f},{cy + 0.1 * scale:.2f} "
        f"L{cx - 0.9 * scale:.2f},{cy + 2.5 * scale:.2f} "
        f"L{cx + 3.4 * scale:.2f},{cy - 2.4 * scale:.2f}"
    )
    return (
        f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="{sw:.2f}" '
        f'stroke-linecap="round" stroke-linejoin="round"/>'
    )


def icon_x(cx: float, cy: float, r: float = 2.9, stroke: str = INK, sw: float = 1.45) -> str:
    """Crisp vector X mark centered at (cx, cy)."""
    assert sw >= 0.80
    d = (
        f"M{cx - r:.2f},{cy - r:.2f} L{cx + r:.2f},{cy + r:.2f} "
        f"M{cx + r:.2f},{cy - r:.2f} L{cx - r:.2f},{cy + r:.2f}"
    )
    return (
        f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="{sw:.2f}" '
        f'stroke-linecap="round"/>'
    )


def icon_diamond(
    cx: float,
    cy: float,
    r: float = 3.5,
    fill: str = PAPER,
    stroke: str = INK,
    sw: float = 1.00,
) -> str:
    """Hollow (or filled) diamond marker centered at (cx, cy)."""
    assert sw >= 0.80
    d = (
        f"M{cx:.2f},{cy - r:.2f} "
        f"L{cx + r:.2f},{cy:.2f} "
        f"L{cx:.2f},{cy + r:.2f} "
        f"L{cx - r:.2f},{cy:.2f} Z"
    )
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw:.2f}" stroke-linejoin="miter"/>'


def icon_replay(cx: float, cy: float, r: float = 2.9, stroke: str = INK, sw: float = 0.90) -> list[str]:
    """Clockwise circular replay arc with clean symmetric arrowhead tangent at upper right."""
    assert sw >= 0.80
    # Angles in SVG screen coordinates (y downward): sweep 253 deg clockwise from 65 deg to -42 deg.
    a0 = math.radians(65.0)
    a1 = math.radians(-42.0)
    x_start = cx + r * math.cos(a0)
    y_start = cy + r * math.sin(a0)
    x_end = cx + r * math.cos(a1)
    y_end = cy + r * math.sin(a1)
    # Clockwise unit tangent at a1 is (-sin(a1), cos(a1)); outward normal is (cos(a1), sin(a1))
    tx, ty = -math.sin(a1), math.cos(a1)
    nx, ny = math.cos(a1), math.sin(a1)
    ah_len = 2.5
    ah_half = 1.45
    tip_x, tip_y = x_end + tx * (ah_len * 0.55), y_end + ty * (ah_len * 0.55)
    base_x, base_y = x_end - tx * (ah_len * 0.45), y_end - ty * (ah_len * 0.45)
    b1_x, b1_y = base_x + nx * ah_half, base_y + ny * ah_half
    b2_x, b2_y = base_x - nx * ah_half, base_y - ny * ah_half
    arc = (
        f"M{x_start:.2f},{y_start:.2f} "
        f"A{r:.2f},{r:.2f} 0 1,1 {x_end:.2f},{y_end:.2f}"
    )
    tri = f"M{tip_x:.2f},{tip_y:.2f} L{b1_x:.2f},{b1_y:.2f} L{b2_x:.2f},{b2_y:.2f} Z"
    return [
        f'<path d="{arc}" fill="none" stroke="{stroke}" stroke-width="{sw:.2f}" stroke-linecap="round"/>',
        f'<path d="{tri}" fill="{stroke}" stroke="none"/>',
    ]


def dot(cx: float, cy: float, r: float = 2.0, fill: str = INK) -> str:
    """Solid unstroked junction dot."""
    return f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{fill}" stroke="none"/>'


def band_shell(
    x: float,
    y: float,
    w: float,
    h: float,
    step_label: str,
    title_label: str,
    note_label: str,
    hdr_h: float = 20.0,
) -> list[str]:
    """Draw a tinted step band with an inverted Step badge and header strip."""
    tag_w = 46.0
    bl = y + 13.0
    return [
        rect(x, y, w, h, fill=TINT, stroke=GRAY_DARK, sw=0.85),
        rect(x + tag_w, y, w - tag_w, hdr_h, fill=PAPER, stroke=INK, sw=0.85),
        rect(x, y, tag_w, hdr_h, fill=INK, stroke=INK, sw=0.85),
        text(x + tag_w / 2.0, bl, step_label, size=8.2, weight="bold", fill=PAPER, anchor="middle"),
        text(x + tag_w + 8.0, bl, title_label, size=8.8, weight="bold", fill=INK, anchor="start"),
        text(x + w - 8.0, bl, note_label, size=8.0, style="italic", fill=GRAY_DARK, anchor="end"),
    ]


def draw() -> str:
    W = TEXT_WIDTH_IN * PT_PER_IN  # 367.2 pt (5.10 in)
    H = 460.0  # 6.39 in (well below 545.0 pt ceiling with caption on 7 x 10 in page)
    mx = 3.6
    cw = W - 2.0 * mx  # 360.0 pt
    right = W - mx  # 363.6 pt

    body: list[str] = [
        # Opaque white backdrop required for print safety
        rect(0, 0, W, H, fill=PAPER, stroke="none", sw=0),
        # Title block (house style)
        text(mx, 14.5, HEADING, size=10.5, weight="bold", fill=INK, anchor="start"),
        text(mx, 26.2, SUBTITLE, size=8.1, fill=GRAY_DARK, anchor="start"),
        line(mx, 32.8, right, 32.8, stroke=INK, sw=0.90),
    ]

    # =========================================================================
    # BAND A — Step 1: speculate in parallel
    # =========================================================================
    ba_y = 41.0
    ba_h = 179.0
    ba_bot = ba_y + ba_h  # 220.0
    body.extend(
        band_shell(
            mx,
            ba_y,
            cw,
            ba_h,
            "Step 1",
            "Speculate in parallel",
            "Three provisional runs launch together",
        )
    )

    # Vertical positions of the three parallel gate-lane cards
    card_x = 160.0
    card_w = 194.6  # ends at 354.6 (9.0 pt inside right band border 363.6)
    card_h = 34.0
    l1_y = 72.0
    l2_y = 117.0
    l3_y = 176.0  # 25.0 pt gap beneath Lane 2 bottom (151.0) for dotted invalidation arrow
    l1_cy = l1_y + card_h / 2.0  # 89.0
    l2_cy = l2_y + card_h / 2.0  # 134.0
    l3_cy = l3_y + card_h / 2.0  # 193.0

    # Left column: Base head H0 centered on Lane 2
    h0_x = 12.0
    h0_w = 64.0
    h0_h = 46.0
    h0_y = l2_cy - h0_h / 2.0  # 111.0
    h0_hdr = 15.0
    h0_sw = 1.25
    h0_cx = h0_x + h0_w / 2.0
    body.extend(
        [
            rect(h0_x, h0_y, h0_w, h0_h, fill=PAPER, stroke="none", sw=0),
            rect(h0_x, h0_y, h0_w, h0_hdr, fill=GRAY_LIGHT, stroke="none", sw=0),
            line(h0_x, h0_y + h0_hdr, h0_x + h0_w, h0_y + h0_hdr, stroke=INK, sw=0.80),
            rect(h0_x, h0_y, h0_w, h0_h, fill="none", stroke=INK, sw=h0_sw),
            text(h0_cx, h0_y + 10.4, "Base head", size=8.0, weight="bold", fill=INK, anchor="middle"),
            text(h0_cx, h0_y + 29.8, "H0", size=10.5, weight="bold", fill=INK, anchor="middle"),
            text(h0_cx, h0_y + 40.8, "main branch", size=8.0, fill=GRAY_DARK, anchor="middle"),
        ]
    )

    # Left column: Queued order card beneath H0 (solid thin border; dashed reserved for failure)
    q_x = h0_x
    q_w = h0_w
    q_h = 37.0
    q_y = 173.0
    body.extend(
        [
            rect(q_x, q_y, q_w, q_h, fill=PAPER, stroke=GRAY_DARK, sw=0.80),
            text(q_x + q_w / 2.0, q_y + 11.8, "Queued order", size=8.0, fill=GRAY_DARK, anchor="middle"),
        ]
    )
    chip_w = 17.5
    chip_h = 14.5
    chip_gap = 2.5
    chip_x0 = q_x + (q_w - (3.0 * chip_w + 2.0 * chip_gap)) / 2.0
    chip_y = q_y + 17.2
    for idx, cid in enumerate(("C1", "C2", "C3")):
        cx_chip = chip_x0 + idx * (chip_w + chip_gap)
        body.append(rect(cx_chip, chip_y, chip_w, chip_h, fill=TINT, stroke=INK, sw=0.80))
        body.append(text(cx_chip + chip_w / 2.0, chip_y + 10.1, cid, size=8.0, weight="bold", fill=INK, anchor="middle"))

    # Dispatch payload and actor/owner annotation facing the fan-out distribution bus
    x_bus = 99.0
    body.extend(
        [
            text(x_bus - 6.5, 76.5, "Provisional tree", size=8.0, weight="bold", fill=INK, anchor="end"),
            text(x_bus - 6.5, 86.6, "queue controller", size=8.0, style="italic", fill=GRAY_DARK, anchor="end"),
            text(x_bus - 6.5, 96.6, "to gate runner", size=8.0, style="italic", fill=GRAY_DARK, anchor="end"),
        ]
    )

    # Orthogonal fan-out bus from H0 right outer edge to the three gate lanes
    body.append(line(h0_x + h0_w + h0_sw / 2.0, l2_cy, x_bus, l2_cy, stroke=INK, sw=1.10))
    body.append(
        f'<path d="M{x_bus:.2f},{l1_cy:.2f} L{x_bus:.2f},{l3_cy:.2f}" fill="none" '
        f'stroke="{INK}" stroke-width="1.10" stroke-linecap="square"/>'
    )
    body.append(dot(x_bus, l2_cy, r=2.1, fill=INK))

    # Align all three arrowhead endpoints for crisp vertical alignment (>= 0.75 pt clear of thickest outer border)
    branch_x2 = card_x - 1.70 / 2.0 - ARROW_TIP_EXT - 0.75  # 157.70
    lane_meta = [
        (l1_cy, "Lane 1", card_x - 1.40 / 2.0),
        (l2_cy, "Lane 2", card_x - 1.70 / 2.0),
        (l3_cy, "Lane 3", card_x - 1.05 / 2.0),
    ]
    lbl_x = (x_bus + branch_x2 - ARROW_BASE_BACK) / 2.0  # centered on visible bare shaft
    for lcy, lane_lbl, outer_left in lane_meta:
        body.append(
            checked_arrow(
                x_bus,
                lcy,
                branch_x2,
                lcy,
                stroke=INK,
                sw=1.10,
                marker="arrow",
                target_outer=outer_left,
            )
        )
        body.append(text(lbl_x, lcy - 4.4, lane_lbl, size=8.0, weight="bold", fill=INK, anchor="middle"))

    # Lane 1 card: H0 + C1 -> PASS (solid bold ink border + accent left rail + inverted check pill)
    rail_w = 5.5
    body.extend(
        [
            rect(card_x, l1_y, card_w, card_h, fill=PAPER, stroke="none", sw=0),
            rect(card_x, l1_y, rail_w, card_h, fill=ACCENT, stroke="none", sw=0),
            line(card_x + rail_w, l1_y, card_x + rail_w, l1_y + card_h, stroke=INK, sw=0.80),
            rect(card_x, l1_y, card_w, card_h, fill="none", stroke=INK, sw=1.40),
            text(card_x + 12.0, l1_y + 13.8, "H0 + C1", size=9.0, weight="bold", fill=INK, anchor="start"),
            text(card_x + 12.0, l1_y + 25.6, "Clean prefix, ready", size=8.0, fill=GRAY_DARK, anchor="start"),
            # Inverted accent PASS badge
            rect(294.6, l1_y + 7.5, 52.8, 19.0, fill=ACCENT, stroke=INK, sw=0.90, rx=2.0),
            icon_check(307.0, l1_cy, scale=0.98, stroke=PAPER, sw=1.50),
            text(315.4, l1_cy + 2.8, "PASS", size=8.0, weight="bold", fill=PAPER, anchor="start"),
        ]
    )

    # Lane 2 card: H0 + C1 + C2 -> FAIL (heavy black dashed border + white high-contrast X pill)
    body.extend(
        [
            rect(card_x, l2_y, card_w, card_h, fill=PAPER, stroke="none", sw=0),
            rect(card_x, l2_y, card_w, card_h, fill="none", stroke=INK, sw=1.70, dash="5.5,2.8"),
            text(card_x + 12.0, l2_y + 13.8, "H0 + C1 + C2", size=9.0, weight="bold", fill=INK, anchor="start"),
            text(card_x + 12.0, l2_y + 25.6, "Gate check fails on C2", size=8.0, fill=INK, anchor="start"),
            # High-contrast ink-outlined FAIL badge
            rect(294.6, l2_y + 7.5, 52.8, 19.0, fill=PAPER, stroke=INK, sw=1.30, rx=2.0),
            icon_x(307.6, l2_cy, r=2.8, stroke=INK, sw=1.50),
            text(316.4, l2_cy + 2.8, "FAIL", size=8.0, weight="bold", fill=INK, anchor="start"),
        ]
    )

    # Dotted downward invalidation arrow aligned directly beneath C2 in Lane 2 -> Lane 3
    inv_x = 224.5
    inv_y1 = l2_y + card_h + 0.85  # clear of Lane 2 outer dashed stroke (151.85)
    inv_y2 = l3_y - 1.05 / 2.0 - ARROW_TIP_EXT - 0.80  # tip 0.80 pt clear of Lane 3 outer top
    body.extend(
        [
            checked_arrow(
                inv_x,
                inv_y1,
                inv_x,
                inv_y2,
                stroke=INK,
                sw=1.00,
                dash="1.6,2.2",
                marker="arrow",
                target_outer=l3_y - 1.05 / 2.0,
            ),
            text(inv_x + 7.5, l2_y + card_h + 10.6, "C2 fail status", size=8.0, weight="bold", fill=INK, anchor="start"),
            text(
                inv_x + 7.5,
                l2_y + card_h + 20.1,
                "controller marks tainted",
                size=8.0,
                style="italic",
                fill=GRAY_DARK,
                anchor="start",
            ),
        ]
    )

    # Lane 3 card: H0 + C1 + C2 + C3 -> Invalidated (45-deg vector hatch + PAPER text knockout + hollow diamond pill)
    body.append(rect(card_x, l3_y, card_w, card_h, fill=PAPER, stroke="none", sw=0))
    body.extend(
        clip_diag_hatch(
            card_x,
            l3_y,
            card_w,
            card_h,
            step=6.0,
            offset_frac=0.45,
            min_seg=1.8,
            stroke=GRAY_DARK,
            sw=0.80,
        )
    )
    body.extend(
        [
            # Opaque PAPER knockout panel behind left label block so text never fights hatching
            rect(card_x + 8.5, l3_y + 3.6, 86.5, card_h - 7.2, fill=PAPER, stroke="none", sw=0),
            text(card_x + 12.5, l3_y + 13.8, "H0 + C1 + C2 + C3", size=8.5, weight="bold", fill=INK, anchor="start"),
            text(card_x + 12.5, l3_y + 25.4, "Tainted by C2, discard", size=8.0, fill=GRAY_DARK, anchor="start"),
            # Outlined white Invalidated badge with hollow diamond icon
            rect(277.0, l3_y + 7.5, 70.4, 19.0, fill=PAPER, stroke=INK, sw=0.95, rx=2.0),
            icon_diamond(286.8, l3_cy, r=3.5, fill=PAPER, stroke=INK, sw=1.05),
            text(294.4, l3_cy + 2.8, "Invalidated", size=8.0, weight="bold", fill=INK, anchor="start"),
            # Crisp outer frame drawn last so hatch line endpoints sit inside the border
            rect(card_x, l3_y, card_w, card_h, fill="none", stroke=GRAY_DARK, sw=1.05),
        ]
    )

    # =========================================================================
    # INTER-BAND TRANSITION — Step 1 outcomes -> Step 2
    # =========================================================================
    bb_y = 244.0
    trans_x = 180.0
    trans_y1 = ba_bot + 0.45
    trans_y2 = bb_y - 0.85 / 2.0 - ARROW_TIP_EXT - 0.80
    body.extend(
        [
            checked_arrow(
                trans_x,
                trans_y1,
                trans_x,
                trans_y2,
                stroke=INK,
                sw=1.15,
                marker="arrow",
                target_outer=bb_y - 0.85 / 2.0,
            ),
            text(trans_x - 8.5, ba_bot + 14.2, "Step 1 outcomes", size=8.0, weight="bold", fill=INK, anchor="end"),
            text(
                trans_x + 8.5,
                ba_bot + 14.2,
                "gate runner to queue controller",
                size=8.0,
                style="italic",
                fill=GRAY_DARK,
                anchor="start",
            ),
        ]
    )

    # =========================================================================
    # BAND B — Step 2: merge, evict, and replay
    # =========================================================================
    bb_h = 167.0
    body.extend(
        band_shell(
            mx,
            bb_y,
            cw,
            bb_h,
            "Step 2",
            "Merge, evict, and replay",
            "Exact-head order preserved",
        )
    )

    row_cy = 303.0
    box_h = 54.0
    box_y = row_cy - box_h / 2.0  # 276.0

    # Prior base head H0 (receded frame compared with focal H1)
    p0_x = 12.0
    p0_w = 42.0
    p0_h = 38.0
    p0_y = row_cy - p0_h / 2.0  # 284.0
    p0_cx = p0_x + p0_w / 2.0
    body.extend(
        [
            rect(p0_x, p0_y, p0_w, p0_h, fill=PAPER, stroke=GRAY_DARK, sw=1.00),
            text(p0_cx, p0_y + 14.5, "Prior", size=8.0, fill=GRAY_DARK, anchor="middle"),
            text(p0_cx, p0_y + 28.0, "H0", size=9.8, weight="bold", fill=INK, anchor="middle"),
        ]
    )

    # Focal new mainline head H1 = H0 + C1 (double border + inverted accent header)
    h1_x = 122.0
    h1_w = 78.0
    h1_cx = h1_x + h1_w / 2.0
    h1_sw = 1.40
    ins = 2.4
    h1_hdr = 16.5
    body.extend(
        [
            rect(h1_x, box_y, h1_w, box_h, fill=PAPER, stroke=INK, sw=h1_sw),
            rect(h1_x + ins, box_y + ins, h1_w - 2.0 * ins, box_h - 2.0 * ins, fill=PAPER, stroke="none", sw=0),
            rect(h1_x + ins, box_y + ins, h1_w - 2.0 * ins, h1_hdr, fill=ACCENT, stroke="none", sw=0),
            line(
                h1_x + ins,
                box_y + ins + h1_hdr,
                h1_x + h1_w - ins,
                box_y + ins + h1_hdr,
                stroke=INK,
                sw=0.80,
            ),
            rect(h1_x + ins, box_y + ins, h1_w - 2.0 * ins, box_h - 2.0 * ins, fill="none", stroke=ACCENT, sw=0.85),
            icon_check(h1_x + 14.0, box_y + ins + h1_hdr / 2.0, scale=0.80, stroke=PAPER, sw=1.35),
            text(h1_x + 20.2, box_y + ins + 11.2, "H1: new head", size=8.0, weight="bold", fill=PAPER, anchor="start"),
            text(h1_cx, box_y + 32.8, "H0 + C1", size=9.2, weight="bold", fill=INK, anchor="middle"),
            text(h1_cx, box_y + 44.2, "C1 merged", size=8.0, fill=GRAY_DARK, anchor="middle"),
        ]
    )

    # Heavy solid mainline advance arrow: H0 -> H1
    adv_x1 = p0_x + p0_w + 0.50
    adv_x2 = h1_x - h1_sw / 2.0 - ARROW_TIP_EXT - 0.85
    adv_mid = (adv_x1 + adv_x2) / 2.0
    body.extend(
        [
            checked_arrow(
                adv_x1,
                row_cy,
                adv_x2,
                row_cy,
                stroke=ACCENT,
                sw=1.65,
                marker="arrow-accent",
                target_outer=h1_x - h1_sw / 2.0,
            ),
            text(adv_mid, row_cy - 14.5, "H0 + C1 tree", size=8.0, weight="bold", fill=INK, anchor="middle"),
            text(adv_mid, row_cy - 5.2, "merged head", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"),
            text(adv_mid, row_cy + 12.2, "controller", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"),
            text(adv_mid, row_cy + 21.5, "advances head", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"),
        ]
    )

    # Lane 3 replay card: H1 + C3 (thick accent border + tinted header + vector replay icon)
    rep_x = 270.0
    rep_w = 84.6  # ends at 354.6, flush with Band A cards
    rep_cx = rep_x + rep_w / 2.0
    rep_sw = 1.65
    rep_hdr = 15.8
    body.extend(
        [
            rect(rep_x, box_y, rep_w, box_h, fill=PAPER, stroke="none", sw=0),
            rect(rep_x, box_y, rep_w, rep_hdr, fill=TINT, stroke="none", sw=0),
            line(rep_x, box_y + rep_hdr, rep_x + rep_w, box_y + rep_hdr, stroke=ACCENT, sw=0.85),
            rect(rep_x, box_y, rep_w, box_h, fill="none", stroke=ACCENT, sw=rep_sw),
            *icon_replay(rep_x + 12.2, box_y + rep_hdr / 2.0 + 0.2, r=2.9, stroke=INK, sw=0.95),
            text(rep_x + 19.2, box_y + 10.9, "Lane 3 replay", size=8.0, weight="bold", fill=INK, anchor="start"),
            text(rep_cx, box_y + 29.2, "H1 + C3", size=9.2, weight="bold", fill=INK, anchor="middle"),
            text(rep_cx, box_y + 39.6, "Re-gated at", size=8.0, fill=GRAY_DARK, anchor="middle"),
            text(rep_cx, box_y + 48.8, "exact head", size=8.0, fill=GRAY_DARK, anchor="middle"),
        ]
    )

    # Forward replay arrow: H1 -> H1 + C3 (passing the C2 eviction fork cleanly)
    fork_x = 226.0
    fwd_x1 = h1_x + h1_w + h1_sw / 2.0
    fwd_x2 = rep_x - rep_sw / 2.0 - ARROW_TIP_EXT - 0.85
    fwd_mid = (fwd_x1 + fwd_x2) / 2.0
    assert fork_x - fwd_x1 >= MIN_BARE_SHAFT, "pre-fork horizontal segment below 12 pt"
    body.extend(
        [
            line(fwd_x1, row_cy, fork_x, row_cy, stroke=INK, sw=1.15),
            checked_arrow(
                fork_x,
                row_cy,
                fwd_x2,
                row_cy,
                stroke=INK,
                sw=1.15,
                marker="arrow",
                target_outer=rep_x - rep_sw / 2.0,
            ),
            dot(fork_x, row_cy, r=2.1, fill=INK),
            text(fwd_mid, box_y + 2.4, "Clean tree", size=8.0, weight="bold", fill=INK, anchor="middle"),
            text(fwd_mid, box_y + 11.7, "controller to", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"),
            text(fwd_mid, box_y + 20.9, "gate runner", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"),
            text((fork_x + rep_x) / 2.0 - 0.5, row_cy + 12.2, "C3 kept", size=8.0, fill=INK, anchor="middle"),
        ]
    )

    # Downward dashed eviction arrow for failing C2 -> isolated removal card
    ev_w = 136.0
    ev_h = 31.0
    ev_x = fork_x - ev_w / 2.0  # 158.0..294.0, centered squarely on fork_x = 226.0
    ev_y = 371.0  # bottom 402.0 (9.0 pt inside Band B bottom 411.0)
    ev_sw = 1.70
    ev_cy = ev_y + ev_h / 2.0
    ev_y1 = row_cy + 2.1
    ev_y2 = ev_y - ev_sw / 2.0 - ARROW_TIP_EXT - 0.85
    body.extend(
        [
            checked_arrow(
                fork_x,
                ev_y1,
                fork_x,
                ev_y2,
                stroke=INK,
                sw=1.30,
                dash="4.8,2.6",
                marker="arrow",
                target_outer=ev_y - ev_sw / 2.0,
            ),
            # Left context cue (clears H1 bottom 330.0)
            text(fork_x - 7.5, 344.2, "C2 failed", size=8.0, style="italic", fill=GRAY_DARK, anchor="end"),
            text(fork_x - 7.5, 353.8, "in Lane 2", size=8.0, style="italic", fill=GRAY_DARK, anchor="end"),
            # Right eviction payload and actor/owner label
            text(fork_x + 7.5, 341.0, "Evicted with", size=8.0, weight="bold", fill=INK, anchor="start"),
            text(fork_x + 7.5, 350.4, "failure receipt", size=8.0, weight="bold", fill=INK, anchor="start"),
            text(
                fork_x + 7.5,
                360.0,
                "controller to submitter",
                size=8.0,
                style="italic",
                fill=GRAY_DARK,
                anchor="start",
            ),
            # Evicted C2 target card (heavy dashed ink border matching Lane 2)
            rect(ev_x, ev_y, ev_w, ev_h, fill=PAPER, stroke="none", sw=0),
            rect(ev_x, ev_y, ev_w, ev_h, fill="none", stroke=INK, sw=ev_sw, dash="5.5,2.8"),
            rect(ev_x + 11.5, ev_cy - 7.5, 15.0, 15.0, fill=PAPER, stroke=INK, sw=1.20, rx=1.8),
            icon_x(ev_x + 19.0, ev_cy, r=2.9, stroke=INK, sw=1.45),
            text(ev_x + 33.5, ev_y + 12.6, "C2 removed from queue", size=8.5, weight="bold", fill=INK, anchor="start"),
            text(ev_x + 33.5, ev_y + 24.0, "Receipt sent to submitter", size=8.0, fill=GRAY_DARK, anchor="start"),
        ]
    )

    # Lower-left compact queue-state summary card mirroring Band A's Queued order widget
    sum_x = 12.0
    sum_w = 104.0
    sum_h = 56.0
    sum_y = 346.0  # bottom 402.0, flush with evicted C2 card
    sum_hdr = 15.0
    body.extend(
        [
            rect(sum_x, sum_y, sum_w, sum_h, fill=PAPER, stroke="none", sw=0),
            rect(sum_x, sum_y, sum_w, sum_hdr, fill=GRAY_LIGHT, stroke="none", sw=0),
            line(sum_x, sum_y + sum_hdr, sum_x + sum_w, sum_y + sum_hdr, stroke=INK, sw=0.80),
            rect(sum_x, sum_y, sum_w, sum_h, fill="none", stroke=GRAY_DARK, sw=0.85),
            text(sum_x + sum_w / 2.0, sum_y + 10.4, "After Step 2", size=8.0, weight="bold", fill=INK, anchor="middle"),
            # Row 1: C1 merged
            rect(sum_x + 8.5, sum_y + 20.0, 9.0, 9.0, fill=ACCENT, stroke=INK, sw=0.80, rx=1.2),
            icon_check(sum_x + 13.0, sum_y + 24.5, scale=0.68, stroke=PAPER, sw=1.25),
            text(sum_x + 23.0, sum_y + 27.3, "C1: merged to H1", size=8.0, fill=INK, anchor="start"),
            # Row 2: C2 evicted
            rect(sum_x + 8.5, sum_y + 32.5, 9.0, 9.0, fill=PAPER, stroke=INK, sw=1.05, dash="2.4,1.2", rx=1.2),
            icon_x(sum_x + 13.0, sum_y + 37.0, r=2.1, stroke=INK, sw=1.15),
            text(sum_x + 23.0, sum_y + 39.8, "C2: evicted alone", size=8.0, fill=INK, anchor="start"),
            # Row 3: C3 replayed
            *icon_replay(sum_x + 13.0, sum_y + 49.0, r=2.7, stroke=INK, sw=0.90),
            text(sum_x + 23.0, sum_y + 51.8, "C3: replayed on H1", size=8.0, fill=INK, anchor="start"),
        ]
    )

    # =========================================================================
    # LEGEND BAR — monochrome-redundant encoding key
    # =========================================================================
    leg_y = 419.0
    leg_h = 22.0
    leg_cy = leg_y + leg_h / 2.0  # 430.0
    leg_bl = leg_cy + 2.8
    sw_s = 10.0
    sw_y = leg_cy - sw_s / 2.0
    body.append(rect(mx, leg_y, cw, leg_h, fill=PAPER, stroke=GRAY_LIGHT, sw=0.85))

    # Key 1: Pass / merged
    k1_x = 15.5
    body.extend(
        [
            rect(k1_x, sw_y, sw_s, sw_s, fill=ACCENT, stroke=INK, sw=0.85, rx=1.2),
            icon_check(k1_x + sw_s / 2.0, leg_cy, scale=0.72, stroke=PAPER, sw=1.30),
            text(k1_x + sw_s + 4.5, leg_bl, "Pass / merged", size=8.0, fill=INK, anchor="start"),
        ]
    )

    # Key 2: Fail / evicted
    k2_x = 102.0
    body.extend(
        [
            rect(k2_x, sw_y, sw_s, sw_s, fill=PAPER, stroke=INK, sw=1.30, dash="3.0,1.5", rx=1.2),
            icon_x(k2_x + sw_s / 2.0, leg_cy, r=2.3, stroke=INK, sw=1.25),
            text(k2_x + sw_s + 4.5, leg_bl, "Fail / evicted", size=8.0, fill=INK, anchor="start"),
        ]
    )

    # Key 3: Invalidated (45-deg vector hatch + hollow diamond)
    k3_x = 187.0
    body.append(rect(k3_x, sw_y, sw_s, sw_s, fill=PAPER, stroke="none", sw=0))
    body.extend(
        clip_diag_hatch(
            k3_x,
            sw_y,
            sw_s,
            sw_s,
            step=5.0,
            offset_frac=0.80,
            min_seg=2.0,
            stroke=GRAY_DARK,
            sw=0.80,
        )
    )
    body.extend(
        [
            rect(k3_x, sw_y, sw_s, sw_s, fill="none", stroke=GRAY_DARK, sw=0.90),
            icon_diamond(k3_x + sw_s + 7.2, leg_cy, r=3.4, fill=PAPER, stroke=INK, sw=1.00),
            text(k3_x + sw_s + 14.4, leg_bl, "Invalidated", size=8.0, fill=INK, anchor="start"),
        ]
    )

    # Key 4: Re-gated replay
    k4_x = 276.0
    body.extend(
        [
            rect(k4_x, sw_y, sw_s, sw_s, fill=PAPER, stroke="none", sw=0),
            rect(k4_x, sw_y, sw_s, 3.6, fill=TINT, stroke="none", sw=0),
            rect(k4_x, sw_y, sw_s, sw_s, fill="none", stroke=ACCENT, sw=1.45),
            *icon_replay(k4_x + sw_s + 7.2, leg_cy + 0.1, r=2.8, stroke=INK, sw=0.90),
            text(k4_x + sw_s + 14.4, leg_bl, "Re-gated replay", size=8.0, fill=INK, anchor="start"),
        ]
    )

    # =========================================================================
    # FOOTER NOTE (zero ledger IDs, zero em dashes)
    # =========================================================================
    body.append(
        text(
            mx,
            453.5,
            "Conceptual diagram: generic base H0 and changes C1, C2, and C3. Dashed lines mark failure.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    return svg(W, H, body, TITLE, ALT)


def main() -> int:
    dest = FIGURES / "ch12" / "fig-12-3-speculative-queue"
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    src.write_text(draw(), encoding="utf-8")
    finish(src)
    dest.with_name(dest.name + ".spec.md").write_text(
        SPEC.format(title=TITLE, caption=CAPTION, alt=ALT),
        encoding="utf-8",
    )
    print(f"ch12_speculative_queue: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
