#!/usr/bin/env python3
"""Draw Figure 8-5: Illustrative static plan-lint report and preview digest.

Pure-vector, monochrome-safe three-band admission-gate diagram for Section 8.7.1
(Linting the Plan) of *The Last Commit*, using tools/figures/theme.py.

Constructed, illustrative payload pairing verified reference-harness rule codes
(PL001-PL013; PL001-PL011 hard errors, PL012-PL013 warnings only) with the
read-only import preview contract (deterministic dependency-first topological
order with ties broken by task ID, SHA-256 source digest plus per-task digests,
and explicit non-transactional preview-only boundary). Static lint runs after
planning and before any worker token is spent.

Layout at the 5.10 in (367.2 pt) printed text block (height 370.0 pt, well
within the 545.0 pt Amazon KDP ceiling including caption margin):
  - Header block: bold sentence-case title, dashed corner pill marked
    "Illustrative sample", one-line subtitle, and solid ink rule.
  - Admission context strip: three horizontal stages ("Proposed workplan",
    inverted "Static plan lint (zero I/O)", and "Admission outcome") linked by
    two filled-head horizontal arrows with 13.8 pt visible bare shafts stopping
    at least 0.7 pt clear of each box's painted stroke edge.
  - Band 1 -- REJECT (blocked from execution): 1.40 pt solid ink rounded frame,
    analytically clipped 45-degree diagonally hatched left stripe (step 5.0 pt,
    stroke 0.85 pt), shaded light-gray header bar, solid ink square badge with
    vector X, inverted solid ink pill "Return to planner", and three
    tabular-aligned error rows (PL002, PL003, PL009) with muted right-aligned
    check categories.
  - Band 2 -- WARN (admitted with notice): 1.05 pt dashed dark-gray rounded
    frame, staggered circular-dot left stripe, white dashed-bottom header bar,
    dark-gray ink-bordered triangle badge with vector exclamation mark, dashed
    open pill "Non-blocking", and one tabular-aligned warning row (PL013).
  - Band 3 -- PASS (ready for human review): double-bordered focal frame
    (1.35 pt solid ink outer rect, 2.0 pt clear white channel, 1.05 pt solid
    accent inner rect), solid accent left stripe, tinted accent-ruled header
    bar, double-bordered accent stadium badge reading "OK", double-bordered
    white pill with vector checkmark reading "To human review", three aligned
    key-value preview fields (Checks, Topological order, Source digest), and a
    dashed-top tinted footer strip stating the read-only preview boundary.
  - Single-row monochrome-safe swatch legend and two-line illustrative footer.

Typography: Linux Biolinum O only; every text element >= 8.0 pt.
Strokes: every non-zero stroke-width >= 0.82 pt (clearing KDP's 0.75 pt floor).
Zero em dashes (U+2014) in visible figure text, caption, alt text, or spec.
Zero ledger IDs in visible figure text or caption (traced in spec Data field).
"""

from __future__ import annotations

import math
import re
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

FIG_ID = "fig-08-5"
SLUG = "fig-08-5-lint-result-sample"
TITLE = "Illustrative static plan-lint report and preview digest"

CAPTION = (
    "Figure 8-5. Illustrative static plan-lint report showing three hard "
    "rejections, one warning, and a passing read-only preview digest."
)

ALT = (
    "Three-band structured admission-gate diagram titled Static plan-lint report "
    "and preview digest, tagged Illustrative sample in the upper right. A subtitle "
    "notes three illustrative outcomes of static admission: errors block, warnings "
    "note, and pass previews. A compact top flow strip links Proposed workplan, an "
    "inverted black box labeled Static plan lint (zero I/O), and Admission outcome "
    "with two right-pointing horizontal arrows. Below sit three stacked rounded "
    "report bands sharing a vertical left rail column. The top band, framed in "
    "solid black with a diagonally hatched left stripe, a shaded header bar, a "
    "solid black square badge marked X, and an inverted black pill reading Return "
    "to planner, is labeled REJECT (blocked from execution). It lists three "
    "aligned error rows: PL002 for Cycle detected between leaf-b and leaf-d tagged "
    "DAG cycle, PL003 for Overlapping write path module/clock on parallel leaves "
    "tagged Write scope, and PL009 for Feature leaf missing base-failing check "
    "tagged Base check. The middle band, framed with a dashed gray border, a "
    "dotted left stripe, a white header bar, a gray triangle badge carrying an "
    "exclamation mark, and a dashed open pill reading Non-blocking, is labeled "
    "WARN (admitted with notice). It lists one aligned warning row: PL013 for "
    "Multi-outcome warning: consider splitting leaf-e tagged Granularity. The "
    "bottom band, elevated inside a double border of solid black outside and solid "
    "accent inside with a solid accent left stripe, a tinted header bar, a "
    "double-bordered accent pill badge reading OK, and a double-bordered white "
    "pill with a checkmark reading To human review, is labeled PASS (ready for "
    "human review). It shows three key-value fields: Checks lists PL001 to PL011 "
    "errors equal to 0 and Warnings (PL012, PL013) equal to 0; Topological order "
    "lists Deterministic, dependency-first with ties broken by task ID; and Source "
    "digest shows a bordered chip reading sha256: truncated sample plus per-task "
    "digests. A tinted dashed-top strip inside the bottom of the PASS band carries "
    "an open diamond marker and reads Preview only: no tasks submitted; not an "
    "import transaction or revision mechanism. Beneath the three bands, a "
    "single-row swatch legend keys the hatched black square to Hard error (blocks "
    "dispatch), the dotted dashed square to Warning (non-blocking), and the "
    "double-framed solid accent square to Clean preview (digest frozen). A footer "
    "notes that the payload is constructed and illustrative with verified rule IDs "
    "and preview contract dated December 10, 2026 from the reference harness, that "
    "lint runs after planning and before worker tokens are spent, and directs "
    "readers to see the sources in the caption."
)

SPEC_TEMPLATE = """# Figure 8-5: {title}

- **Figure ID:** {fig_id}
- **Title:** {title}
- **Kind:** Three-band structured admission-gate diagram (illustrative payload with verified rule IDs; docs/04-format.md, Figures)
- **Section:** 8.7.1 (Linting the Plan, `s07-linting-the-plan.md`)
- **Purpose:** Contrast deterministic hard rejections, non-blocking warnings, and an admitted plan preview carrying a content digest while stopping short of task submission, showing that static lint runs after planning and before any worker token is spent.
- **Data:** illustrative / constructed sample payload; verified rule codes `PL001`-`PL013` (`PL001`-`PL011` hard errors including `PL002`, `PL003`, `PL009`; `PL012`-`PL013` warnings only including `PL013`; zero names assigned to `PL006` or `PL012`, no nonexistent `PL014`/`PL015`) from `R-AD-04`, and read-only preview contract (deterministic dependency-first topological order with ties broken by task ID, `sha256:` source digest plus per-task digests, and non-transactional preview-only guarantee) from `R-AD-15` (reference harness pin read December 10, 2026). Matches `records/ch08.plan-agy.md` (Section 3, Figure 8-5). Zero private names, local paths, or measured counts.
- **Elements:** Opaque white backdrop at full 5.10 in (367.2 pt) printed text width by {height:.1f} pt ({height_in:.2f} in) height, well below the 545.0 pt Amazon KDP page ceiling including caption room. All text is set strictly in `Linux Biolinum O` at 8.0 pt to 10.6 pt, and every non-zero stroke width is at least 0.82 pt (clearing KDP's 0.75 pt floor). A top title block pairs the bold title `Static plan-lint report and preview digest` with a dashed tinted pill marked `Illustrative sample`, a one-line subtitle, and a 1.00 pt solid ink divider rule. Directly beneath, a three-node context strip (`Proposed workplan`, inverted solid-ink `Static plan lint (zero I/O)`, and `Admission outcome`) is connected by two horizontal filled-head arrows (13.8 pt visible bare shafts, stopping at least 0.7 pt clear of the painted box strokes). Three stacked rounded-corner report bands span 2.0 to 365.2 pt and share a vertical left rail boundary at 15.0 pt, a centered badge axis at 34.0 pt, a band-title axis at 54.0 pt, and a body left inset at 24.0 pt, using four redundant grayscale-safe encodings (left-rail fill pattern, outer frame style, geometric badge silhouette plus glyph, and right-side disposition pill): (1) `REJECT (blocked from execution)` has a 1.40 pt solid ink frame, an analytically clipped 45-degree diagonally hatched left rail (step 5.0 pt, stroke 0.85 pt over light tint), a light-gray (`#C9C9C6`) header bar, a solid ink square badge with a crisp white vector `X`, an inverted solid ink right pill reading `Return to planner`, and three tabular-aligned error rows with bordered `PL002`, `PL003`, and `PL009` code pills, single-line descriptions (`Cycle detected between leaf-b and leaf-d`, `Overlapping write path module/clock on parallel leaves`, `Feature leaf missing base-failing check`), and muted italic right categories (`DAG cycle`, `Write scope`, `Base check`); (2) `WARN (admitted with notice)` has a 1.05 pt dashed dark-gray frame, a staggered circular-dot left rail, a white header bar with a dashed bottom rule, a dark-gray ink-bordered upright triangle badge with a white vector exclamation mark, a dashed white right pill reading `Non-blocking`, and one aligned warning row (`PL013`, `Multi-outcome warning: consider splitting leaf-e`, `Granularity`); (3) `PASS (ready for human review)` is elevated inside a double border (1.35 pt solid ink outer rect, 2.0 pt clear white channel, 1.05 pt solid accent `#16697A` inner rect) with a solid accent left rail, a tinted accent-ruled header bar, a double-bordered accent stadium badge reading `OK`, a double-bordered white right pill with a vector checkmark reading `To human review`, three aligned key-value fields (`Checks`: `PL001 to PL011 errors = 0  |  Warnings (PL012, PL013) = 0`; `Topological order`: `Deterministic, dependency-first; ties broken by task ID`; `Source digest`: bordered accent chip `sha256: <truncated sample>` followed by `+ per-task digests`), and a dashed-top tinted notice bar carrying an open accent diamond marker reading `Preview only: no tasks submitted; not an import transaction or revision mechanism.` Below the bands sits a single-row swatch legend keying the hatched square (`Hard error (blocks dispatch)`), dotted dashed square (`Warning (non-blocking)`), and double-framed solid accent square (`Clean preview (digest frozen)`), separated by a 0.82 pt light-gray rule from a two-line footer marking the payload constructed and illustrative (December 10, 2026), noting lint runs after planning and before worker tokens are spent, and directing readers to see the sources in the caption.
- **The one thing to see:** Hard lint errors halt worker dispatch deterministically before worker tokens are spent, while a clean preview freezes bytes by digest without submitting the job.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch08_plan_lint.py`. Do not redraw or relabel; change the generator.
"""

# Canvas dimensions (typographic points; 72 pt = 1 in)
W = TEXT_WIDTH_IN * PT_PER_IN  # 367.2 pt exact (5.10 in)
H = 370.0  # 5.14 in; well under 545.0 pt print-page ceiling

LEFT = 2.0
RIGHT = W - 2.0  # 365.2 pt
BAND_W = RIGHT - LEFT  # 363.2 pt
STRIPE_RIGHT = 15.0
BADGE_CX = 34.0
TITLE_X = 54.0
BODY_LEFT = 24.0
BODY_RIGHT = 356.0
MIN_STROKE = 0.82


def left_rounded_rect_path(x: float, y: float, w: float, h: float, r: float) -> str:
    """Closed SVG path for a rectangle rounded only on its top-left and bottom-left corners."""
    r = min(r, w, h / 2.0)
    return (
        f"M{x + w:.2f},{y:.2f} "
        f"L{x + r:.2f},{y:.2f} "
        f"A{r:.2f},{r:.2f} 0 0 0 {x:.2f},{y + r:.2f} "
        f"L{x:.2f},{y + h - r:.2f} "
        f"A{r:.2f},{r:.2f} 0 0 0 {x + r:.2f},{y + h:.2f} "
        f"L{x + w:.2f},{y + h:.2f} Z"
    )


def top_right_rounded_rect_path(x: float, y: float, w: float, h: float, r: float) -> str:
    """Closed SVG path for a rectangle rounded only on its top-right corner."""
    r = min(r, w, h)
    return (
        f"M{x:.2f},{y:.2f} "
        f"L{x + w - r:.2f},{y:.2f} "
        f"A{r:.2f},{r:.2f} 0 0 1 {x + w:.2f},{y + r:.2f} "
        f"L{x + w:.2f},{y + h:.2f} "
        f"L{x:.2f},{y + h:.2f} Z"
    )


def bottom_right_rounded_rect_path(x: float, y: float, w: float, h: float, r: float) -> str:
    """Closed SVG path for a rectangle rounded only on its bottom-right corner."""
    r = min(r, w, h)
    return (
        f"M{x:.2f},{y:.2f} "
        f"L{x + w:.2f},{y:.2f} "
        f"L{x + w:.2f},{y + h - r:.2f} "
        f"A{r:.2f},{r:.2f} 0 0 1 {x + w - r:.2f},{y + h:.2f} "
        f"L{x:.2f},{y + h:.2f} Z"
    )


def _clamp_segment_to_left_rounded(
    x1: float,
    y1: float,
    x2: float,
    y2: float,
    w: float,
    h: float,
    r: float,
) -> tuple[float, float, float, float] | None:
    """Trim a 45-degree segment (x + y = c) inside local [0, w] x [0, h] rounded on left corners."""
    # Parameterize along t = x (with y = c - x, x1 <= x2).
    if x2 < x1:
        x1, y1, x2, y2 = x2, y2, x1, y1
    c = x1 + y1
    # Top-left quarter circle centered at (r, r): keep x + y >= 2r - sqrt(2)*r.
    min_c_tl = r * (2.0 - math.sqrt(2.0))
    if c <= min_c_tl + 0.35:
        return None
    if x1 < r and y1 < r:
        # Closest approach to (r, r) already satisfies radius; intersect line x + y = c with circle.
        disc = 2.0 * r * r - (c - 2.0 * r) ** 2
        if disc <= 0.0:
            return None
        s = math.sqrt(disc) * 0.5
        tx_a = c * 0.5 - s
        ty_a = c * 0.5 + s
        tx_b = c * 0.5 + s
        ty_b = c * 0.5 - s
        if tx_a < r and ty_a < r:
            x1, y1 = max(x1, tx_a), c - max(x1, tx_a)
        if tx_b < r and ty_b < r:
            x2, y2 = min(x2, tx_b), c - min(x2, tx_b)
    # Bottom-left quarter circle centered at (r, h - r).
    if x1 < r and y1 > h - r:
        # Solve (x - r)^2 + (c - x - (h - r))^2 = r^2.
        k = c - h + r
        qa = 2.0
        qb = -2.0 * (r + k)
        qc = r * r + k * k - r * r
        disc = qb * qb - 4.0 * qa * qc
        if disc <= 0.0:
            return None
        root_hi = (-qb + math.sqrt(disc)) / (2.0 * qa)
        if root_hi < r:
            x1 = max(x1, root_hi)
            y1 = c - x1
    if x2 - x1 < 0.9:
        return None
    return (x1, y1, x2, y2)


def clip_diag_hatch(
    x: float,
    y: float,
    w: float,
    h: float,
    step: float = 5.0,
    stroke: str = INK,
    sw: float = 0.85,
    left_rx: float = 0.0,
) -> list[str]:
    """Emit analytically clipped 45-degree vector hatch lines inside (x, y, w, h)."""
    assert step >= 5.0 and sw >= MIN_STROKE
    pad = sw * 0.55
    ix, iy = x + pad, y + pad
    iw, ih = w - 2.0 * pad, h - 2.0 * pad
    ir = max(0.0, left_rx - pad)
    out: list[str] = []
    if iw <= 0.6 or ih <= 0.6:
        return out
    c = step * 0.60
    while c < iw + ih:
        x1 = max(0.0, c - ih)
        y1 = c - x1
        x2 = min(iw, c)
        y2 = c - x2
        seg = (
            _clamp_segment_to_left_rounded(x1, y1, x2, y2, iw, ih, ir)
            if ir > 0.0
            else ((x1, y1, x2, y2) if (x2 - x1) >= 0.9 else None)
        )
        if seg is not None:
            sx1, sy1, sx2, sy2 = seg
            out.append(
                f'<line x1="{ix + sx1:.2f}" y1="{iy + sy1:.2f}" '
                f'x2="{ix + sx2:.2f}" y2="{iy + sy2:.2f}" '
                f'stroke="{stroke}" stroke-width="{sw:.2f}" stroke-linecap="butt"/>'
            )
        c += step
    return out


def dot_stripe(x: float, y: float, w: float, h: float, r: float = 1.25, fill: str = GRAY_DARK) -> list[str]:
    """Emit two staggered vertical columns of crisp filled circles for the WARN rail."""
    out: list[str] = []
    cx_left = x + w * 0.31
    cx_right = x + w * 0.69
    row_step = 4.6
    cy = y + 4.9
    row_idx = 0
    while cy <= y + h - 4.7:
        cx = cx_left if row_idx % 2 == 0 else cx_right
        out.append(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{fill}" stroke="none"/>')
        cy += row_step
        row_idx += 1
    return out


def filled_polygon(pts: list[tuple[float, float]], fill: str, stroke: str = "none", sw: float = 0.0, join: str = "miter") -> str:
    """Emit a closed polygon path."""
    d = " ".join(f"{'M' if i == 0 else 'L'}{px:.2f},{py:.2f}" for i, (px, py) in enumerate(pts)) + " Z"
    if stroke == "none":
        return f'<path d="{d}" fill="{fill}" stroke="none"/>'
    assert sw >= MIN_STROKE
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw:.2f}" stroke-linejoin="{join}"/>'


def h_arrow_right(
    left_box_edge: float,
    right_box_edge: float,
    y: float,
    stroke: str = INK,
    sw: float = 0.95,
    gap: float = 1.2,
    head_len: float = 5.8,
    head_w: float = 5.0,
) -> list[str]:
    """Draw a horizontal right-pointing arrow stopping clear of both box edges."""
    assert sw >= MIN_STROKE
    x1 = left_box_edge + gap
    tip_x = right_box_edge - gap
    base_x = tip_x - head_len
    bare = base_x - x1
    assert bare >= 12.0, f"visible bare arrow shaft below 12 pt: {bare:.2f} pt"
    hw = head_w / 2.0
    return [
        line(x1, y, base_x + 0.6, y, stroke=stroke, sw=sw),
        filled_polygon([(base_x, y - hw), (base_x, y + hw), (tip_x, y)], fill=stroke),
    ]


def draw_badge_reject(cx: float, cy: float) -> list[str]:
    """Solid black square badge holding a bold white vector X."""
    size = 14.4
    half = size / 2.0
    arm = 3.5
    return [
        f'<rect x="{cx - half:.2f}" y="{cy - half:.2f}" width="{size:.2f}" height="{size:.2f}" '
        f'rx="1.6" fill="{INK}" stroke="none"/>',
        f'<line x1="{cx - arm:.2f}" y1="{cy - arm:.2f}" x2="{cx + arm:.2f}" y2="{cy + arm:.2f}" '
        f'stroke="{PAPER}" stroke-width="1.75" stroke-linecap="round"/>',
        f'<line x1="{cx + arm:.2f}" y1="{cy - arm:.2f}" x2="{cx - arm:.2f}" y2="{cy + arm:.2f}" '
        f'stroke="{PAPER}" stroke-width="1.75" stroke-linecap="round"/>',
    ]


def draw_badge_warn(cx: float, cy: float) -> list[str]:
    """Dark-gray ink-bordered upright triangle badge holding a crisp white exclamation mark."""
    top_y = cy - 7.3
    bot_y = cy + 6.7
    half_base = 8.4
    return [
        filled_polygon(
            [(cx, top_y), (cx + half_base, bot_y), (cx - half_base, bot_y)],
            fill=GRAY_DARK,
            stroke=INK,
            sw=0.90,
            join="round",
        ),
        f'<line x1="{cx:.2f}" y1="{cy - 2.9:.2f}" x2="{cx:.2f}" y2="{cy + 1.5:.2f}" '
        f'stroke="{PAPER}" stroke-width="1.70" stroke-linecap="round"/>',
        f'<circle cx="{cx:.2f}" cy="{cy + 4.0:.2f}" r="1.05" fill="{PAPER}" stroke="none"/>',
    ]


def draw_badge_pass(cx: float, cy: float) -> list[str]:
    """Double-bordered accent stadium badge holding bold white OK."""
    ow, oh = 25.0, 15.6
    iw, ih = 20.6, 11.2
    return [
        rect(cx - ow / 2.0, cy - oh / 2.0, ow, oh, fill=PAPER, stroke=ACCENT, sw=0.88, rx=oh / 2.0),
        f'<rect x="{cx - iw / 2.0:.2f}" y="{cy - ih / 2.0:.2f}" width="{iw:.2f}" height="{ih:.2f}" '
        f'rx="{ih / 2.0:.2f}" fill="{ACCENT}" stroke="none"/>',
        text(cx, cy + 2.65, "OK", size=8.0, weight="bold", fill=PAPER, anchor="middle"),
    ]


def build_svg() -> str:
    body: list[str] = []

    # 1. Opaque white canvas backdrop (no border stroke).
    body.append(f'<rect x="0" y="0" width="{W:.1f}" height="{H:.1f}" fill="{PAPER}" stroke="none"/>')

    # 2. Title block + corner "Illustrative sample" marker pill.
    body.append(
        text(LEFT, 14.2, "Static plan-lint report and preview digest", size=10.6, weight="bold", fill=INK, anchor="start")
    )
    tag_w, tag_h = 72.0, 14.0
    tag_x = RIGHT - tag_w
    tag_y = 3.8
    body.append(rect(tag_x, tag_y, tag_w, tag_h, fill=TINT, stroke=GRAY_DARK, sw=0.82, rx=2.5, dash="2.8,1.8"))
    body.append(
        text(tag_x + tag_w / 2.0, tag_y + 9.6, "Illustrative sample", size=8.0, style="italic", fill=INK, anchor="middle")
    )
    body.append(
        text(
            LEFT,
            26.0,
            "Three illustrative admission outcomes: errors block, warnings note, pass previews",
            size=8.1,
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(line(LEFT, 31.8, RIGHT, 31.8, stroke=INK, sw=1.00))

    # 3. Compact top admission-gate context strip.
    flow_y = 39.2
    flow_h = 21.6
    flow_mid = flow_y + flow_h / 2.0
    n1_x, n1_w = LEFT, 94.0
    n2_x, n2_w = 118.0, 124.0
    n3_x, n3_w = 264.0, RIGHT - 264.0  # 101.2 pt

    body.append(rect(n1_x, flow_y, n1_w, flow_h, fill=TINT, stroke=GRAY_DARK, sw=0.90, rx=2.5))
    body.append(text(n1_x + n1_w / 2.0, flow_mid + 2.7, "Proposed workplan", size=8.0, fill=INK, anchor="middle"))

    body.extend(h_arrow_right(n1_x + n1_w, n2_x, flow_mid, stroke=INK, sw=0.95))

    body.append(
        f'<rect x="{n2_x:.2f}" y="{flow_y:.2f}" width="{n2_w:.2f}" height="{flow_h:.2f}" '
        f'rx="2.5" fill="{INK}" stroke="none"/>'
    )
    body.append(
        text(n2_x + n2_w / 2.0, flow_mid + 2.7, "Static plan lint (zero I/O)", size=8.0, weight="bold", fill=PAPER, anchor="middle")
    )

    body.extend(h_arrow_right(n2_x + n2_w, n3_x, flow_mid, stroke=INK, sw=0.95))

    body.append(rect(n3_x, flow_y, n3_w, flow_h, fill=PAPER, stroke=INK, sw=0.95, rx=2.5))
    body.append(text(n3_x + n3_w / 2.0, flow_mid + 2.7, "Admission outcome", size=8.0, weight="bold", fill=INK, anchor="middle"))

    # 4. Band 1: REJECT (blocked from execution).
    b1_y = 69.2
    hdr_h = 22.8
    row_h = 19.4
    b1_rows = [
        ("PL002", "Cycle detected between leaf-b and leaf-d", "DAG cycle"),
        ("PL003", "Overlapping write path module/clock on parallel leaves", "Write scope"),
        ("PL009", "Feature leaf missing base-failing check", "Base check"),
    ]
    b1_h = hdr_h + len(b1_rows) * row_h + 1.8
    b1_rx = 3.2
    b1_stripe_w = STRIPE_RIGHT - LEFT

    body.append(
        f'<rect x="{LEFT:.2f}" y="{b1_y:.2f}" width="{BAND_W:.2f}" height="{b1_h:.2f}" '
        f'rx="{b1_rx:.2f}" fill="{PAPER}" stroke="none"/>'
    )
    body.append(
        f'<path d="{left_rounded_rect_path(LEFT, b1_y, b1_stripe_w, b1_h, b1_rx)}" fill="{TINT}" stroke="none"/>'
    )
    body.extend(clip_diag_hatch(LEFT, b1_y, b1_stripe_w, b1_h, step=5.0, stroke=INK, sw=0.85, left_rx=b1_rx))
    body.append(
        f'<path d="{top_right_rounded_rect_path(STRIPE_RIGHT, b1_y, RIGHT - STRIPE_RIGHT, hdr_h, b1_rx)}" '
        f'fill="{GRAY_LIGHT}" stroke="none"/>'
    )
    body.append(line(STRIPE_RIGHT, b1_y + hdr_h, RIGHT, b1_y + hdr_h, stroke=INK, sw=1.05))
    body.append(line(STRIPE_RIGHT, b1_y, STRIPE_RIGHT, b1_y + b1_h, stroke=INK, sw=1.00))

    b1_hmid = b1_y + hdr_h / 2.0
    body.extend(draw_badge_reject(BADGE_CX, b1_hmid))
    body.append(text(TITLE_X, b1_hmid + 3.0, "REJECT", size=8.8, weight="bold", fill=INK, anchor="start"))
    body.append(text(90.0, b1_hmid + 2.9, "(blocked from execution)", size=8.2, fill=INK, anchor="start"))

    p1_w, p1_h = 79.0, 14.0
    p1_x = BODY_RIGHT - p1_w
    p1_y = b1_hmid - p1_h / 2.0
    body.append(f'<rect x="{p1_x:.2f}" y="{p1_y:.2f}" width="{p1_w:.2f}" height="{p1_h:.2f}" rx="2.2" fill="{INK}" stroke="none"/>')
    body.append(text(p1_x + p1_w / 2.0, b1_hmid + 2.65, "Return to planner", size=8.0, weight="bold", fill=PAPER, anchor="middle"))

    code_w, code_h = 37.0, 13.0
    msg_x = BODY_LEFT + code_w + 8.5
    for idx, (code, msg, cat) in enumerate(b1_rows):
        ry = b1_y + hdr_h + idx * row_h
        rmid = ry + row_h / 2.0 + 0.5
        if idx > 0:
            body.append(line(BODY_LEFT, ry + 0.5, BODY_RIGHT, ry + 0.5, stroke=GRAY_LIGHT, sw=MIN_STROKE))
        body.append(rect(BODY_LEFT, rmid - code_h / 2.0, code_w, code_h, fill=TINT, stroke=INK, sw=MIN_STROKE, rx=2.0))
        body.append(text(BODY_LEFT + code_w / 2.0, rmid + 2.65, code, size=8.0, weight="bold", fill=INK, anchor="middle"))
        body.append(text(msg_x, rmid + 2.75, msg, size=8.3, fill=INK, anchor="start"))
        body.append(text(BODY_RIGHT, rmid + 2.65, cat, size=8.0, style="italic", fill=GRAY_DARK, anchor="end"))

    # Crisp outer stroke drawn last to seal corners cleanly.
    body.append(rect(LEFT, b1_y, BAND_W, b1_h, fill="none", stroke=INK, sw=1.40, rx=b1_rx))

    # 5. Band 2: WARN (admitted with notice).
    b2_y = b1_y + b1_h + 7.6
    b2_row_h = 20.6
    b2_h = hdr_h + b2_row_h + 1.2
    b2_rx = 3.2

    body.append(
        f'<rect x="{LEFT:.2f}" y="{b2_y:.2f}" width="{BAND_W:.2f}" height="{b2_h:.2f}" '
        f'rx="{b2_rx:.2f}" fill="{PAPER}" stroke="none"/>'
    )
    body.extend(dot_stripe(LEFT, b2_y, b1_stripe_w, b2_h, r=1.22, fill=GRAY_DARK))
    body.append(line(STRIPE_RIGHT, b2_y + hdr_h, RIGHT, b2_y + hdr_h, stroke=GRAY_DARK, sw=0.88, dash="3.2,2.2"))
    body.append(line(STRIPE_RIGHT, b2_y, STRIPE_RIGHT, b2_y + b2_h, stroke=GRAY_DARK, sw=0.88, dash="3.0,2.2"))

    b2_hmid = b2_y + hdr_h / 2.0
    body.extend(draw_badge_warn(BADGE_CX, b2_hmid))
    body.append(text(TITLE_X, b2_hmid + 3.0, "WARN", size=8.8, weight="bold", fill=INK, anchor="start"))
    body.append(text(86.8, b2_hmid + 2.9, "(admitted with notice)", size=8.2, fill=GRAY_DARK, anchor="start"))

    p2_w, p2_h = 62.0, 14.0
    p2_x = BODY_RIGHT - p2_w
    p2_y = b2_hmid - p2_h / 2.0
    body.append(rect(p2_x, p2_y, p2_w, p2_h, fill=PAPER, stroke=GRAY_DARK, sw=0.85, rx=2.2, dash="3.0,1.9"))
    body.append(text(p2_x + p2_w / 2.0, b2_hmid + 2.65, "Non-blocking", size=8.0, fill=GRAY_DARK, anchor="middle"))

    w_mid = b2_y + hdr_h + b2_row_h / 2.0 + 0.4
    body.append(rect(BODY_LEFT, w_mid - code_h / 2.0, code_w, code_h, fill=PAPER, stroke=GRAY_DARK, sw=MIN_STROKE, rx=2.0, dash="2.6,1.6"))
    body.append(text(BODY_LEFT + code_w / 2.0, w_mid + 2.65, "PL013", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text(msg_x, w_mid + 2.75, "Multi-outcome warning: consider splitting leaf-e", size=8.3, fill=INK, anchor="start"))
    body.append(text(BODY_RIGHT, w_mid + 2.65, "Granularity", size=8.0, style="italic", fill=GRAY_DARK, anchor="end"))

    body.append(rect(LEFT, b2_y, BAND_W, b2_h, fill="none", stroke=GRAY_DARK, sw=1.08, rx=b2_rx, dash="5.0,2.6"))

    # 6. Band 3: PASS (ready for human review) -- double-bordered focal band.
    b3_y = b2_y + b2_h + 7.6
    dbl_inset = 3.2  # yields 2.00 pt crisp clear white channel between 1.35 pt ink and 1.05 pt accent borders
    p_row_h = 19.2
    notice_h = 19.6
    b3_in_h = hdr_h + 3 * p_row_h + notice_h
    b3_h = b3_in_h + 2.0 * dbl_inset
    b3_ix = LEFT + dbl_inset  # 5.2 pt
    b3_iy = b3_y + dbl_inset
    b3_iw = BAND_W - 2.0 * dbl_inset  # 356.8 pt
    b3_ir = b3_ix + b3_iw  # 362.0 pt
    b3_orx = 4.0
    b3_irx = 1.8

    # Outer double frame fill.
    body.append(rect(LEFT, b3_y, BAND_W, b3_h, fill=PAPER, stroke=INK, sw=1.35, rx=b3_orx))
    # Solid accent left stripe inside inner frame.
    body.append(
        f'<path d="{left_rounded_rect_path(b3_ix, b3_iy, STRIPE_RIGHT - b3_ix, b3_in_h, b3_irx)}" '
        f'fill="{ACCENT}" stroke="none"/>'
    )
    # Tinted header bar.
    body.append(
        f'<path d="{top_right_rounded_rect_path(STRIPE_RIGHT, b3_iy, b3_ir - STRIPE_RIGHT, hdr_h, b3_irx)}" '
        f'fill="{TINT}" stroke="none"/>'
    )
    # Tinted preview-only footer strip inside PASS band.
    notice_y = b3_iy + hdr_h + 3 * p_row_h
    body.append(
        f'<path d="{bottom_right_rounded_rect_path(STRIPE_RIGHT, notice_y, b3_ir - STRIPE_RIGHT, notice_h, b3_irx)}" '
        f'fill="{TINT}" stroke="none"/>'
    )
    body.append(line(STRIPE_RIGHT, b3_iy + hdr_h, b3_ir, b3_iy + hdr_h, stroke=ACCENT, sw=1.05))
    body.append(line(STRIPE_RIGHT, notice_y, b3_ir, notice_y, stroke=ACCENT, sw=0.85, dash="3.4,2.2"))
    body.append(line(STRIPE_RIGHT, b3_iy, STRIPE_RIGHT, b3_iy + b3_in_h, stroke=INK, sw=0.92))

    b3_hmid = b3_iy + hdr_h / 2.0
    body.extend(draw_badge_pass(BADGE_CX, b3_hmid))
    body.append(text(TITLE_X, b3_hmid + 3.0, "PASS", size=8.8, weight="bold", fill=INK, anchor="start"))
    body.append(text(79.8, b3_hmid + 2.9, "(ready for human review)", size=8.2, fill=INK, anchor="start"))

    # Double-bordered white disposition pill with drawn vector checkmark.
    p3_w, p3_h = 88.0, 15.2
    p3_x = 355.0 - p3_w
    p3_y = b3_hmid - p3_h / 2.0
    body.append(rect(p3_x, p3_y, p3_w, p3_h, fill=PAPER, stroke=ACCENT, sw=0.85, rx=2.6))
    body.append(rect(p3_x + 2.1, p3_y + 2.1, p3_w - 4.2, p3_h - 4.2, fill=PAPER, stroke=ACCENT, sw=MIN_STROKE, rx=1.4))
    ck_x = p3_x + 7.6
    ck_y = b3_hmid + 0.3
    body.append(
        f'<path d="M{ck_x:.2f},{ck_y:.2f} L{ck_x + 2.2:.2f},{ck_y + 2.3:.2f} L{ck_x + 6.1:.2f},{ck_y - 2.6:.2f}" '
        f'fill="none" stroke="{ACCENT}" stroke-width="1.35" stroke-linecap="round" stroke-linejoin="round"/>'
    )
    body.append(text(p3_x + 17.6, b3_hmid + 2.65, "To human review", size=8.0, weight="bold", fill=INK, anchor="start"))

    # Three structured preview rows.
    key_x = BODY_LEFT
    val_x = 104.0
    div_r = 354.5

    # Row 1: Checks summary.
    pr0_mid = b3_iy + hdr_h + p_row_h * 0.5
    body.append(text(key_x, pr0_mid + 2.75, "Checks", size=8.3, weight="bold", fill=INK, anchor="start"))
    body.append(
        text(
            val_x,
            pr0_mid + 2.75,
            "PL001 to PL011 errors = 0\u00a0\u00a0|\u00a0\u00a0Warnings (PL012, PL013) = 0",
            size=8.2,
            fill=INK,
            anchor="start",
        )
    )

    # Row 2: Deterministic topological ordering.
    pr1_y = b3_iy + hdr_h + p_row_h
    pr1_mid = pr1_y + p_row_h * 0.5
    body.append(line(BODY_LEFT, pr1_y, div_r, pr1_y, stroke=GRAY_LIGHT, sw=MIN_STROKE))
    body.append(text(key_x, pr1_mid + 2.75, "Topological order", size=8.3, weight="bold", fill=INK, anchor="start"))
    body.append(
        text(
            val_x,
            pr1_mid + 2.75,
            "Deterministic, dependency-first; ties broken by task ID",
            size=8.2,
            fill=INK,
            anchor="start",
        )
    )

    # Row 3: SHA-256 content digest chip + per-task digests.
    pr2_y = b3_iy + hdr_h + 2.0 * p_row_h
    pr2_mid = pr2_y + p_row_h * 0.5
    body.append(line(BODY_LEFT, pr2_y, div_r, pr2_y, stroke=GRAY_LIGHT, sw=MIN_STROKE))
    body.append(text(key_x, pr2_mid + 2.75, "Source digest", size=8.3, weight="bold", fill=INK, anchor="start"))
    chip_w, chip_h = 103.0, 13.0
    body.append(rect(val_x, pr2_mid - chip_h / 2.0, chip_w, chip_h, fill=TINT, stroke=ACCENT, sw=MIN_STROKE, rx=2.0))
    body.append(
        text(val_x + chip_w / 2.0, pr2_mid + 2.65, "sha256: <truncated sample>", size=8.0, fill=INK, anchor="middle")
    )
    body.append(text(val_x + chip_w + 6.5, pr2_mid + 2.75, "+ per-task digests", size=8.2, fill=GRAY_DARK, anchor="start"))

    # Read-only non-transactional preview footer strip inside PASS band.
    n_mid = notice_y + notice_h / 2.0
    dm_cx, dm_r = BODY_LEFT + 3.6, 3.1
    body.append(
        filled_polygon(
            [(dm_cx, n_mid - dm_r), (dm_cx + dm_r, n_mid), (dm_cx, n_mid + dm_r), (dm_cx - dm_r, n_mid)],
            fill=PAPER,
            stroke=ACCENT,
            sw=0.95,
        )
    )
    body.append(
        f'<text x="{BODY_LEFT + 11.2:.2f}" y="{n_mid + 2.65:.2f}" font-family="{FONT}" '
        f'font-size="8.0" fill="{INK}" text-anchor="start">'
        f'<tspan font-weight="bold" fill="{ACCENT}">{escape("Preview only:")}</tspan>'
        f'{escape(" no tasks submitted; not an import transaction or revision mechanism.")}'
        f"</text>"
    )

    # Seal inner accent border on top.
    body.append(rect(b3_ix, b3_iy, b3_iw, b3_in_h, fill="none", stroke=ACCENT, sw=1.05, rx=b3_irx))

    # 7. Single-row monochrome-safe swatch legend.
    leg_y = b3_y + b3_h + 9.0
    sw_sz = 10.6
    leg_mid = leg_y + sw_sz / 2.0

    # Swatch 1: REJECT hatched black square.
    s1_x = 10.0
    body.append(f'<rect x="{s1_x:.2f}" y="{leg_y:.2f}" width="{sw_sz:.2f}" height="{sw_sz:.2f}" fill="{TINT}" stroke="none"/>')
    body.extend(clip_diag_hatch(s1_x, leg_y, sw_sz, sw_sz, step=5.0, stroke=INK, sw=MIN_STROKE))
    body.append(rect(s1_x, leg_y, sw_sz, sw_sz, fill="none", stroke=INK, sw=1.15, rx=1.2))
    body.append(text(s1_x + sw_sz + 4.8, leg_mid + 2.65, "Hard error (blocks dispatch)", size=8.0, fill=INK, anchor="start"))

    # Swatch 2: WARN dotted dashed square.
    s2_x = 136.5
    body.append(rect(s2_x, leg_y, sw_sz, sw_sz, fill=PAPER, stroke=GRAY_DARK, sw=0.95, rx=1.2, dash="2.8,1.8"))
    for dx, dy in [(3.4, 3.4), (7.2, 3.4), (3.4, 7.2), (7.2, 7.2)]:
        body.append(f'<circle cx="{s2_x + dx:.2f}" cy="{leg_y + dy:.2f}" r="1.05" fill="{GRAY_DARK}" stroke="none"/>')
    body.append(text(s2_x + sw_sz + 4.8, leg_mid + 2.65, "Warning (non-blocking)", size=8.0, fill=INK, anchor="start"))

    # Swatch 3: PASS double-framed solid accent square.
    s3_x = 247.5
    body.append(rect(s3_x, leg_y, sw_sz, sw_sz, fill=PAPER, stroke=INK, sw=0.90, rx=1.4))
    in_pad = 2.4
    in_sz = sw_sz - 2.0 * in_pad
    body.append(
        f'<rect x="{s3_x + in_pad:.2f}" y="{leg_y + in_pad:.2f}" width="{in_sz:.2f}" height="{in_sz:.2f}" '
        f'fill="{ACCENT}" stroke="none"/>'
    )
    body.append(text(s3_x + sw_sz + 4.8, leg_mid + 2.65, "Clean preview (digest frozen)", size=8.0, fill=INK, anchor="start"))

    # 8. Two-line illustrative source note footer.
    rule_y = leg_y + sw_sz + 7.2
    body.append(line(LEFT, rule_y, RIGHT, rule_y, stroke=GRAY_LIGHT, sw=MIN_STROKE))
    body.append(
        text(
            LEFT,
            rule_y + 10.6,
            "Constructed, illustrative payload; verified rule IDs and preview contract (December 10, 2026).",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(
        text(
            LEFT,
            rule_y + 20.6,
            "Reference harness; runs after planning, before worker tokens are spent. See the sources in the caption.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    assert rule_y + 24.0 <= H, f"content exceeds canvas height: {rule_y + 24.0:.2f} > {H:.2f}"
    raw = svg(W, H, body, TITLE, ALT)

    # Self-checks before returning.
    assert "\u2014" not in raw, "em dash (U+2014) found in generated SVG"
    assert "<image" not in raw.lower(), "raster <image> tag found in generated SVG"
    assert 'stroke-width="0"' not in raw, "zero stroke-width attribute found in generated SVG"
    for m in re.finditer(r'stroke-width="([0-9.]+)"', raw):
        val = float(m.group(1))
        assert val >= 0.80, f"stroke-width below 0.80 pt: {val}"
    for m in re.finditer(r'font-size="([0-9.]+)"', raw):
        val = float(m.group(1))
        assert val >= 8.0, f"font-size below 8.0 pt: {val}"
    return raw


def build_spec() -> str:
    assert '"' not in ALT and "{" not in ALT and "}" not in ALT, "Alt text contains forbidden characters"
    assert "\u2014" not in CAPTION and "\u2014" not in ALT, "em dash found in caption or alt text"
    spec = SPEC_TEMPLATE.format(
        fig_id=FIG_ID,
        title=TITLE,
        height=H,
        height_in=H / PT_PER_IN,
        caption=CAPTION,
        alt=ALT,
    )
    assert "\u2014" not in spec, "em dash found in spec"
    return spec


def main() -> int:
    out_dir = FIGURES / "ch08"
    out_dir.mkdir(parents=True, exist_ok=True)
    src_svg = out_dir / f"{SLUG}.src.svg"
    spec_md = out_dir / f"{SLUG}.spec.md"
    src_svg.write_text(build_svg(), encoding="utf-8")
    spec_md.write_text(build_spec(), encoding="utf-8")
    finish(src_svg)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
