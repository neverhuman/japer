#!/usr/bin/env python3
r"""Draw Figure 17-3: Three claims hidden inside one pass, three tests, and present evidence status.

Chapter 17 signature exhibit (Section 17.5, Three Claims That Get Confused) for
*The Last Commit*, built strictly as pure vector SVG on tools/figures/theme.py
(no raster <image> elements, no SVG <pattern> fills, no gradients, no drop
shadows, single typeface Linux Biolinum O with every label >= 8.0 pt horizontal,
every non-zero stroke-width >= 0.85 pt clearing KDP's 0.75 pt floor, and zero
Unicode em dashes in source SVG or spec).

Visual structure across W = 367.2 pt (5.10 in) by H = 516.0 pt (7.17 in),
fitting one 7 x 10 in Amazon KDP no-bleed paperback page with its caption:

1. Header block: bold sentence-case title, one-line subtitle, and a right-aligned
   dashed status ribbon ("Joint test: not run") with a hollow diamond glyph above
   a full-width solid ink divider rule.
2. Decomposition trigger strip: tinted rounded card ("Bundled phrase: the model
   just solved it") feeding downward via a solid black filled-head arrow (visible
   bare shaft >= 13.0 pt, stopping >= 0.85 pt clear of outer stroke ink) into the
   three-gate evidence matrix.
3. Three-gate evidence matrix (four columns: Claim, Question and test, Measure,
   Status (Dec 2026)) spanning Rows 1 to 3 separated by explicit 13.5 pt gaps
   marked "not linked" across broken horizontal rules inside Column 4:
   - Row 1: One-pass delivery | Emitted executable before feedback? | Latency,
     build pass | Pilot track A (dagger) -- solid black frame and left rail,
     21% light-gray pill, solid border, filled black square glyph.
   - Row 2: Constructive novelty | Outside closed recipe inventory? | Edit/AST
     distance | Open: not tested -- dashed dark-gray frame, hollow left edge,
     pure white pill, dashed border, hollow circle glyph.
   - Row 3: Held-out utility | Beats baselines on unseen family? | Margin vs.
     control | Separate pilot B (dagger) -- dotted (short square-dash) black
     frame, white-notched accent left rail, analytically clipped 45-degree
     diagonal hatched Status cell (perpendicular pitch 5.2 pt, stroke 0.85 pt),
     white pill with dotted border and black-outlined filled accent triangle
     glyph, plus opaque white knockout pad behind the two-line track qualifier.
   - Right margin joint-requirement bracket: heavy 1.65 pt accent vertical rail
     linking all three row centers through two opaque white circular plus-junction
     badges (native vector crosses), dropping cleanly into the Joint Claim Banner
     via a filled accent downward arrowhead labeled "All 3 required" (visible bare
     shaft strictly >= 14.0 pt clear of Row 3's outer border and banner border).
4. Focal Joint Claim Gate Banner: double-bordered frame (outer 1.55 pt dashed
   accent, clean white channel, inner 0.90 pt solid ink), left inverted accent
   badge ("1 + 2 + 3 / Same bytes"), bold headline ("Joint claim on one committed
   artifact: E-7 not run"), and scoped sub-line ("No independent replay on record;
   separate pilots never test the same bytes.").
5. Companion pairwise counterexample matrix ("Why passing two of three is not a
   single-shot solve"): compares Algorithm selector (1 and 3 met, novelty missing),
   Random emitted code (1 and 2 met, utility missing), Iterative agent loop
   (2 and 3 met, one-pass missing), and Single-shot solver (E-7, all three open
   on the same bytes) using native vector check, cross, and dashed question marks.
6. Two-row monochrome-safe legend and italic footer carrying the dagger scope
   note ("Unpublished author manuscripts, not yet replayed.") and the pointer
   "See the sources in the caption."

Ledger identifiers (R-*, X-*, L-*) and unpublished-manuscript clean-swap guidance
stay exclusively in the caption and .spec.md file, never inside the SVG.

Run with:
    SOURCE_DATE_EPOCH=1765411200 python3 tools/figures/ch17_three_claims.py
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
    MIN_PT,
    PAPER,
    PT_PER_IN,
    TEXT_WIDTH_IN,
    TINT,
    finish,
    line,
    path,
    svg,
    text,
)

DAGGER = "\u2020"

FIG_ID = "fig-17-3"
SLUG = "fig-17-3-three-claims-matrix"
W = round(TEXT_WIDTH_IN * PT_PER_IN, 1)  # 367.2 pt (5.10 in printed text block)
H = 516.0  # fits one 7 x 10 in paperback page with caption (<= 540.0 pt)

MIN_STROKE_PT = 0.85  # strictly above 0.80 pt requirement and KDP 0.75 pt floor
CLEAR = 0.85  # minimum white gap from arrow start/tip to outer stroke ink
HEAD_LEN = 5.00
HEAD_HALF_W = 2.75
SHAFT_TUCK = 0.85

TITLE = "Three claims hidden inside one pass, three tests, and present evidence status"
DISPLAY_TITLE = "Three claims hidden inside one pass"
DISPLAY_SUBTITLE = "Three independent tests, their measures, and present evidence status"

CAPTION = (
    "Figure 17-3. Three claims, tests, measures, and recorded evidence tracks as of "
    "December 10, 2026, showing separate dagger-marked author-manuscript tracks and "
    "an unrun joint test (R-EZ-01, R-EZ-02, R-EZ-03, R-OT-08, B-10, E-7)."
)

# Zero double quotes, curly quotes, braces, square brackets, or em dashes in ALT.
ALT = (
    "A structured vertical matrix diagram titled Three claims hidden inside one pass, "
    "with subtitle Three independent tests, their measures, and present evidence status, "
    "and a dashed badge at the top right with a hollow diamond reading Joint test: not run. "
    "Below the header rule, a tinted rounded card reading Bundled phrase: the model just "
    "solved it points downward through a solid black arrow labeled Separate into three "
    "independent gates into a four-column matrix with dark header bar labeled Claim, "
    "Question and test, Measure, and Status Dec 2026. Three separated horizontal row cards "
    "list the three claims, with broken horizontal rules labeled not linked in the gaps "
    "between their status cells. Row 1, framed in solid black with a solid black left bar "
    "and filled circular badge 1, lists One-pass delivery, glossed Arrives in one forward "
    "pass; question Emitted executable before feedback, test Hash first bytes prior to eval, "
    "zero retries; measure Latency and build pass, with note Compile result and failures "
    "retained; and in a tinted status cell a medium-gray solid-bordered pill with a filled "
    "square reading Pilot track A dagger, above Author manuscript dagger and Delivery track "
    "only. Row 2, framed in dashed dark gray with an open left edge and hollow circular "
    "badge 2, lists Constructive novelty, glossed New, not picked from a catalog; question "
    "Outside closed recipe inventory, test Test vs. retrieval and algorithm selection; "
    "measure Edit or AST distance, with note Gap beyond closed recipe inventory; and in a "
    "white status cell a white dashed-bordered pill with a hollow circle reading Open: not "
    "tested, above No novelty check recorded in tracks. Row 3, framed in dotted black with "
    "a white-notched teal-accent left bar and filled accent circular badge 3, lists "
    "Held-out utility, glossed Useful on unseen task families; question Beats baselines on "
    "unseen family, test Same budget vs. loop, best-of-k, and human; measure Margin vs. "
    "control, with note Full denominator and declared budget; and in a diagonally hatched "
    "status cell a white dotted-bordered pill with a filled triangle reading Separate pilot "
    "B dagger, above a white knockout box reading Different design and related manuscript "
    "dagger. Along the right margin, a heavy teal-accent vertical bracket joins all three "
    "rows through two white circular plus badges and terminates in a downward arrow labeled "
    "All 3 required pointing into a full-width double-bordered banner framed in dashed "
    "accent outside solid black. The banner carries an inverted badge reading 1 plus 2 plus "
    "3, Same bytes, and states Joint claim on one committed artifact: E-7 not run, followed "
    "by No independent replay on record; separate pilots never test the same bytes. Below "
    "the banner, a compact five-column counterexample table titled Why passing two of three "
    "is not a single-shot solve compares four rows across columns 1. One-pass, 2. Novel, "
    "3. Useful, and What is missing: Algorithm selector meets 1 and 3 but misses 2, noted "
    "Picks from closed catalog; Random emitted code meets 1 and 2 but misses 3, noted "
    "Fails held-out task gate; Iterative agent loop meets 2 and 3 but misses 1, noted Uses "
    "multi-pass feedback; and Single-shot solver E-7 shows dashed question marks in all "
    "three columns, noted All 3 on same bytes, open. A two-row legend decodes the three "
    "status track styles, claim met checkmark, claim missing cross, untested jointly mark, "
    "and unlinked evidence tracks rule above a footer stating dagger Unpublished author "
    "manuscripts, not yet replayed, and See the sources in the caption."
)

SPEC = """# Figure 17-3: {title}

- **Figure ID:** {fig_id} (`figures/ch17/{slug}.svg`; Chapter 17 Signature Exhibit)
- **Title:** {title}
- **Kind:** Structured three-gate evidence-mapping matrix with joint-claim banner and pairwise counterexample truth table (pure vector, horizontal sentence-case labels throughout, `docs/04-format.md`, Figures)
- **Section:** 17.5 (Three Claims That Get Confused, `s05-three-claims-that-get-confused.md`; placed after 17.5.3 bridging to 17.6; trace `<!-- R-EZ-01 R-EZ-02 R-EZ-03 R-OT-08 B-10 E-7 -->`)
- **Purpose:** Deliver Chapter 17's Signature Exhibit by splitting the bundled single-pass headline claim into three independent gates (one-pass delivery, constructive novelty, held-out utility), pairing each gate with its question, test, measure, and separate recorded evidence track as of December 10, 2026, showing that the joint same-artifact gate (`B-10`, `E-7`) has not been run, and illustrating why passing any two of the three claims fails to establish a single-shot solve.
- **Data:** `R-EZ-01, R-EZ-02, R-EZ-03, R-OT-08, B-10, E-7` (qualitative evidence-track mapping snapshot as of December 10, 2026; unit: categorical gate status per claim plus presence/absence counterexample flags; zero raw benchmark numbers printed in the figure so prose and Engine Room keep full same-paragraph denominators and design disclosures intact. Clean-swap note for blocking input `A-07`: if dagger-marked unpublished author-manuscript rows are withheld at press, replace the Row 1 and Row 3 right-column status pills with `Pending E-7` in dashed open styling, remove the dagger footnote clause, and update `Data` to `E-7`.)
- **Elements:** Opaque white `#FFFFFF` backdrop (`stroke="none"`) sized `367.2 pt` (`5.10 in` printed text width) by `516.0 pt` (`7.17 in`, fitting one `7 x 10 in` Amazon KDP no-bleed paperback page together with its caption); strictly pure vector paths with zero `<image>` raster elements, zero `<pattern>` fills, zero gradients or shadows, single typeface `Linux Biolinum O` with every text label `>= 8.0 pt` horizontal in sentence case, every non-zero `stroke-width >= 0.85 pt` (clearing KDP's `0.75 pt` floor with margin), strictly theme palette (`#1A1A1A`, `#5E5E5E`, `#C9C9C6`, `#F1F1EE`, `#FFFFFF`, `#16697A`), and zero em dashes. Header block pairs bold `10.6 pt` title `Three claims hidden inside one pass` and `8.1 pt` muted subtitle `Three independent tests, their measures, and present evidence status` with a top-right dashed accent ribbon pill (`1.20 pt`, `4.2,2.2` dash, hollow diamond icon, bold `Joint test: not run`) above a full-width `1.25 pt` solid ink rule. Below the rule, a tinted rectangular trigger box (`198.0 x 21.0 pt`, `1.05 pt` solid ink frame, `3.4 pt` solid ink left rail) centered over the matrix reads `Bundled phrase: the model just solved it`, linked downward by a solid black filled-head arrow (`1.15 pt`, visible bare shaft `13.4 pt`, stopping `>= 0.85 pt` clear of outer stroke ink on both ends, labeled `Separate into three independent gates` to the right) into the inverted black four-column matrix header bar (`Claim` `78.0 pt`, `Question and test` `88.0 pt`, `Measure` `75.0 pt`, `Status (Dec 2026)` `96.0 pt`; total `337.0 pt`). Three independent `54.0 pt`-tall row cards are spaced by `13.5 pt` vertical gaps carrying broken horizontal dark-gray rules (`0.85 pt`, `3.0,2.2` dash) interrupted by opaque white knockout labels `not linked` across Column 4. Redundant black-and-white encodings distinguish all three evidence tracks across five channels (glyph shape, border dash pattern, pill fill tone, status-cell background treatment, and row left rail): Row 1 (`One-pass delivery`, solid `1.05 pt` ink frame, `3.5 pt` solid ink left rail, filled ink circle `1`, gloss `Arrives in one forward pass`; `Emitted executable before feedback?` / `Hash first bytes prior to eval; zero retries.`; `Latency and build pass` / `Compile result; failures retained`; flat `#F1F1EE` status cell holding a `#C9C9C6` 21%-gray pill, `1.05 pt` solid ink border, filled ink square glyph, bold `Pilot track A` with dagger, over `Author manuscript` with dagger / `Delivery track only`); Row 2 (`Constructive novelty`, dashed `1.00 pt` dark-gray frame, `4.2,2.4` dash, hollow left edge, hollow white circle `2`, gloss `New, not picked from a catalog`; `Outside closed recipe inventory?` / `Test vs. retrieval and algorithm selection.`; `Edit or AST distance` / `Gap beyond closed recipe inventory`; plain white status cell holding a white pill, `1.00 pt` dashed dark-gray border, hollow circle glyph, bold `Open: not tested`, over `No novelty check recorded in tracks`); Row 3 (`Held-out utility`, dotted `1.15 pt` ink frame, `2.0,2.0` short square-dash, `3.5 pt` accent left rail with horizontal white notches, black-outlined accent circle `3`, gloss `Useful on unseen task families`; `Beats baselines on unseen family?` / `Same budget vs. loop, best-of-k, and human.`; `Margin vs. control` / `Full denominator; declared budget`; status cell filled with analytically clipped 45-degree diagonal hatching at `5.2 pt` perpendicular spacing and `0.85 pt` `#C9C9C6` stroke, topped by a white pill with `1.15 pt` dotted `2.0,2.0` ink border, black-outlined filled accent triangle glyph, bold `Separate pilot B` with dagger, and an opaque white knockout box holding `Different design and related manuscript` with dagger). A right-margin `1.65 pt` solid accent grouping bracket spans the three row midpoints (`x = 354.5 pt`, prongs stopping `1.8 pt` clear of outer row borders), passes through two opaque white circular plus-junction badges (`r = 5.6 pt`, `1.05 pt` accent ring, native vector ink crossbars), and descends with a filled accent arrowhead (labeled `All 3 required`, bare shaft `14.1 pt` below Row 3's bottom ink edge, stopping `0.85 pt` clear of the banner's outer border ink) into a full-width `38.0 pt` double-bordered focal Joint Claim Banner (`1.55 pt` dashed `5.0,2.5` accent outer border, white separation channel, `0.90 pt` solid ink inner frame, white fill). Inside sits an inverted accent-filled, ink-bordered badge (`1 + 2 + 3` / `Same bytes`), bold `8.4 pt` headline `Joint claim on one committed artifact: E-7 not run`, and `8.0 pt` scoped line `No independent replay on record; separate pilots never test the same bytes.` Below a `14.5 pt` break sits a bordered five-column pairwise counterexample matrix (`355.2 x 85.0 pt`) titled `Why passing two of three is not a single-shot solve` (right italic tag `Pairwise counterexamples`) with `#C9C9C6` header strip (`System pattern`, `1. One-pass`, `2. Novel`, `3. Useful`, `What is missing`), three white counterexample rows (`Algorithm selector`: check, cross, check, `Picks from closed catalog`; `Random emitted code`: check, check, cross, `Fails held-out task gate`; `Iterative agent loop`: cross, check, check, `Uses multi-pass feedback`), and a tinted lower row separated by a `1.00 pt` solid ink rule (`Single-shot solver (E-7)`: three dashed accent question-mark pills, `All 3 on same bytes (open)`). Native vector checkmarks inside solid ink circles, diagonal crosses inside hollow dark-gray circles, and `8.0 pt` bold question marks inside dashed accent pills encode status without color reliance. Beneath a `0.85 pt` `#C9C9C6` divider sits a two-row monochrome-safe legend (row 1: miniature swatch pills for track A, open, and separate pilot B; row 2: claim met, claim missing, untested jointly `E-7`, and unlinked evidence tracks rule) and an italic `8.0 pt` footer (`Unpublished author manuscripts, not yet replayed.` with dagger on the left; `See the sources in the caption.` on the right).
- **The one thing to see:** Passing delivery on one pilot and utility on a separately designed pilot leaves constructive novelty untested and never tests all three claims on the same committed artifact.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch17_three_claims.py`. Do not redraw or relabel; change the generator.
"""

assert '"' not in ALT and "\u201c" not in ALT and "\u201d" not in ALT, "Alt text forbids double quotes"
assert "{" not in ALT and "}" not in ALT, "Alt text forbids braces"
assert "[" not in ALT and "]" not in ALT, "Alt text forbids square brackets"
assert "\u2014" not in TITLE and "\u2014" not in DISPLAY_TITLE and "\u2014" not in DISPLAY_SUBTITLE
assert "\u2014" not in CAPTION and "\u2014" not in ALT and "\u2014" not in SPEC


def box(
    x: float,
    y: float,
    w: float,
    h: float,
    fill: str = PAPER,
    stroke: str = "none",
    sw: float = 0.0,
    rx: float = 0.0,
    dash: str = "",
) -> str:
    """Emit a rectangle, omitting stroke-width when unfilled-stroke to avoid thin-stroke flags."""
    if stroke == "none" or sw == 0.0:
        r_attr = f' rx="{rx:.2f}"' if rx > 0 else ""
        return f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}"{r_attr} fill="{fill}" stroke="none"/>'
    assert sw >= MIN_STROKE_PT, f"stroke-width {sw} below {MIN_STROKE_PT} pt"
    r_attr = f' rx="{rx:.2f}"' if rx > 0 else ""
    d_attr = f' stroke-dasharray="{dash}"' if dash else ""
    return (
        f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}"{r_attr} '
        f'fill="{fill}" stroke="{stroke}" stroke-width="{sw:.2f}"{d_attr}/>'
    )


def circle(
    cx: float,
    cy: float,
    r: float,
    fill: str = PAPER,
    stroke: str = "none",
    sw: float = 0.0,
    dash: str = "",
) -> str:
    """Emit a crisp vector circle."""
    if stroke == "none" or sw == 0.0:
        return f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{fill}" stroke="none"/>'
    assert sw >= MIN_STROKE_PT, f"stroke-width {sw} below {MIN_STROKE_PT} pt"
    d_attr = f' stroke-dasharray="{dash}"' if dash else ""
    return (
        f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="{sw:.2f}"{d_attr}/>'
    )


def polygon(
    pts: list[tuple[float, float]],
    fill: str = INK,
    stroke: str = "none",
    sw: float = 0.0,
    join: str = "miter",
) -> str:
    """Emit a closed polygon."""
    coords = " ".join(f"{x:.2f},{y:.2f}" for x, y in pts)
    if stroke == "none" or sw == 0.0:
        return f'<polygon points="{coords}" fill="{fill}" stroke="none"/>'
    assert sw >= MIN_STROKE_PT, f"stroke-width {sw} below {MIN_STROKE_PT} pt"
    return (
        f'<polygon points="{coords}" fill="{fill}" stroke="{stroke}" '
        f'stroke-width="{sw:.2f}" stroke-linejoin="{join}"/>'
    )


def mixed_text(
    x: float,
    y: float,
    runs: list[tuple[str, str, str, str, float]],
    size: float = 8.2,
    anchor: str = "middle",
) -> str:
    """Emit one horizontal <text> with (content, weight, style, fill, dx) <tspan> runs."""
    assert size >= MIN_PT, f"text below {MIN_PT} pt"
    spans = "".join(
        f'<tspan font-weight="{wt}" font-style="{st}" fill="{fl}"'
        + (f' dx="{dx:.2f}"' if dx else "")
        + f">{escape(s)}</tspan>"
        for s, wt, st, fl, dx in runs
    )
    return (
        f'<text x="{x:.2f}" y="{y:.2f}" font-family="{FONT}" font-size="{size}" '
        f'text-anchor="{anchor}">{spans}</text>'
    )


def diagonal_hatch(
    x: float,
    y: float,
    w: float,
    h: float,
    step: float = 5.2,
    sw: float = 0.85,
    color: str = GRAY_LIGHT,
    inset: float = 0.65,
    upward: bool = True,
) -> list[str]:
    """Return analytically clipped pure-vector 45-degree diagonal hatch segments.

    Perpendicular spacing between adjacent lines is strictly `step` (>= 5.0 pt),
    avoiding SVG <pattern> rasterization issues in PDF/KDP pipelines.
    """
    assert step >= 5.0, f"hatch step {step} below 5.0 pt"
    assert sw >= MIN_STROKE_PT, f"hatch stroke {sw} below {MIN_STROKE_PT} pt"
    x0, y0 = x + inset, y + inset
    x1, y1 = x + w - inset, y + h - inset
    if x1 <= x0 or y1 <= y0:
        return []
    dc = step * math.sqrt(2.0)
    elems: list[str] = []
    if upward:
        # Lines satisfying x + y = c (bottom-left to top-right in SVG y-down coords)
        c_min = x0 + y0 + dc * 0.45
        c_max = x1 + y1 - dc * 0.25
        c = c_min
        while c <= c_max:
            pts: list[tuple[float, float]] = []
            yl = c - x0
            if y0 <= yl <= y1:
                pts.append((x0, yl))
            yr = c - x1
            if y0 <= yr <= y1:
                pts.append((x1, yr))
            xt = c - y0
            if x0 < xt < x1:
                pts.append((xt, y0))
            xb = c - y1
            if x0 < xb < x1:
                pts.append((xb, y1))
            if len(pts) >= 2:
                pts.sort()
                p0, p1 = pts[0], pts[-1]
                if math.hypot(p1[0] - p0[0], p1[1] - p0[1]) >= 1.2:
                    elems.append(line(p0[0], p0[1], p1[0], p1[1], stroke=color, sw=sw))
            c += dc
    else:
        # Lines satisfying y - x = c (top-left to bottom-right)
        c_min = y0 - x1 + dc * 0.45
        c_max = y1 - x0 - dc * 0.25
        c = c_min
        while c <= c_max:
            pts = []
            yl = x0 + c
            if y0 <= yl <= y1:
                pts.append((x0, yl))
            yr = x1 + c
            if y0 <= yr <= y1:
                pts.append((x1, yr))
            xt = y0 - c
            if x0 < xt < x1:
                pts.append((xt, y0))
            xb = y1 - c
            if x0 < xb < x1:
                pts.append((xb, y1))
            if len(pts) >= 2:
                pts.sort()
                p0, p1 = pts[0], pts[-1]
                if math.hypot(p1[0] - p0[0], p1[1] - p0[1]) >= 1.2:
                    elems.append(line(p0[0], p0[1], p1[0], p1[1], stroke=color, sw=sw))
            c += dc
    return elems


def arrow_down(x: float, y_start: float, y_tip: float, color: str = INK, sw: float = 1.15) -> list[str]:
    """Draw a vertical downward arrow with explicit filled triangle head and >= 12 pt bare shaft."""
    assert sw >= MIN_STROKE_PT
    head_base = y_tip - HEAD_LEN
    bare_shaft = head_base - y_start
    assert bare_shaft >= 12.0, f"downward arrow bare shaft {bare_shaft:.2f} pt < 12.0 pt"
    shaft = line(x, y_start, x, head_base + SHAFT_TUCK, stroke=color, sw=sw)
    head = polygon(
        [(x - HEAD_HALF_W, head_base), (x + HEAD_HALF_W, head_base), (x, y_tip)],
        fill=color,
    )
    return [shaft, head]


def glyph_diamond(cx: float, cy: float, rx: float = 3.4, ry: float = 3.4, stroke: str = ACCENT, sw: float = 1.10) -> str:
    """Hollow diamond glyph for unrun joint test indicator."""
    pts = [(cx, cy - ry), (cx + rx, cy), (cx, cy + ry), (cx - rx, cy)]
    return polygon(pts, fill=PAPER, stroke=stroke, sw=sw, join="miter")


def glyph_triangle_up(
    cx: float,
    cy: float,
    half_w: float = 3.3,
    half_h: float = 2.9,
    fill: str = ACCENT,
    stroke: str = INK,
    sw: float = 0.85,
) -> str:
    """Upward-pointing equilateral-style triangle glyph for separate pilot track B."""
    pts = [(cx, cy - half_h), (cx + half_w, cy + half_h), (cx - half_w, cy + half_h)]
    return polygon(pts, fill=fill, stroke=stroke, sw=sw, join="round")


def mark_check(cx: float, cy: float, r: float = 4.6) -> list[str]:
    """Solid black circular badge with white native vector checkmark (claim met)."""
    d = (
        f"M{cx - r * 0.48:.2f},{cy + r * 0.04:.2f} "
        f"L{cx - r * 0.12:.2f},{cy + r * 0.40:.2f} "
        f"L{cx + r * 0.50:.2f},{cy - r * 0.36:.2f}"
    )
    return [
        circle(cx, cy, r, fill=INK),
        (
            f'<path d="{d}" fill="none" stroke="{PAPER}" stroke-width="1.15" '
            f'stroke-linecap="round" stroke-linejoin="round"/>'
        ),
    ]


def mark_cross(cx: float, cy: float, r: float = 4.6) -> list[str]:
    """Hollow dark-gray circular badge with black vector cross (claim missing)."""
    o = r * 0.38
    return [
        circle(cx, cy, r, fill=PAPER, stroke=GRAY_DARK, sw=0.95),
        (
            f'<path d="M{cx - o:.2f},{cy - o:.2f} L{cx + o:.2f},{cy + o:.2f} '
            f'M{cx + o:.2f},{cy - o:.2f} L{cx - o:.2f},{cy + o:.2f}" '
            f'fill="none" stroke="{INK}" stroke-width="1.05" stroke-linecap="round"/>'
        ),
    ]


def mark_open_q(cx: float, cy: float, w: float = 15.0, h: float = 11.4) -> list[str]:
    """Dashed accent rounded pill holding 8.0 pt bold question mark (untested jointly)."""
    return [
        box(cx - w / 2.0, cy - h / 2.0, w, h, fill=PAPER, stroke=ACCENT, sw=1.00, rx=2.0, dash="2.8,1.8"),
        text(cx, cy + 2.8, "?", size=8.0, weight="bold", fill=INK, anchor="middle"),
    ]


def plus_junction(cx: float, cy: float, r: float = 5.6) -> list[str]:
    """Opaque white circular badge with accent ring and vector plus crossbar."""
    arm = 2.65
    return [
        circle(cx, cy, r, fill=PAPER, stroke=ACCENT, sw=1.05),
        line(cx - arm, cy, cx + arm, cy, stroke=INK, sw=1.15),
        line(cx, cy - arm, cx, cy + arm, stroke=INK, sw=1.15),
    ]


def unlinked_separator(x_left: float, x_right: float, y_mid: float, label: str = "not linked") -> list[str]:
    """Broken dashed horizontal line inside Column 4 with opaque PAPER knockout halo behind text."""
    cx = (x_left + x_right) / 2.0
    halo_w = 40.0
    halo_h = 10.0
    return [
        line(x_left + 4.5, y_mid, x_right - 4.5, y_mid, stroke=GRAY_DARK, sw=0.85, dash="3.0,2.2"),
        box(cx - halo_w / 2.0, y_mid - halo_h / 2.0, halo_w, halo_h, fill=PAPER, rx=1.5),
        text(cx, y_mid + 2.5, label, size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"),
    ]


def draw() -> str:
    body: list[str] = []
    mx = 6.0
    right = W - mx  # 361.2 pt
    cw = right - mx  # 355.2 pt

    # Opaque PAPER background rect (stroke="none")
    body.append(box(0.0, 0.0, W, H, fill=PAPER))

    # ── 1. Header block ──────────────────────────────────────────────────────
    body.append(text(mx, 18.8, DISPLAY_TITLE, size=10.6, weight="bold", fill=INK, anchor="start"))
    body.append(text(mx, 31.0, DISPLAY_SUBTITLE, size=8.1, fill=GRAY_DARK, anchor="start"))

    # Top-right dashed status ribbon
    rib_w, rib_h = 86.4, 20.0
    rib_x = right - rib_w  # 274.8 pt
    rib_y = 8.8
    body.append(box(rib_x, rib_y, rib_w, rib_h, fill=PAPER, stroke=ACCENT, sw=1.15, rx=2.0, dash="4.0,2.2"))
    body.append(glyph_diamond(rib_x + 8.8, rib_y + rib_h / 2.0, rx=3.3, ry=3.3, stroke=ACCENT, sw=1.05))
    body.append(
        text(
            rib_x + 15.8,
            rib_y + 12.7,
            "Pilot: Fig. 17-5",
            size=8.0,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )

    body.append(line(mx, 38.4, right, 38.4, stroke=INK, sw=1.25))

    # ── 2. Decomposition trigger strip ───────────────────────────────────────
    # Aligned over the 4-column matrix horizontal center (6.0 .. 343.0 -> 174.5)
    m_x = mx
    col_widths = (78.0, 88.0, 75.0, 96.0)
    c1 = m_x                        # 6.0   .. 84.0  Claim
    c2 = c1 + col_widths[0]         # 84.0  .. 172.0 Question and test
    c3 = c2 + col_widths[1]         # 172.0 .. 247.0 Measure
    c4 = c3 + col_widths[2]         # 247.0 .. 343.0 Status (Dec 2026)
    m_right = c4 + col_widths[3]    # 343.0
    m_w = m_right - m_x             # 337.0
    m_mid = (m_x + m_right) / 2.0   # 174.5

    trig_w, trig_h = 198.0, 21.0
    trig_x = m_mid - trig_w / 2.0   # 75.5 .. 273.5
    trig_y = 45.4
    trig_sw = 1.05
    body.append(box(trig_x, trig_y, trig_w, trig_h, fill=TINT, stroke=INK, sw=trig_sw))
    body.append(box(trig_x + 0.4, trig_y + 0.4, 3.4, trig_h - 0.8, fill=INK))
    body.append(
        mixed_text(
            m_mid + 1.4,
            trig_y + 13.3,
            [
                ("Bundled phrase:", "bold", "normal", INK, 0.0),
                ("the model just solved it", "normal", "italic", INK, 2.8),
            ],
            size=8.3,
            anchor="middle",
        )
    )

    # Downward arrow from trigger box into matrix header bar (bare shaft = 13.4 pt)
    hdr_y = 86.8
    hdr_h = 19.5
    arr1_start = trig_y + trig_h + trig_sw / 2.0 + CLEAR  # 67.78
    arr1_tip = hdr_y - CLEAR                               # 85.95
    body.extend(arrow_down(m_mid, arr1_start, arr1_tip, color=INK, sw=1.15))
    body.append(
        text(
            m_mid + 8.5,
            (arr1_start + arr1_tip) / 2.0 + 2.6,
            "Separate into three independent gates",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    # ── 3. Main three-gate evidence matrix ───────────────────────────────────
    body.append(box(m_x, hdr_y, m_w, hdr_h, fill=INK))
    for cx_div in (c2, c3, c4):
        body.append(line(cx_div, hdr_y + 3.2, cx_div, hdr_y + hdr_h - 3.2, stroke=GRAY_DARK, sw=0.85))
    hdr_base = hdr_y + 12.6
    body.append(text(c1 + 6.0, hdr_base, "Claim", size=8.2, weight="bold", fill=PAPER, anchor="start"))
    body.append(text(c2 + 5.5, hdr_base, "Question and test", size=8.2, weight="bold", fill=PAPER, anchor="start"))
    body.append(text(c3 + 5.2, hdr_base, "Measure", size=8.2, weight="bold", fill=PAPER, anchor="start"))
    body.append(text(c4 + col_widths[3] / 2.0, hdr_base, "Status (Dec 2026)", size=8.2, weight="bold", fill=PAPER, anchor="middle"))

    row_h = 54.0
    row_gap = 13.5
    row_ys = [
        hdr_y + hdr_h + 5.5,                        # Row 1: 111.8 .. 165.8 (mid 138.8)
        hdr_y + hdr_h + 5.5 + (row_h + row_gap),    # Row 2: 179.3 .. 233.3 (mid 206.3)
        hdr_y + hdr_h + 5.5 + 2 * (row_h + row_gap),  # Row 3: 246.8 .. 300.8 (mid 273.8)
    ]
    c4_cx = c4 + col_widths[3] / 2.0  # 295.0
    pill_w, pill_h = 87.6, 19.6
    pill_x = c4_cx - pill_w / 2.0     # 251.2

    # Common vertical offsets inside each 54.0 pt row card
    q1_dy, q2_dy = 15.8, 25.1
    d1_dy, d2_dy = 37.8, 47.0

    rows = [
        {
            "num": "1",
            "title": ("One-pass", "delivery"),
            "gloss": ("Arrives in one", "forward pass"),
            "question": ("Emitted executable", "before feedback?"),
            "test": ("Hash first bytes prior", "to eval; zero retries."),
            "measure": ("Latency and", "build pass"),
            "measure_sub": ("Compile result;", "failures retained"),
            "pill_label": f"Pilot track A{DAGGER}",
            "status_sub": (f"Author manuscript{DAGGER}", "Delivery track only"),
            "kind": "track_a",
        },
        {
            "num": "2",
            "title": ("Constructive", "novelty"),
            "gloss": ("New, not picked", "from a catalog"),
            "question": ("Outside closed", "recipe inventory?"),
            "test": ("Test vs. retrieval and", "algorithm selection."),
            "measure": ("Edit or AST", "distance"),
            "measure_sub": ("Gap beyond closed", "recipe inventory"),
            "pill_label": "Open: not tested",
            "status_sub": ("No novelty check", "recorded in tracks"),
            "kind": "open",
        },
        {
            "num": "3",
            "title": ("Held-out", "utility"),
            "gloss": ("Useful on unseen", "task families"),
            "question": ("Beats baselines on", "unseen family?"),
            "test": ("Same budget vs. loop,", "best-of-k, and human."),
            "measure": ("Margin vs.", "control"),
            "measure_sub": ("Full denominator;", "declared budget"),
            "pill_label": f"Separate pilot B{DAGGER}",
            "status_sub": ("Different design and", f"related manuscript{DAGGER}"),
            "kind": "track_b",
        },
    ]

    for ry, row in zip(row_ys, rows):
        kind = row["kind"]

        # Base white card backdrop
        body.append(box(m_x, ry, m_w, row_h, fill=PAPER))

        # Status column B&W-distinct cell background
        if kind == "track_a":
            body.append(box(c4, ry + 0.6, col_widths[3] - 0.6, row_h - 1.2, fill=TINT))
        elif kind == "track_b":
            body.extend(
                diagonal_hatch(
                    c4,
                    ry,
                    col_widths[3],
                    row_h,
                    step=5.2,
                    sw=0.85,
                    color=GRAY_LIGHT,
                    inset=0.9,
                    upward=True,
                )
            )

        # Internal column dividers (stop cleanly inside top/bottom borders)
        for cx_div in (c2, c3, c4):
            body.append(line(cx_div, ry + 0.8, cx_div, ry + row_h - 0.8, stroke=GRAY_LIGHT, sw=0.85))

        # Row card outer frame + left rail (redundant B&W encoding)
        if kind == "track_a":
            body.append(box(m_x, ry, m_w, row_h, fill="none", stroke=INK, sw=1.05))
            body.append(box(m_x + 0.4, ry + 0.4, 3.4, row_h - 0.8, fill=INK))
        elif kind == "open":
            body.append(box(m_x, ry, m_w, row_h, fill="none", stroke=GRAY_DARK, sw=1.00, dash="4.2,2.4"))
        else:
            # White-notched accent left rail (distinct from Row 1 solid black rail in grayscale)
            body.append(box(m_x + 0.4, ry + 0.6, 3.4, row_h - 1.2, fill=ACCENT))
            ny = ry + 6.5
            while ny < ry + row_h - 4.0:
                body.append(box(m_x + 0.4, ny, 3.4, 2.2, fill=PAPER))
                ny += 7.2
            body.append(box(m_x, ry, m_w, row_h, fill="none", stroke=INK, sw=1.15, dash="2.0,2.0"))

        # Col 1: Numbered circular badge + bold claim title + italic beat gloss
        bx, by, br = c1 + 12.2, ry + 18.8, 5.6
        if kind == "track_a":
            body.append(circle(bx, by, br, fill=INK))
            body.append(text(bx, by + 2.7, row["num"], size=8.0, weight="bold", fill=PAPER, anchor="middle"))
        elif kind == "open":
            body.append(circle(bx, by, br, fill=PAPER, stroke=INK, sw=1.10))
            body.append(text(bx, by + 2.7, row["num"], size=8.0, weight="bold", fill=INK, anchor="middle"))
        else:
            body.append(circle(bx, by, br, fill=ACCENT, stroke=INK, sw=0.95))
            body.append(text(bx, by + 2.7, row["num"], size=8.0, weight="bold", fill=PAPER, anchor="middle"))

        t1, t2 = row["title"]
        g1, g2 = row["gloss"]
        body.append(text(c1 + 21.0, ry + q1_dy, t1, size=8.2, weight="bold", fill=INK, anchor="start"))
        body.append(text(c1 + 21.0, ry + q2_dy, t2, size=8.2, weight="bold", fill=INK, anchor="start"))
        body.append(text(c1 + 7.5, ry + d1_dy, g1, size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))
        body.append(text(c1 + 7.5, ry + d2_dy, g2, size=8.0, style="italic", fill=GRAY_DARK, anchor="start"))

        # Col 2: Bold question + test detail
        q1, q2 = row["question"]
        s1, s2 = row["test"]
        body.append(text(c2 + 5.5, ry + q1_dy, q1, size=8.0, weight="bold", fill=INK, anchor="start"))
        body.append(text(c2 + 5.5, ry + q2_dy, q2, size=8.0, weight="bold", fill=INK, anchor="start"))
        body.append(text(c2 + 5.5, ry + d1_dy, s1, size=8.0, fill=GRAY_DARK, anchor="start"))
        body.append(text(c2 + 5.5, ry + d2_dy, s2, size=8.0, fill=GRAY_DARK, anchor="start"))

        # Col 3: Primary measure (2-line bold rhythm matching Cols 1 and 2) + scope detail
        m1, m2 = row["measure"]
        ms1, ms2 = row["measure_sub"]
        body.append(text(c3 + 5.5, ry + q1_dy, m1, size=8.0, weight="bold", fill=INK, anchor="start"))
        body.append(text(c3 + 5.5, ry + q2_dy, m2, size=8.0, weight="bold", fill=INK, anchor="start"))
        body.append(text(c3 + 5.5, ry + d1_dy, ms1, size=8.0, fill=GRAY_DARK, anchor="start"))
        body.append(text(c3 + 5.5, ry + d2_dy, ms2, size=8.0, fill=GRAY_DARK, anchor="start"))

        # Col 4: B&W-distinct status badge pill + two-line source/track qualifier
        py = ry + 7.6
        p_mid = py + pill_h / 2.0
        st1, st2 = row["status_sub"]
        if kind == "track_a":
            body.append(box(pill_x, py, pill_w, pill_h, fill=GRAY_LIGHT, stroke=INK, sw=1.05, rx=2.0))
            body.append(box(pill_x + 6.0, p_mid - 2.8, 5.6, 5.6, fill=INK))
            body.append(
                text(pill_x + 15.8, p_mid + 2.7, row["pill_label"], size=8.0, weight="bold", fill=INK, anchor="start")
            )
        elif kind == "open":
            body.append(box(pill_x, py, pill_w, pill_h, fill=PAPER, stroke=GRAY_DARK, sw=1.00, rx=2.0, dash="3.6,2.2"))
            body.append(circle(pill_x + 8.6, p_mid, 2.8, fill=PAPER, stroke=INK, sw=1.05))
            body.append(
                text(pill_x + 15.2, p_mid + 2.7, row["pill_label"], size=8.0, weight="bold", fill=INK, anchor="start")
            )
        else:
            body.append(box(pill_x, py, pill_w, pill_h, fill=PAPER, stroke=INK, sw=1.15, rx=2.0, dash="2.0,2.0"))
            body.append(glyph_triangle_up(pill_x + 8.3, p_mid + 0.2, half_w=3.3, half_h=2.85, fill=ACCENT, stroke=INK, sw=0.85))
            body.append(
                text(pill_x + 14.5, p_mid + 2.7, row["pill_label"], size=8.0, weight="bold", fill=INK, anchor="start")
            )
            # Crisp opaque white knockout box so track qualifier stays high-contrast over hatch
            body.append(box(c4 + 5.0, ry + 29.8, col_widths[3] - 10.0, 20.6, fill=PAPER, rx=1.5))

        body.append(text(c4_cx, ry + d1_dy, st1, size=8.0, fill=GRAY_DARK, anchor="middle"))
        body.append(text(c4_cx, ry + d2_dy, st2, size=8.0, fill=GRAY_DARK, anchor="middle"))

    # Discontinuity indicators between Status cells (showing separate unlinked evidence tracks)
    gap12_mid = (row_ys[0] + row_h + row_ys[1]) / 2.0  # 172.55
    gap23_mid = (row_ys[1] + row_h + row_ys[2]) / 2.0  # 240.05
    body.extend(unlinked_separator(c4, m_right, gap12_mid, "not linked"))
    body.extend(unlinked_separator(c4, m_right, gap23_mid, "not linked"))

    # Right-margin heavy joint-requirement bracket joining all three rows into Joint Banner
    brk_x0 = m_right + 2.4  # 1.8 pt clear of Row 3's 1.15 pt outer stroke ink
    brk_stem = 354.6        # circular + badge (r=5.6) stays within 349.0 .. 360.2 (< 361.2)
    row_mids = [ry + row_h / 2.0 for ry in row_ys]  # 138.8, 206.3, 273.8

    ban_y = 322.2
    ban_h = 38.0
    ban_outer_sw = 1.55
    arr2_tip = ban_y - ban_outer_sw / 2.0 - CLEAR  # 320.58
    arr2_base = arr2_tip - HEAD_LEN                # 315.58
    # Even strictly beneath Row 3's outer bottom ink (301.38), bare shaft is 14.20 pt >= 12.0 pt
    assert arr2_base - (row_ys[2] + row_h + 0.58) >= 12.0

    # Top and middle horizontal prongs, third prong, and continuous stem down to arrowhead
    body.append(
        path(
            f"M{brk_x0:.2f},{row_mids[0]:.2f} L{brk_stem:.2f},{row_mids[0]:.2f} "
            f"L{brk_stem:.2f},{arr2_base + SHAFT_TUCK:.2f}",
            stroke=ACCENT,
            sw=1.65,
        )
    )
    body.append(line(brk_x0, row_mids[1], brk_stem, row_mids[1], stroke=ACCENT, sw=1.65))
    body.append(line(brk_x0, row_mids[2], brk_stem, row_mids[2], stroke=ACCENT, sw=1.65))
    body.append(
        polygon(
            [(brk_stem - HEAD_HALF_W - 0.3, arr2_base), (brk_stem + HEAD_HALF_W + 0.3, arr2_base), (brk_stem, arr2_tip)],
            fill=ACCENT,
        )
    )
    body.extend(plus_junction(brk_stem, gap12_mid, r=5.6))
    body.extend(plus_junction(brk_stem, gap23_mid, r=5.6))

    body.append(
        text(
            brk_stem - 7.5,
            314.0,
            "All 3 required",
            size=8.0,
            weight="bold",
            fill=ACCENT,
            anchor="end",
        )
    )

    # ── 4. Focal Joint Claim Gate Banner ─────────────────────────────────────
    # Double border: outer dashed accent + white channel + inner solid ink
    bo_x = mx + ban_outer_sw / 2.0
    bo_w = cw - ban_outer_sw
    body.append(box(bo_x, ban_y, bo_w, ban_h, fill=PAPER, stroke=ACCENT, sw=ban_outer_sw, rx=2.5, dash="5.0,2.5"))
    inset_in = 2.8
    body.append(
        box(
            bo_x + inset_in,
            ban_y + inset_in,
            bo_w - 2 * inset_in,
            ban_h - 2 * inset_in,
            fill=PAPER,
            stroke=INK,
            sw=0.90,
            rx=1.2,
        )
    )

    # Left inverted badge ("1 + 2 + 3 / Same bytes")
    jb_x, jb_y, jb_w, jb_h = bo_x + 6.4, ban_y + 5.8, 54.0, ban_h - 11.6
    body.append(box(jb_x, jb_y, jb_w, jb_h, fill=ACCENT, stroke=INK, sw=0.95, rx=1.5))
    body.append(text(jb_x + jb_w / 2.0, jb_y + 10.7, "1 + 2 + 3", size=8.0, weight="bold", fill=PAPER, anchor="middle"))
    body.append(text(jb_x + jb_w / 2.0, jb_y + 20.5, "Same bytes", size=8.0, weight="bold", fill=PAPER, anchor="middle"))

    jtxt_x = jb_x + jb_w + 8.5
    body.append(
        text(
            jtxt_x,
            ban_y + 16.2,
            "Joint test on one committed artifact (4-arm pilot: Fig. 17-5)",
            size=8.4,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        text(
            jtxt_x,
            ban_y + 28.0,
            "Human arm and replay stay open; separate tracks never test the same bytes.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    # ── 5. Companion pairwise counterexample mini-matrix ─────────────────────
    sub_y = 378.2
    body.append(
        text(
            mx,
            sub_y,
            "Why passing two of three is not a single-shot solve",
            size=8.3,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        text(
            right,
            sub_y,
            "Pairwise counterexamples",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="end",
        )
    )

    t_y = 383.4
    th_h = 17.0
    tr_h = 16.5
    tt_h = 18.5
    t_h = th_h + 3 * tr_h + tt_h  # 85.0 pt (383.4 .. 468.4)

    tc1 = mx             # 6.0   .. 112.0  System pattern (106.0)
    tc2 = tc1 + 106.0    # 112.0 .. 162.0  1. One-pass (50.0)
    tc3 = tc2 + 50.0     # 162.0 .. 204.0  2. Novel (42.0)
    tc4 = tc3 + 42.0     # 204.0 .. 248.0  3. Useful (44.0)
    tc5 = tc4 + 44.0     # 248.0 .. 361.2  What is missing (113.2)

    body.append(box(mx, t_y, cw, t_h, fill=PAPER))
    body.append(box(mx, t_y, cw, th_h, fill=GRAY_LIGHT))
    target_y = t_y + th_h + 3 * tr_h
    body.append(box(mx, target_y, cw, tt_h, fill=TINT))

    # Subtle vertical grid dividers across body and header
    for vx in (tc2, tc3, tc4, tc5):
        body.append(line(vx, t_y + 0.5, vx, t_y + t_h - 0.5, stroke=GRAY_LIGHT, sw=0.85))
    # Darker header tick dividers so readable over GRAY_LIGHT strip
    for vx in (tc2, tc3, tc4, tc5):
        body.append(line(vx, t_y + 2.5, vx, t_y + th_h - 2.5, stroke=GRAY_DARK, sw=0.85))

    # Header labels
    th_base = t_y + 11.2
    body.append(text(tc1 + 6.0, th_base, "System pattern", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(text((tc2 + tc3) / 2.0, th_base, "1. One-pass", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text((tc3 + tc4) / 2.0, th_base, "2. Novel", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text((tc4 + tc5) / 2.0, th_base, "3. Useful", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text(tc5 + 6.0, th_base, "What is missing", size=8.0, weight="bold", fill=INK, anchor="start"))

    body.append(line(mx, t_y + th_h, right, t_y + th_h, stroke=INK, sw=0.90))

    counterexamples = [
        ("Algorithm selector", ("yes", "no", "yes"), "Picks from closed catalog"),
        ("Random emitted code", ("yes", "yes", "no"), "Fails held-out task gate"),
        ("Iterative agent loop", ("no", "yes", "yes"), "Uses multi-pass feedback"),
    ]
    flag_centers = ((tc2 + tc3) / 2.0, (tc3 + tc4) / 2.0, (tc4 + tc5) / 2.0)

    for idx, (label, flags, missing) in enumerate(counterexamples):
        ry = t_y + th_h + idx * tr_h
        rmid = ry + tr_h / 2.0
        if idx > 0:
            body.append(line(mx, ry, right, ry, stroke=GRAY_LIGHT, sw=0.85))
        body.append(text(tc1 + 6.0, rmid + 2.7, label, size=8.0, fill=INK, anchor="start"))
        for fcx, flag in zip(flag_centers, flags):
            body.extend(mark_check(fcx, rmid, r=4.4) if flag == "yes" else mark_cross(fcx, rmid, r=4.4))
        body.append(text(tc5 + 6.0, rmid + 2.7, missing, size=8.0, fill=GRAY_DARK, anchor="start"))

    # Focal target row (Single-shot solver E-7)
    body.append(line(mx, target_y, right, target_y, stroke=INK, sw=1.00))
    tmid = target_y + tt_h / 2.0
    body.append(text(tc1 + 6.0, tmid + 2.7, "Single-shot solver (E-7)", size=8.0, weight="bold", fill=INK, anchor="start"))
    for fcx in flag_centers:
        body.extend(mark_open_q(fcx, tmid, w=14.6, h=11.0))
    body.append(text(tc5 + 6.0, tmid + 2.7, "All 3 on same bytes (open)", size=8.0, weight="bold", fill=INK, anchor="start"))

    # Crisp outer frame of counterexample table
    body.append(box(mx, t_y, cw, t_h, fill="none", stroke=INK, sw=0.95))

    # ── 6. Two-row monochrome-safe legend and footer ─────────────────────────
    leg_rule_y = 475.6
    body.append(line(mx, leg_rule_y, right, leg_rule_y, stroke=GRAY_LIGHT, sw=0.85))

    # Legend row 1: status badge tracks
    l1_mid = 485.0
    sw_w, sw_h = 14.4, 9.8
    # Swatch A
    lx = mx
    body.append(box(lx, l1_mid - sw_h / 2.0, sw_w, sw_h, fill=GRAY_LIGHT, stroke=INK, sw=0.95, rx=1.4))
    body.append(box(lx + 4.8, l1_mid - 2.4, 4.8, 4.8, fill=INK))
    body.append(text(lx + sw_w + 3.8, l1_mid + 2.6, f"Solid / gray: pilot track A{DAGGER}", size=8.0, fill=INK, anchor="start"))

    # Swatch Open
    lx2 = 120.5
    body.append(box(lx2, l1_mid - sw_h / 2.0, sw_w, sw_h, fill=PAPER, stroke=GRAY_DARK, sw=0.95, rx=1.4, dash="3.0,1.8"))
    body.append(circle(lx2 + sw_w / 2.0, l1_mid, 2.35, fill=PAPER, stroke=INK, sw=0.90))
    body.append(text(lx2 + sw_w + 3.8, l1_mid + 2.6, "Dashed / white: open", size=8.0, fill=INK, anchor="start"))

    # Swatch B
    lx3 = 216.5
    body.append(box(lx3, l1_mid - sw_h / 2.0, sw_w, sw_h, fill=PAPER))
    body.extend(diagonal_hatch(lx3, l1_mid - sw_h / 2.0, sw_w, sw_h, step=5.0, sw=0.85, color=GRAY_LIGHT, inset=0.5))
    body.append(box(lx3, l1_mid - sw_h / 2.0, sw_w, sw_h, fill="none", stroke=INK, sw=1.05, rx=1.4, dash="1.8,1.8"))
    body.append(glyph_triangle_up(lx3 + sw_w / 2.0, l1_mid + 0.3, half_w=2.8, half_h=2.4, fill=ACCENT, stroke=INK, sw=0.85))
    body.append(text(lx3 + sw_w + 3.8, l1_mid + 2.6, f"Dotted / hatched: separate pilot B{DAGGER}", size=8.0, fill=INK, anchor="start"))

    # Legend row 2: counterexample symbols and unlinked separator (flush inside mx .. right)
    l2_mid = 497.6
    body.extend(mark_check(mx + 4.3, l2_mid, r=4.1))
    body.append(text(mx + 12.0, l2_mid + 2.6, "Claim met", size=8.0, fill=GRAY_DARK, anchor="start"))

    body.extend(mark_cross(71.5, l2_mid, r=4.1))
    body.append(text(79.2, l2_mid + 2.6, "Claim missing", size=8.0, fill=GRAY_DARK, anchor="start"))

    body.extend(mark_open_q(153.5, l2_mid, w=13.4, h=9.6))
    body.append(text(163.8, l2_mid + 2.6, "Untested jointly (E-7)", size=8.0, fill=GRAY_DARK, anchor="start"))

    body.append(line(255.0, l2_mid, 272.0, l2_mid, stroke=GRAY_DARK, sw=0.85, dash="3.0,2.2"))
    body.append(text(right, l2_mid + 2.6, "Unlinked evidence tracks", size=8.0, fill=GRAY_DARK, anchor="end"))

    # Footer row
    foot_y = 510.6
    body.append(
        text(
            mx,
            foot_y,
            f"{DAGGER}Unpublished author manuscripts, not yet replayed.",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(
        text(
            right,
            foot_y,
            "See the sources in the caption.",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="end",
        )
    )

    return svg(W, H, body, TITLE, ALT)


def main() -> int:
    out_dir = FIGURES / "ch17"
    out_dir.mkdir(parents=True, exist_ok=True)
    base = out_dir / SLUG
    src = base.with_name(base.name + ".src.svg")
    src_text = draw()
    assert "\u2014" not in src_text, "Em dash found in source SVG"
    assert not re.search(r"\b[RXL]-[A-Z0-9-]+\b", src_text), "Ledger ID leaked into source SVG"
    assert "<image" not in src_text.lower(), "Raster <image> found in source SVG"
    assert "<pattern" not in src_text.lower(), "SVG <pattern> found in source SVG"
    src.write_text(src_text, encoding="utf-8")
    finish(src)
    base.with_name(base.name + ".spec.md").write_text(
        SPEC.format(fig_id=FIG_ID, slug=SLUG, title=TITLE, caption=CAPTION, alt=ALT),
        encoding="utf-8",
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
