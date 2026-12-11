#!/usr/bin/env python3
"""Draw Figure 11-3: Hierarchy of evidence beside the anatomy of one receipt.

Signature exhibit for Chapter 11 (Section 11.3, paired by backward reference in
Section 11.4): pure-vector, Amazon KDP monochrome-safe two-panel composite
structural diagram built on tools/figures/theme.py. Conceptual diagram only:
zero measured rates or counts, zero filesystem paths, zero account handles,
zero project code names, and zero vendor or model names appear in the figure.

Layout at the 5.10 in (367.2 pt) printed text block (height 440.0 pt):
  - Title header, single-line subtitle, and horizontal divider rule.
  - Two top- and bottom-aligned panels (y = 62.0 to 392.0 pt) separated by a
    20.0 pt zoom gutter (x = 208.0 to 228.0 pt):
      * Left panel (x = 2.5 to 208.0 pt, w = 205.5 pt), eyebrow
        "Evidence strength (low to high)": five right-aligned stepped horizontal
        bars widening upward from weakest (1) to strongest (5), separated into
        two structural tiers by a heavy horizontal double rule with a padlock
        knockout pill reading "Trust boundary / doer separated from judge":
          5. Production over a window (solid accent fill, bold ink outer border,
             inset white frame, inverted black badge 5)
          4. Hidden check / independent verifier (diagonally hatched tinted rim,
             bold accent border, opaque white inset card, inverted accent badge
             4 rimmed in ink; focal rung zoomed rightward)
          --- Trust boundary (doer separated from judge) ---
          3. Visible check (tinted fill, solid dark-gray border, solid ink
             badge 3)
          2. Exit code (white fill, dashed dark-gray border, dashed badge 2)
          1. Worker claim (white fill, dotted dark-gray border, dotted badge 1)
        A square vertical bracket on the left edge of rungs 2 and 3 marks
        "Static audit: Reads code and config without running." (horizontal text).
        An upward directional cue beside rung 1 notes "Lower rungs fail cheaply."
      * Zoom connector (x = 210.0 to 226.0 pt): opaque tinted expansion wedge
        bounded by two solid accent leader lines stopping at least 1.2 pt clear
        of both box outer ink edges, expanding rung 4 into the receipt card.
      * Right panel (x = 228.0 to 364.7 pt, w = 136.7 pt), eyebrow
        "Anatomy of one receipt": solid ink-framed four-compartment card
        (y = 62.0 to 338.0 pt) topped by an inverted black header bar
        ("Single verification receipt / Four bound fields (rung 4)"), bound
        along the left interior by a solid accent rail, with four alternating
        white and tinted bands joined by interlocking trapezoidal dovetail notch
        dividers:
          (a) Check (ID, rule version, digest; generic placeholder chip)
          (b) Revision (Exact commit SHA tested; generic placeholder chip)
          (c) Result (Pass or fail, output hash; generic placeholder chip)
          (d) Identity (Pinned runner, signature; generic placeholder chip)
        Directly beneath (y = 349.0 to 392.0 pt), a detached dashed strip with a
        native-vector broken chain-link glyph warns:
        "Drop any one field: receipt is unverifiable."
  - Thin rule, single-row three-swatch B&W-safe legend, and quiet italic footer.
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

W = round(TEXT_WIDTH_IN * PT_PER_IN, 1)  # 367.2 pt (5.10 in)
H = 440.0  # one-page signature exhibit, comfortably <= 540.0 pt

TITLE = "Hierarchy of evidence beside the anatomy of one receipt"

CAPTION = (
    "Figure 11-3. Five rungs of verification evidence with the trust boundary "
    "and static-audit scope on the left, beside the four bound fields of one "
    "receipt."
)

ALT = (
    "Two-panel composite structural diagram titled Hierarchy of evidence beside "
    "the anatomy of one receipt. The left panel, headed Evidence strength low "
    "to high with strongest at top, stacks five right-aligned horizontal "
    "stepped bars that widen upward from weakest at the bottom to strongest at "
    "the top. Below a heavy horizontal divider are three rungs: 1, Worker claim, "
    "narrowest, on white fill with a dotted border and dotted badge, noting "
    "Limit: self-report only, no execution shown; 2, Exit code, slightly wider, "
    "on white fill with a dashed border and dashed badge, noting Limit: process "
    "finished, not contract met; and 3, Visible check, wider, on light gray "
    "tinted fill with a solid dark-gray border and solid badge, noting Limit: "
    "worker can read or mirror the test. A quiet upward arrow beside rung 1 "
    "reads Lower rungs fail cheaply. A vertical square bracket hugging the left "
    "edge of rungs 2 and 3 is labeled horizontally Static audit: Reads code and "
    "config without running. Above rung 3, a bold full-width double solid black "
    "horizontal divider crosses behind a white black-bordered pill carrying a "
    "closed padlock icon and the text Trust boundary, doer separated from judge. "
    "Above the trust boundary are two substantially wider rungs: 4, Hidden "
    "check or independent verifier, framed by a bold accent border and a "
    "diagonally hatched tinted rim around a white inset card with an inverted "
    "accent badge 4, reading Sealed oracle or separate verifier host, Limit: "
    "sample of held-out cases only; and 5, Production over a window, widest, "
    "filled solid accent with a bold black outer border, an inset white frame, "
    "and an inverted black badge 5, reading Live runtime over a declared "
    "window, Limit: observed traffic only, not unseen days. Two solid accent "
    "callout leader lines enclosing a light tinted expansion wedge zoom rung 4 "
    "rightward across a center gutter into the right panel, headed Anatomy of "
    "one receipt. The right panel holds a solid black-framed four-compartment "
    "card with an inverted black header bar reading Single verification receipt, "
    "Four bound fields rung 4, and a vertical solid accent binding rail along "
    "its inner left edge. Four stacked compartments alternate white and light "
    "gray fill and interlock through centered trapezoidal dovetail notches "
    "along each interior divider: a, Check, ID, rule version, digest, with "
    "placeholder token sha256 pinned-check; b, Revision, Exact commit SHA "
    "tested, with placeholder token rev target-head-sha; c, Result, Pass or "
    "fail, output hash, with placeholder token pass or fail and output-hash; "
    "and d, Identity, Pinned runner, signature, with placeholder token key "
    "verifier-key-id. Detached beneath the card sits a dashed rectangular strip "
    "carrying a broken chain-link icon and the warning Drop any one field: "
    "receipt is unverifiable. At the bottom, a three-swatch legend decodes the "
    "dashed box as below trust boundary, the diagonally hatched accent-bordered "
    "box as independent check zoomed, and the solid accent black-bordered box "
    "as live window strongest, above an italic footer noting that the diagram "
    "is conceptual with generic placeholder tokens and directing readers to the "
    "sources in the caption."
)

assert '"' not in ALT and "{" not in ALT and "}" not in ALT, "Alt text contains forbidden characters"

SPEC = """# Figure 11-3: {title}

- **Figure ID:** fig-11-3
- **Title:** {title}
- **Kind:** two-panel composite structural diagram (signature exhibit; `docs/04-format.md`, Figures)
- **Section:** 11.3 (`11.3.1`, paired via backward reference in `11.4.1`)
- **Purpose:** Rank the five levels of verification evidence by independence and behavioral reach while zooming into the four inseparable fields bound inside a single receipt.
- **Data:** none (conceptual diagram grounded in `spine`, `R-AD-02`, `R-JK-11`, and `R-JY-12`; no measured rates or counts; field values inside the receipt compartments are generic symbolic placeholder tokens only).
- **Elements:** Pure-vector composite diagram on an opaque white (`#FFFFFF`) backdrop at full printed text width (`367.2` pt / `5.10` in) by `440.0` pt height (`6.11` in, fitting comfortably on one `7 x 10` in page with its caption), rendered strictly in `Linux Biolinum O` (`8.0` pt to `10.8` pt), horizontal text only, every non-zero stroke width at least `0.85` pt (clearing KDP's `0.75` pt floor with scaling margin), zero raster `<image>` nodes, zero transparency, and zero em dashes. A header block (`Hierarchy of evidence beside the anatomy of one receipt`, one-line subtitle, and `0.85` pt divider rule) sits above two flush top- and bottom-aligned panels spanning `y = 62.0` to `392.0` pt across a `20.0` pt center gutter (`x = 208.0` to `228.0` pt):
  - *Left panel (`x = 2.5` to `208.0` pt, width `205.5` pt), eyebrow `Evidence strength (low to high)` with right italic cue `strongest at top` and `1.05` pt solid ink underline:* Five right-aligned stepped horizontal bars widened upward (bottom to top), using progressive width, fill luminance, border weight/dash pattern, diagonal hatching, and progressive numbered square badges for B&W-redundant distinction:
    1. `Worker claim` (`x = 80.0` to `208.0`, `y = 346.0` to `392.0` pt): `#FFFFFF` fill, `1.10` pt round-dotted `#5E5E5E` border, dotted badge `1`, subtitle `Limit: self-report only; / no execution shown.` To its left sits a `27.0` pt bare-shaft vertical upward arrow beside the quiet italic note `Lower rungs / fail cheaply.`
    2. `Exit code` (`x = 73.0` to `208.0`, `y = 291.0` to `337.0` pt): `#FFFFFF` fill, `1.05` pt dashed `#5E5E5E` border, dashed badge `2`, subtitle `Limit: process finished, / not contract met.`
    3. `Visible check` (`x = 66.0` to `208.0`, `y = 236.0` to `282.0` pt): `#F1F1EE` tint fill, `1.05` pt solid `#5E5E5E` border, solid ink badge `3`, subtitle `Limit: worker can read / or mirror the test.`
    - *Static-audit bracket (`x = 50.0` to `71.2` pt, `y = 240.0` to `333.0` pt):* `1.00` pt solid ink stepped square bracket hugging the left edges of rungs 2 and 3 (stopping `1.8` pt clear of each border) with a left midpoint tick pointing to the horizontal right-aligned annotation `Static audit` / `Reads code / and config / without / running.`
    - *Trust boundary divider (`x = 2.5` to `208.0` pt, centered at `y = 211.0` pt):* Two full-width `1.65` pt solid `#1A1A1A` horizontal bars separated by a clear white channel, interrupted at center by an opaque `#FFFFFF` knockout halo and a `1.15` pt solid ink rounded pill (`x = 44.75` to `165.75` pt, leaving `39.75` pt of bare double rule visible on each side) containing a native-vector closed padlock glyph beside `Trust boundary` / `doer separated from judge`.
    4. `Hidden check / independent verifier` (`x = 12.0` to `208.0`, `y = 126.0` to `186.0` pt, zoomed focal rung): `#F1F1EE` fill with analytically clipped 45-degree `#5E5E5E` diagonal hatching (step `5.2` pt, stroke `0.85` pt) framed by a `1.55` pt solid accent (`#16697A`) outer border, holding an opaque `#FFFFFF` inset card (`0.85` pt accent border) that keeps all text crisp over the hatched rim; inverted solid accent square badge `4` rimmed in ink; text `Sealed oracle or separate verifier host.` / `Limit: sample of held-out cases only.`
    5. `Production over a window` (`x = 2.5` to `208.0`, `y = 62.0` to `117.0` pt, widest rung): solid `#16697A` fill, `1.65` pt bold `#1A1A1A` outer border, `0.85` pt inset `#FFFFFF` frame, inverted solid ink square badge `5` rimmed in white, and white text reading `Live runtime over a declared window.` / `Limit: observed traffic only, not unseen days.`
  - *Zoom callout connector (`x = 210.0` to `226.0` pt):* Opaque `#F1F1EE` tapered expansion wedge bounded by upper (`65.6` pt) and lower (`152.4` pt) `1.00` pt solid `#16697A` leader lines (`16.0` pt horizontal span, stopping `1.22` pt clear of rung 4's outer border ink and `1.32` pt clear of the receipt card's outer border ink) linking rung 4 to the expanded receipt card.
  - *Right panel (`x = 228.0` to `364.7` pt, width `136.7` pt), eyebrow `Anatomy of one receipt` with `1.35` pt accent underline carrying a centered ink-rimmed accent diamond:*
    - *Receipt card (`y = 62.0` to `338.0` pt, `1.35` pt solid ink outer frame):* Inverted `#1A1A1A` header strip (`y = 62.0` to `92.0` pt) labeled `Single verification receipt` / `Four bound fields (rung 4)`, a `3.8` pt solid `#16697A` interior left binding rail edged with a `0.85` pt ink line, and four equal `61.5` pt stacked bands alternating `#FFFFFF` and `#F1F1EE` fill linked by `1.00` pt solid ink horizontal dividers featuring centered downward interlocking trapezoidal dovetail notches: `(a) Check` (`ID, rule version, digest`, placeholder chip `sha256: <pinned-check>`), `(b) Revision` (`Exact commit SHA tested`, placeholder chip `rev: <target-head-sha>`), `(c) Result` (`Pass or fail, output hash`, placeholder chip `pass | fail, <output-hash>`), and `(d) Identity` (`Pinned runner, signature`, placeholder chip `key: <verifier-key-id>`).
    - *Broken-link strip (`y = 349.0` to `392.0` pt):* Detached `1.00` pt dashed `#5E5E5E` white box containing a native-vector broken chain-link icon above `Drop any one field:` / `receipt is unverifiable.`
  - *Legend and footer (`y = 403.0` to `440.0` pt):* `0.85` pt light-gray rule above a flush-aligned three-swatch row (`Below trust boundary`, `Independent check (zoomed)`, `Live window (strongest)`) and italic footer `Conceptual diagram with generic placeholder tokens; no measured values. See the sources in the caption.`
- **The one thing to see:** Higher rungs cross the trust boundary from self-report to independent behavioral checks, and any single receipt holds weight only when check, revision, result, and identity stay bound together.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch11_evidence_receipt.py`. Do not redraw or relabel; change the generator.
"""


def clip_diag_hatch(
    x: float,
    y: float,
    w: float,
    h: float,
    step: float = 5.2,
    stroke: str = GRAY_DARK,
    sw: float = 0.85,
) -> list[str]:
    """Emit analytically clipped 45-degree hatch lines inside (x, y, w, h)."""
    assert step >= 5.0 and sw >= 0.80
    out: list[str] = []
    if w <= 0.5 or h <= 0.5:
        return out
    c = step * 0.52
    while c < w + h:
        x1 = max(0.0, c - h)
        y1 = c - x1
        x2 = min(w, c)
        y2 = c - x2
        if abs(x2 - x1) >= 0.9 and abs(y2 - y1) >= 0.9:
            out.append(line(x + x1, y + y1, x + x2, y + y2, stroke=stroke, sw=sw))
        c += step
    return out


def filled_poly(pts: list[tuple[float, float]], fill: str) -> str:
    """Emit an opaque filled polygon path with zero stroke."""
    d = " ".join(f"{'M' if i == 0 else 'L'}{px:.2f},{py:.2f}" for i, (px, py) in enumerate(pts)) + " Z"
    return f'<path d="{d}" fill="{fill}" stroke="none"/>'


def dotted_rect(x: float, y: float, w: float, h: float, fill: str, stroke: str, sw: float, dash: str) -> str:
    """Emit a rectangle with rounded dot linecaps for crisp monochrome print."""
    return (
        f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}" '
        f'stroke-dasharray="{dash}" stroke-linecap="round"/>'
    )


def diamond_marker(cx: float, cy: float, r: float = 3.0, fill: str = ACCENT, stroke: str = INK, sw: float = 0.85) -> str:
    """Solid diamond outlined in ink for B&W-redundant structural accent."""
    d = (
        f"M{cx:.2f},{cy - r:.2f} L{cx + r:.2f},{cy:.2f} "
        f"L{cx:.2f},{cy + r:.2f} L{cx - r:.2f},{cy:.2f} Z"
    )
    return path(d, stroke=stroke, sw=sw, fill=fill)


def padlock_icon(cx: float, cy: float) -> list[str]:
    """Crisp native-vector closed padlock glyph centered near (cx, cy)."""
    body_w = 10.2
    body_h = 7.4
    bx = cx - body_w / 2.0
    by = cy - 0.3
    shackle_r = 3.1
    shackle_top = by - 4.4
    shackle_d = (
        f"M{cx - shackle_r:.2f},{by + 0.3:.2f} "
        f"L{cx - shackle_r:.2f},{shackle_top + shackle_r:.2f} "
        f"A{shackle_r:.2f},{shackle_r:.2f} 0 0 1 {cx + shackle_r:.2f},{shackle_top + shackle_r:.2f} "
        f"L{cx + shackle_r:.2f},{by + 0.3:.2f}"
    )
    return [
        f'<path d="{shackle_d}" fill="none" stroke="{INK}" stroke-width="1.30" stroke-linecap="butt"/>',
        rect(bx, by, body_w, body_h, fill=INK, stroke=INK, sw=0.85, rx=1.1),
        f'<circle cx="{cx:.2f}" cy="{by + 2.9:.2f}" r="1.15" fill="{PAPER}" stroke="none"/>',
        rect(cx - 0.55, by + 3.4, 1.10, 2.3, fill=PAPER, stroke="none", sw=0),
    ]


def broken_link_icon(cx: float, cy: float) -> list[str]:
    """Native-vector severed chain-link icon with clean horizontal spacing."""
    # Left half-link (closed on far left, cleanly open facing center break).
    left_d = (
        f"M{cx - 4.4:.2f},{cy - 3.0:.2f} "
        f"L{cx - 10.6:.2f},{cy - 3.0:.2f} "
        f"A3.0,3.0 0 1 0 {cx - 10.6:.2f},{cy + 3.0:.2f} "
        f"L{cx - 4.4:.2f},{cy + 3.0:.2f}"
    )
    # Right half-link (closed on far right, cleanly open facing center break).
    right_d = (
        f"M{cx + 4.4:.2f},{cy - 3.0:.2f} "
        f"L{cx + 10.6:.2f},{cy - 3.0:.2f} "
        f"A3.0,3.0 0 1 1 {cx + 10.6:.2f},{cy + 3.0:.2f} "
        f"L{cx + 4.4:.2f},{cy + 3.0:.2f}"
    )
    # Center short fracture sparks marking the missing bond.
    return [
        f'<path d="{left_d}" fill="none" stroke="{INK}" stroke-width="1.30" stroke-linecap="round"/>',
        f'<path d="{right_d}" fill="none" stroke="{INK}" stroke-width="1.30" stroke-linecap="round"/>',
        f'<path d="M{cx - 1.2:.2f},{cy - 2.3:.2f} L{cx - 2.4:.2f},{cy - 5.1:.2f}" '
        f'fill="none" stroke="{INK}" stroke-width="0.90" stroke-linecap="round"/>',
        f'<path d="M{cx + 1.2:.2f},{cy - 2.3:.2f} L{cx + 2.4:.2f},{cy - 5.1:.2f}" '
        f'fill="none" stroke="{INK}" stroke-width="0.90" stroke-linecap="round"/>',
        f'<path d="M{cx - 1.2:.2f},{cy + 2.3:.2f} L{cx - 2.4:.2f},{cy + 5.1:.2f}" '
        f'fill="none" stroke="{INK}" stroke-width="0.90" stroke-linecap="round"/>',
        f'<path d="M{cx + 1.2:.2f},{cy + 2.3:.2f} L{cx + 2.4:.2f},{cy + 5.1:.2f}" '
        f'fill="none" stroke="{INK}" stroke-width="0.90" stroke-linecap="round"/>',
    ]


def rank_badge(x: float, y: float, label: str, kind: str, size: float = 13.6) -> list[str]:
    """Square rank badge with progressive monochrome-safe visual weight (1 to 5)."""
    cy_bl = y + size * 0.74
    cx = x + size / 2.0
    if kind == "dotted":
        box = dotted_rect(x, y, size, size, fill=PAPER, stroke=GRAY_DARK, sw=1.00, dash="1.0,2.2")
        fg = GRAY_DARK
    elif kind == "dashed":
        box = rect(x, y, size, size, fill=PAPER, stroke=GRAY_DARK, sw=0.95, dash="3.0,1.6")
        fg = INK
    elif kind == "solid":
        box = rect(x, y, size, size, fill=PAPER, stroke=INK, sw=1.00)
        fg = INK
    elif kind == "accent":
        box = rect(x, y, size, size, fill=ACCENT, stroke=INK, sw=0.95)
        fg = PAPER
    elif kind == "ink":
        box = rect(x, y, size, size, fill=INK, stroke=PAPER, sw=0.90)
        fg = PAPER
    else:
        raise ValueError(f"Unknown badge kind: {kind}")
    return [box, text(cx, cy_bl, label, size=8.0, weight="bold", fill=fg, anchor="middle")]


def dovetail_divider(x_left: float, x_right: float, y: float, upper_fill: str, notch_cx: float) -> list[str]:
    """Horizontal compartment divider with centered downward interlocking notch."""
    half_top = 9.0
    half_bot = 5.8
    depth = 5.0
    notch_pts = [
        (notch_cx - half_top, y - 0.6),
        (notch_cx + half_top, y - 0.6),
        (notch_cx + half_bot, y + depth),
        (notch_cx - half_bot, y + depth),
    ]
    d = (
        f"M{x_left:.2f},{y:.2f} "
        f"L{notch_cx - half_top:.2f},{y:.2f} "
        f"L{notch_cx - half_bot:.2f},{y + depth:.2f} "
        f"L{notch_cx + half_bot:.2f},{y + depth:.2f} "
        f"L{notch_cx + half_top:.2f},{y:.2f} "
        f"L{x_right:.2f},{y:.2f}"
    )
    return [
        filled_poly(notch_pts, upper_fill),
        f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="1.00" stroke-linejoin="miter"/>',
    ]


def draw() -> str:
    body: list[str] = []

    # Opaque paper backdrop (zero transparency for KDP print compliance).
    body.append(rect(0.0, 0.0, W, H, fill=PAPER, stroke="none", sw=0))

    ml = 2.5
    mr = W - 2.5  # 364.7

    # --- Header: title, single-line subtitle, quiet horizontal divider ---
    body.append(text(ml, 15.8, TITLE, size=10.6, weight="bold", fill=INK, anchor="start"))
    body.append(
        text(
            ml,
            27.6,
            "Stronger rungs cross the trust boundary; each receipt binds four inseparable fields.",
            size=8.1,
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(line(ml, 34.5, mr, 34.5, stroke=GRAY_LIGHT, sw=0.85))

    # --- Panel geometry (flush top and bottom: y = 62.0..392.0 pt) ---
    lp_right = 208.0
    rp_left = 228.0
    rp_w = mr - rp_left  # 136.7
    rp_cx = rp_left + rp_w / 2.0  # 296.35
    top_y = 62.0
    bot_y = 392.0

    # --- Panel eyebrows ---
    body.append(text(ml, 48.0, "Evidence strength (low to high)", size=8.6, weight="bold", fill=INK, anchor="start"))
    body.append(text(lp_right, 48.0, "strongest at top", size=8.0, style="italic", fill=GRAY_DARK, anchor="end"))
    body.append(line(ml, 54.6, lp_right, 54.6, stroke=INK, sw=1.05))

    body.append(text(rp_left, 48.0, "Anatomy of one receipt", size=8.6, weight="bold", fill=ACCENT, anchor="start"))
    body.append(line(rp_left, 54.6, mr, 54.6, stroke=ACCENT, sw=1.35))
    body.append(diamond_marker(rp_cx, 54.6, r=2.6, fill=ACCENT, stroke=INK, sw=0.85))

    # =========================================================================
    # LEFT PANEL: Five right-aligned stepped evidence rungs + trust boundary
    # =========================================================================

    # Rung 5 (top, widest): Production over a window
    r5_x, r5_y, r5_h = ml, top_y, 55.0
    r5_w = lp_right - r5_x  # 205.5
    body.append(rect(r5_x, r5_y, r5_w, r5_h, fill=ACCENT, stroke=INK, sw=1.65))
    body.append(rect(r5_x + 3.0, r5_y + 3.0, r5_w - 6.0, r5_h - 6.0, fill="none", stroke=PAPER, sw=0.85))
    body.extend(rank_badge(r5_x + 9.5, r5_y + 10.5, "5", kind="ink", size=14.0))
    r5_tx = r5_x + 30.5
    body.append(text(r5_tx, r5_y + 20.6, "Production over a window", size=8.8, weight="bold", fill=PAPER, anchor="start"))
    body.append(text(r5_tx, r5_y + 33.4, "Live runtime over a declared window.", size=8.0, fill=PAPER, anchor="start"))
    body.append(
        text(r5_tx, r5_y + 43.8, "Limit: observed traffic only, not unseen days.", size=8.0, fill=PAPER, anchor="start")
    )

    # Rung 4 (focal zoomed rung): Hidden check / independent verifier
    r4_x, r4_y, r4_h = 12.0, 126.0, 60.0
    r4_w = lp_right - r4_x  # 196.0
    body.append(rect(r4_x, r4_y, r4_w, r4_h, fill=TINT, stroke="none", sw=0))
    body.extend(clip_diag_hatch(r4_x + 0.8, r4_y + 0.8, r4_w - 1.6, r4_h - 1.6, step=5.2, stroke=GRAY_DARK, sw=0.85))
    # Opaque white inset card keeps all rung 4 copy completely unobstructed over the hatched rim.
    in_x, in_y = r4_x + 5.4, r4_y + 5.0
    in_w, in_h = r4_w - 10.8, r4_h - 10.0
    body.append(rect(in_x, in_y, in_w, in_h, fill=PAPER, stroke=ACCENT, sw=0.85))
    body.append(rect(r4_x, r4_y, r4_w, r4_h, fill="none", stroke=ACCENT, sw=1.55))
    body.extend(rank_badge(in_x + 5.6, in_y + 8.0, "4", kind="accent", size=13.8))
    r4_tx = in_x + 25.4
    body.append(
        text(r4_tx, in_y + 18.0, "Hidden check / independent verifier", size=8.5, weight="bold", fill=INK, anchor="start")
    )
    body.append(
        text(r4_tx, in_y + 30.8, "Sealed oracle or separate verifier host.", size=8.0, fill=INK, anchor="start")
    )
    body.append(
        text(r4_tx, in_y + 41.2, "Limit: sample of held-out cases only.", size=8.0, fill=GRAY_DARK, anchor="start")
    )

    # Heavy horizontal double divider: Trust boundary (centered at y = 211.0 pt)
    tb_y = 211.0
    tb_cx = (ml + lp_right) / 2.0  # 105.25
    body.append(line(ml, tb_y - 2.1, lp_right, tb_y - 2.1, stroke=INK, sw=1.65))
    body.append(line(ml, tb_y + 2.1, lp_right, tb_y + 2.1, stroke=INK, sw=1.65))
    pill_w = 121.0
    pill_h = 26.0
    pill_x = tb_cx - pill_w / 2.0  # 44.75
    pill_y = tb_y - pill_h / 2.0  # 198.0
    # Opaque knockout halo keeps the double divider clean clear of the pill frame.
    body.append(rect(pill_x - 2.5, pill_y - 1.5, pill_w + 5.0, pill_h + 3.0, fill=PAPER, stroke="none", sw=0))
    body.append(rect(pill_x, pill_y, pill_w, pill_h, fill=PAPER, stroke=INK, sw=1.15, rx=2.6))
    body.extend(padlock_icon(pill_x + 13.5, tb_y))
    body.append(text(pill_x + 25.5, tb_y - 2.0, "Trust boundary", size=8.2, weight="bold", fill=INK, anchor="start"))
    body.append(text(pill_x + 25.5, tb_y + 8.1, "doer separated from judge", size=8.0, fill=GRAY_DARK, anchor="start"))

    # Rung 3: Visible check
    r3_x, r3_y, r3_h = 66.0, 236.0, 46.0
    r3_w = lp_right - r3_x  # 142.0
    body.append(rect(r3_x, r3_y, r3_w, r3_h, fill=TINT, stroke=GRAY_DARK, sw=1.05))
    body.extend(rank_badge(r3_x + 6.8, r3_y + 8.0, "3", kind="solid", size=13.5))
    r3_tx = r3_x + 26.5
    body.append(text(r3_tx, r3_y + 17.8, "Visible check", size=8.6, weight="bold", fill=INK, anchor="start"))
    body.append(text(r3_tx, r3_y + 29.6, "Limit: worker can read", size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(text(r3_tx, r3_y + 39.3, "or mirror the test.", size=8.0, fill=GRAY_DARK, anchor="start"))

    # Rung 2: Exit code
    r2_x, r2_y, r2_h = 73.0, 291.0, 46.0
    r2_w = lp_right - r2_x  # 135.0
    body.append(rect(r2_x, r2_y, r2_w, r2_h, fill=PAPER, stroke=GRAY_DARK, sw=1.05, dash="4.8,2.6"))
    body.extend(rank_badge(r2_x + 6.8, r2_y + 8.0, "2", kind="dashed", size=13.5))
    r2_tx = r2_x + 26.5
    body.append(text(r2_tx, r2_y + 17.8, "Exit code", size=8.6, weight="bold", fill=INK, anchor="start"))
    body.append(text(r2_tx, r2_y + 29.6, "Limit: process finished,", size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(text(r2_tx, r2_y + 39.3, "not contract met.", size=8.0, fill=GRAY_DARK, anchor="start"))

    # Stepped vertical square bracket hugging rungs 2 and 3: Static audit
    brk_x = 57.5
    brk_top = r3_y + 4.0  # 240.0
    brk_bot = r2_y + r2_h - 4.0  # 333.0
    brk_mid = (brk_top + brk_bot) / 2.0  # 286.5
    brk_d = (
        f"M{r3_x - 1.8:.2f},{brk_top:.2f} "
        f"L{brk_x:.2f},{brk_top:.2f} "
        f"L{brk_x:.2f},{brk_bot:.2f} "
        f"L{r2_x - 1.8:.2f},{brk_bot:.2f}"
    )
    body.append(f'<path d="{brk_d}" fill="none" stroke="{INK}" stroke-width="1.00" stroke-linejoin="miter"/>')
    body.append(line(brk_x, brk_mid, brk_x - 4.5, brk_mid, stroke=INK, sw=1.00))
    sa_x = 50.2
    body.append(text(sa_x, 269.8, "Static audit", size=8.0, weight="bold", fill=INK, anchor="end"))
    body.append(text(sa_x, 279.8, "Reads code", size=8.0, fill=GRAY_DARK, anchor="end"))
    body.append(text(sa_x, 289.4, "and config", size=8.0, fill=GRAY_DARK, anchor="end"))
    body.append(text(sa_x, 299.0, "without", size=8.0, fill=GRAY_DARK, anchor="end"))
    body.append(text(sa_x, 308.6, "running.", size=8.0, fill=GRAY_DARK, anchor="end"))

    # Rung 1 (bottom, narrowest): Worker claim
    r1_x, r1_y, r1_h = 80.0, 346.0, 46.0
    r1_w = lp_right - r1_x  # 128.0
    body.append(dotted_rect(r1_x, r1_y, r1_w, r1_h, fill=PAPER, stroke=GRAY_DARK, sw=1.10, dash="1.1,2.4"))
    body.extend(rank_badge(r1_x + 6.8, r1_y + 8.0, "1", kind="dotted", size=13.5))
    r1_tx = r1_x + 26.5
    body.append(text(r1_tx, r1_y + 17.8, "Worker claim", size=8.6, weight="bold", fill=INK, anchor="start"))
    body.append(text(r1_tx, r1_y + 29.6, "Limit: self-report only;", size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(text(r1_tx, r1_y + 39.3, "no execution shown.", size=8.0, fill=GRAY_DARK, anchor="start"))

    # Quiet upward cue inside open bottom-left pocket beside rung 1 (bare shaft = 27.0 pt)
    ax = 9.0
    ay_bot = 385.5
    ay_tip = 353.0
    head_h = 5.5
    body.append(line(ax, ay_bot, ax, ay_tip + head_h - 0.6, stroke=GRAY_DARK, sw=0.95))
    body.append(filled_poly([(ax, ay_tip), (ax - 2.6, ay_tip + head_h), (ax + 2.6, ay_tip + head_h)], GRAY_DARK))
    body.append(text(16.0, 367.2, "Lower rungs", size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))
    body.append(text(16.0, 377.0, "fail cheaply.", size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))

    # =========================================================================
    # CENTER GUTTER: Zoom callout expanding rung 4 into the receipt card
    # =========================================================================
    card_top = top_y  # 62.0
    card_bot = 338.0
    card_h = card_bot - card_top  # 276.0
    # Stop cleanly clear of outer ink edges (rung 4 right ink = 208.78; card left ink = 227.33).
    zx_l = 210.0
    zx_r = 226.0
    assert zx_r - zx_l >= 12.0, "Zoom connector horizontal span shorter than 12 pt"
    zy_lt = r4_y + 1.0
    zy_lb = r4_y + r4_h - 1.0
    zy_rt = card_top + 1.4
    zy_rb = card_bot - 1.4
    body.append(filled_poly([(zx_l, zy_lt), (zx_r, zy_rt), (zx_r, zy_rb), (zx_l, zy_lb)], TINT))
    body.append(line(zx_l, zy_lt, zx_r, zy_rt, stroke=ACCENT, sw=1.00))
    body.append(line(zx_l, zy_lb, zx_r, zy_rb, stroke=ACCENT, sw=1.00))

    # =========================================================================
    # RIGHT PANEL: Four-compartment interlocking receipt card + broken-link strip
    # =========================================================================
    hdr_h = 30.0
    body.append(rect(rp_left, card_top, rp_w, hdr_h, fill=INK, stroke="none", sw=0))
    body.append(
        text(rp_cx, card_top + 13.1, "Single verification receipt", size=8.5, weight="bold", fill=PAPER, anchor="middle")
    )
    body.append(
        text(rp_cx, card_top + 23.8, "Four bound fields (rung 4)", size=8.0, style="italic", fill=PAPER, anchor="middle")
    )

    rail_w = 3.8
    rail_x = rp_left + 0.6
    inner_l = rail_x + rail_w  # 232.4
    notch_cx = (inner_l + mr) / 2.0  # 298.55
    band_top = card_top + hdr_h  # 92.0
    band_h = (card_bot - band_top) / 4.0  # 61.5

    fields = [
        ("a", "Check", "ID, rule version, digest", "sha256: <pinned-check>", PAPER, TINT),
        ("b", "Revision", "Exact commit SHA tested", "rev: <target-head-sha>", TINT, PAPER),
        ("c", "Result", "Pass or fail, output hash", "pass | fail, <output-hash>", PAPER, TINT),
        ("d", "Identity", "Pinned runner, signature", "key: <verifier-key-id>", TINT, PAPER),
    ]

    # Paint band backgrounds first so dovetail notches overlay the band directly beneath.
    for idx, (_, _, _, _, bg, _) in enumerate(fields):
        by = band_top + idx * band_h
        body.append(rect(inner_l, by, mr - inner_l, band_h, fill=bg, stroke="none", sw=0))

    # Solid accent left binding rail visually ties all four required fields together.
    body.append(rect(rail_x, band_top, rail_w, card_bot - band_top, fill=ACCENT, stroke="none", sw=0))
    body.append(line(inner_l, band_top, inner_l, card_bot, stroke=INK, sw=0.85))
    body.append(line(rp_left, band_top, mr, band_top, stroke=INK, sw=1.00))

    # Draw interlocking trapezoidal notch dividers between adjacent compartments.
    for idx in range(1, len(fields)):
        dy = band_top + idx * band_h
        upper_bg = fields[idx - 1][4]
        body.extend(dovetail_divider(inner_l, mr, dy, upper_bg, notch_cx))

    # Populate compartment badges, headings, descriptors, and placeholder token chips.
    pad_x = 6.5
    content_x = inner_l + pad_x  # 238.9
    chip_w = (mr - pad_x) - content_x  # 119.3
    for idx, (letter, heading, desc, token, _, chip_bg) in enumerate(fields):
        by = band_top + idx * band_h
        badge_y = by + 10.0
        badge_s = 12.6
        body.append(rect(content_x, badge_y, badge_s, badge_s, fill=PAPER, stroke=INK, sw=0.95))
        body.append(
            text(
                content_x + badge_s / 2.0,
                badge_y + badge_s * 0.72,
                letter,
                size=8.0,
                weight="bold",
                fill=INK,
                anchor="middle",
            )
        )
        body.append(text(content_x + badge_s + 5.4, by + 19.2, heading, size=8.7, weight="bold", fill=INK, anchor="start"))
        body.append(text(content_x, by + 33.4, desc, size=8.0, fill=INK, anchor="start"))
        chip_y = by + 38.8
        chip_h = 15.2
        body.append(rect(content_x, chip_y, chip_w, chip_h, fill=chip_bg, stroke=GRAY_LIGHT, sw=0.85, rx=1.6))
        body.append(text(content_x + 5.2, chip_y + 10.2, token, size=8.0, fill=GRAY_DARK, anchor="start"))

    # Crisp outer border enclosing the complete receipt card.
    body.append(rect(rp_left, card_top, rp_w, card_h, fill="none", stroke=INK, sw=1.35))

    # Detached broken-link warning strip flush with the bottom of rung 1.
    bl_y = 349.0
    bl_h = bot_y - bl_y  # 43.0
    body.append(rect(rp_left, bl_y, rp_w, bl_h, fill=PAPER, stroke=GRAY_DARK, sw=1.00, dash="4.2,2.4"))
    body.extend(broken_link_icon(rp_cx, bl_y + 10.6))
    body.append(text(rp_cx, bl_y + 26.2, "Drop any one field:", size=8.1, weight="bold", fill=INK, anchor="middle"))
    body.append(text(rp_cx, bl_y + 36.2, "receipt is unverifiable.", size=8.0, fill=GRAY_DARK, anchor="middle"))

    # =========================================================================
    # BOTTOM LEGEND AND FOOTER
    # =========================================================================
    body.append(line(ml, 403.0, mr, 403.0, stroke=GRAY_LIGHT, sw=0.85))
    sw_s = 10.0
    leg_y = 410.2
    leg_bl = leg_y + 8.0

    # Swatch 1: Below trust boundary (dashed white box)
    l1_x = ml
    body.append(rect(l1_x, leg_y, sw_s, sw_s, fill=PAPER, stroke=GRAY_DARK, sw=1.00, dash="3.0,1.6"))
    body.append(text(l1_x + sw_s + 5.0, leg_bl, "Below trust boundary", size=8.0, fill=INK, anchor="start"))

    # Swatch 2: Independent check, zoomed (diagonally hatched box, accent border)
    l2_x = 125.0
    body.append(rect(l2_x, leg_y, sw_s, sw_s, fill=TINT, stroke="none", sw=0))
    body.extend(clip_diag_hatch(l2_x + 0.6, leg_y + 0.6, sw_s - 1.2, sw_s - 1.2, step=5.0, stroke=GRAY_DARK, sw=0.85))
    body.append(rect(l2_x, leg_y, sw_s, sw_s, fill="none", stroke=ACCENT, sw=1.20))
    body.append(text(l2_x + sw_s + 5.0, leg_bl, "Independent check (zoomed)", size=8.0, fill=INK, anchor="start"))

    # Swatch 3: Live window, strongest (solid accent fill, bold ink border)
    l3_x = 270.7
    body.append(rect(l3_x, leg_y, sw_s, sw_s, fill=ACCENT, stroke=INK, sw=1.25))
    body.append(text(l3_x + sw_s + 5.0, leg_bl, "Live window (strongest)", size=8.0, fill=INK, anchor="start"))

    body.append(
        text(
            ml,
            433.8,
            "Conceptual diagram with generic placeholder tokens; no measured values. See the sources in the caption.",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    out = svg(W, H, body, TITLE, ALT)
    assert "\u2014" not in out, "Em dash found inside SVG source"
    return out


def main() -> int:
    dest = FIGURES / "ch11" / "fig-11-3-evidence-hierarchy-receipt"
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    src.write_text(draw(), encoding="utf-8")
    finish(src)
    dest.with_name(dest.name + ".spec.md").write_text(
        SPEC.format(title=TITLE, caption=CAPTION, alt=ALT),
        encoding="utf-8",
    )
    print(f"ch11_evidence_receipt: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
