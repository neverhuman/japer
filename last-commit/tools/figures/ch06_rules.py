#!/usr/bin/env python3
"""Draw Figure 6-2: Where a rule can live.

Chapter 6 generic conceptual diagram (section 6.4.3, no empirical data) built
from records/ch06.plan.md (section 5 and section 12 rulings) using
tools/figures/theme.py:
- A vertical ladder of five numbered horizontal rungs, ordered bottom to top:
  1. A sentence in a document
  2. An editor or linter warning in the worker's checkout
  3. A hook or local test in the worker's checkout
  4. A required check in continuous integration, defined outside the worker's
     write path
  5. The merge decision
- A prominent horizontal enforcement line between rungs 3 and 4 carrying an
  inverted "Enforcement line" badge. A hook or local test stays below the line
  because a worker with a shell can skip or edit it.
- Two right-hand brackets separating the zones: rungs 1 to 3 labeled "The
  worker can skip or edit it" and rungs 4 to 5 labeled "Enforced against a
  worker".
- Exactly one upward arrow along the left side, labeled horizontally "Later in
  the change".
- Pure vector using theme.py palette only, horizontal sentence-case labels in
  Linux Biolinum O at >= 8.0 pt, every non-zero stroke-width >= 0.8 pt (above
  the 0.75 pt print floor), and redundant monochrome-safe encodings (solid vs
  dashed rung borders and rails, solid filled accent numeral tabs with white
  bold digits vs diagonally hatched tabs with hollow circular knockouts,
  tinted vs white card bodies, bold vs regular primary text, and solid bracket
  with filled square vs dashed bracket with hollow circle).

    python3 tools/figures/ch06_rules.py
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

FIG_ID = "fig-06-2"
TITLE = "Where a rule can live"
SUBTITLE = "Five rungs from a document to the merge decision, split by enforcement"
CAPTION = (
    "Figure 6-2. Five places a rule can live, from a sentence in a document to "
    "the merge decision, marked by whether a worker can skip or edit each."
)
PURPOSE = (
    "Show the five enforcement layers where a rule can live, from documentation "
    "to the merge decision, making clear the line between the three rungs inside "
    "the worker's checkout that a worker can skip or edit and the two rungs "
    "enforced against a worker."
)
SEE = (
    "A rule binds a worker only on a rung the worker cannot skip or edit, so a "
    "rule caught early in the checkout also needs a backstop above the line."
)
# No double quotes or braces inside Alt text.
ALT = (
    "A vertical ladder of five rungs numbered 1 at the bottom to 5 at the top, "
    "with one upward arrow along the left side labeled later in the change. "
    "Below a heavy horizontal enforcement line, rungs 1 to 3 represent layers "
    "inside the worker's reach and use dashed borders, white card bodies, "
    "diagonally hatched left numeral tabs with hollow circular knockouts, and "
    "dashed vertical ladder rails: rung 1 is a sentence in a document; rung 2 "
    "is an editor or linter warning in the worker's checkout; and rung 3 is a "
    "hook or local test in the worker's checkout. A dashed bracket with a "
    "hollow circle beside the bottom three rungs reads The worker can skip or "
    "edit it. Above the enforcement line, rungs 4 and 5 use heavy solid borders, "
    "tinted card bodies, solid teal left numeral tabs with bold white digits, "
    "bold titles, and solid vertical ladder rails: rung 4 is a required check "
    "in continuous integration, defined outside the worker's write path; and "
    "rung 5 is the merge decision. A heavy solid bracket with a filled square "
    "beside the top two rungs reads Enforced against a worker. A horizontal "
    "legend below the ladder matches both rung encodings, and a one-line footer "
    "notes that this is a generic diagram with no data and that a rule caught "
    "early in the checkout also needs a backstop above the line."
)

SPEC = """# Figure 6-2: {title}

- **Figure ID:** `fig-06-2`
- **Title:** {title}
- **Kind:** Diagram, generic, no data; a vertical ladder of five rungs (`docs/04-format.md`, Figures)
- **Section:** 6.4.3 (*Every Rule Is a Linter, a Test, or a Hook*)
- **Purpose:** {purpose}
- **Data:** None (illustrative, generic conceptual diagram with no empirical data; `records/ch06.plan.md`, section 5)
- **Elements:**
  - Header with title (`Where a rule can live`), one-line subtitle noting five rungs from a document to the merge decision split by enforcement, and a horizontal rule, followed by quiet horizontal column labels (`Rung (bottom to top)` and `Enforcement`).
  - One unbroken vertical upward arrow along the left side spanning from the base of rung 1 to the top of rung 5, grounded by a short horizontal foot tick and labeled horizontally `Later in the change`.
  - Five equal-width, equal-height horizontal rung cards arranged in a centered vertical ladder joined by twin vertical side rails, ordered bottom to top: (1) `A sentence in a document`; (2) `An editor or linter warning` / `in the worker's checkout`; (3) `A hook or local test` / `in the worker's checkout`; (4) `A required check in continuous integration` / `defined outside the worker's write path`; and (5) `The merge decision`.
  - A bold solid horizontal enforcement line (`1.7 pt`) crossing the wider gap between rung 3 and rung 4 and separating the two right-hand bracket zones, centered with an inverted dark badge reading `Enforcement line`.
  - Two right-hand horizontal-tick brackets: a dashed bracket (`1.0 pt`) carrying a hollow circle centered beside rungs 1 to 3 labeled `The worker can skip or edit it`, and a heavy solid accent bracket (`1.45 pt`) carrying a filled square centered beside rungs 4 to 5 labeled `Enforced against a worker`.
  - Redundant monochrome-safe styling distinguishing enforced rungs (4–5: solid `1.35 pt` dark border, tinted interior, solid accent left numeral tab with bold white digits, bold primary text, solid `1.45 pt` ladder rails) from skippable or editable rungs (1–3: dashed `0.95 pt` gray border, white interior, pure-vector diagonally hatched left numeral tab with `step = 5.2 pt` and `sw = 0.8 pt` behind an opaque circular knockout holding regular digits, regular primary text, dashed `1.0 pt` ladder rails stopped cleanly short of the enforcement line).
  - Compact single-row legend depicting both miniature rung frames alongside a one-line footer stating that the diagram is generic with no data and that a rule caught early in the checkout also needs a backstop above the line. Every text label is horizontal, sentence-case, and set in `Linux Biolinum O` at `>= 8.0 pt`; every non-zero stroke is `>= 0.8 pt`; zero raster images are used.
- **The one thing to see:** {see}
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch06_rules.py`. Do not redraw or relabel; change the generator.
"""

# Ordered bottom (index 0, rung 1) to top (index 4, rung 5).
# Fields: (number, primary_line, qualifier_line, enforced)
RUNGS: list[tuple[str, str, str, bool]] = [
    ("1", "A sentence in a document", "", False),
    ("2", "An editor or linter warning", "in the worker’s checkout", False),
    ("3", "A hook or local test", "in the worker’s checkout", False),
    (
        "4",
        "A required check in continuous integration",
        "defined outside the worker’s write path",
        True,
    ),
    ("5", "The merge decision", "", True),
]


def clip_diag_hatch(
    x: float,
    y: float,
    w: float,
    h: float,
    step: float = 5.2,
    stroke: str = GRAY_LIGHT,
    sw: float = 0.8,
    pad: float = 0.4,
) -> list[str]:
    """Emit analytically clipped 45-degree (/) vector hatch lines inside a rect."""
    ix, iy = x + pad, y + pad
    iw, ih = w - 2.0 * pad, h - 2.0 * pad
    out: list[str] = []
    if iw <= 0.5 or ih <= 0.5:
        return out
    c = step * 0.55
    while c < iw + ih:
        x1 = max(0.0, c - ih)
        y1 = c - x1
        x2 = min(iw, c)
        y2 = c - x2
        if abs(x2 - x1) > 0.25 or abs(y2 - y1) > 0.25:
            out.append(line(ix + x1, iy + y1, ix + x2, iy + y2, stroke=stroke, sw=sw))
        c += step
    return out


def circle(cx: float, cy: float, r: float, fill: str, stroke: str, sw: float) -> str:
    return (
        f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
    )


def right_bracket(
    x_tip: float,
    x_spine: float,
    y_top: float,
    y_bot: float,
    stroke: str,
    sw: float,
    dash: str = "",
) -> str:
    d = (
        f"M{x_tip:.2f},{y_top:.2f} "
        f"L{x_spine:.2f},{y_top:.2f} "
        f"L{x_spine:.2f},{y_bot:.2f} "
        f"L{x_tip:.2f},{y_bot:.2f}"
    )
    return path(d, stroke=stroke, sw=sw, dash=dash)


def draw_legend_swatch(x: float, y: float, w: float, h: float, enforced: bool) -> list[str]:
    """Render a miniature rung-card swatch matching the diagram's dual encoding."""
    tab_w = 7.0
    elems: list[str] = []
    if enforced:
        elems.append(rect(x, y, w, h, fill=TINT, stroke="none", sw=0))
        elems.append(rect(x, y, tab_w, h, fill=ACCENT, stroke="none", sw=0))
        elems.append(line(x + tab_w, y, x + tab_w, y + h, stroke=INK, sw=0.8))
        elems.append(rect(x, y, w, h, fill="none", stroke=INK, sw=1.2))
    else:
        elems.append(rect(x, y, w, h, fill=PAPER, stroke="none", sw=0))
        elems.extend(clip_diag_hatch(x, y, tab_w, h, step=5.0, stroke=GRAY_DARK, sw=0.8, pad=0.5))
        elems.append(line(x + tab_w, y, x + tab_w, y + h, stroke=GRAY_DARK, sw=0.8))
        elems.append(rect(x, y, w, h, fill="none", stroke=GRAY_DARK, sw=0.9, dash="3.0,1.8"))
    return elems


def draw() -> str:
    W = TEXT_WIDTH_IN * PT_PER_IN  # 367.2 pt (5.10 in)
    H = 362.0  # <= 555.0 pt; leaves ample room on a 7 x 10 in page for caption
    mx = 6.0
    right = W - mx  # 361.2 pt

    # Horizontal grid: ladder centered optically on W / 2 = 183.6 pt.
    arrow_x = 59.0
    arrow_lbl_x = arrow_x - 6.5  # 52.5 pt; right-aligned horizontal label

    card_x = 73.0
    card_w = 220.0
    card_right = card_x + card_w  # 293.0 pt; midpoint 183.0 pt
    card_cx = card_x + card_w / 2.0
    tab_w = 23.0
    text_x = card_x + tab_w + 9.0  # 105.0 pt; 188.0 pt to right card border

    rail_l = card_x + tab_w / 2.0  # 84.5 pt; aligned with left numeral tab
    rail_r = card_right - tab_w / 2.0  # 281.5 pt; mirrored on the right side

    div_x0 = arrow_x + 7.5  # 66.5 pt; clear of upward arrow shaft & head
    div_x1 = right  # 361.2 pt; separates upper and lower right-hand brackets

    brk_tip_x = card_right + 6.5  # 299.5 pt
    brk_spine_x = brk_tip_x + 6.0  # 305.5 pt
    brk_lbl_x = brk_spine_x + 8.0  # 313.5 pt; 47.7 pt to right margin

    # Vertical geometry (ordered bottom to top in RUNGS, placed top to bottom on canvas).
    rung_h = 35.0
    rung_gap = 12.0
    div_gap = 34.0

    y_r5 = 56.0
    y_r4 = y_r5 + rung_h + rung_gap  # 103.0
    y_div = y_r4 + rung_h + div_gap / 2.0  # 155.0
    y_r3 = y_r4 + rung_h + div_gap  # 172.0
    y_r2 = y_r3 + rung_h + rung_gap  # 219.0
    y_r1 = y_r2 + rung_h + rung_gap  # 266.0
    ys = [y_r1, y_r2, y_r3, y_r4, y_r5]

    y_top_span = y_r5  # 56.0
    y_bot_span = y_r1 + rung_h  # 301.0

    body: list[str] = [rect(0, 0, W, H, fill=PAPER, stroke="none", sw=0)]

    # ── Header ───────────────────────────────────────────────────────────────
    body.append(text(mx, 16.5, TITLE, size=10.5, weight="bold", fill=INK, anchor="start"))
    body.append(text(mx, 28.5, SUBTITLE, size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(line(mx, 35.5, right, 35.5, stroke=INK, sw=0.8))

    # Quiet horizontal column headers.
    body.append(text(card_x, 49.0, "Rung (bottom to top)", size=8.0, weight="bold", fill=GRAY_DARK, anchor="start"))
    body.append(text(brk_spine_x - 2.0, 49.0, "Enforcement", size=8.0, weight="bold", fill=GRAY_DARK, anchor="start"))

    # ── Single upward arrow on the left ("Later in the change") ──────────────
    # Horizontal foot tick anchors the base of the ladder span cleanly.
    body.append(line(arrow_x - 3.6, y_bot_span, arrow_x + 3.6, y_bot_span, stroke=INK, sw=1.0))
    # markerWidth=7 with refX=9 puts the arrowhead tip 0.7 pt past y2.
    body.append(line(arrow_x, y_bot_span, arrow_x, y_top_span + 0.7, stroke=INK, sw=1.15, marker="arrow"))
    arrow_mid_y = (y_top_span + y_bot_span) / 2.0  # 178.5 pt
    body.append(text(arrow_lbl_x, arrow_mid_y - 2.6, "Later in", size=8.0, style="italic", fill=INK, anchor="end"))
    body.append(text(arrow_lbl_x, arrow_mid_y + 7.6, "the change", size=8.0, style="italic", fill=INK, anchor="end"))

    # ── Vertical ladder side rails (stiles) connecting consecutive rungs ─────
    # Solid rails connect enforced rungs (4 and 5) and seat on the enforcement line.
    for rx in (rail_l, rail_r):
        body.append(line(rx, y_r5 + rung_h, rx, y_r4, stroke=INK, sw=1.45))
        body.append(line(rx, y_r4 + rung_h, rx, y_div - 0.85, stroke=INK, sw=1.45))
        # Dashed rails link skippable/editable rungs (1 to 3) and stop short of the line.
        body.append(line(rx, y_div + 2.4, rx, y_r3, stroke=GRAY_DARK, sw=1.0, dash="2.8,2.2"))
        body.append(line(rx, y_r3 + rung_h, rx, y_r2, stroke=GRAY_DARK, sw=1.0, dash="2.8,2.2"))
        body.append(line(rx, y_r2 + rung_h, rx, y_r1, stroke=GRAY_DARK, sw=1.0, dash="2.8,2.2"))

    # ── Horizontal enforcement line between rung 3 and rung 4 ────────────────
    body.append(line(div_x0, y_div, div_x1, y_div, stroke=INK, sw=1.7))
    badge_w = 84.0
    badge_h = 15.0
    body.append(
        rect(
            card_cx - badge_w / 2.0,
            y_div - badge_h / 2.0,
            badge_w,
            badge_h,
            fill=INK,
            stroke=INK,
            sw=0.8,
            rx=2.0,
        )
    )
    body.append(text(card_cx, y_div + 2.75, "Enforcement line", size=8.0, weight="bold", fill=PAPER, anchor="middle"))

    # ── Five ladder rungs (bottom to top) ────────────────────────────────────
    for (num, primary, qualifier, enforced), y in zip(RUNGS, ys):
        yc = y + rung_h / 2.0
        tab_cx = card_x + tab_w / 2.0

        if enforced:
            body.append(rect(card_x, y, card_w, rung_h, fill=TINT, stroke="none", sw=0))
            body.append(rect(card_x, y, tab_w, rung_h, fill=ACCENT, stroke="none", sw=0))
            body.append(line(card_x + tab_w, y, card_x + tab_w, y + rung_h, stroke=INK, sw=0.85))
            body.append(rect(card_x, y, card_w, rung_h, fill="none", stroke=INK, sw=1.35))
            body.append(text(tab_cx, yc + 3.2, num, size=9.2, weight="bold", fill=PAPER, anchor="middle"))
            if qualifier:
                body.append(text(text_x, y + 14.3, primary, size=8.4, weight="bold", fill=INK, anchor="start"))
                body.append(text(text_x, y + 25.3, qualifier, size=8.0, fill=GRAY_DARK, anchor="start"))
            else:
                body.append(text(text_x, yc + 3.0, primary, size=8.5, weight="bold", fill=INK, anchor="start"))
        else:
            body.append(rect(card_x, y, card_w, rung_h, fill=PAPER, stroke="none", sw=0))
            body.extend(clip_diag_hatch(card_x, y, tab_w, rung_h, step=5.2, stroke=GRAY_LIGHT, sw=0.8, pad=0.6))
            body.append(line(card_x + tab_w, y, card_x + tab_w, y + rung_h, stroke=GRAY_DARK, sw=0.8, dash="3.0,2.2"))
            body.append(rect(card_x, y, card_w, rung_h, fill="none", stroke=GRAY_DARK, sw=0.95, dash="4.4,2.6"))
            # Opaque circular knockout keeps the numeral crisp over the diagonal hatching.
            body.append(circle(tab_cx, yc, 6.4, fill=PAPER, stroke=GRAY_DARK, sw=0.85))
            body.append(text(tab_cx, yc + 2.9, num, size=8.6, fill=INK, anchor="middle"))
            if qualifier:
                body.append(text(text_x, y + 14.3, primary, size=8.5, fill=INK, anchor="start"))
                body.append(text(text_x, y + 25.3, qualifier, size=8.0, fill=GRAY_DARK, anchor="start"))
            else:
                body.append(text(text_x, yc + 2.95, primary, size=8.5, fill=INK, anchor="start"))

    # ── Right-hand enforcement zone brackets ─────────────────────────────────
    # Top two rungs: enforced against a worker.
    top_y0 = y_r5 + 0.8
    top_y1 = y_r4 + rung_h - 0.8
    top_mid = (top_y0 + top_y1) / 2.0  # 97.0 pt
    body.append(right_bracket(brk_tip_x, brk_spine_x, top_y0, top_y1, stroke=ACCENT, sw=1.45))
    sq = 6.2
    body.append(rect(brk_spine_x - sq / 2.0, top_mid - sq / 2.0, sq, sq, fill=ACCENT, stroke=INK, sw=0.85))
    for offset, chunk in ((-10.2, "Enforced"), (0.0, "against a"), (10.2, "worker")):
        body.append(text(brk_lbl_x, top_mid + 2.7 + offset, chunk, size=8.2, weight="bold", fill=INK, anchor="start"))

    # Bottom three rungs: the worker can skip or edit it.
    bot_y0 = y_r3 + 0.8
    bot_y1 = y_r1 + rung_h - 0.8
    bot_mid = (bot_y0 + bot_y1) / 2.0  # 236.5 pt
    body.append(right_bracket(brk_tip_x, brk_spine_x, bot_y0, bot_y1, stroke=GRAY_DARK, sw=1.0, dash="3.4,2.2"))
    body.append(circle(brk_spine_x, bot_mid, 3.3, fill=PAPER, stroke=GRAY_DARK, sw=1.0))
    for offset, chunk in ((-10.2, "The worker"), (0.0, "can skip"), (10.2, "or edit it")):
        body.append(text(brk_lbl_x, bot_mid + 2.7 + offset, chunk, size=8.2, fill=INK, anchor="start"))

    # ── Legend and single-line scope note ────────────────────────────────────
    leg_rule_y = y_bot_span + 15.0  # 316.0 pt
    body.append(line(mx, leg_rule_y, right, leg_rule_y, stroke=GRAY_LIGHT, sw=0.8))

    sw_y = leg_rule_y + 9.0  # 325.0 pt
    sw_w, sw_h = 18.0, 10.0
    leg_lbl_y = sw_y + 7.8

    lx1 = mx
    body.extend(draw_legend_swatch(lx1, sw_y, sw_w, sw_h, enforced=True))
    body.append(
        text(
            lx1 + sw_w + 5.5,
            leg_lbl_y,
            "Solid frame, filled tab: enforced (rungs 4–5)",
            size=8.0,
            fill=INK,
            anchor="start",
        )
    )

    lx2 = 186.0
    body.extend(draw_legend_swatch(lx2, sw_y, sw_w, sw_h, enforced=False))
    body.append(
        text(
            lx2 + sw_w + 5.5,
            leg_lbl_y,
            "Dashed frame, hatched tab: skip or edit (1–3)",
            size=8.0,
            fill=INK,
            anchor="start",
        )
    )

    body.append(
        text(
            mx,
            leg_lbl_y + 18.0,
            "Generic diagram (no data). A rule caught early in the checkout also needs a backstop above the line.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    return svg(W, H, body, TITLE, ALT)


def main() -> int:
    assert '"' not in ALT and "{" not in ALT and "}" not in ALT, "ALT must not contain double quotes or braces"
    dest = FIGURES / "ch06" / "fig-06-2-where-a-rule-lives"
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    src.write_text(draw(), encoding="utf-8")
    finish(src)
    dest.with_name(dest.name + ".spec.md").write_text(
        SPEC.format(title=TITLE, purpose=PURPOSE, see=SEE, caption=CAPTION, alt=ALT),
        encoding="utf-8",
    )
    print(f"ch06_rules: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
