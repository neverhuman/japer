#!/usr/bin/env python3
"""Draw Figure 14-3: The canonical curriculum pipeline.

Chapter 14 block flow diagram with rejection sinks (Section 14.6, placed after
14.6.3, s06-the-curriculum-is-the-standard.md) for *The Last Commit*, built on
tools/figures/theme.py.

Zero-crossing three-stage vector layout:
  - Stage 1 (version-tagged inputs, top-left): side-by-side Canonical
    repositories and Accepted trajectories cards merge cleanly through an
    orthogonal collector rail directly into Gate 1.
  - Sealed evaluation custody (top-right): Held-out eval pool (inverted black
    header with native-vector padlock icon) sits inside a tinted corner walled
    off by a vertical dashed fence on the left and a thick horizontal diagonally
    hatched split barrier labeled "No eval overlap" below. A dashed "read-only
    hash check" arrow passes down through a lintel-framed portal directly into
    Gate 3, beside a short dashed blocked stub terminating at a perpendicular
    stop bar labeled "raw blocked".
  - Stage 2 (fail-closed filter and seal gates, middle row): three sequential
    left-to-right gate boxes:
      1. Rights and license filter
      2. Near-duplicate removal
      3. Family and time-split seal (with accent left stripe and inverted accent
         badge rimmed in ink)
    Each gate drops a parallel vertical dashed arrow ("unknown rights",
    "near-duplicates", "eval overlap") into a wide shaded quarantine audit bar
    ("Excluded items logged (quarantine)", "Never trained" pill, clipped
    45-degree diagonal vector-hatched left rail, dashed black perimeter, and
    zero outgoing arrows).
  - Inter-tier transfer channel: clean, split-sealed survivors exit Gate 3's
    bottom-right edge ("pass"), descend past the quarantine bar along an
    unobstructed right corridor, turn left across a labeled channel
    ("rights-cleared, deduplicated, split-sealed items") with an inline
    directional chevron, and enter the top of Gate 4 with zero line crossings.
  - Stage 3 (format) and Output (training set, bottom row): flush-aligned Gate 4
    ("State-boundary slice and action-loss mask", embedding a two-span visual
    token-mask strip contrasting dashed masked context/tool/error at loss = 0
    against solid accent trained next edit/stop at loss = 1) feeds right into
    the double-bordered hero output card "Versioned training mix + manifest"
    (corner square badge M, pinned canon and tool-schema tag, rights-ledger
    reference, split digest and filter hashes, and base-agnostic training set).
  - Single-row monochrome-safe legend and two-line illustrative footer note
    (no training run or dataset reported; zero ledger IDs inside artwork).

Amazon KDP paperback compliance:
  - Width 367.2 pt exact (5.10 in printed text block); height 518.0 pt
    (<= 545.0 pt so figure and caption fit one 7.00 x 10.00 in page).
  - Opaque white PAPER backdrop rect; zero transparency; zero raster <image>.
  - Strict theme.py palette with redundant B&W-safe encodings (polarity, fill
    tone, solid vs. dashed borders, double frame, square corner badges, inline
    directional chevrons, flat stop bar, and pure-vector 45-degree diagonal
    hatching with perpendicular step 5.0 pt and stroke 0.85 pt).
  - Linux Biolinum O typeface only; every <text> >= 8.0 pt; horizontal labels.
  - Every non-zero stroke-width >= 0.85 pt (clearing 0.80 pt and KDP 0.75 pt).
  - Zero Unicode em dashes anywhere in visible text, SVG source, or alt text.
  - Every arrow bare shaft >= 12.0 pt, stopping 0.70 pt clear of box edges.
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

FIG_ID = "fig-14-3"
W = round(TEXT_WIDTH_IN * PT_PER_IN, 1)  # 367.2 pt (5.10 in text block)
H = 518.0  # <= 545.0 pt ceiling (fits one 7 x 10 in page with caption)

ML = 4.0
RX = W - ML  # 363.2 pt (usable width 359.2 pt)
EDGE_GAP = 0.70  # arrow endpoints stop 0.70 pt clear of box borders
HEAD_LEN = 5.40
HEAD_HALF_W = 2.85
SHAFT_TUCK = 0.80  # tuck shaft slightly inside filled triangle to avoid seam

TITLE = "The canonical curriculum pipeline"
SUBTITLE = "Vetted sources pass four fail-closed gates before entering the versioned training mix"

CAPTION = (
    "Figure 14-3. Pipeline from canonical repositories and accepted trajectories "
    "to rights-cleared, deduplicated training mixes."
)

# Zero double quotes, curly quotes, braces, brackets, em dashes, or open tokens.
ALT = (
    "A zero-crossing three-stage pipeline diagram with rejection sinks tracing how "
    "canonical repositories and accepted trajectories become a versioned training mix. "
    "At top left, Stage 1 shows two version-tagged input boxes side by side: Canonical "
    "repositories, noting tagged canon version, curated repository and test units, and "
    "static standard snapshots; and Accepted trajectories, noting receipt, outcome, "
    "repairs, truthful abstentions, and canon and tool-schema tag. Solid black stems "
    "from both boxes join on a horizontal rail labeled merge candidates and drop into "
    "the top of gate 1. At top right, inside a shaded zone labeled Sealed custody and "
    "walled off on the left by a vertical dashed black fence and underneath by a thick "
    "diagonally hatched horizontal split barrier labeled No eval overlap, sits a box "
    "with an inverted black header and padlock icon labeled Held-out eval pool, covering "
    "repository families and a later time split. A dashed vertical arrow labeled read-only "
    "hash check descends from Held-out eval pool through a lintel-framed white portal in "
    "the split barrier directly into the top of gate 3. Beside it, a shorter dashed "
    "vertical stub stops at a flat horizontal bar on top of the barrier labeled raw "
    "blocked. Across the middle row, Stage 2 presents three sequential filter and seal "
    "gates linked left to right by solid black arrows labeled pass: gate 1, Rights and "
    "license filter, checking cleared training grants, license and provenance, fail-closed "
    "on unknown; gate 2, Near-duplicate removal, running exact and near hashing across "
    "repositories and traces to curb repeated records; and gate 3, Family and time-split "
    "seal, accented with a left stripe and inverted badge, matching pool digests, blocking "
    "held-out families, and enforcing the time cutoff. From gates 1, 2, and 3, three "
    "parallel vertical dashed arrows labeled unknown rights, near-duplicates, and eval "
    "overlap drop straight down into a wide shaded bottom-middle quarantine bar enclosed "
    "in a dashed border with a diagonally hatched left rail, header cross icon, bold title "
    "Excluded items logged, quarantine, and a pill labeled Never trained. Its body explains "
    "that unknown rights, near-duplicates, held-out families, and post-cutoff items are "
    "recorded by reason code for audit with zero path into the training mix. Clean items "
    "passing gate 3 exit its bottom-right edge via a solid black rail labeled pass, descend "
    "through an unobstructed right corridor past the quarantine bar, turn left across a "
    "transfer lane labeled rights-cleared, deduplicated, split-sealed items with a leftward "
    "chevron, and drop straight into the top of gate 4. Across the bottom row, Stage 3 "
    "shows gate 4, State-boundary slice and action-loss mask, listing slicing runs at "
    "tool-state boundaries and keeping failing tracebacks for repair turns, above a "
    "two-part token-mask schematic contrasting a dashed light block labeled System, tool, "
    "or error, masked with loss equal to 0 against a dark filled block labeled Next edit "
    "or stop, trained with loss equal to 1. A bold solid accent arrow labeled pack points "
    "right from gate 4 into the output box, framed with a heavy double border, inverted "
    "accent header, and square M corner badge, labeled Versioned training mix plus "
    "manifest. Four rows inside list canon and tool-schema tag, rights-ledger reference, "
    "split digest and filter hashes, and base-agnostic training set. A single-row legend "
    "at the bottom defines accepted flow, drop or hash check, barrier or sink, and "
    "versioned mix, followed by a two-line footer noting that the diagram is an "
    "illustrative architecture with no training run or dataset reported, where every gate "
    "runs fail-closed and excluded items are logged by reason code."
)

SPEC = """# Figure 14-3: {title}

- **Figure ID:** {fig_id} (`figures/ch14/fig-14-3-curriculum-pipeline.svg`)
- **Title:** {title}
- **Kind:** block flow diagram with rejection sinks and sealed split barrier (three-stage zero-crossing vector pipeline; `docs/04-format.md`, Figures)
- **Section:** 14.6 (The Curriculum Is the Standard, `s06-the-curriculum-is-the-standard.md`, placed after 14.6.3)
- **Purpose:** Trace how canonical repositories and accepted execution traces are filtered for rights and licenses, deduplicated, checked against a sealed held-out evaluation pool across a no-overlap split barrier, sliced at tool-state boundaries with action-loss masking, and packaged with a manifest into a versioned, base-agnostic training mix, while logging every rejected record in a quarantine sink with zero return path into training.
- **Data:** none (illustrative vendor-neutral architecture aligned with Chapter 14 prose referencing `B-07`, `GAP-12`, and conditional `X-20` conceptually; no training run or dataset is reported per `A-05`, and zero counts or ledger IDs appear inside the artwork or caption)
- **Elements:** Pure-vector diagram on an opaque white (`#FFFFFF`) backdrop at exact printed text width `{width:.1f}` pt by `{height:.1f}` pt (`{width_in:.2f}` in by `{height_in:.2f}` in, clearing the `545.0` pt ceiling so figure and caption fit together on one `7.00 x 10.00` in Amazon KDP paperback page), using only `Linux Biolinum O` (`8.0` pt to `10.5` pt, all horizontal sentence-case labels), zero transparency, zero raster `<image>` nodes, zero Unicode em dashes, and every non-zero stroke width at least `0.85` pt (strictly above `0.80` pt and KDP's `0.75` pt floor). Header band carries the bold `10.5` pt title `The canonical curriculum pipeline`, a right-aligned tinted `Illustrative` pill (`0.85` pt dark-gray border), the `8.0` pt subtitle `Vetted sources pass four fail-closed gates before entering the versioned training mix`, and a full-width `0.95` pt black rule. Row 1 (`Stage 1: version-tagged inputs`, left) places two equal `109.0 x 56.0` pt solid-bordered white cards with `3.6` pt black left rails and tinted header bands: `Canonical repositories` (`Tagged canon version`, `Curated repo and test units`, `Static standard snapshots`) and `Accepted trajectories` (`Receipt, outcome, repairs,`, `and truthful abstentions`, `Canon and tool-schema tag`), merged via vertical stems, a horizontal rail with an opaque white `merge candidates` knockout halo, a filled junction dot, and a centered downward solid black arrow (`28.3` pt bare shaft stopping `0.70` pt clear) into gate 1. Isolated at top right (`Sealed custody`) inside a tinted corner bounded on the left by a `1.40` pt vertical dashed black fence and below by a `10.0` pt tall split barrier wall (`#5E5E5E` 45-degree pure-vector diagonal hatching at `5.0` pt perpendicular step and `0.85` pt stroke, framed by heavy `1.55` pt dashed black rails and solid vertical end-caps, overlaid with a `1.05` pt solid-bordered opaque white pill reading `No eval overlap`), sits `Held-out eval pool` (inverted solid black header with native-vector white padlock glyph and body `Repo families and later` / `time split (sealed)`). A vertical dashed dark-gray arrow (`read-only hash check`, `19.3` pt upper bare shaft above the lintel-framed white portal and `26.4` pt lower bare shaft below it) enters gate 3 directly; beside it at `x = 309.5` pt, a `15.8` pt dashed stub stops at a `1.60` pt flat horizontal perpendicular bar with clear daylight above the barrier pill, labeled `raw blocked`. Row 2 (`Stage 2: filter and seal gates`) aligns three `76.0` pt tall gates linked left to right by `1.35` pt solid black arrows labeled `pass` (`16.2` pt bare shafts): gate `1` `Rights and license filter` (`Cleared training grant`, `License and provenance`, tinted footer `Fail-closed on unknown`), gate `2` `Near-duplicate removal` (`Exact and near hashing`, `Across repos and traces`, tinted footer `Curbs repeated records`), and gate `3` `Family and time-split seal` (reinforced with a `1.25` pt border, `3.2` pt solid accent left stripe, and inverted accent square badge rimmed in black; `Match pool digests`, `Block held-out families`, tinted footer `Enforce time cutoff`). Each of gates 1 to 3 drops a vertical dashed dark-gray arrow (`1.15` pt) across centered single-line opaque white knockout halos (`unknown rights`, `near-duplicates`, `eval overlap`, each keeping `13.8` pt of visible bare dashed shaft both above and below its halo) into the wide quarantine audit bar (`Excluded items logged (quarantine)`, `321.0 x 47.0` pt, dashed `1.15` pt black frame, `10.0` pt diagonally hatched left rail at `5.0` pt step and `0.85` pt stroke, light-gray header with vector cross badge and bordered white `Never trained` pill, tinted body reading `Unknown rights, near-duplicates, held-out families, and post-cutoff items` / `recorded by reason code for audit; zero path into the training mix.`, and zero outgoing arrows). Survivors passing gate 3 exit its bottom-right edge (`x = 349.0` pt) on a `1.35` pt solid black rail across a `pass` knockout halo (`13.8` pt bare shaft above), descend cleanly down the unobstructed right corridor past the quarantine bar with a downward inline chevron, travel left along `y = 354.5` pt through an opaque white knockout halo reading `rights-cleared, deduplicated, split-sealed items` past a leftward chevron, and drop straight down (`17.4` pt bare vertical shaft) into the center of gate 4 with zero unintended crossings. Row 3 pairs two flush-aligned `86.0` pt tall cards labeled above as `Stage 3: format` and `Output: training set`: gate `4` `State-boundary slice and action-loss mask` (`174.0` pt wide, listing `Slice runs at tool-state boundaries` and `Keep failing tracebacks for repair turns`, enclosing a two-span inline token-mask strip comparing a dashed tinted block `System / tool / error` / `masked (loss = 0)` against a solid accent black-bordered block with bold white text `Next edit / stop` / `trained (loss = 1)`), linked by a bold `1.60` pt solid accent horizontal arrow labeled `pack` (`19.0` pt bare shaft) to the hero output card `Versioned training mix` / `+ manifest` (`159.2` pt wide, double solid border combining a `1.80` pt accent outer frame with a `2.7` pt white seam and `0.90` pt black inner keyline, inverted accent header holding a bordered white square corner badge `M`, and four diamond-bulleted rows: `Canon and tool-schema tag`, `Rights-ledger reference`, `Split digest and filter hashes`, and `Base-agnostic training set`). Below a `0.85` pt light-gray rule sits a centered four-item monochrome-safe legend (`Accepted flow`, `Drop / hash check`, `Barrier / sink`, and `Versioned mix`, with `12.8` pt bare arrow shafts) and a two-line `8.0` pt footer clarifying that the figure is an illustrative fail-closed architecture with no training run or dataset reported.
- **The one thing to see:** Every repository unit and accepted trajectory crosses rights, deduplication, and sealed held-out leakage gates with logged drops before action-loss masking and entry into the versioned training mix.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch14_curriculum.py`. Do not redraw or relabel; change the generator.
"""

assert all(ch not in ALT for ch in ('"', "\u201c", "\u201d", "\u2018", "\u2019", "{", "}", "[", "]")), (
    "Alt text must not contain quotes, braces, or brackets"
)
assert all("\u2014" not in s for s in (TITLE, SUBTITLE, CAPTION, ALT, SPEC)), (
    "Metadata and spec must not contain Unicode em dashes"
)


def fill_rect(x: float, y: float, w: float, h: float, fill: str, rx: float = 0.0) -> str:
    """Emit a pure filled opaque rectangle with no stroke."""
    rx_attr = f' rx="{rx:.2f}"' if rx > 0 else ""
    return f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}"{rx_attr} fill="{fill}" stroke="none"/>'


def filled_poly(pts: list[tuple[float, float]], fill: str) -> str:
    """Emit a closed filled polygon path with no stroke."""
    coords = " ".join(f"{'M' if i == 0 else 'L'}{px:.2f},{py:.2f}" for i, (px, py) in enumerate(pts))
    return f'<path d="{coords} Z" fill="{fill}" stroke="none"/>'


def arrow_head(
    tx: float,
    ty: float,
    direction: str,
    fill: str,
    length: float = HEAD_LEN,
    half_w: float = HEAD_HALF_W,
) -> str:
    """Draw a filled triangular arrowhead whose tip sits at (tx, ty)."""
    if direction == "right":
        pts = [(tx - length, ty - half_w), (tx - length, ty + half_w), (tx, ty)]
    elif direction == "left":
        pts = [(tx + length, ty - half_w), (tx + length, ty + half_w), (tx, ty)]
    elif direction == "down":
        pts = [(tx - half_w, ty - length), (tx + half_w, ty - length), (tx, ty)]
    elif direction == "up":
        pts = [(tx - half_w, ty + length), (tx + half_w, ty + length), (tx, ty)]
    else:
        raise ValueError(f"Unsupported arrow direction: {direction!r}")
    return filled_poly(pts, fill)


def arrow_h(
    x1: float,
    x2: float,
    y: float,
    stroke: str = INK,
    sw: float = 1.30,
    dash: str = "",
    head_len: float = HEAD_LEN,
    half_w: float = HEAD_HALF_W,
) -> list[str]:
    """Draw a horizontal line segment ending in a crisp filled arrowhead at x2."""
    direction = "right" if x2 > x1 else "left"
    shaft_len = abs(x2 - x1) - head_len
    assert shaft_len >= 12.0, f"Horizontal arrow bare shaft below 12 pt: {shaft_len:.2f} pt"
    end_x = x2 - head_len + SHAFT_TUCK if direction == "right" else x2 + head_len - SHAFT_TUCK
    return [
        line(x1, y, end_x, y, stroke=stroke, sw=sw, dash=dash),
        arrow_head(x2, y, direction, stroke, length=head_len, half_w=half_w),
    ]


def arrow_v(
    x: float,
    y1: float,
    y2: float,
    stroke: str = INK,
    sw: float = 1.30,
    dash: str = "",
    head_len: float = HEAD_LEN,
    half_w: float = HEAD_HALF_W,
) -> list[str]:
    """Draw a vertical line segment ending in a crisp filled arrowhead at y2."""
    direction = "down" if y2 > y1 else "up"
    shaft_len = abs(y2 - y1) - head_len
    assert shaft_len >= 12.0, f"Vertical arrow bare shaft below 12 pt: {shaft_len:.2f} pt"
    end_y = y2 - head_len + SHAFT_TUCK if direction == "down" else y2 + head_len - SHAFT_TUCK
    return [
        line(x, y1, x, end_y, stroke=stroke, sw=sw, dash=dash),
        arrow_head(x, y2, direction, stroke, length=head_len, half_w=half_w),
    ]


def diag_hatch_rect(
    x: float,
    y: float,
    w: float,
    h: float,
    step: float = 5.0,
    stroke: str = GRAY_DARK,
    sw: float = 0.85,
    inset: float = 0.45,
) -> list[str]:
    """Analytically clip 45-degree lower-left to upper-right hatch segments to a rectangle."""
    assert step >= 5.0 and sw >= 0.80, "Hatch spacing and stroke must meet KDP print minimums"
    x0, y0 = x + inset, y + inset
    x1, y1 = x + w - inset, y + h - inset
    if x1 <= x0 or y1 <= y0:
        return []
    dc = step * math.sqrt(2.0)
    c_start = x0 + y0 + dc * 0.45
    c_end = x1 + y1 - dc * 0.15
    segs: list[str] = []
    c = c_start
    while c <= c_end:
        pts: list[tuple[float, float]] = []
        # Intersect x + y = c with rectangle boundaries.
        for px in (x0, x1):
            py = c - px
            if y0 <= py <= y1:
                pts.append((px, py))
        for py in (y0, y1):
            px = c - py
            if x0 < px < x1:
                pts.append((px, py))
        if len(pts) >= 2:
            p_a, p_b = pts[0], pts[-1]
            if math.hypot(p_b[0] - p_a[0], p_b[1] - p_a[1]) >= 0.9:
                segs.append(line(p_a[0], p_a[1], p_b[0], p_b[1], stroke=stroke, sw=sw))
        c += dc
    return segs


def knockout_label(
    cx: float,
    cy: float,
    w: float,
    h: float,
    label: str,
    fill: str = GRAY_DARK,
    style: str = "italic",
    weight: str = "normal",
    size: float = 8.0,
    border: str = "",
    border_sw: float = 0.85,
    rx: float = 1.6,
) -> list[str]:
    """Place an opaque PAPER knockout pill behind horizontal text crossing a line."""
    assert size >= MIN_PT
    out: list[str] = []
    if border:
        out.append(rect(cx - w / 2.0, cy - h / 2.0, w, h, fill=PAPER, stroke=border, sw=border_sw, rx=rx))
    else:
        out.append(fill_rect(cx - w / 2.0, cy - h / 2.0, w, h, fill=PAPER, rx=rx))
    out.append(text(cx, cy + 2.55, label, size=size, weight=weight, style=style, fill=fill, anchor="middle"))
    return out


def padlock_icon(cx: float, cy: float, color: str = PAPER, bg: str = INK) -> list[str]:
    """Draw a minimal closed padlock glyph using strokes >= 0.90 pt."""
    # Shackle arc above rectangular lock body.
    shackle = (
        f'<path d="M{cx - 2.25:.2f},{cy - 0.60:.2f} L{cx - 2.25:.2f},{cy - 2.35:.2f} '
        f'A2.25,2.25 0 0,1 {cx + 2.25:.2f},{cy - 2.35:.2f} L{cx + 2.25:.2f},{cy - 0.60:.2f}" '
        f'fill="none" stroke="{color}" stroke-width="1.05" stroke-linecap="round"/>'
    )
    body_rect = fill_rect(cx - 3.45, cy - 0.80, 6.90, 5.10, fill=color, rx=0.75)
    keyhole = f'<circle cx="{cx:.2f}" cy="{cy + 1.75:.2f}" r="1.05" fill="{bg}" stroke="none"/>'
    return [shackle, body_rect, keyhole]


def diamond(cx: float, cy: float, r: float, fill: str) -> str:
    """Draw a solid filled four-point diamond bullet with no stroke."""
    return filled_poly([(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)], fill)


def draw_input_card(x: float, y: float, w: float, h: float, title_s: str, lines_spec: list[tuple[str, str, str]]) -> list[str]:
    """Render a Stage 1 version-tagged candidate source card."""
    rail_w = 3.6
    hdr_h = 18.0
    ix = x + rail_w
    iw = w - rail_w
    icx = ix + iw / 2.0
    out = [
        fill_rect(x, y, w, h, fill=PAPER),
        fill_rect(ix, y, iw, hdr_h, fill=TINT),
        fill_rect(x, y, rail_w, h, fill=INK),
        line(ix, y + hdr_h, x + w, y + hdr_h, stroke=GRAY_LIGHT, sw=0.85),
        rect(x, y, w, h, fill="none", stroke=INK, sw=1.10),
        text(icx, y + 11.8, title_s, size=8.2, weight="bold", fill=INK, anchor="middle"),
    ]
    ys = [y + 29.0, y + 39.6, y + 50.2]
    for ly, (s, fill_c, style_s) in zip(ys, lines_spec):
        out.append(text(icx, ly, s, size=8.0, style=style_s, fill=fill_c, anchor="middle"))
    return out


def draw_filter_gate(
    x: float,
    y: float,
    w: float,
    h: float,
    num: str,
    title_lines: tuple[str, str],
    body_lines: tuple[str, str],
    footer_note: str,
    accented: bool = False,
) -> list[str]:
    """Render a Stage 2 fail-closed sequential filter gate card."""
    stripe_w = 3.2 if accented else 0.0
    hdr_h = 26.5
    ftr_h = 16.0
    ix = x + stripe_w
    iw = w - stripe_w
    icx = ix + iw / 2.0
    badge_s = 13.5
    bx = ix + 5.8
    by = y + (hdr_h - badge_s) / 2.0
    tx = bx + badge_s + 5.5

    out = [
        fill_rect(x, y, w, h, fill=PAPER),
        fill_rect(ix, y, iw, hdr_h, fill=GRAY_LIGHT),
        fill_rect(ix, y + h - ftr_h, iw, ftr_h, fill=TINT),
    ]
    if accented:
        out.append(fill_rect(x, y, stripe_w, h, fill=ACCENT))
        out.append(line(ix, y, ix, y + h, stroke=INK, sw=0.85))
    out.extend(
        [
            line(ix, y + hdr_h, x + w, y + hdr_h, stroke=INK, sw=0.90),
            line(ix, y + h - ftr_h, x + w, y + h - ftr_h, stroke=GRAY_LIGHT, sw=0.85),
            rect(x, y, w, h, fill="none", stroke=INK, sw=1.25 if accented else 1.10),
        ]
    )
    if accented:
        out.append(rect(bx, by, badge_s, badge_s, fill=ACCENT, stroke=INK, sw=0.90, rx=1.4))
    else:
        out.append(fill_rect(bx, by, badge_s, badge_s, fill=INK, rx=1.4))
    out.extend(
        [
            text(bx + badge_s / 2.0, by + 9.6, num, size=8.4, weight="bold", fill=PAPER, anchor="middle"),
            text(tx, y + 11.4, title_lines[0], size=8.2, weight="bold", fill=INK, anchor="start"),
            text(tx, y + 21.4, title_lines[1], size=8.2, weight="bold", fill=INK, anchor="start"),
            text(icx, y + 39.8, body_lines[0], size=8.0, fill=INK, anchor="middle"),
            text(icx, y + 50.8, body_lines[1], size=8.0, fill=INK, anchor="middle"),
            text(icx, y + h - 5.4, footer_note, size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"),
        ]
    )
    return out


def draw() -> str:
    """Build and return the complete source SVG markup for Figure 14-3."""
    body: list[str] = []

    # Opaque print-safe white page backdrop (zero transparency).
    body.append(fill_rect(0.0, 0.0, W, H, fill=PAPER))

    # ── 0. Header block ───────────────────────────────────────────────────────
    body.append(text(ML, 18.0, TITLE, size=10.5, weight="bold", fill=INK, anchor="start"))
    pill_w, pill_h = 48.0, 13.5
    pill_x, pill_y = RX - pill_w, 7.6
    body.append(rect(pill_x, pill_y, pill_w, pill_h, fill=TINT, stroke=GRAY_DARK, sw=0.85, rx=2.0))
    body.append(text(pill_x + pill_w / 2.0, pill_y + 9.3, "Illustrative", size=8.0, fill=GRAY_DARK, anchor="middle"))
    body.append(text(ML, 32.0, SUBTITLE, size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(line(ML, 40.5, RX, 40.5, stroke=INK, sw=0.95))

    # ── 1. Row 1: Stage 1 inputs (left) & Sealed eval custody (right) ─────────
    body.append(text(ML, 53.6, "Stage 1: version-tagged inputs", size=8.0, weight="bold", fill=INK, anchor="start"))

    # Tinted enclosure and L-shaped vertical dashed custody fence at top-right.
    fence_x = 240.0
    bar_y = 127.0
    bar_h = 10.0
    body.append(fill_rect(fence_x, 45.2, RX - fence_x, bar_y - 45.2, fill=TINT))
    body.append(line(fence_x, 45.2, fence_x, bar_y, stroke=INK, sw=1.40, dash="4.2,2.4"))
    body.append(line(fence_x - 3.2, 45.2, fence_x + 3.2, 45.2, stroke=INK, sw=1.40))
    body.append(line(RX, 45.2, RX, bar_y, stroke=GRAY_LIGHT, sw=0.85))
    body.append(line(fence_x + 3.2, 45.2, RX, 45.2, stroke=GRAY_LIGHT, sw=0.85))
    body.append(text(248.5, 53.8, "Sealed custody", size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))

    # Stage 1 input cards.
    in_y, in_w, in_h = 59.0, 109.0, 56.0
    r_x = ML  # 4.0 .. 113.0
    t_x = r_x + in_w + 8.0  # 121.0 .. 230.0
    body.extend(
        draw_input_card(
            r_x,
            in_y,
            in_w,
            in_h,
            "Canonical repositories",
            [
                ("Tagged canon version", INK, "normal"),
                ("Curated repo and test units", INK, "normal"),
                ("Static standard snapshots", GRAY_DARK, "italic"),
            ],
        )
    )
    body.extend(
        draw_input_card(
            t_x,
            in_y,
            in_w,
            in_h,
            "Accepted trajectories",
            [
                ("Receipt, outcome, repairs,", INK, "normal"),
                ("and truthful abstentions", INK, "normal"),
                ("Canon and tool-schema tag", GRAY_DARK, "italic"),
            ],
        )
    )

    # Held-out eval pool card inside sealed custody corner.
    ev_x, ev_y, ev_w, ev_h = 247.5, 59.0, 110.2, 46.5  # 247.5 .. 357.7
    ev_hdr_h = 18.0
    ev_cx = ev_x + ev_w / 2.0
    body.append(fill_rect(ev_x, ev_y, ev_w, ev_h, fill=PAPER))
    body.append(fill_rect(ev_x, ev_y, ev_w, ev_hdr_h, fill=INK))
    body.append(rect(ev_x, ev_y, ev_w, ev_h, fill="none", stroke=INK, sw=1.25))
    # Visually center padlock (7.0 pt) + gap (4.2 pt) + title (~69.1 pt) inside 110.2 pt header.
    group_left = ev_cx - (7.0 + 4.2 + 69.1) / 2.0
    body.extend(padlock_icon(group_left + 3.5, ev_y + 8.9, color=PAPER, bg=INK))
    body.append(text(group_left + 11.2, ev_y + 11.7, "Held-out eval pool", size=8.2, weight="bold", fill=PAPER, anchor="start"))
    body.append(text(ev_cx, ev_y + 29.4, "Repo families and later", size=8.0, fill=INK, anchor="middle"))
    body.append(text(ev_cx, ev_y + 39.6, "time split (sealed)", size=8.0, fill=GRAY_DARK, anchor="middle"))

    # ── 2. Merge collector (left) & Hatched split barrier wall (right) ────────
    g_y, g_h = 171.0, 76.0
    g1_x, g1_w = ML, 103.0  # 4.0 .. 107.0 (cx = 55.5)
    g2_x, g2_w = 130.0, 103.0  # 130.0 .. 233.0 (cx = 181.5)
    g3_x, g3_w = 256.0, RX - 256.0  # 256.0 .. 363.2 (w = 107.2)
    g1_cx = g1_x + g1_w / 2.0  # 55.5
    g2_cx = g2_x + g2_w / 2.0  # 181.5
    t_stem_x = t_x + 3.6 + (in_w - 3.6) / 2.0  # 177.3
    merge_y = 134.0

    # Vertical drops from both input cards and horizontal merge rail into Gate 1.
    body.append(line(g1_cx, in_y + in_h + EDGE_GAP, g1_cx, merge_y, stroke=INK, sw=1.30))
    body.append(
        path(
            f"M{t_stem_x:.2f},{in_y + in_h + EDGE_GAP:.2f} L{t_stem_x:.2f},{merge_y:.2f} L{g1_cx:.2f},{merge_y:.2f}",
            stroke=INK,
            sw=1.30,
        )
    )
    body.extend(
        knockout_label(
            (g1_cx + t_stem_x) / 2.0,
            merge_y,
            64.0,
            11.4,
            "merge candidates",
            fill=GRAY_DARK,
            style="italic",
        )
    )
    body.extend(arrow_v(g1_cx, merge_y + 2.4, g_y - EDGE_GAP, stroke=INK, sw=1.30))
    body.append(f'<circle cx="{g1_cx:.2f}" cy="{merge_y:.2f}" r="2.65" fill="{INK}" stroke="{PAPER}" stroke-width="0.85"/>')

    # Stage 2 eyebrow centered cleanly above Gate 2.
    body.append(text(g2_x, 165.0, "Stage 2: filter and seal gates", size=8.0, weight="bold", fill=INK, anchor="start"))

    # Horizontal split barrier wall between Held-out eval pool and Gate 3.
    portal_l, portal_r = 262.0, 274.0
    hash_x = (portal_l + portal_r) / 2.0  # 268.0
    body.append(fill_rect(fence_x, bar_y, RX - fence_x, bar_h, fill=PAPER))
    body.extend(diag_hatch_rect(fence_x, bar_y, portal_l - fence_x, bar_h, step=5.0, stroke=GRAY_DARK, sw=0.85, inset=0.5))
    body.extend(diag_hatch_rect(portal_r, bar_y, RX - portal_r, bar_h, step=5.0, stroke=GRAY_DARK, sw=0.85, inset=0.5))
    # Heavy dashed top and bottom barrier rails broken cleanly at the portal jambs.
    for ry in (bar_y, bar_y + bar_h):
        body.append(line(fence_x, ry, portal_l, ry, stroke=INK, sw=1.55, dash="4.4,2.2"))
        body.append(line(portal_r, ry, RX, ry, stroke=INK, sw=1.55, dash="4.4,2.2"))
    # Solid end-caps and portal jamb bars.
    body.append(line(fence_x, bar_y - 0.8, fence_x, bar_y + bar_h + 0.8, stroke=INK, sw=1.55))
    body.append(line(RX, bar_y - 0.8, RX, bar_y + bar_h + 0.8, stroke=INK, sw=1.55))
    body.append(line(portal_l, bar_y - 1.5, portal_l, bar_y + bar_h + 1.5, stroke=INK, sw=1.40))
    body.append(line(portal_r, bar_y - 1.5, portal_r, bar_y + bar_h + 1.5, stroke=INK, sw=1.40))

    # Pill centered symmetrically across the right hatched span (274.0 .. 363.2 -> 318.6).
    body.extend(
        knockout_label(
            318.6,
            bar_y + bar_h / 2.0,
            69.0,
            13.6,
            "No eval overlap",
            fill=INK,
            style="normal",
            weight="bold",
            border=INK,
            border_sw=1.05,
            rx=2.0,
        )
    )

    # Read-only hash check vertical dashed arrow through the lintel-framed portal.
    body.extend(arrow_v(hash_x, ev_y + ev_h + EDGE_GAP, g_y - EDGE_GAP, stroke=GRAY_DARK, sw=1.15, dash="3.8,2.2"))
    body.append(text(hash_x + 8.0, 156.2, "read-only hash check", size=8.0, style="italic", fill=INK, anchor="start"))

    # Blocked raw-item egress stub terminating at a perpendicular stop bar clear above the pill.
    blk_x = 309.5
    blk_top = ev_y + ev_h + EDGE_GAP  # 106.2
    blk_bot = 122.0  # 1.88 pt ink-to-ink daylight above pill top; shaft length = 15.8 pt >= 12.0 pt
    body.append(line(blk_x, blk_top, blk_x, blk_bot, stroke=GRAY_DARK, sw=1.05, dash="2.8,2.0"))
    body.append(line(blk_x - 4.8, blk_bot, blk_x + 4.8, blk_bot, stroke=INK, sw=1.60))
    body.append(text(blk_x + 7.2, 116.6, "raw blocked", size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))

    # ── 3. Row 2: Three sequential fail-closed filter gates ───────────────────
    body.extend(
        draw_filter_gate(
            g1_x,
            g_y,
            g1_w,
            g_h,
            "1",
            ("Rights and", "license filter"),
            ("Cleared training grant", "License and provenance"),
            "Fail-closed on unknown",
            accented=False,
        )
    )
    body.extend(
        draw_filter_gate(
            g2_x,
            g_y,
            g2_w,
            g_h,
            "2",
            ("Near-duplicate", "removal"),
            ("Exact and near hashing", "Across repos and traces"),
            "Curbs repeated records",
            accented=False,
        )
    )
    body.extend(
        draw_filter_gate(
            g3_x,
            g_y,
            g3_w,
            g_h,
            "3",
            ("Family and", "time-split seal"),
            ("Match pool digests", "Block held-out families"),
            "Enforce time cutoff",
            accented=True,
        )
    )

    flow_y = g_y + g_h / 2.0  # 209.0
    body.extend(arrow_h(g1_x + g1_w + EDGE_GAP, g2_x - EDGE_GAP, flow_y, stroke=INK, sw=1.35))
    body.append(text((g1_x + g1_w + g2_x) / 2.0, flow_y - 5.6, "pass", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"))
    body.extend(arrow_h(g2_x + g2_w + EDGE_GAP, g3_x - EDGE_GAP, flow_y, stroke=INK, sw=1.35))
    body.append(text((g2_x + g2_w + g3_x) / 2.0, flow_y - 5.6, "pass", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"))

    # ── 4. Rejection drops (Gates 1-3) & Quarantine audit sink bar ────────────
    q_x, q_y, q_w, q_h = ML, 293.0, 321.0, 47.0  # 4.0 .. 325.0
    drop_halo_y = 267.3  # 13.8 pt bare shaft both above (247.7..261.5) and below (273.1..286.9)
    drop_halo_h = 11.6
    g3_drop_x = 286.0

    for dx, hw, lbl in (
        (g1_cx, 57.0, "unknown rights"),
        (g2_cx, 57.0, "near-duplicates"),
        (g3_drop_x, 46.0, "eval overlap"),
    ):
        body.extend(arrow_v(dx, g_y + g_h + EDGE_GAP, q_y - EDGE_GAP, stroke=GRAY_DARK, sw=1.15, dash="3.8,2.2"))
        body.extend(knockout_label(dx, drop_halo_y, hw, drop_halo_h, lbl, fill=GRAY_DARK, style="italic"))

    # Quarantine audit bar (zero outgoing arrows).
    q_rail_w = 10.0
    q_hdr_h = 17.4
    q_ix = q_x + q_rail_w
    q_iw = q_w - q_rail_w
    body.append(fill_rect(q_x, q_y, q_w, q_h, fill=TINT))
    body.append(fill_rect(q_x, q_y, q_rail_w, q_h, fill=PAPER))
    body.extend(diag_hatch_rect(q_x, q_y, q_rail_w, q_h, step=5.0, stroke=GRAY_DARK, sw=0.85, inset=0.5))
    body.append(fill_rect(q_ix, q_y, q_iw, q_hdr_h, fill=GRAY_LIGHT))
    body.append(line(q_ix, q_y, q_ix, q_y + q_h, stroke=INK, sw=0.90))
    body.append(line(q_ix, q_y + q_hdr_h, q_x + q_w, q_y + q_hdr_h, stroke=GRAY_DARK, sw=0.85))
    body.append(rect(q_x, q_y, q_w, q_h, fill="none", stroke=INK, sw=1.15, dash="4.2,2.4"))

    # Native-vector square cross icon in quarantine header.
    cb_x, cb_y, cb_s = q_ix + 6.5, q_y + 3.9, 9.6
    body.append(rect(cb_x, cb_y, cb_s, cb_s, fill=PAPER, stroke=INK, sw=0.90, rx=1.0))
    body.append(line(cb_x + 2.5, cb_y + 2.5, cb_x + cb_s - 2.5, cb_y + cb_s - 2.5, stroke=INK, sw=1.00))
    body.append(line(cb_x + cb_s - 2.5, cb_y + 2.5, cb_x + 2.5, cb_y + cb_s - 2.5, stroke=INK, sw=1.00))
    body.append(text(cb_x + cb_s + 5.0, q_y + 11.4, "Excluded items logged (quarantine)", size=8.3, weight="bold", fill=INK, anchor="start"))

    nt_w, nt_h = 62.0, 12.0
    nt_x, nt_y = q_x + q_w - nt_w - 5.5, q_y + (q_hdr_h - nt_h) / 2.0
    body.append(rect(nt_x, nt_y, nt_w, nt_h, fill=PAPER, stroke=INK, sw=0.85, rx=1.8))
    body.append(text(nt_x + nt_w / 2.0, nt_y + 8.6, "Never trained", size=8.0, weight="bold", fill=INK, anchor="middle"))

    body.append(
        text(
            cb_x,
            q_y + 29.4,
            "Unknown rights, near-duplicates, held-out families, and post-cutoff items",
            size=8.0,
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        text(
            cb_x,
            q_y + 39.8,
            "recorded by reason code for audit; zero path into the training mix.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    # ── 5. Inter-tier survivor routing rail (Gate 3 -> Gate 4, zero crossings) ─
    r3_y, r3_h = 378.0, 86.0
    g4_x, g4_w = ML, 174.0  # 4.0 .. 178.0
    g4_cx = g4_x + g4_w / 2.0  # 91.0
    m_x, m_w = 204.0, RX - 204.0  # 204.0 .. 363.2 (w = 159.2)

    surv_x = 349.0  # 24.0 pt clear right of quarantine bar (325.0)
    lane_y = 354.5  # 14.5 pt below quarantine bar; 23.5 pt above Row 3 boxes
    body.append(
        path(
            f"M{surv_x:.2f},{g_y + g_h + EDGE_GAP:.2f} L{surv_x:.2f},{lane_y:.2f} L{g4_cx:.2f},{lane_y:.2f}",
            stroke=INK,
            sw=1.35,
        )
    )
    body.extend(arrow_v(g4_cx, lane_y, r3_y - EDGE_GAP, stroke=INK, sw=1.35))
    body.extend(knockout_label(surv_x, drop_halo_y, 24.0, drop_halo_h, "pass", fill=INK, style="italic", weight="bold"))
    # Inline directional chevrons guiding the eye along the unobstructed return rail.
    body.append(arrow_head(surv_x, 319.2, "down", INK, length=5.0, half_w=2.65))
    body.append(arrow_head(115.5, lane_y, "left", INK, length=5.0, half_w=2.65))
    body.extend(
        knockout_label(
            231.0,
            lane_y,
            158.0,
            11.4,
            "rights-cleared, deduplicated, split-sealed items",
            fill=INK,
            style="italic",
        )
    )

    # Row 3 eyebrows placed clear of the centered Gate 4 entry arrow (x = 91.0).
    body.append(text(g4_x, 372.0, "Stage 3: format", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(m_x, 372.0, "Output: training set", size=8.0, weight="bold", fill=INK, anchor="start"))

    # ── 6. Row 3: Gate 4 (slice & action-loss mask) & Hero output M ───────────
    g4_hdr_h = 26.0
    body.append(fill_rect(g4_x, r3_y, g4_w, r3_h, fill=PAPER))
    body.append(fill_rect(g4_x, r3_y, g4_w, g4_hdr_h, fill=GRAY_LIGHT))
    body.append(line(g4_x, r3_y + g4_hdr_h, g4_x + g4_w, r3_y + g4_hdr_h, stroke=INK, sw=0.90))
    body.append(rect(g4_x, r3_y, g4_w, r3_h, fill="none", stroke=INK, sw=1.15))

    b4_s = 13.5
    b4_x, b4_y = g4_x + 6.5, r3_y + (g4_hdr_h - b4_s) / 2.0
    body.append(fill_rect(b4_x, b4_y, b4_s, b4_s, fill=INK, rx=1.4))
    body.append(text(b4_x + b4_s / 2.0, b4_y + 9.6, "4", size=8.4, weight="bold", fill=PAPER, anchor="middle"))
    body.append(text(b4_x + b4_s + 6.0, r3_y + 11.2, "State-boundary slice and", size=8.2, weight="bold", fill=INK, anchor="start"))
    body.append(text(b4_x + b4_s + 6.0, r3_y + 21.2, "action-loss mask", size=8.2, weight="bold", fill=INK, anchor="start"))

    # Concise formatting rules inside Gate 4.
    for by_txt, bullet_s in (
        (r3_y + 37.6, "Slice runs at tool-state boundaries"),
        (r3_y + 48.0, "Keep failing tracebacks for repair turns"),
    ):
        body.append(fill_rect(g4_x + 7.5, by_txt - 3.6, 2.6, 2.6, fill=INK))
        body.append(text(g4_x + 13.5, by_txt, bullet_s, size=8.0, fill=INK, anchor="start"))

    # Embedded two-span token-mask schematic contrasting loss = 0 vs. loss = 1.
    ms_y, ms_h = r3_y + 55.2, 24.0
    m0_x, m0_w = g4_x + 6.5, 83.0
    m1_x, m1_w = m0_x + m0_w + 2.5, 75.5
    body.append(rect(m0_x, ms_y, m0_w, ms_h, fill=TINT, stroke=GRAY_DARK, sw=0.90, rx=1.4, dash="3.0,1.8"))
    body.append(text(m0_x + m0_w / 2.0, ms_y + 9.9, "System / tool / error", size=8.0, fill=INK, anchor="middle"))
    body.append(text(m0_x + m0_w / 2.0, ms_y + 19.7, "masked (loss = 0)", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"))

    body.append(rect(m1_x, ms_y, m1_w, ms_h, fill=ACCENT, stroke=INK, sw=1.00, rx=1.4))
    body.append(text(m1_x + m1_w / 2.0, ms_y + 9.9, "Next edit / stop", size=8.0, weight="bold", fill=PAPER, anchor="middle"))
    body.append(text(m1_x + m1_w / 2.0, ms_y + 19.7, "trained (loss = 1)", size=8.0, weight="bold", fill=PAPER, anchor="middle"))

    # Primary output arrow Gate 4 -> Versioned training mix + manifest.
    r3_mid = r3_y + r3_h / 2.0  # 421.0
    body.extend(arrow_h(g4_x + g4_w + EDGE_GAP, m_x - EDGE_GAP, r3_mid, stroke=ACCENT, sw=1.60, head_len=5.6, half_w=3.0))
    body.append(text((g4_x + g4_w + m_x) / 2.0, r3_mid - 6.0, "pack", size=8.0, style="italic", fill=INK, anchor="middle"))

    # Hero output box M (double solid border: outer ACCENT + white seam + inner INK keyline).
    inset = 2.7
    mi_x, mi_y = m_x + inset, r3_y + inset
    mi_w, mi_h = m_w - 2.0 * inset, r3_h - 2.0 * inset
    m_hdr_h = 26.0
    body.append(rect(m_x, r3_y, m_w, r3_h, fill=PAPER, stroke=ACCENT, sw=1.80))
    body.append(fill_rect(mi_x, mi_y, mi_w, mi_h, fill=PAPER))
    body.append(fill_rect(mi_x, mi_y, mi_w, m_hdr_h, fill=ACCENT))
    body.append(line(mi_x, mi_y + m_hdr_h, mi_x + mi_w, mi_y + m_hdr_h, stroke=INK, sw=0.90))
    body.append(rect(mi_x, mi_y, mi_w, mi_h, fill="none", stroke=INK, sw=0.90))

    body.append(text(mi_x + 6.8, mi_y + 11.2, "Versioned training mix", size=8.2, weight="bold", fill=PAPER, anchor="start"))
    body.append(text(mi_x + 6.8, mi_y + 21.2, "+ manifest", size=8.2, weight="bold", fill=PAPER, anchor="start"))

    # Crisp square [M] corner badge inside inverted accent header.
    bm_s = 15.0
    bm_x, bm_y = mi_x + mi_w - bm_s - 6.0, mi_y + (m_hdr_h - bm_s) / 2.0
    body.append(rect(bm_x, bm_y, bm_s, bm_s, fill=PAPER, stroke=INK, sw=1.00, rx=1.4))
    body.append(text(bm_x + bm_s / 2.0, bm_y + 10.5, "M", size=8.6, weight="bold", fill=INK, anchor="middle"))

    manifest_items = [
        "Canon and tool-schema tag",
        "Rights-ledger reference",
        "Split digest and filter hashes",
        "Base-agnostic training set",
    ]
    for idx, item in enumerate(manifest_items):
        iy = mi_y + m_hdr_h + 12.8 + idx * 11.4
        body.append(diamond(mi_x + 9.4, iy - 2.4, 2.25, ACCENT))
        body.append(text(mi_x + 15.6, iy, item, size=8.0, fill=INK, anchor="start"))

    # ── 7. Single-row monochrome-safe legend and illustrative footer ──────────
    body.append(line(ML, 473.5, RX, 473.5, stroke=GRAY_LIGHT, sw=0.85))
    ly = 485.0
    lbl_y = ly + 2.6

    # 1. Accepted flow (12.8 pt bare shaft)
    lx = 12.0
    body.extend(arrow_h(lx, lx + 17.6, ly, stroke=INK, sw=1.30, head_len=4.8, half_w=2.45))
    body.append(text(lx + 21.4, lbl_y, "Accepted flow", size=8.0, fill=INK, anchor="start"))

    # 2. Drop / hash check (12.8 pt bare shaft)
    lx = 104.2
    body.extend(arrow_h(lx, lx + 17.6, ly, stroke=GRAY_DARK, sw=1.15, dash="3.4,2.0", head_len=4.8, half_w=2.45))
    body.append(text(lx + 21.4, lbl_y, "Drop / hash check", size=8.0, fill=INK, anchor="start"))

    # 3. Barrier / sink (pure-vector hatched swatch)
    lx = 209.6
    body.append(fill_rect(lx, ly - 4.2, 11.4, 8.4, fill=PAPER))
    body.extend(diag_hatch_rect(lx, ly - 4.2, 11.4, 8.4, step=5.0, stroke=GRAY_DARK, sw=0.85, inset=0.35))
    body.append(rect(lx, ly - 4.2, 11.4, 8.4, fill="none", stroke=INK, sw=0.90, dash="2.8,1.6"))
    body.append(text(lx + 15.2, lbl_y, "Barrier / sink", size=8.0, fill=INK, anchor="start"))

    # 4. Versioned mix (double-bordered swatch)
    lx = 291.2
    body.append(rect(lx, ly - 4.6, 13.6, 9.2, fill=PAPER, stroke=ACCENT, sw=1.55))
    body.append(rect(lx + 2.4, ly - 2.2, 8.8, 4.4, fill="none", stroke=INK, sw=0.85))
    body.append(text(lx + 17.4, lbl_y, "Versioned mix", size=8.0, fill=INK, anchor="start"))

    # Two-line footer (zero ledger IDs, zero em dashes, no training run claimed).
    body.append(
        text(
            ML,
            501.2,
            "Illustrative architecture (no training run or dataset reported). Every gate runs fail-closed;",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(
        text(
            ML,
            511.2,
            "excluded items are logged by reason code and never enter the versioned training mix.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    out = svg(W, H, body, TITLE, ALT)
    assert "\u2014" not in out, "Generated SVG must contain zero Unicode em dashes"
    return out


def main() -> int:
    dest = FIGURES / "ch14" / "fig-14-3-curriculum-pipeline"
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    src.write_text(draw(), encoding="utf-8")
    finish(src)
    dest.with_name(dest.name + ".spec.md").write_text(
        SPEC.format(
            fig_id=FIG_ID,
            title=TITLE,
            caption=CAPTION,
            alt=ALT,
            width=W,
            height=H,
            width_in=W / PT_PER_IN,
            height_in=H / PT_PER_IN,
        ),
        encoding="utf-8",
    )
    print(f"ch14_curriculum: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
