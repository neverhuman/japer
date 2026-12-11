#!/usr/bin/env python3
"""Draw Figure 11-5: Dual-track gate isolation and offline seeded-fault harness.

Chapter 11 (Section 11.7: 11.7.2 to 11.7.3) conceptual architecture diagram
built strictly on tools/figures/theme.py for Amazon KDP monochrome paperback
and digital editions:
  - Width 367.2 pt (5.10 in printed text block), height 462.0 pt (6.42 in,
    comfortably fitting one 7 x 10 in page with its caption).
  - Pure vector output: zero <image> raster nodes, zero <pattern> fills,
    analytically clipped 45-degree diagonal hatching (step >= 5.0 pt,
    stroke-width >= 0.85 pt), opaque white backdrop (zero transparency).
  - Typography: Linux Biolinum O only, horizontal sentence-case labels,
    every <text> element >= 8.0 pt, zero Unicode em dashes (U+2014).
  - Strokes: every non-zero stroke-width >= 0.85 pt (strictly clearing KDP's
    0.75 pt floor with margin); explicit filled triangular arrowheads keeping
    bare visible shafts >= 12.0 pt and stopping >= 0.70 pt clear of outer box
    ink edges; opaque paper knockout halos wherever lines or labels cross.
  - Monochrome-safe redundant encoding pairing border solidity/multiplicity,
    tone inversion, diagonal hatching, dash style, stop bars, and status icons.

Layout overview:
  - Header block: bold title, one-line subtitle, quiet divider rule.
  - Track 1 (top band, solid ink frame, white fill, inverted black header):
    "Track 1: Verifying a change" ("candidate merge path").
      * Left dashed zone "Worker sandbox (writable)" holds Worker, Visible
        tests, and Code diff.
      * Freestanding vertical double-dashed isolation wall (two parallel
        1.65 pt dashed black rules flanking an opaque white channel, topped by
        a double-bordered "Trust boundary" cap pill and grounded by a footer
        bar). Three parallel dashed blocked probes exit the sandbox and hit
        bold vertical stop bars left of the wall ("no read", "no edit",
        "did not write"). At the bottom row, one solid arrow ("diff only /
        read-only") passes through a gated portal flanked by horizontal lintel
        bars into the isolated verification host.
      * Right hatched sealed zone "Verification host (isolated)" (tinted base
        overlaid with analytically clipped 45-degree dark-gray diagonal hatch,
        step = 6.8 pt, sw = 0.85 pt, solid ink frame, inverted accent header
        bearing a closed padlock icon and "sealed" cue). Opaque white inset
        cards with paper halos hold Protected oracle (held-out expected cases)
        and Independent verifier (separate model and context), both sending
        receipts downward into Gate (pinned rules and hard caps; inverted
        accent header with diamond twin badge), which feeds double-bordered
        Merge witness (closed set).
      * Spanning high above both zones inside Track 1, a symmetric dashed
        correlation arc links Worker and Independent verifier through a
        bordered paper knockout pill: "Shared spec: correlated error still
        possible".
  - Inter-track link: vertically aligned at x = 216.0 pt, a straight double-
    headed dashed accent connector ties Track 1's Gate to Track 2's identically
    sized and styled Gate under test through an opaque bordered badge labeled
    "Same pinned check logic" and a clean masked notch in Track 2's header.
  - Track 2 (bottom band, dashed ink frame, light gray tint fill, inverted
    dark-gray header): "Track 2: Testing the gate itself" paired with a high-
    contrast dashed white pill "Offline, not production".
      * Left: Fault library holding two distinct sub-pills (Seeded gate faults
        and Program mutants).
      * Feed arrow labeled "Real repo and store paths" above and "fake
        provider" below.
      * Center: Gate under test (same locked rules as Track 1), aligned
        directly under Track 1's Gate.
      * Right: two parallel horizontal outcome arrows leading to Rejected
        (block) (solid accent arrow, circle checkmark icon, "Expected for
        non-equivalent faults") and Accepted (pass) (dashed ink arrow,
        double bold ink frame, octagon cross icon, "Gate defect: false green").
      * Bottom note inside Track 2 stating that equivalent mutants cannot be
        killed by any test and offline runs are not production evidence.
  - Single-row four-swatch legend and quiet italic footer directing readers to
    the sources in the caption.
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

W = round(TEXT_WIDTH_IN * PT_PER_IN, 1)  # 367.2 pt (5.10 in printed text block)
H = 462.0  # fits one 7 x 10 in KDP paperback page with caption (<= 545.0 pt)

HEAD_LEN = 5.40
HEAD_HALF_W = 2.80
SHAFT_TUCK = 0.85

TITLE = "Dual-track gate isolation and offline seeded-fault harness"
SUBTITLE = "Isolate verification when judging a change; inject offline faults to test the gate."

CAPTION = (
    "Figure 11-5. Top: isolated change verification across the protected-oracle "
    "boundary with an independent verifier; bottom: offline seeded-fault and "
    "mutation testing of the gate itself."
)

# Zero double quotes, curly braces, or Unicode em dashes in ALT (also SVG <desc>).
ALT = (
    "Two-band horizontal architecture diagram titled Dual-track gate isolation "
    "and offline seeded-fault harness. The top band, framed in solid black on a "
    "white ground with an inverted black header reading Track 1: Verifying a "
    "change and candidate merge path, separates two side-by-side zones with a "
    "vertical double-dashed isolation wall topped by a double-bordered white "
    "pill labeled Trust boundary. On the left, a white dashed-border zone headed "
    "Worker sandbox, writable, contains three stacked cards: Worker (drafts "
    "patch), Visible tests (local loop only), and Code diff (target head). Three "
    "parallel dashed arrows leave the worker sandbox rightward and terminate at "
    "bold vertical stop bars just left of the double-dashed wall, labeled no "
    "read, no edit, and did not write. Below them, a single solid black arrow "
    "aligned with Code diff crosses through a gated portal flanked by horizontal "
    "lintel bars into the isolated verification host, labeled diff only above "
    "and read-only below. On the right, the sealed zone headed Verification host "
    "(isolated) with a closed padlock icon and sealed tag sits inside a solid "
    "black frame filled with light gray tint and 45-degree diagonal hatching. "
    "Opaque white cards inside hold Protected oracle (held-out expected cases) "
    "and Independent verifier (separate model and context) across the top row; "
    "downward solid arrows carrying receipts connect both to Gate (pinned rules "
    "and hard caps), styled with an inverted accent header and a centered "
    "diamond badge, which connects rightward to a double-bordered card labeled "
    "Merge witness (closed set). Spanning across the corridor below the zone "
    "headers, a symmetric dashed gray connector links the top of Worker to the "
    "top of Independent verifier through a bordered white pill straddling the "
    "isolation wall that reads Shared spec: correlated error still possible. In "
    "the white gap between bands, a straight vertical double-headed dashed "
    "accent connector runs from Track 1 Gate through a bordered white badge "
    "labeled Same pinned check logic and a masked opening in the lower band "
    "header directly into Track 2 Gate under test directly beneath it. The "
    "bottom band, tinted light gray inside a dashed black border with a dark "
    "gray inverted header reading Track 2: Testing the gate itself alongside a "
    "dashed white pill labeled Offline, not production, flows left to right: "
    "Fault library holding two pills, Seeded gate faults and Program mutants, "
    "feeds a solid arrow labeled Real repo and store paths above and fake "
    "provider below into Gate under test (same locked rules as Track 1). Two "
    "parallel horizontal arrows exit Gate under test to stacked outcome cards "
    "on the right: a solid accent arrow leads to Rejected (block), marked with "
    "a filled circle checkmark icon and labeled Expected for non-equivalent "
    "faults; a dashed black arrow leads to Accepted (pass), emphasized with a "
    "double bold black border and a filled octagon cross icon and labeled Gate "
    "defect: false green. A footer note inside Track 2 states that equivalent "
    "mutants cannot be killed by any test and offline runs are not production "
    "evidence. At the bottom of the figure, a four-swatch legend identifies the "
    "trust boundary double-dashed wall, the hatched sealed zone, the blocked "
    "path with stop bar, and the same pinned gate diamond swatch, above an "
    "italic note stating that the diagram is conceptual, Track 2 runs offline "
    "and never in production, and directing readers to the sources in the "
    "caption."
)

assert '"' not in ALT and "{" not in ALT and "}" not in ALT, "Forbidden character in ALT"
assert "\u2014" not in TITLE + SUBTITLE + CAPTION + ALT, "Em dash found in text constants"

SPEC = """# Figure 11-5: {title}

- **Figure ID:** fig-11-5
- **Title:** {title}
- **Kind:** dual-track architecture diagram (`docs/04-format.md`, Figures)
- **Section:** 11.7 (`11.7.2` to `11.7.3`)
- **Purpose:** Contrast ordinary change verification across the protected-oracle trust boundary (including independent-verifier separation and shared-specification correlation risk) with offline meta-verification that injects seeded faults and program mutants through the same pinned gate logic to test the gate itself.
- **Data:** none (generic dual-track conceptual architecture diagram grounded in `spine`, `R-AD-05`, `R-AD-02`, `L-72`, and `L-76`; no measured counts, rates, or ledger identifiers appear inside the artwork; the lower track is explicitly marked offline and never a production test).
- **Elements:** Pure-vector dual-track architecture diagram on an opaque white (`#FFFFFF`) backdrop at full printed text width (`367.2` pt / `5.10` in) by `462.0` pt height (`6.42` in, fitting comfortably on one `7 x 10` in paperback page with its caption), typeset exclusively in `Linux Biolinum O` (`8.0` pt to `10.4` pt), horizontal sentence-case labels only, every non-zero stroke width at least `0.85` pt (clearing KDP's `0.75` pt floor with scaling margin), zero `<image>` raster elements, zero `<pattern>` fills, zero transparency, and zero Unicode em dashes. Every connector uses explicit filled triangular arrowheads with visible bare shaft lengths at least `12.0` pt stopping at least `0.80` pt clear of outer box ink edges, plus opaque white knockout halos wherever lines cross borders or diagonal hatching:
  - *Header (`y = 0.0` to `34.5` pt):* Bold title `Dual-track gate isolation and offline seeded-fault harness`, single-line subtitle `Isolate verification when judging a change; inject offline faults to test the gate.`, and a `0.85` pt light-gray horizontal divider rule.
  - *Track 1 band (`x = 2.5` to `364.7` pt, `y = 43.0` to `259.0` pt):* Solid `1.20` pt `#1A1A1A` outer frame on `#FFFFFF` ground topped by an inverted `#1A1A1A` header bar (`y = 43.0` to `63.0` pt) labeled `Track 1: Verifying a change` on the left and italic `candidate merge path` on the right:
    - *Left zone (`Worker sandbox`, `x = 9.0` to `93.0` pt, `y = 69.5` to `251.5` pt):* `1.15` pt dashed `#5E5E5E` border, `#FFFFFF` fill, tinted dashed-bottom header (`Worker sandbox` / `(writable)`), holding three stacked opaque white/tinted cards (`w = 73.0` pt): `Worker` (`Drafts patch`), `Visible tests` (`Local loop only`), and `Code diff` (`Target head`).
    - *Double-dashed isolation wall (centered at `x = 149.5` pt, `y = 93.0` to `251.5` pt):* Two parallel `1.65` pt dashed `#1A1A1A` rules (`x = 146.4` and `152.6` pt, `dash = 5.4,3.0`) flanking an opaque white central seam channel, capped at top (`y = 69.5` to `93.0` pt) by a double-bordered `#FFFFFF` pill (`Trust` / `boundary`) and grounded at bottom (`y = 251.5` pt) by a solid `#1A1A1A` foot rule. Three parallel dashed `#5E5E5E` blocked probe arrows exit the sandbox (`y = 141.0`, `161.5`, and `182.0` pt) and stop against bold `1.90` pt vertical `#1A1A1A` stop bars left of the wall, labeled `no read`, `no edit`, and `did not write`. Aligned with `Code diff` (`y = 221.5` pt), one solid `1.45` pt `#1A1A1A` arrow crosses through a masked gated portal framed by `1.50` pt horizontal `#1A1A1A` lintel bars (`y = 216.0` and `227.0` pt) into the isolated verification host, labeled `diff only` above and italic `read-only` below.
    - *Right hatched sealed zone (`Verification host (isolated)`, `x = 178.0` to `358.2` pt, `y = 69.5` to `251.5` pt):* `1.25` pt solid `#1A1A1A` frame filled with `#F1F1EE` tint and analytically clipped 45-degree `#5E5E5E` diagonal hatching (`step = 6.8` pt, `sw = 0.85` pt), topped by an inverted `#16697A` accent header bar displaying a native-vector closed padlock icon, `Verification host (isolated)`, and italic `sealed`. Four opaque `#FFFFFF` cards (each backed by a `#FFFFFF` halo clearing the hatch, with balanced `6.5` pt left and right hatch rims) sit inside: top row `Protected oracle` (`Held-out` / `expected cases`) and `Independent verifier` (`Separate model` / `and context`), each topped by a `2.8` pt solid `#16697A` accent stripe; bottom row `Gate` (`x = 184.5` to `247.5` pt, centered at `x = 216.0` pt; `1.35` pt `#16697A` frame, inverted `#16697A` header rimmed in `#1A1A1A` with a white-rimmed diamond twin badge, body `Pinned rules` / `and hard caps`) feeding a `16.9` pt bare-shaft arrow rightward into double-bordered `Merge witness` (`Closed set`). Haloed solid `#1A1A1A` arrows carry `receipts` symmetrically downward from both upper cards into `Gate`.
    - *Shared-specification correlation loop (`y = 106.8` pt):* A symmetric `0.95` pt dashed `#5E5E5E` connector (haloed in `#FFFFFF` inside the hatched host and across the sandbox edge) links the top center of `Worker` (`x = 51.0` pt) to the top center of `Independent verifier` (`x = 308.6` pt) through a centered dashed-border `#FFFFFF` knockout pill reading `Shared spec: correlated error still possible`.
  - *Inter-track twin link (`x = 216.0` pt, `y = 243.5` to `323.0` pt):* Straight vertical double-headed `1.35` pt dashed `#16697A` connector vertically aligning Track 1 `Gate` with Track 2 `Gate under test`, passing through a centered bordered `#FFFFFF` badge (`Same pinned check logic` with an accent diamond marker) in the `28.0` pt corridor (`y = 259.0` to `287.0` pt) and through a flush masked vertical notch in Track 2's header bar flanked by `1.00` pt `#1A1A1A` ticks.
  - *Track 2 band (`x = 2.5` to `364.7` pt, `y = 287.0` to `419.5` pt):* `1.20` pt dashed `#1A1A1A` outer frame on `#F1F1EE` tint ground topped by an inverted `#5E5E5E` header bar (`y = 287.0` to `308.0` pt) reading `Track 2: Testing the gate itself` on the left and carrying a dashed-border `#FFFFFF` high-contrast pill reading `Offline, not production` on the right:
    - *Fault library (`x = 10.5` to `105.5` pt, `y = 323.0` to `392.0` pt):* Opaque `#FFFFFF` card containing two stacked sub-pills: `Seeded gate faults` (solid border) and `Program mutants` (dashed border).
    - *Feed arrow (`x = 107.0` to `182.9` pt, `y = 357.5` pt):* Solid `1.30` pt `#1A1A1A` arrow labeled `Real repo and` / `store paths` above and italic `fake provider` below.
    - *Gate under test (`x = 184.5` to `247.5` pt, centered at `x = 216.0` pt, `y = 323.0` to `392.0` pt):* Identical width, horizontal alignment, inverted `#16697A` header, and diamond twin badge as Track 1 `Gate`, reading `Same locked` / `rules as` / `Track 1`.
    - *Outcome cards (`x = 269.0` to `358.2` pt):* Two parallel horizontal arrows (`12.9` pt bare visible shafts) exit `Gate under test`: a solid `1.35` pt `#16697A` arrow (`y = 334.75` pt) to `Rejected (block)` (`1.25` pt solid `#16697A` border, filled `#16697A` circle-checkmark icon, `Expected for` / `non-equivalent faults`); and a dashed `1.40` pt `#1A1A1A` arrow (`y = 379.25` pt) to `Accepted (pass)` (bold double solid `#1A1A1A` border, filled `#1A1A1A` octagon-cross icon, bold `Gate defect:` / `false green`).
    - *Offline scope footnote (`y = 411.5` pt):* `Equivalent mutants cannot be killed by any test. Runs offline; not production evidence.`
  - *Legend and footer (`y = 428.5` to `462.0` pt):* `0.85` pt light-gray rule above a single-row four-swatch monochrome-safe legend (`Trust boundary`, `Sealed zone`, `Blocked path`, `Same pinned gate`) and quiet italic footer `Conceptual dual-track diagram; Track 2 runs offline, never in production. See the sources in the caption.`
- **The one thing to see:** Protecting the oracle tests the change without trusting its author, and running offline seeded faults through the same pinned logic tests whether the gate still catches failures.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch11_seeded_fault.py`. Do not redraw or relabel; change the generator.
"""


def clip_diag_hatch(
    x: float,
    y: float,
    w: float,
    h: float,
    step: float = 6.8,
    stroke: str = GRAY_DARK,
    sw: float = 0.85,
) -> list[str]:
    """Emit analytically clipped 45-degree (/) hatch segments inside (x, y, w, h)."""
    assert step >= 5.0 and sw >= 0.80, "Hatch violates KDP density or stroke floor"
    out: list[str] = []
    if w <= 0.6 or h <= 0.6:
        return out
    c = step * 0.48
    while c < w + h:
        x1 = max(0.0, c - h)
        y1 = c - x1
        x2 = min(w, c)
        y2 = c - x2
        if math.hypot(x2 - x1, y2 - y1) >= 1.1:
            out.append(line(x + x1, y + y1, x + x2, y + y2, stroke=stroke, sw=sw))
        c += step
    return out


def arrow_head(tip_x: float, tip_y: float, dx: float, dy: float, color: str,
               length: float = HEAD_LEN, half_w: float = HEAD_HALF_W) -> str:
    """Emit a filled triangular arrowhead pointing along unit vector (dx, dy)."""
    mag = math.hypot(dx, dy)
    ux, uy = dx / mag, dy / mag
    px, py = -uy, ux
    bx, by = tip_x - ux * length, tip_y - uy * length
    lx, ly = bx + px * half_w, by + py * half_w
    rx, ry = bx - px * half_w, by - py * half_w
    d = f"M{tip_x:.2f},{tip_y:.2f} L{lx:.2f},{ly:.2f} L{rx:.2f},{ry:.2f} Z"
    return f'<path d="{d}" fill="{color}" stroke="none"/>'


def straight_arrow(
    x1: float,
    y1: float,
    x2: float,
    y2: float,
    stroke: str = INK,
    sw: float = 1.25,
    dash: str = "",
    both: bool = False,
    head_len: float = HEAD_LEN,
    head_hw: float = HEAD_HALF_W,
    halo: str = "",
    halo_sw: float = 3.4,
    min_bare: float = 12.0,
) -> list[str]:
    """Emit a straight vector arrow with verified bare visible shaft >= min_bare."""
    assert sw >= 0.80, f"Arrow stroke below 0.80 pt: {sw}"
    dx, dy = x2 - x1, y2 - y1
    dist = math.hypot(dx, dy)
    heads = 2 if both else 1
    bare = dist - heads * head_len
    assert bare >= min_bare - 1e-6, (
        f"Arrow ({x1:.2f},{y1:.2f})->({x2:.2f},{y2:.2f}) bare shaft {bare:.2f} pt < {min_bare} pt"
    )
    ux, uy = dx / dist, dy / dist
    sx1 = x1 + ux * (head_len - SHAFT_TUCK) if both else x1
    sy1 = y1 + uy * (head_len - SHAFT_TUCK) if both else y1
    sx2 = x2 - ux * (head_len - SHAFT_TUCK)
    sy2 = y2 - uy * (head_len - SHAFT_TUCK)
    out: list[str] = []
    if halo:
        out.append(line(x1, y1, x2, y2, stroke=halo, sw=halo_sw))
    out.append(line(sx1, sy1, sx2, sy2, stroke=stroke, sw=sw, dash=dash))
    out.append(arrow_head(x2, y2, ux, uy, stroke, length=head_len, half_w=head_hw))
    if both:
        out.append(arrow_head(x1, y1, -ux, -uy, stroke, length=head_len, half_w=head_hw))
    return out


def diamond(cx: float, cy: float, r: float = 3.0, fill: str = ACCENT,
            stroke: str = PAPER, sw: float = 0.85) -> str:
    """Emit an upright diamond badge for monochrome-redundant gate pairing."""
    assert sw >= 0.80
    d = (
        f"M{cx:.2f},{cy - r:.2f} L{cx + r:.2f},{cy:.2f} "
        f"L{cx:.2f},{cy + r:.2f} L{cx - r:.2f},{cy:.2f} Z"
    )
    return path(d, stroke=stroke, sw=sw, fill=fill)


def padlock_white(cx: float, cy: float, bg: str = ACCENT) -> list[str]:
    """Crisp closed padlock glyph rendered in paper ink for dark header bars."""
    body_w = 8.4
    body_h = 6.1
    bx = cx - body_w / 2.0
    by = cy - 0.1
    sr = 2.55
    s_top = by - 3.7
    shackle_d = (
        f"M{cx - sr:.2f},{by + 0.3:.2f} "
        f"L{cx - sr:.2f},{s_top + sr:.2f} "
        f"A{sr:.2f},{sr:.2f} 0 0 1 {cx + sr:.2f},{s_top + sr:.2f} "
        f"L{cx + sr:.2f},{by + 0.3:.2f}"
    )
    return [
        f'<path d="{shackle_d}" fill="none" stroke="{PAPER}" stroke-width="1.20" stroke-linecap="butt"/>',
        rect(bx, by, body_w, body_h, fill=PAPER, stroke="none", sw=0, rx=0.9),
        f'<circle cx="{cx:.2f}" cy="{by + 2.45:.2f}" r="1.05" fill="{bg}" stroke="none"/>',
        rect(cx - 0.48, by + 2.9, 0.96, 2.0, fill=bg, stroke="none", sw=0),
    ]


def check_circle_icon(cx: float, cy: float, r: float = 4.6, fill: str = ACCENT) -> list[str]:
    """Filled circle containing a bold white checkmark (expected rejection)."""
    chk = (
        f"M{cx - 2.35:.2f},{cy + 0.15:.2f} "
        f"L{cx - 0.65:.2f},{cy + 1.95:.2f} "
        f"L{cx + 2.55:.2f},{cy - 1.85:.2f}"
    )
    return [
        f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{fill}" stroke="{INK}" stroke-width="0.85"/>',
        f'<path d="{chk}" fill="none" stroke="{PAPER}" stroke-width="1.25" stroke-linecap="round" stroke-linejoin="round"/>',
    ]


def cross_octagon_icon(cx: float, cy: float, r: float = 4.85, fill: str = INK) -> list[str]:
    """Filled regular octagon containing a bold white X (gate defect alarm)."""
    pts = []
    for k in range(8):
        ang = math.radians(22.5 + k * 45.0)
        pts.append(f"{cx + r * math.cos(ang):.2f},{cy + r * math.sin(ang):.2f}")
    oct_d = "M" + " L".join(pts) + " Z"
    d = 2.05
    return [
        f'<path d="{oct_d}" fill="{fill}" stroke="none"/>',
        f'<path d="M{cx - d:.2f},{cy - d:.2f} L{cx + d:.2f},{cy + d:.2f}" '
        f'fill="none" stroke="{PAPER}" stroke-width="1.25" stroke-linecap="round"/>',
        f'<path d="M{cx + d:.2f},{cy - d:.2f} L{cx - d:.2f},{cy + d:.2f}" '
        f'fill="none" stroke="{PAPER}" stroke-width="1.25" stroke-linecap="round"/>',
    ]


def tline(x: float, y: float, s: str, size: float = 8.0, weight: str = "normal",
          fill: str = INK, anchor: str = "middle", style: str = "normal") -> str:
    """Wrapper enforcing MIN_PT and banning Unicode em dashes."""
    assert size >= MIN_PT, f"Font below {MIN_PT} pt: {s!r}"
    assert "\u2014" not in s, f"Em dash in visible text: {s!r}"
    return text(x, y, s, size=size, weight=weight, fill=fill, anchor=anchor, style=style)


def halo_rect(x: float, y: float, w: float, h: float, pad: float = 1.6, rx: float = 0.0) -> str:
    """Opaque paper halo behind cards resting on diagonal hatching."""
    return rect(x - pad, y - pad, w + 2.0 * pad, h + 2.0 * pad, fill=PAPER, stroke="none", sw=0, rx=rx)


def draw() -> str:
    body: list[str] = []

    # 1. Opaque white backdrop (zero transparency for KDP print compliance).
    body.append(rect(0.0, 0.0, W, H, fill=PAPER, stroke="none", sw=0))

    ml = 2.5
    mr = W - 2.5  # 364.7
    bw = mr - ml  # 362.2

    # 2. Header: title, concise subtitle, divider rule.
    body.append(tline(ml, 15.8, TITLE, size=10.4, weight="bold", fill=INK, anchor="start"))
    body.append(tline(ml, 27.5, SUBTITLE, size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(line(ml, 34.5, mr, 34.5, stroke=GRAY_LIGHT, sw=0.85))

    # =========================================================================
    # TRACK 1: VERIFYING A CHANGE (solid outer frame, white ground)
    # =========================================================================
    t1_top = 43.0
    t1_bot = 259.0
    t1_h = t1_bot - t1_top  # 216.0
    t1_hdr_h = 20.0
    body.append(rect(ml, t1_top, bw, t1_h, fill=PAPER, stroke=INK, sw=1.20))
    body.append(rect(ml, t1_top, bw, t1_hdr_h, fill=INK, stroke=INK, sw=1.20))
    body.append(tline(ml + 7.0, t1_top + 13.0, "Track 1: Verifying a change",
                      size=8.6, weight="bold", fill=PAPER, anchor="start"))
    body.append(tline(mr - 7.0, t1_top + 12.8, "candidate merge path",
                      size=8.0, style="italic", fill=PAPER, anchor="end"))

    # Shared vertical span for left sandbox, isolation wall, and right sealed host.
    z_top = 69.5
    z_hdr_h = 23.5
    z_body_top = z_top + z_hdr_h  # 93.0
    z_bot = 251.5
    z_h = z_bot - z_top  # 182.0

    # --- Left zone: Worker sandbox (writable) ---
    sb_x = 9.0
    sb_w = 84.0
    sb_r = sb_x + sb_w  # 93.0
    sb_cx = sb_x + sb_w / 2.0  # 51.0
    body.append(rect(sb_x, z_top, sb_w, z_h, fill=PAPER, stroke=GRAY_DARK, sw=1.15, dash="4.5,2.6"))
    body.append(rect(sb_x + 0.6, z_top + 0.6, sb_w - 1.2, z_hdr_h - 0.6, fill=TINT, stroke="none", sw=0))
    body.append(line(sb_x, z_body_top, sb_r, z_body_top, stroke=GRAY_DARK, sw=0.90, dash="3.6,2.2"))
    body.append(tline(sb_cx, z_top + 10.6, "Worker sandbox", size=8.2, weight="bold", fill=INK))
    body.append(tline(sb_cx, z_top + 19.6, "(writable)", size=8.0, style="italic", fill=GRAY_DARK))

    # Stacked cards inside Worker sandbox.
    sc_x = 14.5
    sc_w = 73.0
    sc_r = sc_x + sc_w  # 87.5
    # Worker (top-aligned with Protected oracle and Independent verifier)
    wk_y, wk_h = 128.0, 31.0
    body.append(rect(sc_x, wk_y, sc_w, wk_h, fill=PAPER, stroke=INK, sw=1.10, rx=1.2))
    body.append(tline(sb_cx, wk_y + 13.0, "Worker", size=8.2, weight="bold", fill=INK))
    body.append(tline(sb_cx, wk_y + 23.2, "Drafts patch", size=8.0, fill=GRAY_DARK))

    # Visible tests
    vt_y, vt_h = 166.5, 30.0
    body.append(rect(sc_x, vt_y, sc_w, vt_h, fill=TINT, stroke=GRAY_DARK, sw=1.00, rx=1.2))
    body.append(tline(sb_cx, vt_y + 12.6, "Visible tests", size=8.1, weight="bold", fill=INK))
    body.append(tline(sb_cx, vt_y + 22.6, "Local loop only", size=8.0, fill=GRAY_DARK))

    # Code diff (vertically centered with Gate at y = 221.5)
    cd_y, cd_h = 205.5, 32.0
    cd_cy = cd_y + cd_h / 2.0  # 221.5
    body.append(rect(sc_x, cd_y, sc_w, cd_h, fill=PAPER, stroke=INK, sw=1.15, rx=1.2))
    body.append(tline(sb_cx, cd_y + 13.4, "Code diff", size=8.2, weight="bold", fill=INK))
    body.append(tline(sb_cx, cd_y + 23.8, "Target head", size=8.0, fill=GRAY_DARK))

    # --- Right zone: Verification host (isolated, hatched sealed zone) ---
    vh_x = 178.0
    vh_r = 358.2
    vh_w = vh_r - vh_x  # 180.2
    body.append(rect(vh_x, z_body_top, vh_w, z_bot - z_body_top, fill=TINT, stroke="none", sw=0))
    body.extend(
        clip_diag_hatch(
            vh_x + 0.8,
            z_body_top + 0.8,
            vh_w - 1.6,
            z_bot - z_body_top - 1.6,
            step=6.8,
            stroke=GRAY_DARK,
            sw=0.85,
        )
    )
    # Inverted accent header strip with closed padlock icon and "sealed" cue.
    body.append(rect(vh_x, z_top, vh_w, z_hdr_h, fill=ACCENT, stroke=INK, sw=1.25))
    body.extend(padlock_white(vh_x + 11.2, z_top + 12.6, bg=ACCENT))
    body.append(tline(vh_x + 20.5, z_top + 14.5, "Verification host (isolated)",
                      size=8.2, weight="bold", fill=PAPER, anchor="start"))
    body.append(tline(vh_r - 6.5, z_top + 14.3, "sealed",
                      size=8.0, style="italic", fill=PAPER, anchor="end"))
    # Crisp solid outer frame around the entire hatched sealed host.
    body.append(rect(vh_x, z_top, vh_w, z_h, fill="none", stroke=INK, sw=1.25))

    # Shared gate horizontal column aligned across BOTH Track 1 and Track 2 (6.5 pt balanced hatch rims).
    gate_x = 184.5
    gate_w = 63.0
    gate_r = gate_x + gate_w  # 247.5
    gate_cx = gate_x + gate_w / 2.0  # 216.0

    # Upper row inside Verification host: Protected oracle & Independent verifier.
    ev_y = 128.0
    ev_h = 45.0
    ev_bot = ev_y + ev_h  # 173.0

    po_x, po_w = 184.5, 73.0
    po_cx = po_x + po_w / 2.0  # 221.0
    body.append(halo_rect(po_x, ev_y, po_w, ev_h, pad=1.8, rx=1.4))
    body.append(rect(po_x, ev_y, po_w, ev_h, fill=PAPER, stroke=INK, sw=1.15, rx=1.0))
    body.append(rect(po_x + 0.6, ev_y + 0.6, po_w - 1.2, 2.8, fill=ACCENT, stroke="none", sw=0))
    body.append(tline(po_cx, ev_y + 13.4, "Protected", size=8.1, weight="bold", fill=INK))
    body.append(tline(po_cx, ev_y + 22.4, "oracle", size=8.1, weight="bold", fill=INK))
    body.append(tline(po_cx, ev_y + 32.2, "Held-out", size=8.0, fill=GRAY_DARK))
    body.append(tline(po_cx, ev_y + 40.8, "expected cases", size=8.0, fill=GRAY_DARK))

    iv_x, iv_w = 265.5, 86.2
    iv_cx = iv_x + iv_w / 2.0  # 308.6
    body.append(halo_rect(iv_x, ev_y, iv_w, ev_h, pad=1.8, rx=1.4))
    body.append(rect(iv_x, ev_y, iv_w, ev_h, fill=PAPER, stroke=INK, sw=1.15, rx=1.0))
    body.append(rect(iv_x + 0.6, ev_y + 0.6, iv_w - 1.2, 2.8, fill=ACCENT, stroke="none", sw=0))
    body.append(tline(iv_cx, ev_y + 13.4, "Independent", size=8.1, weight="bold", fill=INK))
    body.append(tline(iv_cx, ev_y + 22.4, "verifier", size=8.1, weight="bold", fill=INK))
    body.append(tline(iv_cx, ev_y + 32.2, "Separate model", size=8.0, fill=GRAY_DARK))
    body.append(tline(iv_cx, ev_y + 40.8, "and context", size=8.0, fill=GRAY_DARK))

    # Lower row inside Verification host: Gate -> Merge witness.
    g1_y = 199.5
    g1_h = 44.0
    g1_bot = g1_y + g1_h  # 243.5
    g1_cy = g1_y + g1_h / 2.0  # 221.5
    g1_hdr_h = 16.0
    body.append(halo_rect(gate_x, g1_y, gate_w, g1_h, pad=1.8, rx=1.4))
    body.append(rect(gate_x, g1_y, gate_w, g1_h, fill=PAPER, stroke=ACCENT, sw=1.35))
    body.append(rect(gate_x, g1_y, gate_w, g1_hdr_h, fill=ACCENT, stroke=INK, sw=1.05))
    body.append(tline(gate_cx, g1_y + 10.6, "Gate", size=8.2, weight="bold", fill=PAPER))
    body.append(diamond(gate_cx, g1_y + g1_hdr_h, r=2.8, fill=ACCENT, stroke=PAPER, sw=0.85))
    body.append(tline(gate_cx, g1_y + 28.4, "Pinned rules", size=8.0, fill=INK))
    body.append(tline(gate_cx, g1_y + 37.8, "and hard caps", size=8.0, fill=INK))

    mw_x = 273.0
    mw_w = 78.7
    mw_cx = mw_x + mw_w / 2.0  # 312.35
    body.append(halo_rect(mw_x, g1_y, mw_w, g1_h, pad=1.8, rx=1.4))
    body.append(rect(mw_x, g1_y, mw_w, g1_h, fill=PAPER, stroke=INK, sw=1.35))
    body.append(rect(mw_x + 2.2, g1_y + 2.2, mw_w - 4.4, g1_h - 4.4, fill="none", stroke=INK, sw=0.85))
    body.append(tline(mw_cx, g1_y + 15.8, "Merge", size=8.2, weight="bold", fill=INK))
    body.append(tline(mw_cx, g1_y + 25.2, "witness", size=8.2, weight="bold", fill=INK))
    body.append(tline(mw_cx, g1_y + 35.6, "Closed set", size=8.0, fill=GRAY_DARK))

    # Haloed interior receipt arrows entering Gate symmetrically (+/-14.5 pt from gate_cx).
    po_drop_x = gate_cx - 14.5  # 201.5
    iv_drop_x = gate_cx + 14.5  # 230.5
    body.extend(
        straight_arrow(
            po_drop_x, ev_bot + 1.5, po_drop_x, g1_y - 1.5,
            stroke=INK, sw=1.15, halo=PAPER, halo_sw=3.4,
        )
    )
    # Orthogonal collector from Independent verifier bottom to Gate top-right.
    iv_arm_y = 186.2
    orth_d = (
        f"M{iv_cx:.2f},{ev_bot + 1.5:.2f} "
        f"L{iv_cx:.2f},{iv_arm_y:.2f} "
        f"L{iv_drop_x:.2f},{iv_arm_y:.2f} "
        f"L{iv_drop_x:.2f},{g1_y - 1.5 - (HEAD_LEN - SHAFT_TUCK):.2f}"
    )
    orth_halo_d = (
        f"M{iv_cx:.2f},{ev_bot + 1.5:.2f} "
        f"L{iv_cx:.2f},{iv_arm_y:.2f} "
        f"L{iv_drop_x:.2f},{iv_arm_y:.2f} "
        f"L{iv_drop_x:.2f},{g1_y - 1.5:.2f}"
    )
    body.append(path(orth_halo_d, stroke=PAPER, sw=3.4))
    body.append(path(orth_d, stroke=INK, sw=1.15))
    body.append(arrow_head(iv_drop_x, g1_y - 1.5, 0.0, 1.0, INK))
    # Opaque paper knockout pill labeling the receipts feed.
    rec_cx = 269.5
    body.append(rect(rec_cx - 17.0, iv_arm_y - 5.6, 34.0, 11.2, fill=PAPER, stroke="none", sw=0, rx=1.5))
    body.append(tline(rec_cx, iv_arm_y + 2.6, "receipts", size=8.0, style="italic", fill=INK))

    # Haloed horizontal arrow: Gate -> Merge witness (23.8 pt total, 18.4 pt bare).
    body.extend(
        straight_arrow(
            gate_r + 1.6, g1_cy, mw_x - 1.6, g1_cy,
            stroke=INK, sw=1.25, halo=PAPER, halo_sw=3.4,
        )
    )

    # --- Distinct freestanding vertical double-dashed isolation wall ---
    wall_cx = 149.5
    wall_dx = 3.1
    wall_l = wall_cx - wall_dx  # 146.4 (outer left ink 145.58)
    wall_r = wall_cx + wall_dx  # 152.6 (outer right ink 153.42)
    body.append(rect(wall_l - 1.2, z_body_top, (wall_r - wall_l) + 2.4, z_bot - z_body_top,
                     fill=PAPER, stroke="none", sw=0))
    body.append(line(wall_l, z_body_top + 0.6, wall_l, z_bot - 0.6, stroke=INK, sw=1.65, dash="5.4,3.0"))
    body.append(line(wall_r, z_body_top + 0.6, wall_r, z_bot - 0.6, stroke=INK, sw=1.65, dash="5.4,3.0"))
    body.append(line(wall_l - 2.8, z_bot, wall_r + 2.8, z_bot, stroke=INK, sw=1.25))

    # Double-bordered "Trust boundary" header cap pill centered on the wall.
    tb_w = 48.0
    tb_x = wall_cx - tb_w / 2.0  # 125.5..173.5 (4.5 pt clear of Verification host)
    body.append(rect(tb_x, z_top, tb_w, z_hdr_h, fill=PAPER, stroke=INK, sw=1.25, rx=1.8))
    body.append(rect(tb_x + 2.1, z_top + 2.1, tb_w - 4.2, z_hdr_h - 4.2, fill="none", stroke=INK, sw=0.85, rx=0.9))
    body.append(tline(wall_cx, z_top + 10.4, "Trust", size=8.0, weight="bold", fill=INK))
    body.append(tline(wall_cx, z_top + 19.3, "boundary", size=8.0, weight="bold", fill=INK))

    # Three blocked access probe arrows with vertical stop bars left of wall.
    probe_x1 = sb_r + 1.5  # 96.5 (0.9 pt clear of sandbox right ink 95.58)
    stop_x = 143.0  # 2.58 pt clear of wall outer left ink 145.58
    probe_tip = stop_x - 1.2  # 141.8 (39.9 pt bare shaft)
    probe_mid = (probe_x1 + stop_x) / 2.0  # 119.75
    for py, plabel in [
        (141.5, "no read"),
        (162.0, "no edit"),
        (182.5, "did not write"),
    ]:
        body.extend(
            straight_arrow(
                probe_x1, py, probe_tip, py,
                stroke=GRAY_DARK, sw=1.05, dash="3.4,2.0",
                head_len=4.8, head_hw=2.45,
            )
        )
        body.append(line(stop_x, py - 4.5, stop_x, py + 4.5, stroke=INK, sw=1.90))
        body.append(tline(probe_mid, py - 4.3, plabel, size=8.0, fill=INK))

    # Gated portal opening through double-dashed wall for read-only Code diff.
    portal_half = 5.4
    body.append(rect(wall_l - 2.6, cd_cy - portal_half, (wall_r - wall_l) + 5.2, 2.0 * portal_half,
                     fill=PAPER, stroke="none", sw=0))
    body.append(line(wall_l - 3.6, cd_cy - portal_half, wall_r + 3.6, cd_cy - portal_half, stroke=INK, sw=1.50))
    body.append(line(wall_l - 3.6, cd_cy + portal_half, wall_r + 3.6, cd_cy + portal_half, stroke=INK, sw=1.50))
    # Subtle paper knockout across Worker sandbox dashed right border.
    body.append(rect(sb_r - 1.4, cd_cy - 2.6, 2.8, 5.2, fill=PAPER, stroke="none", sw=0))
    body.extend(
        straight_arrow(
            sc_r + 1.5, cd_cy, vh_x - 1.5, cd_cy,
            stroke=INK, sw=1.45,
        )
    )
    body.append(tline(probe_mid, cd_cy - 4.8, "diff only", size=8.0, weight="bold", fill=INK))
    body.append(tline(probe_mid, cd_cy + 9.8, "read-only", size=8.0, style="italic", fill=GRAY_DARK))

    # --- Shared-specification correlation arc spanning Worker & Independent verifier ---
    spec_y = 106.8
    spec_tip_y = wk_y - 1.5  # 126.5 (14.3 pt bare vertical shaft on each leg)
    spec_d = (
        f"M{sb_cx:.2f},{spec_tip_y - (HEAD_LEN - SHAFT_TUCK):.2f} "
        f"L{sb_cx:.2f},{spec_y:.2f} "
        f"L{iv_cx:.2f},{spec_y:.2f} "
        f"L{iv_cx:.2f},{spec_tip_y - (HEAD_LEN - SHAFT_TUCK):.2f}"
    )
    spec_halo_r = (
        f"M{vh_x - 2.0:.2f},{spec_y:.2f} "
        f"L{iv_cx:.2f},{spec_y:.2f} "
        f"L{iv_cx:.2f},{spec_tip_y:.2f}"
    )
    body.append(rect(sb_r - 1.5, spec_y - 2.0, 3.0, 4.0, fill=PAPER, stroke="none", sw=0))
    body.append(path(spec_halo_r, stroke=PAPER, sw=3.4))
    body.append(path(spec_d, stroke=GRAY_DARK, sw=0.95, dash="3.8,2.4"))
    body.append(arrow_head(sb_cx, spec_tip_y, 0.0, 1.0, GRAY_DARK))
    body.append(arrow_head(iv_cx, spec_tip_y, 0.0, 1.0, GRAY_DARK))
    # Centered opaque paper knockout pill crossing cleanly over the isolation wall.
    spec_cx = (sb_cx + iv_cx) / 2.0  # 179.8
    spec_pw, spec_ph = 148.0, 15.6
    body.append(halo_rect(spec_cx - spec_pw / 2.0, spec_y - spec_ph / 2.0, spec_pw, spec_ph, pad=1.4, rx=2.6))
    body.append(
        rect(
            spec_cx - spec_pw / 2.0,
            spec_y - spec_ph / 2.0,
            spec_pw,
            spec_ph,
            fill=PAPER,
            stroke=GRAY_DARK,
            sw=0.85,
            rx=2.2,
            dash="3.2,2.0",
        )
    )
    body.append(
        tline(
            spec_cx,
            spec_y + 2.7,
            "Shared spec: correlated error still possible",
            size=8.0,
            style="italic",
            fill=INK,
        )
    )

    # =========================================================================
    # TRACK 2: TESTING THE GATE ITSELF (offline tint band, dashed outer frame)
    # =========================================================================
    t2_top = 287.0
    t2_bot = 419.5
    t2_h = t2_bot - t2_top  # 132.5
    t2_hdr_h = 21.0
    body.append(rect(ml, t2_top, bw, t2_h, fill=TINT, stroke=INK, sw=1.20, dash="6.4,3.2"))
    # Distinct dark-gray inverted header bar signaling offline meta-verification.
    body.append(rect(ml, t2_top, bw, t2_hdr_h, fill=GRAY_DARK, stroke=INK, sw=1.15))
    body.append(tline(ml + 7.0, t2_top + 13.5, "Track 2: Testing the gate itself",
                      size=8.5, weight="bold", fill=PAPER, anchor="start"))
    # High-contrast dashed white pill unambiguously marking Track 2 offline.
    off_w, off_h = 104.0, 14.4
    off_x = mr - 6.0 - off_w  # 254.7..358.7 (well clear of x = 214.5 bridge)
    off_y = t2_top + (t2_hdr_h - off_h) / 2.0
    body.append(rect(off_x, off_y, off_w, off_h, fill=PAPER, stroke=INK, sw=0.95, rx=1.8, dash="3.0,1.8"))
    body.append(tline(off_x + off_w / 2.0, off_y + 9.9, "Offline, not production",
                      size=8.0, weight="bold", fill=INK))

    # --- Inter-track vertical twin bridge (Track 1 Gate <-> Track 2 Gate under test) ---
    g2_y = 323.0
    g2_h = 69.0
    g2_cy = g2_y + g2_h / 2.0  # 357.5
    g2_hdr_h = 23.0
    notch_half = 6.2
    # Clean masked openings where the vertical link passes out of Track 1 and through Track 2 header.
    body.append(rect(gate_cx - 3.0, z_bot - 1.6, 6.0, 3.2, fill=PAPER, stroke="none", sw=0))
    body.append(rect(gate_cx - 3.0, t1_bot - 1.6, 6.0, 3.2, fill=PAPER, stroke="none", sw=0))
    body.append(rect(gate_cx - notch_half, t2_top - 0.8, 2.0 * notch_half, t2_hdr_h + 1.4,
                     fill=PAPER, stroke="none", sw=0))
    body.append(line(gate_cx - notch_half, t2_top, gate_cx - notch_half, t2_top + t2_hdr_h, stroke=INK, sw=1.00))
    body.append(line(gate_cx + notch_half, t2_top, gate_cx + notch_half, t2_top + t2_hdr_h, stroke=INK, sw=1.00))

    bridge_pill_cy = (t1_bot + t2_top) / 2.0  # 273.0
    bridge_pw, bridge_ph = 114.0, 16.4
    bridge_py_top = bridge_pill_cy - bridge_ph / 2.0  # 264.8
    bridge_py_bot = bridge_pill_cy + bridge_ph / 2.0  # 281.2
    # Single continuous double-headed dashed accent arrow with upper bare 14.3 pt, lower bare 34.8 pt.
    body.extend(
        straight_arrow(
            gate_cx, g1_bot + 1.6, gate_cx, g2_y - 1.6,
            stroke=ACCENT, sw=1.35, dash="3.8,2.2", both=True,
        )
    )
    body.append(halo_rect(gate_cx - bridge_pw / 2.0, bridge_py_top, bridge_pw, bridge_ph, pad=1.2, rx=2.2))
    body.append(
        rect(
            gate_cx - bridge_pw / 2.0,
            bridge_py_top,
            bridge_pw,
            bridge_ph,
            fill=PAPER,
            stroke=ACCENT,
            sw=1.05,
            rx=2.0,
        )
    )
    body.append(diamond(gate_cx - bridge_pw / 2.0 + 8.6, bridge_pill_cy, r=2.9, fill=ACCENT, stroke=INK, sw=0.85))
    body.append(
        tline(
            gate_cx + 4.8,
            bridge_pill_cy + 2.7,
            "Same pinned check logic",
            size=8.0,
            weight="bold",
            fill=INK,
        )
    )

    # --- Track 2 Col 1: Fault library ---
    fl_x = 10.5
    fl_w = 95.0
    fl_r = fl_x + fl_w  # 105.5
    fl_cx = fl_x + fl_w / 2.0  # 58.0
    body.append(rect(fl_x, g2_y, fl_w, g2_h, fill=PAPER, stroke=INK, sw=1.15, rx=1.0))
    body.append(rect(fl_x + 0.6, g2_y + 0.6, fl_w - 1.2, 17.2, fill=TINT, stroke="none", sw=0))
    body.append(line(fl_x, g2_y + 17.8, fl_r, g2_y + 17.8, stroke=GRAY_LIGHT, sw=0.85))
    body.append(tline(fl_cx, g2_y + 12.1, "Fault library", size=8.2, weight="bold", fill=INK))

    pill_x, pill_w, pill_h = fl_x + 6.5, fl_w - 13.0, 19.0  # 82.0 pt wide
    p1_y = g2_y + 23.0
    p2_y = g2_y + 45.2
    body.append(rect(pill_x, p1_y, pill_w, pill_h, fill=PAPER, stroke=INK, sw=0.95, rx=2.2))
    body.append(tline(fl_cx, p1_y + 12.2, "Seeded gate faults", size=8.0, fill=INK))
    body.append(rect(pill_x, p2_y, pill_w, pill_h, fill=PAPER, stroke=GRAY_DARK, sw=0.95, rx=2.2, dash="3.2,1.8"))
    body.append(tline(fl_cx, p2_y + 12.2, "Program mutants", size=8.0, fill=INK))

    # --- Track 2 Gap 1: Feed arrow (Fault library -> Gate under test) ---
    feed_mid = (fl_r + gate_x) / 2.0  # 144.25
    body.extend(
        straight_arrow(
            fl_r + 1.5, g2_cy, gate_x - 1.6, g2_cy,
            stroke=INK, sw=1.30,
        )
    )
    body.append(tline(feed_mid, g2_cy - 14.0, "Real repo and", size=8.0, fill=INK))
    body.append(tline(feed_mid, g2_cy - 4.8, "store paths", size=8.0, fill=INK))
    body.append(tline(feed_mid, g2_cy + 10.6, "fake provider", size=8.0, style="italic", fill=GRAY_DARK))

    # --- Track 2 Col 2: Gate under test (visual twin of Track 1 Gate) ---
    body.append(rect(gate_x, g2_y, gate_w, g2_h, fill=PAPER, stroke=ACCENT, sw=1.35))
    body.append(rect(gate_x, g2_y, gate_w, g2_hdr_h, fill=ACCENT, stroke=INK, sw=1.05))
    body.append(tline(gate_cx, g2_y + 10.0, "Gate under", size=8.1, weight="bold", fill=PAPER))
    body.append(tline(gate_cx, g2_y + 19.0, "test", size=8.1, weight="bold", fill=PAPER))
    body.append(diamond(gate_cx, g2_y + g2_hdr_h, r=2.8, fill=ACCENT, stroke=PAPER, sw=0.85))
    body.append(tline(gate_cx, g2_y + 39.2, "Same locked", size=8.0, fill=INK))
    body.append(tline(gate_cx, g2_y + 48.8, "rules as", size=8.0, fill=INK))
    body.append(tline(gate_cx, g2_y + 58.4, "Track 1", size=8.0, weight="bold", fill=INK))

    # --- Track 2 Col 3: Outcome cards (Rejected expected vs. Accepted gate defect) ---
    out_x = 269.0
    out_r = 358.2
    out_w = out_r - out_x  # 89.2
    out_cx = out_x + out_w / 2.0  # 313.6

    # Top outcome: Rejected (block) - expected outcome
    rej_y, rej_h = 316.0, 37.5
    rej_cy = rej_y + rej_h / 2.0  # 334.75
    body.extend(
        straight_arrow(
            gate_r + 1.6, rej_cy, out_x - 1.6, rej_cy,
            stroke=ACCENT, sw=1.35,
        )
    )
    body.append(rect(out_x, rej_y, out_w, rej_h, fill=PAPER, stroke=ACCENT, sw=1.25, rx=1.0))
    rej_grp_w = 9.2 + 3.0 + 59.4  # icon + gap + "Rejected (block)"
    rej_icon_cx = out_cx - rej_grp_w / 2.0 + 4.6
    body.extend(check_circle_icon(rej_icon_cx, rej_y + 10.2, r=4.5, fill=ACCENT))
    body.append(tline(rej_icon_cx + 7.5, rej_y + 13.0, "Rejected (block)",
                      size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(tline(out_cx, rej_y + 23.6, "Expected for", size=8.0, fill=GRAY_DARK))
    body.append(tline(out_cx, rej_y + 32.5, "non-equivalent faults", size=8.0, fill=GRAY_DARK))

    # Bottom outcome: Accepted (pass) - gate defect (false green), double bold frame
    acc_y, acc_h = 359.5, 39.5
    acc_cy = acc_y + acc_h / 2.0  # 379.25
    body.extend(
        straight_arrow(
            gate_r + 1.6, acc_cy, out_x - 1.6, acc_cy,
            stroke=INK, sw=1.40, dash="3.4,1.9",
        )
    )
    body.append(rect(out_x, acc_y, out_w, acc_h, fill=PAPER, stroke=INK, sw=1.55))
    body.append(rect(out_x + 2.2, acc_y + 2.2, out_w - 4.4, acc_h - 4.4, fill="none", stroke=INK, sw=0.85))
    acc_grp_w = 9.6 + 3.0 + 56.5  # icon + gap + "Accepted (pass)"
    acc_icon_cx = out_cx - acc_grp_w / 2.0 + 4.8
    body.extend(cross_octagon_icon(acc_icon_cx, acc_y + 11.4, r=4.75, fill=INK))
    body.append(tline(acc_icon_cx + 7.7, acc_y + 14.2, "Accepted (pass)",
                      size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(tline(out_cx, acc_y + 24.9, "Gate defect:", size=8.0, weight="bold", fill=INK))
    body.append(tline(out_cx, acc_y + 33.7, "false green", size=8.0, weight="bold", fill=INK))

    # Equivalent-mutant footnote inside Track 2.
    body.append(
        tline(
            fl_x,
            412.2,
            "Equivalent mutants cannot be killed by any test. Runs offline; not production evidence.",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    # =========================================================================
    # BOTTOM FOUR-SWATCH LEGEND AND FOOTER
    # =========================================================================
    body.append(line(ml, 428.5, mr, 428.5, stroke=GRAY_LIGHT, sw=0.85))
    ly = 435.3
    lh = 10.2
    lbl = ly + 7.9

    # Swatch 1: Double-dashed isolation wall
    x1 = ml
    body.append(line(x1 + 2.2, ly - 0.3, x1 + 2.2, ly + lh + 0.3, stroke=INK, sw=1.40, dash="3.2,1.8"))
    body.append(line(x1 + 6.8, ly - 0.3, x1 + 6.8, ly + lh + 0.3, stroke=INK, sw=1.40, dash="3.2,1.8"))
    body.append(tline(x1 + 12.2, lbl, "Trust boundary", size=8.0, fill=INK, anchor="start"))

    # Swatch 2: Hatched sealed zone
    x2 = 100.5
    body.append(rect(x2, ly, lh, lh, fill=TINT, stroke="none", sw=0))
    body.extend(clip_diag_hatch(x2 + 0.5, ly + 0.5, lh - 1.0, lh - 1.0, step=5.0, stroke=GRAY_DARK, sw=0.85))
    body.append(rect(x2, ly, lh, lh, fill="none", stroke=INK, sw=1.10))
    body.append(tline(x2 + lh + 4.8, lbl, "Sealed zone", size=8.0, fill=INK, anchor="start"))

    # Swatch 3: Blocked path with stop bar (12.0+ pt segment before stop bar)
    x3 = 188.0
    ym = ly + lh / 2.0
    body.extend(straight_arrow(x3, ym, x3 + 17.0, ym, stroke=GRAY_DARK, sw=1.00, dash="3.0,1.6",
                               head_len=4.2, head_hw=2.1))
    body.append(line(x3 + 18.2, ly + 1.0, x3 + 18.2, ly + lh - 1.0, stroke=INK, sw=1.70))
    body.append(tline(x3 + 23.0, lbl, "Blocked path", size=8.0, fill=INK, anchor="start"))

    # Swatch 4: Same pinned gate twin badge
    x4 = 289.0
    body.append(rect(x4, ly, lh, lh, fill=ACCENT, stroke=INK, sw=1.05))
    body.append(diamond(x4 + lh / 2.0, ym, r=2.7, fill=ACCENT, stroke=PAPER, sw=0.85))
    body.append(tline(x4 + lh + 4.8, lbl, "Same pinned gate", size=8.0, fill=INK, anchor="start"))

    # Quiet italic footer.
    body.append(
        tline(
            ml,
            457.0,
            "Conceptual dual-track diagram; Track 2 runs offline, never in production. See the sources in the caption.",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    out = svg(W, H, body, TITLE, ALT)
    assert "\u2014" not in out, "Unicode em dash detected in generated SVG"
    return out


def main() -> int:
    dest = FIGURES / "ch11" / "fig-11-5-seeded-fault-gate-test"
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    src.write_text(draw(), encoding="utf-8")
    finish(src)
    dest.with_name(dest.name + ".spec.md").write_text(
        SPEC.format(title=TITLE, caption=CAPTION, alt=ALT),
        encoding="utf-8",
    )
    print(
        f"ch11_seeded_fault: wrote {src.name}, {dest.name}.svg, "
        f"{dest.name}.pdf, {dest.name}.spec.md"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
