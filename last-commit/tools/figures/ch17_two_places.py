#!/usr/bin/env python3
"""Draw Figure 17-2: Two places to put a search.

Pure-vector, Amazon KDP monochrome-safe two-row architectural comparison
diagram for Chapter 17 (Section 17.1, Two Places to Put a Search; 17.1.2 and
17.1.3), built strictly on tools/figures/theme.py (zero raster images, zero em
dashes, every non-zero stroke >= 0.85 pt, every label >= 8.0 pt in Linux
Biolinum O).

Conceptual teaching diagram (data: none): contrasts iterative run-time search
paid on every task (top row, Row A) with offline search across a task family or
canon amortized in training and distilled into frozen weights so each new
problem emits a single first artifact at run time (bottom row, Row B). Both
rows terminate at vertically aligned, identical double-bordered Verification
Gate boxes linked by a shared-gate alignment spine.

    python3 tools/figures/ch17_two_places.py
"""

from __future__ import annotations

import math
import sys
from pathlib import Path
from xml.sax.saxutils import escape

sys.path.insert(0, str(Path(__file__).resolve().parent))

from theme import (  # noqa: E402
    ACCENT,
    FIGURES,
    FONT,
    GRAY_DARK,
    GRAY_LIGHT,
    INK,
    MIN_PT,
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

W = round(TEXT_WIDTH_IN * PT_PER_IN, 1)  # 367.2 pt (5.10 in printed text width)
H = 388.0  # comfortably <= 545.0 pt so figure + caption fit one 7 x 10 in page

FIG_ID = "fig-17-2"
SLUG = "fig-17-2-two-places-search"
TITLE = "Two places to put a search"
SUBTITLE = "Moving exploration into training changes when you pay, not whether the gate runs"

CAPTION = (
    "Figure 17-2. Two locations for a search loop: executed per task at run time "
    "in the top row, or run offline during training to emit a single first artifact "
    "before the same gate in the bottom row."
)

ALT = (
    "Two stacked horizontal flow diagrams sharing vertically aligned artifact and "
    "Gate columns on the far right, titled Two places to put a search with a dashed "
    "Conceptual model badge at top right and subtitle Moving exploration into "
    "training changes when you pay, not whether the gate runs. "
    "The top band, framed in a dashed black border and tagged Run time, A. Search "
    "in the loop, variable work paid on every task, runs left to right along a "
    "straight flow: a Problem box labeled 1 task sends a solid black arrow into a "
    "dashed white search-loop container holding Propose pointing right by solid "
    "arrow to Evaluate, with two dashed black rounded elbow arrows carrying open "
    "white triangular heads routing down and left from Evaluate into a dashed gray "
    "Revise box and left and up back into Propose. Text inside the bottom of the "
    "dashed container reads k passes, cost c_loop per task. A solid black arrow "
    "exits Evaluate to a box labeled Selected artifact, captioned best of k beneath, "
    "and continues by solid black arrow to a double-bordered tinted box labeled "
    "Gate, Verification. "
    "A light gray horizontal hairline separates the two bands, crossed on the far "
    "right by a vertical dotted dark gray alignment rail anchored with small black "
    "squares between the two Gate boxes and carrying a white rounded pill labeled "
    "Same gate. "
    "The bottom band splits along a bold vertical dotted black line labeled Deploy "
    "in a small white pill straddling its top edge. Left of the dotted line, a "
    "light gray tinted zone with a solid dark gray border and a narrow left strip "
    "of 45-degree diagonal hatching carries an inverted black badge labeled B. "
    "Offline training beside the italic note paid once. Inside this zone, a Task "
    "family box captioned many tasks feeds right by solid black arrow into a dashed "
    "white box carrying a circular loop arrow icon and text Search loop in training. "
    "A downward solid black arrow labeled distill connects the training search loop "
    "to a focal dark teal box with a heavy black outer border, a crisp inner white "
    "rule, and white bold text reading Frozen weights. At the lower left under a "
    "short gray rule sits left-aligned text reading Fixed cost, C_train, training "
    "or canon. "
    "Right of the dotted Deploy boundary, a pure white zone with a solid black "
    "border carries a solid-framed Run time badge beside the italic note 1 forward "
    "pass, no loop. A New problem box sends a vertical solid black arrow labeled "
    "1 task down to a small dark teal black-rimmed circular junction marked with a "
    "white plus sign, where a thick solid teal arrow enters horizontally from "
    "Frozen weights across a white break in the dotted boundary. From that junction, "
    "one thick solid teal forward arrow labeled 1 pass above and cost c_shot below "
    "runs right to a First artifact box with a thin top teal accent bar, captioned "
    "first try above and aligned "
    "directly beneath Selected artifact. A solid black arrow then carries First "
    "artifact into the second identical double-bordered Gate, Verification box. "
    "Below both bands, a tinted takeaway strip with a solid black left anchor bar "
    "summarizes two lines: When you pay states that the run-time loop pays c_loop "
    "on every task while offline search pays C_train once then c_shot per task; "
    "What stays fixed states that neither route removes the downstream Verification "
    "gate, shifting when search runs rather than whether outputs are checked. "
    "A single-row four-item legend distinguishes iterative loop dashed arrow with "
    "open head, single pass thick solid teal arrow, deploy boundary dotted line, "
    "and shared gate double-bordered box, above an italic footer noting Conceptual "
    "teaching diagram: illustrative cost terms only, no measured rates."
)

SPEC = """# Figure 17-2: {title}

- **Figure ID:** {fig_id} (`figures/ch17/{slug}.svg`)
- **Title:** {title}
- **Kind:** Two-row architectural comparison diagram (horizontal flow comparison with shared vertically aligned right-hand Verification gate; horizontal sentence-case labels throughout)
- **Section:** 17.1 Two Places to Put a Search (`17.1.2` In the Weights, at Training Time; `17.1.3` Amortization)
- **Purpose:** Contrast run-time iterative search (variable cost `c_loop` paid on every task across `k` passes) with offline search across a task family or canon distilled into frozen weights (fixed upfront cost `C_train` paid once, emitting one first artifact at unit cost `c_shot` per task), showing that the exact same downstream Verification gate governs both routes.
- **Data:** none (data-free conceptual teaching diagram; symbolic cost terms `k`, `c_loop`, `C_train`, and `c_shot` carry no empirical values, no measured rates, and no ledger IDs)
- **Elements:** Opaque white `367.2 x 388.0 pt` backdrop (`stroke="none"`); header containing bold `10.5 pt` sentence-case title `Two places to put a search`, top-right dashed monochrome pill `Conceptual model`, `8.0 pt` muted subtitle `Moving exploration into training changes when you pay, not whether the gate runs`, and a full-width `1.15 pt` solid ink divider rule (`y = 36.8 pt`). **Row A (top band, `y = 44.0` to `165.0 pt`, `PAPER` fill, `0.95 pt` dashed ink outer frame):** dashed `Run time` badge, bold label `A. Search in the loop`, and italic gloss `variable work, paid on every task`; straight main flow at `y = 88.5 pt` linking `Problem` (`1 task`) via solid `1.10 pt` ink filled-head arrow (bare shaft `14.8 pt`) piercing a white knockout into a dashed white loop frame (`1.10 pt` ink, `x = 73.0..212.0 pt`) holding `Propose` pointing right (bare shaft `16.3 pt`) to tinted `Evaluate`, paired with two `1.20 pt` dashed ink rounded elbow return arrows carrying open white-filled triangular heads (each leg `>= 13.7 pt`, continuous bare shaft `>= 40 pt`) looping down-left from `Evaluate` to dashed-bordered `Revise` and left-up back to `Propose`, with footer line `k passes, cost c_loop per task`. A solid `1.10 pt` ink arrow exits `Evaluate` across a white knockout (bare shaft `18.8 pt`) to `Selected artifact` (captioned `best of k` below), which connects by solid arrow (bare shaft `14.1 pt`) to the double-bordered `Gate` / `Verification` box (`1.45 pt` ink outer frame, `1.55 pt` white channel, `0.85 pt` ink inner frame, `TINT` inner fill, `x = 301.0..355.0 pt`). **Inter-row divider (`y = 177.5 pt`):** `0.90 pt` light-gray horizontal hairline crossed on the right at `x = 328.0 pt` by a vertical `0.95 pt` dotted dark-gray alignment spine anchored with small filled ink squares between both `Gate` boxes and broken cleanly behind a bordered white pill `Same gate`. **Row B (bottom band, `y = 190.0` to `321.0 pt`):** split vertically at `x = 152.0 pt` by a `1.55 pt` dotted ink deploy boundary topped with a straddling dotted-border white pill `Deploy`. Left zone (`Offline training`, `x = 6.0..152.0 pt`) encodes offline amortization redundantly with `TINT` fill, a solid `1.00 pt` dark-gray border, an analytically clipped `6.0 pt` left stripe of 45-degree diagonal hatching (`step = 5.4 pt`, `sw = 0.85 pt`), an inverted solid black pill `B. Offline training`, and italic `paid once`; inside, `Task family` (`many tasks`) connects right by solid arrow (bare shaft `14.4 pt`) to a dashed white `Search loop in training` box containing a single 280-degree vector circular loop arrow icon (bare arc `21.0 pt`), then downward by solid arrow labeled `distill` (bare shaft `13.5 pt`) into the focal `Frozen weights` node (solid accent fill, heavy `1.65 pt` ink outer frame, crisp `0.85 pt` inner white frame, bold white text), while the lower-left slot beneath a short gray rule prints left-aligned `Fixed cost`, `C_train`, `training or canon`. Right zone (`Run time`, `x = 152.0..361.2 pt`) uses `PAPER` fill and a solid `1.00 pt` ink border with solid-bordered badge `Run time` and italic `1 forward pass, no loop`; `New problem` sends a vertical solid `1.05 pt` ink arrow labeled `1 task` (bare shaft `28.9 pt`) down into a circular accent black-rimmed junction marked with a white plus sign (`cx = 181.5, cy = 295.0 pt`), met from the left across a flush tint-and-white break in the dotted deploy boundary by a thick `1.90 pt` solid accent arrow from `Frozen weights` (bare shaft `23.3 pt`). One thick `1.95 pt` solid accent hero arrow (bare shaft `36.2 pt`) labeled bold `1 pass` above and italic `cost c_shot` below links the junction to `First artifact` (bearing a subtle inner top accent bar, captioned `first try` above, and vertically aligned directly under Row A's `Selected artifact`), feeding by solid `1.10 pt` ink arrow (bare shaft `14.1 pt`) into the identical double-bordered `Gate` / `Verification` box. **Bottom summary, legend, and footer:** full-width tinted strip (`0.90 pt` ink border, `3.2 pt` solid black left bar) pairing `When you pay:` and `What stays fixed:` summary lines; a single-row four-item monochrome-safe connector legend (`Iterative loop`, `Single pass`, `Deploy boundary`, `Shared gate`); and a quiet italic footer `Conceptual teaching diagram: illustrative cost terms only, no measured rates.` All text is horizontal sentence-case `Linux Biolinum O` (`8.0` to `10.5 pt`), zero em dashes, zero raster tags, every drawn non-zero stroke `>= 0.85 pt`, and every arrow stops `0.95` to `1.00 pt` clear of box outer edges.
- **The one thing to see:** Moving search from the loop into the weights changes *when* search is paid for, not whether the output faces the same Verification gate.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch17_two_places.py`. Do not redraw or relabel; change the generator.
"""

HEAD_LEN = 5.6
HEAD_HALF_W = 2.55
HERO_HEAD_LEN = 6.2
HERO_HEAD_HALF_W = 2.95
CLEAR = 1.0  # gap outside stroke ink edges (strictly >= 0.7 pt)
MIN_BARE_SHAFT = 12.0

_SHAFT_LOG: list[tuple[str, float]] = []


def plain_rect(x: float, y: float, w: float, h: float, fill: str, rx: float = 0.0) -> str:
    """Emit a borderless opaque rectangle with no zero-width stroke attribute."""
    r_attr = f' rx="{rx:.2f}"' if rx > 0 else ""
    return f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}"{r_attr} fill="{fill}" stroke="none"/>'


def arrow_head(tx: float, ty: float, ux: float, uy: float, length: float, half_w: float,
               color: str, open_head: bool = False, sw: float = 0.90) -> str:
    """Draw a triangular arrowhead pointing along unit vector (ux, uy) ending strictly at (tx, ty)."""
    bx = tx - ux * length
    by = ty - uy * length
    px, py = -uy * half_w, ux * half_w
    p1 = f"{tx:.2f},{ty:.2f}"
    p2 = f"{bx + px:.2f},{by + py:.2f}"
    p3 = f"{bx - px:.2f},{by - py:.2f}"
    if open_head:
        return (
            f'<polygon points="{p1} {p2} {p3}" fill="{PAPER}" stroke="{color}" '
            f'stroke-width="{sw:.2f}" stroke-linejoin="miter"/>'
        )
    return f'<polygon points="{p1} {p2} {p3}" fill="{color}" stroke="none"/>'


def straight_arrow(label: str, x1: float, y1: float, x2: float, y2: float,
                   sw: float = 1.10, color: str = INK, dash: str = "",
                   head_len: float = HEAD_LEN, head_hw: float = HEAD_HALF_W,
                   open_head: bool = False) -> str:
    """Emit a straight arrow whose shaft stops cleanly at the arrowhead base."""
    dx, dy = x2 - x1, y2 - y1
    total = math.hypot(dx, dy)
    ux, uy = dx / total, dy / total
    bare = total - head_len
    assert bare >= MIN_BARE_SHAFT, f"arrow {label!r} bare shaft {bare:.2f} pt < {MIN_BARE_SHAFT} pt"
    _SHAFT_LOG.append((label, bare))
    # Tuck solid shaft 0.4 pt inside filled head base to prevent anti-aliasing seam;
    # open head stops strictly at the base line so no shaft peeks through white interior.
    overlap = 0.0 if open_head else 0.4
    sx2 = x2 - ux * (head_len - overlap)
    sy2 = y2 - uy * (head_len - overlap)
    ds = f' stroke-dasharray="{dash}"' if dash else ""
    shaft = (
        f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{sx2:.2f}" y2="{sy2:.2f}" '
        f'stroke="{color}" stroke-width="{sw:.2f}"{ds}/>'
    )
    head = arrow_head(x2, y2, ux, uy, head_len, head_hw, color, open_head=open_head, sw=max(0.90, sw * 0.8))
    return shaft + head


def elbow_arrow(label: str, pts: tuple[tuple[float, float], tuple[float, float], tuple[float, float]],
                radius: float = 4.0, sw: float = 1.20, color: str = INK, dash: str = "3.8,2.2",
                head_len: float = HEAD_LEN, head_hw: float = HEAD_HALF_W,
                open_head: bool = True) -> str:
    """Emit a single-bend rounded orthogonal arrow verifying both straight legs and total bare shaft."""
    (x0, y0), (xc, yc), (x1, y1) = pts
    d1x, d1y = xc - x0, yc - y0
    l1 = math.hypot(d1x, d1y)
    u1x, u1y = d1x / l1, d1y / l1

    d2x, d2y = x1 - xc, y1 - yc
    l2 = math.hypot(d2x, d2y)
    u2x, u2y = d2x / l2, d2y / l2

    bare1 = l1 - radius
    bare2 = l2 - radius - head_len
    arc_len = 0.5 * math.pi * radius
    total_bare = bare1 + arc_len + bare2
    assert bare1 >= MIN_BARE_SHAFT and bare2 >= MIN_BARE_SHAFT, (
        f"elbow {label!r} bare legs ({bare1:.2f}, {bare2:.2f}) pt < {MIN_BARE_SHAFT} pt"
    )
    _SHAFT_LOG.append((label, total_bare))

    c1x, c1y = xc - u1x * radius, yc - u1y * radius
    c2x, c2y = xc + u2x * radius, yc + u2y * radius
    overlap = 0.0 if open_head else 0.4
    ex, ey = x1 - u2x * (head_len - overlap), y1 - u2y * (head_len - overlap)
    d = f"M{x0:.2f},{y0:.2f} L{c1x:.2f},{c1y:.2f} Q{xc:.2f},{yc:.2f} {c2x:.2f},{c2y:.2f} L{ex:.2f},{ey:.2f}"
    shaft = path(d, stroke=color, sw=sw, dash=dash, fill="none")
    head = arrow_head(x1, y1, u2x, u2y, head_len, head_hw, color, open_head=open_head, sw=0.95)
    return shaft + head


def diag_hatch_rect(x: float, y: float, w: float, h: float, step: float = 5.4,
                    sw: float = 0.85, color: str = GRAY_DARK) -> str:
    """Analytically clip 45-degree NE-SW hatch segments inside [x, x+w] x [y, y+h].

    step is the perpendicular spacing between adjacent diagonal strokes (>= 5.0 pt).
    """
    assert step >= 5.0 and sw >= 0.80
    spacing_axis = step * math.sqrt(2.0)
    segs: list[str] = []
    # Lines x + y = c crossing the box.
    c_min = x + y + spacing_axis * 0.45
    c_max = x + w + y + h - spacing_axis * 0.25
    c = c_min
    while c <= c_max:
        # Intersect x + y = c with x in [x, x+w] and y in [y, y+h].
        xa = max(x, c - (y + h))
        xb = min(x + w, c - y)
        if xb - xa > 0.3:
            ya = c - xa
            yb = c - xb
            segs.append(f"M{xa:.2f},{ya:.2f} L{xb:.2f},{yb:.2f}")
        c += spacing_axis
    return f'<path d="{" ".join(segs)}" fill="none" stroke="{color}" stroke-width="{sw:.2f}"/>'


def loop_glyph(cx: float, cy: float, r: float = 5.0, sw: float = 0.95, color: str = INK) -> str:
    """Draw a crisp 280-degree clockwise circular arrow glyph (bare arc >= 21 pt)."""
    start_deg = -50.0
    sweep_deg = 280.0
    end_deg = start_deg + sweep_deg  # 230 deg (top-left quadrant pointing NE across 12 o'clock)
    a0 = math.radians(start_deg)
    a1 = math.radians(end_deg)
    x0, y0 = cx + r * math.cos(a0), cy + r * math.sin(a0)
    x1, y1 = cx + r * math.cos(a1), cy + r * math.sin(a1)
    arc_len = r * math.radians(sweep_deg)
    head_l = 3.4
    head_hw = 1.85
    assert arc_len - head_l >= MIN_BARE_SHAFT, f"loop glyph arc {arc_len - head_l:.2f} < {MIN_BARE_SHAFT}"
    _SHAFT_LOG.append(("training loop glyph arc", arc_len - head_l))
    # Clockwise unit tangent at end angle a1 in SVG y-down coordinates is (-sin a1, cos a1).
    tx, ty = -math.sin(a1), math.cos(a1)
    tip_x = x1 + tx * 2.1
    tip_y = y1 + ty * 2.1
    d = f"M{x0:.2f},{y0:.2f} A{r:.2f},{r:.2f} 0 1 1 {x1:.2f},{y1:.2f}"
    return (
        f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{sw:.2f}" stroke-linecap="round"/>'
        + arrow_head(tip_x, tip_y, tx, ty, head_l, head_hw, color, open_head=False)
    )


def gate_box(x: float, y: float, w: float, h: float) -> str:
    """Draw the shared double-bordered Verification gate node."""
    inset = 2.7
    parts = [
        rect(x, y, w, h, fill=PAPER, stroke=INK, sw=1.45, rx=2.5),
        rect(x + inset, y + inset, w - 2 * inset, h - 2 * inset, fill=TINT, stroke=INK, sw=0.85, rx=1.4),
        text(x + w / 2, y + h / 2 - 2.6, "Gate", size=8.8, weight="bold", fill=INK),
        text(x + w / 2, y + h / 2 + 8.4, "Verification", size=8.0, weight="normal", fill=GRAY_DARK),
    ]
    return "".join(parts)


def rich_line(x: float, y: float, spans: list[tuple[str, str, str]], size: float = 8.0) -> str:
    """Emit a single left-aligned <text> with preserved inter-span spaces for librsvg."""
    assert size >= MIN_PT
    chunks: list[str] = []
    for content, weight, style in spans:
        chunks.append(
            f'<tspan xml:space="preserve" font-family="{FONT}" font-size="{size}" '
            f'font-weight="{weight}" font-style="{style}" fill="{INK}">{escape(content)}</tspan>'
        )
    return (
        f'<text xml:space="preserve" x="{x:.2f}" y="{y:.2f}" font-family="{FONT}" '
        f'font-size="{size}" fill="{INK}" text-anchor="start">{"".join(chunks)}</text>'
    )


def build_svg() -> str:
    _SHAFT_LOG.clear()
    g: list[str] = []

    # Opaque print-safe PAPER backdrop with zero stroke.
    g.append(plain_rect(0.0, 0.0, W, H, PAPER))

    x_left = 6.0
    x_right = W - 6.0  # 361.2
    content_w = x_right - x_left  # 355.2

    # Shared far-right alignment columns across Row A and Row B.
    art_x, art_w = 232.0, 46.0      # 232.0..278.0 (center 255.0)
    gate_x, gate_w = 301.0, 54.0    # 301.0..355.0 (center 328.0)
    art_cx = art_x + art_w / 2
    gate_cx = gate_x + gate_w / 2

    # ------------------------------------------------------------------
    # Header
    # ------------------------------------------------------------------
    g.append(text(x_left, 16.5, TITLE, size=10.5, weight="bold", fill=INK, anchor="start"))
    badge_w, badge_h = 76.0, 15.0
    badge_x = x_right - badge_w
    g.append(rect(badge_x, 6.2, badge_w, badge_h, fill=PAPER, stroke=INK, sw=0.85, rx=2.2, dash="3.2,2.0"))
    g.append(text(badge_x + badge_w / 2, 16.3, "Conceptual model", size=8.0, fill=INK))
    g.append(text(x_left, 29.8, SUBTITLE, size=8.0, fill=GRAY_DARK, anchor="start"))
    g.append(line(x_left, 36.8, x_right, 36.8, stroke=INK, sw=1.15))

    # ------------------------------------------------------------------
    # Row A: Run-time search (in the loop)
    # ------------------------------------------------------------------
    ra_y, ra_h = 44.0, 121.0  # 44.0..165.0
    ra_bot = ra_y + ra_h
    g.append(rect(x_left, ra_y, content_w, ra_h, fill=PAPER, stroke=INK, sw=0.95, rx=3.0, dash="5.0,2.8"))

    # Row A header strip
    g.append(rect(12.0, 49.0, 46.0, 14.5, fill=PAPER, stroke=INK, sw=0.90, rx=2.0, dash="3.0,1.9"))
    g.append(text(35.0, 58.9, "Run time", size=8.0, weight="bold", fill=INK))
    g.append(text(64.0, 59.0, "A. Search in the loop", size=8.3, weight="bold", fill=INK, anchor="start"))
    g.append(text(149.0, 59.0, "variable work, paid on every task", size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))

    ya_mid = 89.0

    # Dashed search-loop enclosure (white body contrasts with Row B tinted offline zone)
    loop_x, loop_y, loop_w, loop_h = 73.0, 68.0, 139.0, 90.0  # 73.0..212.0, 68.0..158.0
    g.append(rect(loop_x, loop_y, loop_w, loop_h, fill=PAPER, stroke=INK, sw=1.10, rx=4.0, dash="4.4,2.5"))

    # Problem node
    prob_x, prob_w, prob_h = 12.0, 45.0, 33.0
    prob_y = ya_mid - prob_h / 2
    g.append(rect(prob_x, prob_y, prob_w, prob_h, fill=PAPER, stroke=INK, sw=1.05, rx=2.5))
    g.append(text(prob_x + prob_w / 2, ya_mid - 2.3, "Problem", size=8.2, weight="bold", fill=INK))
    g.append(text(prob_x + prob_w / 2, ya_mid + 8.4, "1 task", size=8.0, style="italic", fill=GRAY_DARK))

    # Propose, Evaluate, Revise inside loop frame
    prop_x, prop_w, stage_h = 80.5, 47.0, 26.0
    prop_y = ya_mid - stage_h / 2  # 76.0..102.0
    eval_x, eval_w = 152.5, 52.0   # 152.5..204.5
    eval_y = prop_y

    rev_x, rev_w, rev_h = 121.0, 43.0, 22.0  # centered at 142.5
    rev_y = 115.5                            # 115.5..137.5, mid 126.5
    rev_mid = rev_y + rev_h / 2

    g.append(rect(prop_x, prop_y, prop_w, stage_h, fill=PAPER, stroke=INK, sw=1.05, rx=2.2))
    g.append(text(prop_x + prop_w / 2, ya_mid + 2.7, "Propose", size=8.2, weight="bold", fill=INK))

    g.append(rect(eval_x, eval_y, eval_w, stage_h, fill=TINT, stroke=INK, sw=1.05, rx=2.2))
    g.append(text(eval_x + eval_w / 2, ya_mid + 2.7, "Evaluate", size=8.2, weight="bold", fill=INK))

    g.append(rect(rev_x, rev_y, rev_w, rev_h, fill=PAPER, stroke=GRAY_DARK, sw=1.00, rx=2.2, dash="3.4,2.0"))
    g.append(text(rev_x + rev_w / 2, rev_mid + 2.7, "Revise", size=8.1, weight="bold", fill=INK))

    # Cost line inside dashed loop footer
    g.append(text(loop_x + loop_w / 2, 150.8, "k passes, cost c_loop per task", size=8.0, style="italic", fill=INK))

    # Selected artifact node (Row A)
    art_h = 33.0
    arta_y = ya_mid - art_h / 2
    g.append(rect(art_x, arta_y, art_w, art_h, fill=PAPER, stroke=INK, sw=1.10, rx=2.5))
    g.append(text(art_cx, ya_mid - 2.3, "Selected", size=8.1, weight="bold", fill=INK))
    g.append(text(art_cx, ya_mid + 8.3, "artifact", size=8.1, weight="bold", fill=INK))
    g.append(text(art_cx, arta_y + art_h + 11.8, "best of k", size=8.0, style="italic", fill=GRAY_DARK))

    # Gate node (Row A)
    gate_h = 37.0
    gatea_y = ya_mid - gate_h / 2  # 70.5..107.5
    g.append(gate_box(gate_x, gatea_y, gate_w, gate_h))

    # Row A white knockouts where straight entry/exit arrows cross the dashed loop boundary
    g.append(plain_rect(loop_x - 2.4, ya_mid - 3.6, 4.8, 7.2, PAPER))
    g.append(plain_rect(loop_x + loop_w - 2.4, ya_mid - 3.6, 4.8, 7.2, PAPER))

    # Row A horizontal solid arrows
    g.append(straight_arrow(
        "Problem -> Propose",
        prob_x + prob_w + 1.05 / 2 + CLEAR, ya_mid,
        prop_x - 1.05 / 2 - CLEAR, ya_mid,
        sw=1.10, color=INK,
    ))
    g.append(straight_arrow(
        "Propose -> Evaluate",
        prop_x + prop_w + 1.05 / 2 + CLEAR, ya_mid,
        eval_x - 1.05 / 2 - CLEAR, ya_mid,
        sw=1.10, color=INK,
    ))
    g.append(straight_arrow(
        "Evaluate -> Selected artifact",
        eval_x + eval_w + 1.05 / 2 + CLEAR, ya_mid,
        art_x - 1.10 / 2 - CLEAR, ya_mid,
        sw=1.10, color=INK,
    ))
    g.append(straight_arrow(
        "Selected artifact -> Gate A",
        art_x + art_w + 1.10 / 2 + CLEAR, ya_mid,
        gate_x - 1.45 / 2 - CLEAR, ya_mid,
        sw=1.10, color=INK,
    ))

    # Row A iterative dashed elbow arrows with open triangular heads
    ret_right_x = 190.5
    ret_left_x = 94.5
    g.append(elbow_arrow(
        "Evaluate -> Revise",
        (
            (ret_right_x, eval_y + stage_h + 1.05 / 2 + CLEAR),
            (ret_right_x, rev_mid),
            (rev_x + rev_w + 1.00 / 2 + CLEAR, rev_mid),
        ),
        radius=4.0, sw=1.20, color=INK, dash="3.8,2.2", open_head=True,
    ))
    g.append(elbow_arrow(
        "Revise -> Propose",
        (
            (rev_x - 1.00 / 2 - CLEAR, rev_mid),
            (ret_left_x, rev_mid),
            (ret_left_x, prop_y + stage_h + 1.05 / 2 + CLEAR),
        ),
        radius=4.0, sw=1.20, color=INK, dash="3.8,2.2", open_head=True,
    ))

    # ------------------------------------------------------------------
    # Row B: Offline search distilled into weights -> single shot
    # ------------------------------------------------------------------
    rb_y, rb_h = 190.0, 131.0  # 190.0..321.0
    rb_bot = rb_y + rb_h
    x_split = 152.0
    hatch_w = 6.0

    # Left zone: Offline training (TINT fill + 45-deg hatched left anchor strip)
    g.append(plain_rect(x_left, rb_y, x_split - x_left, rb_h, TINT))
    g.append(diag_hatch_rect(x_left + 0.5, rb_y + 0.5, hatch_w - 0.5, rb_h - 1.0, step=5.4, sw=0.85, color=GRAY_DARK))
    g.append(line(x_left + hatch_w, rb_y, x_left + hatch_w, rb_bot, stroke=GRAY_DARK, sw=0.85))
    g.append(path(
        f"M{x_split:.2f},{rb_y:.2f} L{x_left:.2f},{rb_y:.2f} L{x_left:.2f},{rb_bot:.2f} L{x_split:.2f},{rb_bot:.2f}",
        stroke=GRAY_DARK, sw=1.00, fill="none",
    ))

    # Right zone: Run time single pass (pure PAPER fill + solid INK border)
    g.append(plain_rect(x_split, rb_y, x_right - x_split, rb_h, PAPER))
    g.append(path(
        f"M{x_split:.2f},{rb_y:.2f} L{x_right:.2f},{rb_y:.2f} L{x_right:.2f},{rb_bot:.2f} L{x_split:.2f},{rb_bot:.2f}",
        stroke=INK, sw=1.00, fill="none",
    ))

    # Inter-row divider + shared vertical Gate alignment rail (drawn cleanly across gap)
    div_y = 177.5
    g.append(line(x_left, div_y, x_right, div_y, stroke=GRAY_LIGHT, sw=0.90))

    yb_top = 236.5
    yb_bot = 295.0
    gateb_y = yb_bot - gate_h / 2  # 276.5..313.5

    rail_y1 = gatea_y + gate_h + 1.45 / 2 + 2.6
    rail_y2 = gateb_y - 1.45 / 2 - 2.6
    # Subtle PAPER knockout sleeves where vertical alignment rail crosses horizontal rules
    for cross_y in (ra_bot, div_y, rb_y):
        g.append(plain_rect(gate_cx - 3.0, cross_y - 2.2, 6.0, 4.4, PAPER))
    g.append(line(gate_cx, rail_y1, gate_cx, rail_y2, stroke=GRAY_DARK, sw=0.95, dash="1.8,2.6"))
    sq = 3.8
    g.append(plain_rect(gate_cx - sq / 2, rail_y1 - sq / 2, sq, sq, INK))
    g.append(plain_rect(gate_cx - sq / 2, rail_y2 - sq / 2, sq, sq, INK))

    sg_w, sg_h = 52.0, 14.5
    g.append(rect(gate_cx - sg_w / 2, div_y - sg_h / 2, sg_w, sg_h, fill=PAPER, stroke=INK, sw=0.90, rx=7.25))
    g.append(text(gate_cx, div_y + 2.7, "Same gate", size=8.0, weight="bold", fill=INK))

    # Dotted vertical deploy boundary at x_split
    g.append(line(x_split, rb_y + 0.5, x_split, rb_bot - 0.5, stroke=INK, sw=1.55, dash="1.6,2.8"))
    dep_w, dep_h = 40.0, 13.8
    g.append(rect(x_split - dep_w / 2, rb_y - dep_h / 2, dep_w, dep_h, fill=PAPER, stroke=INK, sw=0.90, rx=2.2, dash="1.6,1.8"))
    g.append(text(x_split, rb_y + 2.7, "Deploy", size=8.0, weight="bold", fill=INK))

    # Zone headers (sitting clear beneath the straddling Deploy pill)
    g.append(rect(17.5, 198.5, 78.0, 14.8, fill=INK, stroke=INK, sw=0.85, rx=2.0))
    g.append(text(56.5, 208.5, "B. Offline training", size=8.0, weight="bold", fill=PAPER))
    g.append(text(100.5, 208.5, "paid once", size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))

    g.append(rect(159.5, 198.5, 46.0, 14.8, fill=PAPER, stroke=INK, sw=1.05, rx=2.0))
    g.append(text(182.5, 208.5, "Run time", size=8.0, weight="bold", fill=INK))
    g.append(text(211.0, 208.5, "1 forward pass, no loop", size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))

    # Offline zone upper boxes: Task family -> Search loop in training
    tf_x, tf_w, tf_h = 17.5, 44.0, 32.0  # 17.5..61.5
    tf_y = yb_top - tf_h / 2             # 220.5..252.5
    tf_cx = tf_x + tf_w / 2
    g.append(rect(tf_x, tf_y, tf_w, tf_h, fill=PAPER, stroke=INK, sw=1.00, rx=2.5))
    g.append(text(tf_cx, yb_top - 2.2, "Task", size=8.1, weight="bold", fill=INK))
    g.append(text(tf_cx, yb_top + 8.1, "family", size=8.1, weight="bold", fill=INK))
    g.append(text(tf_cx, tf_y + tf_h + 10.6, "many tasks", size=8.0, style="italic", fill=GRAY_DARK))

    sl_x, sl_w, sl_h = 84.5, 60.0, 39.0  # 84.5..144.5, center 114.5
    sl_y = yb_top - sl_h / 2             # 217.0..256.0
    sl_cx = sl_x + sl_w / 2
    g.append(rect(sl_x, sl_y, sl_w, sl_h, fill=PAPER, stroke=INK, sw=1.10, rx=3.2, dash="4.2,2.4"))
    g.append(loop_glyph(sl_cx, sl_y + 9.4, r=5.0, sw=0.95, color=INK))
    g.append(text(sl_cx, sl_y + 24.4, "Search loop", size=8.0, weight="bold", fill=INK))
    g.append(text(sl_cx, sl_y + 34.0, "in training", size=8.0, weight="normal", fill=INK))

    # Offline zone lower-left fixed cost note (left-aligned with Task family)
    g.append(line(17.5, 269.5, 74.5, 269.5, stroke=GRAY_LIGHT, sw=0.85))
    g.append(text(17.5, 282.5, "Fixed cost", size=8.0, weight="bold", fill=INK, anchor="start"))
    g.append(text(17.5, 293.0, "C_train", size=8.2, weight="bold", style="italic", fill=INK, anchor="start"))
    g.append(text(17.5, 304.0, "training or canon", size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))

    # Offline zone lower-right focal box: Frozen weights
    fw_x, fw_w, fw_h = sl_x, sl_w, 33.0  # 84.5..144.5
    fw_y = yb_bot - fw_h / 2             # 278.5..311.5
    fw_inset = 2.6
    g.append(rect(fw_x, fw_y, fw_w, fw_h, fill=ACCENT, stroke=INK, sw=1.65, rx=2.5))
    g.append(rect(fw_x + fw_inset, fw_y + fw_inset, fw_w - 2 * fw_inset, fw_h - 2 * fw_inset,
                  fill="none", stroke=PAPER, sw=0.85, rx=1.4))
    g.append(text(sl_cx, yb_bot - 2.1, "Frozen", size=8.3, weight="bold", fill=PAPER))
    g.append(text(sl_cx, yb_bot + 8.3, "weights", size=8.3, weight="bold", fill=PAPER))

    # Offline internal arrows
    g.append(straight_arrow(
        "Task family -> Search loop",
        tf_x + tf_w + 1.00 / 2 + CLEAR, yb_top,
        sl_x - 1.10 / 2 - CLEAR, yb_top,
        sw=1.05, color=INK,
    ))
    g.append(straight_arrow(
        "Search loop -> Frozen weights",
        sl_cx, sl_y + sl_h + 1.10 / 2 + CLEAR,
        sl_cx, fw_y - 1.65 / 2 - CLEAR,
        sw=1.10, color=INK,
    ))
    g.append(text(sl_cx + 4.8, (sl_y + sl_h + fw_y) / 2 + 2.6, "distill", size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))

    # Run-time right zone: New problem -> junction <- Frozen weights -> First artifact -> Gate B
    jx, jy, jr, j_sw = 181.5, yb_bot, 4.9, 1.20
    np_w, np_h = 45.0, 32.0
    np_x = jx - np_w / 2                 # 159.0..204.0
    np_y = yb_top - np_h / 2             # 220.5..252.5
    g.append(rect(np_x, np_y, np_w, np_h, fill=PAPER, stroke=INK, sw=1.05, rx=2.5))
    g.append(text(jx, yb_top - 2.2, "New", size=8.1, weight="bold", fill=INK))
    g.append(text(jx, yb_top + 8.1, "problem", size=8.1, weight="bold", fill=INK))

    # Apply-weights junction circle (accent fill, ink ring, crisp white plus)
    g.append(f'<circle cx="{jx:.2f}" cy="{jy:.2f}" r="{jr:.2f}" fill="{ACCENT}" stroke="{INK}" stroke-width="{j_sw:.2f}"/>')
    plus = 2.4
    g.append(line(jx - plus, jy, jx + plus, jy, stroke=PAPER, sw=0.95))
    g.append(line(jx, jy - plus, jx, jy + plus, stroke=PAPER, sw=0.95))

    # First artifact node (Row B, aligned straight beneath Selected artifact)
    artb_y = yb_bot - art_h / 2          # 278.5..311.5
    g.append(rect(art_x, artb_y, art_w, art_h, fill=PAPER, stroke=INK, sw=1.20, rx=2.5))
    g.append(plain_rect(art_x + 1.8, artb_y + 1.7, art_w - 3.6, 2.5, ACCENT, rx=0.6))
    g.append(text(art_cx, yb_bot - 1.3, "First", size=8.1, weight="bold", fill=INK))
    g.append(text(art_cx, yb_bot + 8.9, "artifact", size=8.1, weight="bold", fill=INK))
    g.append(text(art_cx, artb_y - 5.2, "first try", size=8.0, style="italic", fill=GRAY_DARK))

    # Gate node (Row B, identical to Row A)
    g.append(gate_box(gate_x, gateb_y, gate_w, gate_h))

    # Flush split-color knockout bridge across dotted deploy boundary where weights enter run time
    g.append(plain_rect(x_split - 2.2, jy - 3.6, 2.2, 7.2, TINT))
    g.append(plain_rect(x_split, jy - 3.6, 2.2, 7.2, PAPER))

    # Run-time arrows
    g.append(straight_arrow(
        "New problem -> junction",
        jx, np_y + np_h + 1.05 / 2 + CLEAR,
        jx, jy - jr - j_sw / 2 - CLEAR,
        sw=1.05, color=INK,
    ))
    g.append(text(jx + 5.0, (np_y + np_h + jy - jr) / 2 + 2.2, "1 task", size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))

    g.append(straight_arrow(
        "Frozen weights -> junction",
        fw_x + fw_w + 1.65 / 2 + CLEAR, jy,
        jx - jr - j_sw / 2 - CLEAR, jy,
        sw=1.90, color=ACCENT, head_len=5.4, head_hw=2.65,
    ))

    hero_x1 = jx + jr + j_sw / 2 + CLEAR
    hero_x2 = art_x - 1.20 / 2 - CLEAR
    hero_cx = (hero_x1 + hero_x2) / 2
    g.append(straight_arrow(
        "junction -> First artifact",
        hero_x1, jy, hero_x2, jy,
        sw=1.95, color=ACCENT, head_len=HERO_HEAD_LEN, head_hw=HERO_HEAD_HALF_W,
    ))
    g.append(text(hero_cx - 1.0, jy - 7.8, "1 pass", size=8.2, weight="bold", fill=INK))
    g.append(text(hero_cx - 1.0, jy + 12.2, "cost c_shot", size=8.0, style="italic", fill=INK))

    g.append(straight_arrow(
        "First artifact -> Gate B",
        art_x + art_w + 1.20 / 2 + CLEAR, jy,
        gate_x - 1.45 / 2 - CLEAR, jy,
        sw=1.10, color=INK,
    ))

    # ------------------------------------------------------------------
    # Bottom takeaway strip
    # ------------------------------------------------------------------
    strip_y, strip_h = 328.0, 29.0  # 328.0..357.0
    g.append(rect(x_left, strip_y, content_w, strip_h, fill=TINT, stroke=INK, sw=0.90, rx=1.8))
    g.append(plain_rect(x_left + 0.45, strip_y + 0.45, 3.2, strip_h - 0.9, INK))
    g.append(rich_line(15.0, strip_y + 11.4, [
        ("When you pay: ", "bold", "normal"),
        ("loop pays ", "normal", "normal"),
        ("c_loop", "normal", "italic"),
        (" on every task; offline pays ", "normal", "normal"),
        ("C_train", "normal", "italic"),
        (" once, then ", "normal", "normal"),
        ("c_shot", "normal", "italic"),
        (" per task.", "normal", "normal"),
    ], size=8.0))
    g.append(rich_line(15.0, strip_y + 22.8, [
        ("What stays fixed: ", "bold", "normal"),
        ("both routes hit the same Verification gate; search moves, checks stay.", "normal", "normal"),
    ], size=8.0))

    # ------------------------------------------------------------------
    # Single-row monochrome-safe legend
    # ------------------------------------------------------------------
    leg_y = 369.5
    lx = 6.0

    # 1. Iterative loop
    g.append(straight_arrow("legend loop", lx, leg_y, lx + 20.0, leg_y, sw=1.15, color=INK,
                            dash="3.4,2.0", head_len=4.8, head_hw=2.2, open_head=True))
    g.append(text(lx + 24.0, leg_y + 2.7, "Iterative loop", size=8.0, fill=INK, anchor="start"))

    # 2. Single pass
    lx = 104.0
    g.append(straight_arrow("legend shot", lx, leg_y, lx + 20.0, leg_y, sw=1.95, color=ACCENT,
                            head_len=5.4, head_hw=2.55, open_head=False))
    g.append(text(lx + 24.0, leg_y + 2.7, "Single pass", size=8.0, fill=INK, anchor="start"))

    # 3. Deploy boundary
    lx = 197.0
    g.append(line(lx, leg_y, lx + 18.0, leg_y, stroke=INK, sw=1.55, dash="1.6,2.6"))
    g.append(text(lx + 22.0, leg_y + 2.7, "Deploy boundary", size=8.0, fill=INK, anchor="start"))

    # 4. Shared gate
    lx = 304.0
    g.append(rect(lx, leg_y - 4.5, 13.0, 9.0, fill=PAPER, stroke=INK, sw=1.35, rx=1.4))
    g.append(rect(lx + 2.3, leg_y - 2.2, 8.4, 4.4, fill=TINT, stroke=INK, sw=0.85, rx=0.6))
    g.append(text(lx + 17.0, leg_y + 2.7, "Shared gate", size=8.0, fill=INK, anchor="start"))

    # Quiet italic conceptual footer (no ledger IDs, no em dashes)
    g.append(text(
        x_left, 383.2,
        "Conceptual teaching diagram: illustrative cost terms only, no measured rates.",
        size=8.0, style="italic", fill=GRAY_DARK, anchor="start",
    ))

    return svg(W, H, g, TITLE, ALT)


def main() -> int:
    assert '"' not in ALT and "{" not in ALT and "}" not in ALT, "disallowed chars in ALT"
    out_dir = FIGURES / "ch17"
    out_dir.mkdir(parents=True, exist_ok=True)
    src_svg = out_dir / f"{SLUG}.src.svg"
    spec_md = out_dir / f"{SLUG}.spec.md"

    content = build_svg()
    assert "\u2014" not in content, "em dash found in source SVG"
    assert "<image" not in content, "raster image tag found in source SVG"

    src_svg.write_text(content, encoding="utf-8")
    finish(src_svg)

    spec_text = SPEC.format(
        fig_id=FIG_ID,
        slug=SLUG,
        title=TITLE,
        caption=CAPTION,
        alt=ALT,
    )
    spec_md.write_text(spec_text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
