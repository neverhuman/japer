#!/usr/bin/env python3
"""Draw Figure 20-3: Directed lineage graph under a withdrawn input grant.

Chapter 20 derivation graph (Section 20.5.2, A Lineage Graph; cross-referenced in
Sections 20.5.3 and 20.10.1) built using tools/figures/theme.py:
- Four-column, planar (zero-crossing), left-to-right DAG of 9 rounded artifact nodes
  at full printed text width (5.10 in = 367.2 pt) and 508.0 pt height, keeping every
  label horizontal, sentence-case, and >= 8.0 pt in Linux Biolinum O:
  - 4 unaffected clean inputs (opaque white fill, 0.95 pt solid GRAY_DARK border,
    tinted header tagged [OK] Clean, tinted bottom id | grant slot):
    Internal eval suite, Base weights (licensed), Harness rules, Contract v2.
  - 1 revocation trigger input (double solid border pairing outer 1.65 pt ACCENT
    and inner 0.85 pt INK inset 2.4 pt, inverted ACCENT header tagged [X] REVOKED,
    opaque white body, tinted footer g0 | revoked): Third-party dataset G.
  - 4 downstream tainted artifacts (pure-vector 45-degree diagonal hatching with
    5.15 pt perpendicular spacing and 1.15 pt GRAY_LIGHT stroke over opaque white,
    1.40 pt dashed INK border, inverted INK header tagged [!] STOP-USE, opaque white
    text plate leaving a wide hatched apron on all sides, tinted footer id | grant):
    Merged training slice (d5 | hold), Fine-tuned checkpoint (m6 | hold),
    Prior eval receipt (v7 | void; stale; invalidated), and
    Deployed release R (r8 | hold; artifact + config digest).
- 8 directed edges with pure filled vector arrowheads stopping 0.7 pt clear of node
  edges and every visible bare shaft well above 12.0 pt (redundant stroke weight and
  dash encodings plus opaque paper knockout halos):
  - 4 tainted derivation edges: 1.65 pt solid INK (propagating forward from G).
  - 3 clean derivation edges: 0.95 pt solid GRAY_DARK with derived from knockouts.
  - 1 evaluation edge: 1.10 pt dashed GRAY_DARK with evaluated by knockout.
- Bottom four-box shaded disposition strip (Revoke access, Retrain without G,
  Replace component, Counsel review) plus exact-forgetting boundary note.
- Aligned two-row monochrome-safe legend (nodes and edges) and two-line footer.

Illustrative diagram (generic capability pipeline inspired by W3C PROV-DM concepts;
makes no empirical measurement or legal ruling; zero ledger IDs in SVG or caption).
Complies with Amazon KDP paperback print rules (367.2 pt width, <= 545.0 pt height,
pure vector, zero rasters, >= 10% gray shading fill #E6E6E3, Linux Biolinum O >= 8.0 pt,
every non-zero stroke >= 0.85 pt, zero em dashes, redundant B&W-safe encodings).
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
    finish,
    line,
    path,
    rect,
    svg,
    text,
)

# >= 10% black-ink tint for KDP-legible paperback shading (per KDP print spec).
TINT_KDP = "#E6E6E3"

W = round(TEXT_WIDTH_IN * PT_PER_IN, 1)  # 367.2 pt (5.10 in)
H = 508.0

TITLE = "Directed lineage graph under a withdrawn input grant"
SUBTITLE = "Forward trace marks tainted descendants for stop-use while clean inputs remain reusable"

CAPTION = (
    "Figure 20-3. Illustrative directed lineage graph showing how withdrawing one input "
    "grant propagates stop-use and receipt invalidation to downstream artifacts while "
    "unaffected inputs remain reusable."
)

# NOTE: Zero double quotes, curly braces, or em dashes in ALT (also reused as SVG <desc>).
ALT = (
    "Left-to-right directed acyclic graph with nine rounded nodes across four columns "
    "labeled 1. Inputs, 2. Data prep, 3. Tuning, and 4. Outputs, where every node carries "
    "a bottom footer slot showing its identifier and grant state. "
    "A top direction arrow reads Forward traversal from revoked grant (node footer: id | grant). "
    "Thick solid black arrows trace tainted derivation, thin solid gray arrows show clean "
    "derived-from inputs, and a dashed gray arrow marks evaluated by. "
    "Four white solid-bordered nodes marked [OK] Clean stay unaffected in column 1: "
    "Internal eval suite (e3 | internal), Base weights (licensed) (b1 | licensed), "
    "Harness rules (h4 | internal), and Contract v2 (c2 | internal). "
    "One double-bordered teal node marked [X] REVOKED in an inverted teal header, "
    "Third-party dataset G (g0 | revoked), sits in column 1 as the revocation trigger. "
    "Thick solid black arrows propagate forward from dataset G into four diagonally hatched, "
    "dashed-black-bordered nodes topped with inverted black headers marked [!] STOP-USE: "
    "Merged training slice (d5 | hold) in column 2; Fine-tuned checkpoint (m6 | hold) in "
    "column 3, which also receives a clean input arrow from Base weights (licensed); "
    "Prior eval receipt (v7 | void) in upper column 4, labeled stale and invalidated, which "
    "also receives a dashed evaluated-by arrow from Internal eval suite; and Deployed "
    "release R (r8 | hold) in lower column 4, labeled artifact plus config digest, which also "
    "receives clean input arrows from Harness rules and Contract v2. "
    "A shaded strip across the bottom presents four white disposition boxes labeled "
    "Revoke access, Retrain without G, Replace component, and Counsel review, followed by "
    "an italic line stating No claim that trained weights forget a removed input exactly. "
    "Below a divider sit a two-row monochrome-safe legend for the three node states and "
    "three arrow types, and a footer stating this is an illustrative pipeline where a digest "
    "proves identity rather than permission, operational only and not legal advice."
)

SPEC = """# Figure 20-3: {title}

- **Figure ID:** fig-20-3 (`fig-20-3`, `figures/ch20/fig-20-3-lineage-withdrawn-grant.svg`)
- **Title:** {title}
- **Kind:** directed acyclic derivation graph with forward blast-radius marking (pure vector SVG; horizontal sentence-case labels throughout, at least 8.0 pt)
- **Section:** 20.5 (`20.5.2` A Lineage Graph; cross-referenced in `20.5.3` Withdrawn Grants and Stop-Use and `20.10.1` Inputs You Had No Right to Use, `s05-rights-and-lineage.md`)
- **Purpose:** Demonstrate how revoking a single third-party input grant propagates forward across derived datasets, tuned weights, cached evaluation receipts, and the deployed release while leaving unaffected input branches clearly marked for reuse.
- **Data:** illustrative (generic capability pipeline inspired by W3C PROV-DM concepts, `L-Ch20-3`, conceptual companion to `B-07` and `GAP-12`; not the chapter Lab scenario and makes no empirical measurement or legal ruling)
- **Elements:** Opaque white backdrop at 367.2 pt (5.10 in) width by 508.0 pt height. Header with 10.2 pt bold title, 8.1 pt dark-gray subtitle, and full-width 1.10 pt solid black rule, followed by a full-width 0.95 pt directional traversal arrow broken by an opaque white knockout reading `Forward traversal from revoked grant (node footer: id | grant)` and four `#E6E6E3`-shaded (`>= 10%` KDP-legible gray) stage headers: `1. Inputs` (74.2 pt wide), `2. Data prep` (71.0 pt), `3. Tuning` (71.0 pt), and `4. Outputs` (77.0 pt), separated by three 22.0 pt inter-column gutters. Planar zero-crossing DAG of nine rounded rectangles (`rx = 3.8`), each holding a top status band, centered horizontal label, and `#E6E6E3` bottom `id | grant` footer slot separated by a 0.85 pt horizontal rule, using triple-redundant grayscale-safe encoding: four unaffected clean nodes in column 1 (`#FFFFFF` fill, 0.95 pt solid dark-gray border, `#E6E6E3` header `[OK] Clean`): `Internal eval suite` (`e3 | internal`), `Base weights (licensed)` (`b1 | licensed`), `Harness rules` (`h4 | internal`), and `Contract v2` (`c2 | internal`); one revocation trigger in column 1 beneath the `Grant withdrawn` eyebrow (double solid border pairing an outer 1.65 pt accent frame with an inner 0.85 pt black keyline inset 2.4 pt, opaque white body, inverted accent header with white `[X] REVOKED`, footer `g0 | revoked`): `Third-party dataset G`; and four downstream tainted nodes beneath the `Forward stop-use propagation` eyebrow (pure-vector 45-degree diagonal hatching over opaque white with 5.15 pt perpendicular spacing and 1.15 pt light-gray lines analytically clipped to each body, unbroken 1.40 pt dashed black outer border, inset inverted black header pill with white `[!] STOP-USE`, centered opaque white knockout text plate leaving generous hatched aprons around the copy): `Merged training slice` (`d5 | hold`) in column 2, `Fine-tuned checkpoint` (`m6 | hold`) in column 3, `Prior eval receipt` (`v7 | void`, italic sub-label `stale; invalidated`) in upper column 4, and `Deployed release R` (`r8 | hold`, sub-label `artifact + config digest`) in lower column 4. Eight directed edges rendered with pure filled vector arrowheads clearing painted node ink edges by at least 0.78 pt (every visible bare shaft at least 13.5 pt): four 1.65 pt solid black tainted derivation edges (`Third-party dataset G` to `Merged training slice`, `Merged training slice` to `Fine-tuned checkpoint`, `Fine-tuned checkpoint` branching orthogonally up to `Prior eval receipt` and down to `Deployed release R` with an opaque white `derived from` knockout on the vertical drop); three 0.95 pt solid dark-gray clean derivation edges (`Base weights (licensed)` branching orthogonally up into `Fine-tuned checkpoint`, `Harness rules` to `Deployed release R`, and `Contract v2` to `Deployed release R`), each carrying a centered opaque white `derived from` knockout; and one 1.10 pt dashed dark-gray evaluation edge from `Internal eval suite` straight to `Prior eval receipt` carrying an italic `evaluated by` knockout. Below the DAG sits a full-width `#E6E6E3` disposition container (62.0 pt tall, 0.95 pt solid black border) titled `Disposition options after stop-use:` with subtitle `select per tainted artifact`, four equal white rounded cards (`Revoke access` / `block reads, APIs`; `Retrain without G` / `clean slice only`; `Replace component` / `swap weight, code`; `Counsel review` / `scope hold, notice`), and the centered italic caveat `No claim that trained weights forget a removed input exactly.`. Beneath a 0.85 pt light-gray rule sit a column-aligned two-row monochrome-safe legend matching the three node styles and three arrow styles (legend arrow bare shafts 14.6 to 15.0 pt) and a two-line footer stating that the pipeline is illustrative, that a digest proves identity rather than permission, that the diagram is operational only rather than legal advice, and pointing to the sources in the caption.
- **The one thing to see:** A forward lineage trace isolates the exact descendants requiring stop-use and receipt invalidation after one input grant is revoked, while showing which unaffected components survive for reuse.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch20_lineage_graph.py`. Do not redraw or relabel; change the generator.
"""

# Nominal box-center offsets equal half outer stroke + >= 0.78 pt visible air gap.
CLEAR_CLEAN = 1.3    # 0.95 / 2 + 0.825 pt air gap
CLEAR_REVOKED = 1.6  # 1.65 / 2 + 0.775 pt air gap
CLEAR_TAINTED = 1.5  # 1.40 / 2 + 0.800 pt air gap
MIN_SW = 0.85


def _top_round_path(x: float, y: float, w: float, h: float, r: float) -> str:
    """Closed path for a rectangle rounded only on its top two corners."""
    r = min(r, w * 0.5, h)
    return (
        f"M{x + r:.2f},{y:.2f} "
        f"L{x + w - r:.2f},{y:.2f} "
        f"A{r:.2f},{r:.2f} 0 0 1 {x + w:.2f},{y + r:.2f} "
        f"L{x + w:.2f},{y + h:.2f} "
        f"L{x:.2f},{y + h:.2f} "
        f"L{x:.2f},{y + r:.2f} "
        f"A{r:.2f},{r:.2f} 0 0 1 {x + r:.2f},{y:.2f} Z"
    )


def _bot_round_path(x: float, y: float, w: float, h: float, r: float) -> str:
    """Closed path for a rectangle rounded only on its bottom two corners."""
    r = min(r, w * 0.5, h)
    return (
        f"M{x:.2f},{y:.2f} "
        f"L{x + w:.2f},{y:.2f} "
        f"L{x + w:.2f},{y + h - r:.2f} "
        f"A{r:.2f},{r:.2f} 0 0 1 {x + w - r:.2f},{y + h:.2f} "
        f"L{x + r:.2f},{y + h:.2f} "
        f"A{r:.2f},{r:.2f} 0 0 1 {x:.2f},{y + h - r:.2f} Z"
    )


def _filled_arrow_head(tx: float, ty: float, dx: float, dy: float, length: float, half_w: float, fill: str) -> str:
    """Emit a pure filled triangular arrowhead pointing toward (tx, ty) along unit vector (dx, dy)."""
    bx = tx - dx * length
    by = ty - dy * length
    px = -dy * half_w
    py = dx * half_w
    d = f"M{tx:.2f},{ty:.2f} L{bx + px:.2f},{by + py:.2f} L{bx - px:.2f},{by - py:.2f} Z"
    return f'<path d="{d}" fill="{fill}" stroke="none"/>'


def straight_arrow(
    x1: float,
    y1: float,
    x2: float,
    y2: float,
    stroke: str = INK,
    sw: float = 1.0,
    dash: str = "",
    head_len: float = 5.6,
    head_hw: float = 2.7,
) -> list[str]:
    """Emit a straight shaft stopping at the arrowhead base plus a filled triangular head."""
    assert sw >= MIN_SW, f"stroke below {MIN_SW} pt: {sw}"
    vx, vy = x2 - x1, y2 - y1
    dist = math.hypot(vx, vy)
    assert dist > head_len + 1.0, f"arrow too short: {dist:.2f}"
    dx, dy = vx / dist, vy / dist
    sx, sy = x2 - dx * (head_len - 0.6), y2 - dy * (head_len - 0.6)
    return [
        line(x1, y1, sx, sy, stroke=stroke, sw=sw, dash=dash),
        _filled_arrow_head(x2, y2, dx, dy, head_len, head_hw, stroke),
    ]


def elbow_arrow(
    x1: float,
    y1: float,
    cx: float,
    cy: float,
    x2: float,
    y2: float,
    radius: float = 4.0,
    stroke: str = INK,
    sw: float = 1.0,
    dash: str = "",
    head_len: float = 5.8,
    head_hw: float = 2.8,
) -> list[str]:
    """Emit a single-bend orthogonal rounded L-arrow (x1,y1) -> (cx,cy) -> (x2,y2)."""
    assert sw >= MIN_SW, f"stroke below {MIN_SW} pt: {sw}"
    v1x, v1y = cx - x1, cy - y1
    v2x, v2y = x2 - cx, y2 - cy
    l1, l2 = math.hypot(v1x, v1y), math.hypot(v2x, v2y)
    u1x, u1y = v1x / l1, v1y / l1
    u2x, u2y = v2x / l2, v2y / l2
    r = min(radius, l1 * 0.4, (l2 - head_len) * 0.4)
    p1x, p1y = cx - u1x * r, cy - u1y * r
    p2x, p2y = cx + u2x * r, cy + u2y * r
    sx, sy = x2 - u2x * (head_len - 0.6), y2 - u2y * (head_len - 0.6)
    d = f"M{x1:.2f},{y1:.2f} L{p1x:.2f},{p1y:.2f} Q{cx:.2f},{cy:.2f} {p2x:.2f},{p2y:.2f} L{sx:.2f},{sy:.2f}"
    return [
        path(d, stroke=stroke, sw=sw, dash=dash, fill="none"),
        _filled_arrow_head(x2, y2, u2x, u2y, head_len, head_hw, stroke),
    ]


def diag_hatch_rect(
    x: float,
    y: float,
    w: float,
    h: float,
    perp_step: float = 5.15,
    stroke: str = GRAY_LIGHT,
    sw: float = 1.15,
    inset: float = 0.7,
    phase: float = 0.45,
) -> list[str]:
    """Emit pure-vector 45-degree diagonal hatch segments clipped analytically to a rectangle.

    Uses perpendicular spacing perp_step (>= 5.0 pt) between adjacent diagonals (line step
    along x + y = c is perp_step * sqrt(2)). Emitting explicit clipped segments avoids SVG
    <pattern> rasterization or transform-scaled hairline artifacts during PDF conversion.
    """
    assert perp_step >= 5.0, f"hatch perpendicular step below 5.0 pt: {perp_step}"
    assert sw >= MIN_SW, f"hatch stroke below {MIN_SW} pt: {sw}"
    ix, iy = x + inset, y + inset
    iw, ih = w - 2.0 * inset, h - 2.0 * inset
    if iw <= 0.5 or ih <= 0.5:
        return []
    c_step = perp_step * math.sqrt(2.0)
    out: list[str] = []
    c = c_step * phase
    while c < iw + ih:
        u1 = max(0.0, c - ih)
        u2 = min(iw, c)
        if (u2 - u1) * math.sqrt(2.0) >= 1.4:
            x1, y1 = ix + u1, iy + (c - u1)
            x2, y2 = ix + u2, iy + (c - u2)
            out.append(line(x1, y1, x2, y2, stroke=stroke, sw=sw))
        c += c_step
    return out


def knockout_label(
    cx: float,
    cy: float,
    label: str,
    pad_w: float,
    box_h: float = 11.4,
    size: float = 8.0,
    weight: str = "normal",
    style: str = "normal",
    fill: str = GRAY_DARK,
) -> list[str]:
    """Render an opaque PAPER knockout pill centered at (cx, cy) behind a horizontal label."""
    return [
        rect(cx - pad_w * 0.5, cy - box_h * 0.5, pad_w, box_h, fill=PAPER, stroke="none", sw=0, rx=1.8),
        text(cx, cy + size * 0.32, label, size=size, weight=weight, style=style, fill=fill, anchor="middle"),
    ]


def draw_clean_node(
    x: float,
    y: float,
    w: float,
    h: float,
    lines: list[tuple[str, float, str, str]],
    footer: str,
    rx: float = 3.8,
) -> list[str]:
    """Render an unaffected clean artifact node (white fill, solid GRAY_DARK border, [OK] Clean)."""
    hdr_h = 13.8
    ftr_h = 13.5
    cx = x + w * 0.5
    els: list[str] = [
        rect(x, y, w, h, fill=PAPER, stroke="none", sw=0, rx=rx),
        f'<path d="{_top_round_path(x, y, w, hdr_h, rx)}" fill="{TINT_KDP}" stroke="none"/>',
        f'<path d="{_bot_round_path(x, y + h - ftr_h, w, ftr_h, rx)}" fill="{TINT_KDP}" stroke="none"/>',
        line(x + 0.4, y + hdr_h, x + w - 0.4, y + hdr_h, stroke=GRAY_LIGHT, sw=0.85),
        line(x + 0.4, y + h - ftr_h, x + w - 0.4, y + h - ftr_h, stroke=GRAY_LIGHT, sw=0.85),
        rect(x, y, w, h, fill="none", stroke=GRAY_DARK, sw=0.95, rx=rx),
        text(cx, y + 9.6, "[OK] Clean", size=8.0, weight="bold", fill=INK, anchor="middle"),
    ]
    body_mid = y + hdr_h + (h - hdr_h - ftr_h) * 0.5
    line_gap = 9.8
    start_y = body_mid - (len(lines) - 1) * line_gap * 0.5 + 2.6
    for idx, (s, sz, wt, col) in enumerate(lines):
        els.append(text(cx, start_y + idx * line_gap, s, size=sz, weight=wt, fill=col, anchor="middle"))
    els.append(text(cx, y + h - 4.1, footer, size=8.0, weight="normal", fill=INK, anchor="middle"))
    return els


def draw_revoked_node(
    x: float,
    y: float,
    w: float,
    h: float,
    lines: list[tuple[str, float, str, str]],
    footer: str,
    rx: float = 4.0,
) -> list[str]:
    """Render the revoked trigger node (double solid ACCENT + INK border, inverted ACCENT header)."""
    inset = 2.4
    ix, iy, iw, ih = x + inset, y + inset, w - 2.0 * inset, h - 2.0 * inset
    irx = max(1.6, rx - inset)
    hdr_h = 14.4
    ftr_h = 14.0
    cx = x + w * 0.5
    els: list[str] = [
        rect(x, y, w, h, fill=PAPER, stroke=ACCENT, sw=1.65, rx=rx),
        rect(ix, iy, iw, ih, fill=PAPER, stroke="none", sw=0, rx=irx),
        f'<path d="{_top_round_path(ix, iy, iw, hdr_h, irx)}" fill="{ACCENT}" stroke="none"/>',
        f'<path d="{_bot_round_path(ix, iy + ih - ftr_h, iw, ftr_h, irx)}" fill="{TINT_KDP}" stroke="none"/>',
        line(ix + 0.3, iy + hdr_h, ix + iw - 0.3, iy + hdr_h, stroke=INK, sw=0.85),
        line(ix + 0.3, iy + ih - ftr_h, ix + iw - 0.3, iy + ih - ftr_h, stroke=INK, sw=0.85),
        rect(ix, iy, iw, ih, fill="none", stroke=INK, sw=0.85, rx=irx),
        text(cx, iy + 9.9, "[X] REVOKED", size=8.0, weight="bold", fill=PAPER, anchor="middle"),
    ]
    body_mid = iy + hdr_h + (ih - hdr_h - ftr_h) * 0.5
    line_gap = 10.0
    start_y = body_mid - (len(lines) - 1) * line_gap * 0.5 + 2.7
    for idx, (s, sz, wt, col) in enumerate(lines):
        els.append(text(cx, start_y + idx * line_gap, s, size=sz, weight=wt, fill=col, anchor="middle"))
    els.append(text(cx, iy + ih - 4.3, footer, size=8.0, weight="bold", fill=INK, anchor="middle"))
    return els


def draw_tainted_node(
    x: float,
    y: float,
    w: float,
    h: float,
    lines: list[tuple[str, float, str, str, str]],
    footer: str,
    plate_w: float,
    plate_h: float,
    rx: float = 3.8,
    phase: float = 0.45,
) -> list[str]:
    """Render a tainted downstream node (vector diagonal hatch, dashed INK border, [!] STOP-USE)."""
    pad = 2.2
    pill_h = 12.8
    body_y = y + pad + pill_h + 1.0  # y + 16.0: crisp 1.0 pt white channel beneath pill header
    ftr_h = 13.8
    body_h = h - (body_y - y) - ftr_h
    cx = x + w * 0.5
    body_mid = body_y + body_h * 0.5
    els: list[str] = [
        rect(x, y, w, h, fill=PAPER, stroke="none", sw=0, rx=rx),
    ]
    # Pure-vector diagonal hatching spanning the entire interior body strip.
    els.extend(
        diag_hatch_rect(
            x,
            body_y,
            w,
            body_h,
            perp_step=5.15,
            stroke=GRAY_LIGHT,
            sw=1.15,
            inset=1.0,
            phase=phase,
        )
    )
    # Inset inverted INK header pill (keeps dashed perimeter crisp with zero edge protrusions)
    # and shaded id | grant footer slot.
    els.extend(
        [
            rect(x + pad, y + pad, w - 2.0 * pad, pill_h, fill=INK, stroke="none", sw=0, rx=1.7),
            f'<path d="{_bot_round_path(x, y + h - ftr_h, w, ftr_h, rx)}" fill="{TINT_KDP}" stroke="none"/>',
            line(x + 1.1, y + h - ftr_h, x + w - 1.1, y + h - ftr_h, stroke=INK, sw=0.85),
            # Opaque white knockout plate centered inside the hatched body for crisp print contrast.
            rect(cx - plate_w * 0.5, body_mid - plate_h * 0.5, plate_w, plate_h, fill=PAPER, stroke="none", sw=0, rx=2.2),
            # Unbroken dashed outer frame drawn on top for clean B&W-redundant perimeter marking.
            rect(x, y, w, h, fill="none", stroke=INK, sw=1.40, rx=rx, dash="4.6,2.5"),
            text(cx, y + pad + 9.0, "[!] STOP-USE", size=8.0, weight="bold", fill=PAPER, anchor="middle"),
        ]
    )
    line_gap = 9.7
    start_y = body_mid - (len(lines) - 1) * line_gap * 0.5 + 2.6
    for idx, (s, sz, wt, sty, col) in enumerate(lines):
        els.append(text(cx, start_y + idx * line_gap, s, size=sz, weight=wt, style=sty, fill=col, anchor="middle"))
    els.append(text(cx, y + h - 4.2, footer, size=8.0, weight="bold", fill=INK, anchor="middle"))
    return els


def draw() -> str:
    body: list[str] = []
    mx = 4.0
    right = W - mx  # 363.2 pt

    # Opaque PAPER backdrop covering the full trim frame (stroke="none", sw=0).
    body.append(rect(0, 0, W, H, fill=PAPER, stroke="none", sw=0))

    # ── Header block ─────────────────────────────────────────────────────────
    body.append(text(mx, 18.8, TITLE, size=10.2, weight="bold", fill=INK, anchor="start"))
    body.append(text(mx, 30.0, SUBTITLE, size=8.1, weight="normal", fill=GRAY_DARK, anchor="start"))
    body.append(line(mx, 36.2, right, 36.2, stroke=INK, sw=1.10))

    # ── Direction bar ────────────────────────────────────────────────────────
    dir_y = 45.6
    body.extend(straight_arrow(mx, dir_y, right - 0.5, dir_y, stroke=GRAY_DARK, sw=0.95, head_len=5.4, head_hw=2.5))
    body.extend(
        knockout_label(
            W * 0.5 - 2.0,
            dir_y,
            "Forward traversal from revoked grant (node footer: id | grant)",
            pad_w=210.0,
            box_h=11.0,
            size=8.0,
            fill=GRAY_DARK,
        )
    )

    # ── Four column definitions (three 22.0 pt gutters) ──────────────────────
    c1x, c1w = 4.0, 74.2    # right = 78.2
    c2x, c2w = 100.2, 71.0  # right = 171.2
    c3x, c3w = 193.2, 71.0  # right = 264.2
    c4x, c4w = 286.2, 77.0  # right = 363.2
    stages = [
        (c1x, c1w, "1. Inputs"),
        (c2x, c2w, "2. Data prep"),
        (c3x, c3w, "3. Tuning"),
        (c4x, c4w, "4. Outputs"),
    ]
    st_y, st_h = 54.0, 14.5
    for sx, sw_, slabel in stages:
        body.append(rect(sx, st_y, sw_, st_h, fill=TINT_KDP, stroke=GRAY_DARK, sw=0.85, rx=2.2))
        body.append(text(sx + sw_ * 0.5, st_y + 10.0, slabel, size=8.0, weight="bold", fill=INK, anchor="middle"))

    # ── Eyebrow cues aligned on one shared baseline above the revoked spine ──
    body.append(text(c1x + c1w * 0.5, 136.8, "Grant withdrawn", size=8.0, weight="bold", fill=ACCENT, anchor="middle"))
    body.append(
        text(
            (c2x + c3x + c3w) * 0.5,
            136.8,
            "Forward stop-use propagation",
            size=8.0,
            weight="bold",
            fill=INK,
            anchor="middle",
        )
    )

    # ── Node coordinates (strictly planar 4-column grid, y = 75.5..364.0) ────
    eval_box = (c1x, 75.5, c1w, 50.0)       # mid_y = 100.5, bottom = 125.5
    ds_g_box = (c1x, 143.5, c1w, 62.0)      # mid_y = 174.5, bottom = 205.5
    base_box = (c1x, 217.5, c1w, 50.0)      # mid_y = 242.5, bottom = 267.5
    harn_box = (c1x, 275.0, c1w, 41.5)      # mid_y = 295.75, bottom = 316.5
    cont_box = (c1x, 322.5, c1w, 41.5)      # mid_y = 343.25, bottom = 364.0

    slice_box = (c2x, 141.5, c2w, 66.0)     # mid_y = 174.5, bottom = 207.5
    ckpt_box = (c3x, 141.5, c3w, 66.0)      # mid_y = 174.5, bottom = 207.5
    rcpt_box = (c4x, 75.5, c4w, 72.0)       # mid_y = 111.5, bottom = 147.5
    rel_box = (c4x, 275.0, c4w, 89.0)       # mid_y = 319.5, bottom = 364.0

    # ── Eight directed edges (zero crossings, bare shafts >= 13.5 pt) ────────
    # 1. Internal eval suite --dashed--> Prior eval receipt (evaluated by)
    y_eval = 100.5
    body.extend(
        straight_arrow(
            eval_box[0] + eval_box[2] + CLEAR_CLEAN,
            y_eval,
            rcpt_box[0] - CLEAR_TAINTED,
            y_eval,
            stroke=GRAY_DARK,
            sw=1.10,
            dash="4.2,2.8",
            head_len=5.4,
            head_hw=2.5,
        )
    )
    body.extend(
        knockout_label(
            (eval_box[0] + eval_box[2] + rcpt_box[0]) * 0.5,
            y_eval,
            "evaluated by",
            pad_w=49.5,
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
        )
    )

    # 2. Third-party dataset G ==solid INK==> Merged training slice (bare shaft 13.5 pt)
    y_spine = 174.5
    body.extend(
        straight_arrow(
            ds_g_box[0] + ds_g_box[2] + CLEAR_REVOKED,
            y_spine,
            slice_box[0] - CLEAR_TAINTED,
            y_spine,
            stroke=INK,
            sw=1.65,
            head_len=5.4,
            head_hw=2.8,
        )
    )

    # 3. Merged training slice ==solid INK==> Fine-tuned checkpoint (bare shaft 13.6 pt)
    body.extend(
        straight_arrow(
            slice_box[0] + slice_box[2] + CLEAR_TAINTED,
            y_spine,
            ckpt_box[0] - CLEAR_TAINTED,
            y_spine,
            stroke=INK,
            sw=1.65,
            head_len=5.4,
            head_hw=2.8,
        )
    )

    # 4. Base weights (licensed) --solid GRAY_DARK--> Fine-tuned checkpoint (bottom center)
    ckpt_cx = ckpt_box[0] + ckpt_box[2] * 0.5
    y_base = 242.5
    body.extend(
        elbow_arrow(
            base_box[0] + base_box[2] + CLEAR_CLEAN,
            y_base,
            ckpt_cx,
            y_base,
            ckpt_cx,
            ckpt_box[1] + ckpt_box[3] + CLEAR_TAINTED,
            radius=4.0,
            stroke=GRAY_DARK,
            sw=0.95,
            head_len=5.2,
            head_hw=2.4,
        )
    )
    body.extend(
        knockout_label(
            c2x + c2w * 0.5,
            y_base,
            "derived from",
            pad_w=49.0,
            size=8.0,
            fill=GRAY_DARK,
        )
    )

    # 5. Fine-tuned checkpoint ==solid INK==> Prior eval receipt (bottom center)
    c4_cx = rcpt_box[0] + rcpt_box[2] * 0.5
    body.extend(
        elbow_arrow(
            ckpt_box[0] + ckpt_box[2] + CLEAR_TAINTED,
            170.0,
            c4_cx,
            170.0,
            c4_cx,
            rcpt_box[1] + rcpt_box[3] + CLEAR_TAINTED,
            radius=3.2,
            stroke=INK,
            sw=1.65,
            head_len=5.4,
            head_hw=2.8,
        )
    )

    # 6. Fine-tuned checkpoint ==solid INK==> Deployed release R (top center)
    body.extend(
        elbow_arrow(
            ckpt_box[0] + ckpt_box[2] + CLEAR_TAINTED,
            184.0,
            c4_cx,
            184.0,
            c4_cx,
            rel_box[1] - CLEAR_TAINTED,
            radius=4.0,
            stroke=INK,
            sw=1.65,
            head_len=5.4,
            head_hw=2.8,
        )
    )
    body.extend(
        knockout_label(
            c4_cx,
            231.0,
            "derived from",
            pad_w=49.5,
            size=8.0,
            weight="bold",
            fill=INK,
        )
    )

    # 7. Harness rules --solid GRAY_DARK--> Deployed release R
    y_harn = 296.0
    body.extend(
        straight_arrow(
            harn_box[0] + harn_box[2] + CLEAR_CLEAN,
            y_harn,
            rel_box[0] - CLEAR_TAINTED,
            y_harn,
            stroke=GRAY_DARK,
            sw=0.95,
            head_len=5.2,
            head_hw=2.4,
        )
    )
    body.extend(
        knockout_label(
            (harn_box[0] + harn_box[2] + rel_box[0]) * 0.5,
            y_harn,
            "derived from",
            pad_w=49.0,
            size=8.0,
            fill=GRAY_DARK,
        )
    )

    # 8. Contract v2 --solid GRAY_DARK--> Deployed release R
    y_cont = 343.4
    body.extend(
        straight_arrow(
            cont_box[0] + cont_box[2] + CLEAR_CLEAN,
            y_cont,
            rel_box[0] - CLEAR_TAINTED,
            y_cont,
            stroke=GRAY_DARK,
            sw=0.95,
            head_len=5.2,
            head_hw=2.4,
        )
    )
    body.extend(
        knockout_label(
            (cont_box[0] + cont_box[2] + rel_box[0]) * 0.5,
            y_cont,
            "derived from",
            pad_w=49.0,
            size=8.0,
            fill=GRAY_DARK,
        )
    )

    # ── Render all 9 nodes ───────────────────────────────────────────────────
    body.extend(
        draw_clean_node(
            *eval_box,
            lines=[("Internal", 8.1, "bold", INK), ("eval suite", 8.1, "bold", INK)],
            footer="e3 | internal",
        )
    )
    body.extend(
        draw_revoked_node(
            *ds_g_box,
            lines=[("Third-party", 8.1, "bold", INK), ("dataset G", 8.1, "bold", INK)],
            footer="g0 | revoked",
        )
    )
    body.extend(
        draw_clean_node(
            *base_box,
            lines=[("Base weights", 8.1, "bold", INK), ("(licensed)", 8.0, "normal", GRAY_DARK)],
            footer="b1 | licensed",
        )
    )
    body.extend(
        draw_clean_node(
            *harn_box,
            lines=[("Harness rules", 8.1, "bold", INK)],
            footer="h4 | internal",
        )
    )
    body.extend(
        draw_clean_node(
            *cont_box,
            lines=[("Contract v2", 8.1, "bold", INK)],
            footer="c2 | internal",
        )
    )

    body.extend(
        draw_tainted_node(
            *slice_box,
            lines=[
                ("Merged", 8.1, "bold", "normal", INK),
                ("training slice", 8.1, "bold", "normal", INK),
            ],
            footer="d5 | hold",
            plate_w=55.0,
            plate_h=22.5,
            phase=0.38,
        )
    )
    body.extend(
        draw_tainted_node(
            *ckpt_box,
            lines=[
                ("Fine-tuned", 8.1, "bold", "normal", INK),
                ("checkpoint", 8.1, "bold", "normal", INK),
            ],
            footer="m6 | hold",
            plate_w=51.0,
            plate_h=22.5,
            phase=0.62,
        )
    )
    body.extend(
        draw_tainted_node(
            *rcpt_box,
            lines=[
                ("Prior eval", 8.1, "bold", "normal", INK),
                ("receipt", 8.1, "bold", "normal", INK),
                ("stale; invalidated", 8.0, "normal", "italic", GRAY_DARK),
            ],
            footer="v7 | void",
            plate_w=63.0,
            plate_h=31.0,
            phase=0.30,
        )
    )
    body.extend(
        draw_tainted_node(
            *rel_box,
            lines=[
                ("Deployed", 8.1, "bold", "normal", INK),
                ("release R", 8.1, "bold", "normal", INK),
                ("artifact +", 8.0, "normal", "normal", GRAY_DARK),
                ("config digest", 8.0, "normal", "normal", GRAY_DARK),
            ],
            footer="r8 | hold",
            plate_w=55.0,
            plate_h=41.5,
            phase=0.52,
        )
    )

    # ── Bottom four-box disposition strip ────────────────────────────────────
    strip_y, strip_h = 374.0, 62.0
    body.append(rect(mx, strip_y, right - mx, strip_h, fill=TINT_KDP, stroke=INK, sw=0.95, rx=3.5))
    body.append(
        text(
            mx + 6.0,
            strip_y + 12.2,
            "Disposition options after stop-use:",
            size=8.0,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        text(
            right - 6.0,
            strip_y + 12.2,
            "select per tainted artifact",
            size=8.0,
            weight="normal",
            fill=GRAY_DARK,
            anchor="end",
        )
    )
    actions = [
        ("Revoke access", "block reads, APIs"),
        ("Retrain without G", "clean slice only"),
        ("Replace component", "swap weight, code"),
        ("Counsel review", "scope hold, notice"),
    ]
    pad_x = 5.5
    card_gap = 4.0
    card_w = (right - mx - 2.0 * pad_x - 3.0 * card_gap) / 4.0  # 84.05 pt
    card_y = strip_y + 18.0
    card_h = 27.5
    for i, (head, sub) in enumerate(actions):
        ax = mx + pad_x + i * (card_w + card_gap)
        acx = ax + card_w * 0.5
        body.append(rect(ax, card_y, card_w, card_h, fill=PAPER, stroke=INK, sw=0.90, rx=2.5))
        body.append(text(acx, card_y + 11.4, head, size=8.0, weight="bold", fill=INK, anchor="middle"))
        body.append(text(acx, card_y + 21.8, sub, size=8.0, weight="normal", fill=GRAY_DARK, anchor="middle"))
    body.append(
        text(
            W * 0.5,
            strip_y + 56.2,
            "No claim that trained weights forget a removed input exactly.",
            size=8.0,
            style="italic",
            fill=INK,
            anchor="middle",
        )
    )

    # ── Light horizontal divider ─────────────────────────────────────────────
    body.append(line(mx, 444.5, right, 444.5, stroke=GRAY_LIGHT, sw=0.85))

    # ── Two-row column-aligned monochrome-safe legend ────────────────────────
    lx = (4.0, 134.0, 264.0)
    sw_w, sw_h = 20.0, 11.4
    lbl_off = sw_w + 5.5

    # Row 1: node states
    r1_y = 450.6
    r1_ty = r1_y + 8.3

    # Swatch 1: Clean input
    body.append(rect(lx[0], r1_y, sw_w, sw_h, fill=PAPER, stroke="none", sw=0, rx=1.8))
    body.append(f'<path d="{_top_round_path(lx[0], r1_y, sw_w, 3.3, 1.8)}" fill="{TINT_KDP}" stroke="none"/>')
    body.append(rect(lx[0], r1_y, sw_w, sw_h, fill="none", stroke=GRAY_DARK, sw=0.95, rx=1.8))
    body.append(text(lx[0] + lbl_off, r1_ty, "Clean input ([OK], reusable)", size=8.0, fill=INK, anchor="start"))

    # Swatch 2: Revoked trigger (double border + accent top band)
    body.append(rect(lx[1], r1_y, sw_w, sw_h, fill=PAPER, stroke=ACCENT, sw=1.45, rx=2.0))
    body.append(rect(lx[1] + 2.2, r1_y + 2.2, sw_w - 4.4, 2.7, fill=ACCENT, stroke="none", sw=0))
    body.append(rect(lx[1] + 2.2, r1_y + 2.2, sw_w - 4.4, sw_h - 4.4, fill="none", stroke=INK, sw=0.85, rx=0.6))
    body.append(text(lx[1] + lbl_off, r1_ty, "Revoked trigger ([X])", size=8.0, fill=INK, anchor="start"))

    # Swatch 3: Tainted node (diagonal hatch + inset black top pill + dashed INK border)
    body.append(rect(lx[2], r1_y, sw_w, sw_h, fill=PAPER, stroke="none", sw=0, rx=1.8))
    body.extend(
        diag_hatch_rect(
            lx[2],
            r1_y + 4.3,
            sw_w,
            sw_h - 4.3,
            perp_step=5.05,
            stroke=GRAY_LIGHT,
            sw=1.05,
            inset=0.8,
            phase=0.35,
        )
    )
    body.append(rect(lx[2] + 1.8, r1_y + 1.8, sw_w - 3.6, 2.3, fill=INK, stroke="none", sw=0, rx=0.6))
    body.append(rect(lx[2], r1_y, sw_w, sw_h, fill="none", stroke=INK, sw=1.25, rx=1.8, dash="3.4,1.9"))
    body.append(text(lx[2] + lbl_off, r1_ty, "Tainted ([!] stop-use)", size=8.0, fill=INK, anchor="start"))

    # Row 2: edge types (20.0 pt arrows so even legend bare shafts exceed 12.0 pt)
    r2_y = 472.2
    r2_ty = r2_y + 2.7
    body.extend(straight_arrow(lx[0], r2_y, lx[0] + sw_w, r2_y, stroke=INK, sw=1.65, head_len=5.4, head_hw=2.7))
    body.append(text(lx[0] + lbl_off, r2_ty, "Tainted derivation", size=8.0, fill=INK, anchor="start"))

    body.extend(straight_arrow(lx[1], r2_y, lx[1] + sw_w, r2_y, stroke=GRAY_DARK, sw=0.95, head_len=5.0, head_hw=2.3))
    body.append(text(lx[1] + lbl_off, r2_ty, "Clean input (derived from)", size=8.0, fill=INK, anchor="start"))

    body.extend(
        straight_arrow(
            lx[2],
            r2_y,
            lx[2] + sw_w,
            r2_y,
            stroke=GRAY_DARK,
            sw=1.10,
            dash="4.0,2.4",
            head_len=5.0,
            head_hw=2.3,
        )
    )
    body.append(text(lx[2] + lbl_off, r2_ty, "Evaluated by", size=8.0, fill=INK, anchor="start"))

    # ── Two-line quiet footer ────────────────────────────────────────────────
    body.append(
        text(
            mx,
            490.2,
            "Illustrative lineage pipeline (not a measured system). A digest proves identity, never permission.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(
        text(
            mx,
            500.4,
            "Operational diagram only, not legal advice. See the sources in the caption.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    return svg(W, H, body, TITLE, ALT)


def main() -> int:
    dest = FIGURES / "ch20" / "fig-20-3-lineage-withdrawn-grant"
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    content = draw()
    assert "\u2014" not in content, "SVG source must not contain em dashes"
    assert '"' not in ALT and "{" not in ALT and "}" not in ALT, "Alt text must not contain double quotes or braces"
    src.write_text(content, encoding="utf-8")
    finish(src)
    dest.with_name(dest.name + ".spec.md").write_text(
        SPEC.format(title=TITLE, caption=CAPTION, alt=ALT),
        encoding="utf-8",
    )
    print(f"ch20_lineage_graph: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
