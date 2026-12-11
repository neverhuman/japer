#!/usr/bin/env python3
"""Draw Figure 13-5: The tuning ladder, ranking six places to keep a lesson.

Chapter 13 signature exhibit (Section 13.9, s09-six-places-to-keep-a-lesson.md)
built using tools/figures/theme.py:
- Six ascending horizontal rung cards arranged bottom-to-top from Rung 1 (Memory)
  to Rung 6 (The solver), reusing Chapter 2 Figure 2-3's exact six place names and
  ranking them qualitatively from lowest to highest change cost:
  - Rung 6: The solver (Ch. 15-17) -- Cost 4/4 Highest, Speed 0/4 Slowest,
    Reversibility 2/4 Low-med, Rights: Eval + search IP.
  - Rung 5: The weights (Ch. 14) -- Cost 3/4 High, Speed 1/4 Slow,
    Reversibility 1/4 Swap checkpoint, Rights: Licensed training data.
  - Dashed horizontal re-qualification threshold between Rungs 4 and 5, broken by
    an opaque PAPER knockout pill separating model/solver changes above from
    context, harness, and repo rungs below.
  - Rung 4: The canon (Ch. 6) -- Cost 2/4 Moderate, Speed 2/4 Medium,
    Reversibility 3/4 Rule revert, Rights: Repo governance.
  - Rung 3: The harness (Ch. 9) -- Cost 2/4 Low-mod, Speed 3/4 Fast-med,
    Reversibility 3/4 Code/config rollback, Rights: Repo write access.
  - Rung 2: Skills -- Cost 1/4 Low, Speed 4/4 Fast,
    Reversibility 4/4 Delete or pin file, Rights: Internal procedure.
  - Rung 1: Memory (inverted Start here pill badge) -- Cost 0/4 Lowest,
    Speed 4/4 Immediate, Reversibility 4/4 Delete entry, Rights: Scoped session/team.
- Framed by two distinct upward vector rails (all labels horizontal, sentence case):
  - Left rail: solid 1.65 pt ACCENT spine with perpendicular rung pegs anchored to
    a Start at bottom pill and pointing up to the Escalation rule banner.
  - Right rail: continuous dashed 1.35 pt INK shaft anchored to a Lowest reach
    (next run) pill and pointing up to the Blast radius of a wrong lesson rises banner.
- Five-step Harvey-ball circle meters drawn strictly as native SVG circle/arc sector
  paths (never Unicode glyphs), paired inline with exact 0/4-4/4 numerals and direct
  qualitative descriptors beneath so meaning never depends on color alone.
- Two-row monochrome-safe legend (5-step meter scale and 4 matched rung tier swatches)
  above a two-line qualitative footer note.

Qualitative ordinal diagram (Data: none; zero fabricated dollars, hours, or lifts).
Complies with Amazon KDP paperback print rules (367.2 pt width, 533.0 pt height,
pure vector, zero rasters, Linux Biolinum O >= 8.0 pt everywhere, every non-zero
stroke >= 0.85 pt, zero em dashes in SVG source or visible text, and redundant
non-color encodings for grayscale print).
"""

from __future__ import annotations

import math
import sys
from dataclasses import dataclass
from pathlib import Path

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
    rect,
    svg,
    text,
)

W = round(TEXT_WIDTH_IN * PT_PER_IN, 1)  # 367.2 pt (5.10 in text block)
H = 533.0  # comfortably <= 540 pt one-page signature exhibit budget

TITLE = "The tuning ladder: six places to keep a lesson"
EYEBROW = "Qualitative; ranks Ch. 2 Fig. 2-3"
SUBTITLE = "Ranked from local, reversible edits at the bottom to system-wide changes at the top"

CAPTION = (
    "Figure 13-5. The tuning ladder: six places to keep a lesson, "
    "ordered qualitatively from lowest to highest change cost."
)

# NOTE: Zero double quotes, curly quotes, braces, or em dashes in ALT (also SVG <desc>).
ALT = (
    "An ascending six-rung ladder diagram ordered from rung 1 at the bottom to rung 6 at the top "
    "across five aligned columns: Place, Change cost, Turnaround speed, Reversibility, and Rights needed. "
    "Three numeric-ordinal columns pair five-step filled circle meters from empty 0/4 to solid 4/4 "
    "with short horizontal text descriptors. "
    "A solid upward arrow rail on the left connects a bottom pill labeled Start at bottom to a top "
    "banner labeled Escalation rule, read bottom up, climb only if eval stays red. "
    "A dashed upward arrow rail on the right connects a bottom pill labeled Lowest reach, next run, "
    "to a top banner labeled Blast radius of a wrong lesson rises, wider reach per rung, referencing "
    "Chapter 2 Figure 2-3. "
    "A dashed horizontal divider between rungs 4 and 5 carries a white label stating Above: re-qualify "
    "model or solver, and Below: context, harness, and repo. "
    "From bottom to top the six rungs are: "
    "rung 1 Memory, white card with a gray border and an inverted Start here pill, scoped note, "
    "cost 0/4 lowest, turnaround speed 4/4 immediate, reversibility 4/4 delete entry, rights scoped session or team; "
    "rung 2 Skills, white card with a gray border, loaded procedure per matched task, "
    "cost 1/4 low, turnaround speed 4/4 fast, reversibility 4/4 delete or pin file, rights internal procedure; "
    "rung 3 The harness, white card with a firmer black border, hooks and tool guards referencing Chapter 9, "
    "cost 2/4 low to moderate, turnaround speed 3/4 fast to medium, reversibility 3/4 code or config rollback, "
    "rights repo write access; "
    "rung 4 The canon, white card with a firmer black border, checked repo rule referencing Chapter 6, "
    "cost 2/4 moderate, turnaround speed 2/4 medium, reversibility 3/4 rule revert, rights repo governance; "
    "rung 5 The weights, tinted card with a bold accent border and diagonal-hatched left spine bar, "
    "model defaults referencing Chapter 14, cost 3/4 high, turnaround speed 1/4 slow, "
    "reversibility 1/4 swap checkpoint, rights licensed training data; "
    "and rung 6 The solver, tinted card with a heavy black border and solid black left spine bar, "
    "how search runs referencing Chapters 15 to 17, cost 4/4 highest, turnaround speed 0/4 slowest, "
    "reversibility 2/4 low to moderate, rights evaluation and search intellectual property. "
    "A two-row legend decodes the five circle meters from 0/4 lowest to 4/4 highest and the four "
    "monochrome-safe rung border and bar tiers, above a note stating that the ranking is a qualitative "
    "ordinal scale whose exact costs vary by organization and that teams should climb only when lower "
    "rungs miss the eval, recurrence justifies upkeep, and data rights clear."
)

SPEC = """# Figure 13-5: {title}

- **Figure ID:** fig-13-5 (`figures/ch13/fig-13-5-tuning-ladder.svg`)
- **Title:** {title}
- **Kind:** ranked six-rung schematic ladder (Chapter 13 signature exhibit; horizontal sentence-case labels throughout, `docs/04-format.md`, Figures)
- **Section:** 13.9 (Six Places to Keep a Lesson, `s09-six-places-to-keep-a-lesson.md`; referenced in the 13.9 opener and placed in 13.9.5)
- **Purpose:** fulfill Chapter 2 section 2.7.2's forward link by arranging Chapter 2 Figure 2-3's exact six unranked storage surfaces into an ascending cost ladder from Memory (rung 1, bottom) to The solver (rung 6, top) across change cost, turnaround speed, reversibility, and rights needed
- **Data:** none (qualitative ordinal ranking; zero empirical measurements, ledger IDs, fabricated dollars, hours, or accuracy lifts; references Chapter 2 Figure 2-3, Chapter 6, Chapter 9, Chapter 14, and Chapters 15 to 17)
- **Elements:** opaque white backdrop at full 5.10 in (367.2 pt) text width by 533.0 pt height; header holding bold title, right-aligned qualitative cross-reference to Chapter 2 Figure 2-3, concise subtitle, and a full-width 1.10 pt solid black rule. Two horizontal framing callout banners sit directly above matching vertical upward rails spanning the full ladder height (pure filled triangular arrowheads stopping 1.2 pt clear of each banner's bottom stroke, bare rail segments all well above 12 pt): on the left, a tinted solid-accent banner (`Escalation rule (read bottom up): Climb only if eval stays red`) fed by a solid 1.65 pt accent rail with 0.95 pt perpendicular rung pegs anchored above a `Start at bottom` pill; on the right, a white dashed-black banner (`Blast radius of a wrong lesson rises: Wider reach per rung (Ch. 2 Fig. 2-3)`) fed by a continuous dashed 1.35 pt black shaft anchored above a `Lowest reach (next run)` pill, with italic center guidance reading `Compare cost, speed, and undo before climbing`. A tinted column header strip aligns five columns (`Place`, `Change cost`, `Turnaround speed`, `Reversibility`, and `Rights needed`). Six ascending rounded cards (`327.2 pt` wide; rungs 6 to 2 each `48.0 pt` tall, rung 1 `50.0 pt` tall) stack bottom-to-top with redundant grayscale-safe tier styling: rung 1 `Memory` (white card, 0.90 pt gray border, white badge `1`, inverted accent `Start here` pill framed in black; `0/4` Lowest, `4/4` Immediate, `4/4` Delete entry, `Scoped session/team`); rung 2 `Skills` (white card, 0.90 pt gray border, white badge `2`; `1/4` Low, `4/4` Fast, `4/4` Delete or pin file, `Internal procedure`); rung 3 `The harness` (white card, 1.10 pt black border, light-gray badge `3`, Ch. 9; `2/4` Low to mod, `3/4` Fast to med, `3/4` Code/config rollback, `Repo write access`); rung 4 `The canon` (white card, 1.10 pt black border, light-gray badge `4`, Ch. 6; `2/4` Moderate, `2/4` Medium, `3/4` Rule revert, `Repo governance`); a 22.0 pt threshold band holding a 1.20 pt dashed black line masked behind a solid-bordered white knockout pill reading `Above: re-qualify model or solver | Below: context, harness, and repo`; rung 5 `The weights` (tinted card, 1.40 pt accent border, left 5.8 pt pure-vector 45-degree diagonal-hatched accent spine bar at 5.0 pt perpendicular spacing and 0.85 pt stroke, inverted accent badge `5` framed in black, Ch. 14; `3/4` High, `1/4` Slow, `1/4` Swap checkpoint, `Licensed training data`); and rung 6 `The solver` (tinted card, 1.55 pt black border, left 5.8 pt solid black spine bar, inverted black badge `6`, Ch. 15 to 17; `4/4` Highest, `0/4` Slowest, `2/4` Low to mod, `Eval + search IP`). All 18 table meters and 5 legend meters are native SVG filled circle/arc sectors (never Unicode glyphs) with 0.95 pt (table) or 0.85 pt (legend) black rims paired beside bold `0/4` to `4/4` fractions and explicit text labels. Beneath a 0.85 pt light-gray rule sit a two-row monochrome-safe legend (five-step ordinal circle scale and four matched rung tier swatches) and a two-line footer noting that the scale is qualitative and climbs require a failing eval, recurring upkeep justification, and cleared data rights.
- **The one thing to see:** Four lower-cost, reversible rungs (memory, skills, the harness, and the canon) sit below modifying model weights or the solver, and both change cost and wrong-lesson blast radius climb together.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch13_tuning_ladder.py`. Do not redraw or relabel; change the generator.
"""


@dataclass(frozen=True)
class Rung:
    num: int
    name: str
    sub1: str
    sub2: str
    cost_q: int
    cost_lines: tuple[str, ...]
    speed_q: int
    speed_lines: tuple[str, ...]
    rev_q: int
    rev_lines: tuple[str, ...]
    rights_lines: tuple[str, ...]
    tier: str  # "solver" | "weights" | "repo" | "context"
    start_badge: bool = False


# Ordered top-to-bottom visually (Rung 6 highest cost -> Rung 1 lowest cost).
RUNGS: tuple[Rung, ...] = (
    Rung(
        num=6,
        name="The solver",
        sub1="How search runs",
        sub2="Ch. 15\u201317",
        cost_q=4,
        cost_lines=("Highest",),
        speed_q=0,
        speed_lines=("Slowest",),
        rev_q=2,
        rev_lines=("Low\u2013med",),
        rights_lines=("Eval +", "search IP"),
        tier="solver",
    ),
    Rung(
        num=5,
        name="The weights",
        sub1="Model defaults",
        sub2="Ch. 14",
        cost_q=3,
        cost_lines=("High",),
        speed_q=1,
        speed_lines=("Slow",),
        rev_q=1,
        rev_lines=("Swap", "checkpoint"),
        rights_lines=("Licensed", "training data"),
        tier="weights",
    ),
    Rung(
        num=4,
        name="The canon",
        sub1="Checked repo rule",
        sub2="Ch. 6",
        cost_q=2,
        cost_lines=("Moderate",),
        speed_q=2,
        speed_lines=("Medium",),
        rev_q=3,
        rev_lines=("Rule revert",),
        rights_lines=("Repo", "governance"),
        tier="repo",
    ),
    Rung(
        num=3,
        name="The harness",
        sub1="Hooks, tool guards",
        sub2="Ch. 9",
        cost_q=2,
        cost_lines=("Low\u2013mod",),
        speed_q=3,
        speed_lines=("Fast\u2013med",),
        rev_q=3,
        rev_lines=("Code/config", "rollback"),
        rights_lines=("Repo write", "access"),
        tier="repo",
    ),
    Rung(
        num=2,
        name="Skills",
        sub1="Loaded procedure",
        sub2="Per matched task",
        cost_q=1,
        cost_lines=("Low",),
        speed_q=4,
        speed_lines=("Fast",),
        rev_q=4,
        rev_lines=("Delete or", "pin file"),
        rights_lines=("Internal", "procedure"),
        tier="context",
    ),
    Rung(
        num=1,
        name="Memory",
        sub1="Scoped note",
        sub2="",
        cost_q=0,
        cost_lines=("Lowest",),
        speed_q=4,
        speed_lines=("Immediate",),
        rev_q=4,
        rev_lines=("Delete entry",),
        rights_lines=("Scoped", "session/team"),
        tier="context",
        start_badge=True,
    ),
)


def filled_triangle(pts: list[tuple[float, float]], fill: str) -> str:
    """Emit a pure filled vector triangle with zero stroke."""
    p0, p1, p2 = pts
    d = f"M{p0[0]:.2f},{p0[1]:.2f} L{p1[0]:.2f},{p1[1]:.2f} L{p2[0]:.2f},{p2[1]:.2f} Z"
    return f'<path d="{d}" fill="{fill}" stroke="none"/>'


def diag_hatch_rect(
    x: float,
    y: float,
    w: float,
    h: float,
    perp_step: float,
    stroke: str,
    sw: float,
    inset: float = 0.4,
) -> list[str]:
    """Emit pure-vector 45-degree upward-right hatch segments clipped analytically to a rectangle.

    Uses x + y = c lines spaced orthogonally by perp_step (>= 5.0 pt for KDP print safety).
    """
    assert perp_step >= 5.0, f"hatch perpendicular step below 5.0 pt: {perp_step}"
    assert sw >= 0.85, f"hatch stroke below 0.85 pt: {sw}"
    x0, y0 = x + inset, y + inset
    x1, y1 = x + w - inset, y + h - inset
    if x1 <= x0 or y1 <= y0:
        return []
    dc = perp_step * math.sqrt(2.0)
    c_start = x0 + y0 + dc * 0.45
    c_end = x1 + y1 - dc * 0.25
    out: list[str] = []
    c = c_start
    while c <= c_end:
        pts: list[tuple[float, float]] = []
        # Intersect x + y = c with the 4 rectangle edges.
        yt = y0
        xt = c - yt
        if x0 <= xt <= x1:
            pts.append((xt, yt))
        yb = y1
        xb = c - yb
        if x0 <= xb <= x1:
            pts.append((xb, yb))
        xl = x0
        yl = c - xl
        if y0 < yl < y1:
            pts.append((xl, yl))
        xr = x1
        yr = c - xr
        if y0 < yr < y1:
            pts.append((xr, yr))
        if len(pts) >= 2:
            pts.sort()
            p_a, p_b = pts[0], pts[-1]
            if math.hypot(p_b[0] - p_a[0], p_b[1] - p_a[1]) >= 1.2:
                out.append(line(p_a[0], p_a[1], p_b[0], p_b[1], stroke=stroke, sw=sw))
        c += dc
    return out


def harvey_ball(
    cx: float,
    cy: float,
    r: float,
    quarters: int,
    fill: str = INK,
    rim_stroke: str = INK,
    rim_sw: float = 0.95,
) -> list[str]:
    """Draw a native-SVG 5-step Harvey-ball meter (quarters in 0..4), clockwise from 12 o'clock."""
    assert quarters in (0, 1, 2, 3, 4), f"invalid Harvey-ball step: {quarters}"
    assert rim_sw >= 0.85, f"Harvey-ball rim stroke below 0.85 pt: {rim_sw}"
    elems = [f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{PAPER}" stroke="none"/>']
    if quarters == 1:
        d = (
            f"M{cx:.2f},{cy:.2f} L{cx:.2f},{cy - r:.2f} "
            f"A{r:.2f},{r:.2f} 0 0 1 {cx + r:.2f},{cy:.2f} Z"
        )
        elems.append(f'<path d="{d}" fill="{fill}" stroke="none"/>')
    elif quarters == 2:
        d = (
            f"M{cx:.2f},{cy:.2f} L{cx:.2f},{cy - r:.2f} "
            f"A{r:.2f},{r:.2f} 0 0 1 {cx:.2f},{cy + r:.2f} Z"
        )
        elems.append(f'<path d="{d}" fill="{fill}" stroke="none"/>')
    elif quarters == 3:
        d = (
            f"M{cx:.2f},{cy:.2f} L{cx:.2f},{cy - r:.2f} "
            f"A{r:.2f},{r:.2f} 0 1 1 {cx - r:.2f},{cy:.2f} Z"
        )
        elems.append(f'<path d="{d}" fill="{fill}" stroke="none"/>')
    elif quarters == 4:
        elems.append(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{fill}" stroke="none"/>')
    elems.append(
        f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="none" '
        f'stroke="{rim_stroke}" stroke-width="{rim_sw:.2f}"/>'
    )
    return elems


def draw_meter_cell(
    col_cx: float,
    y0: float,
    quarters: int,
    labels: tuple[str, ...],
) -> list[str]:
    """Draw a horizontally centered [Harvey ball + fraction] unit above 1-2 text lines."""
    out: list[str] = []
    r = 6.5
    cy = y0 + 13.8
    # Combined unit width: 2*r (13.0) + gap (3.2) + '4/4' (~11.0) = 27.2 pt.
    ball_cx = col_cx - 7.1
    frac_x = col_cx + 2.6
    out.extend(harvey_ball(ball_cx, cy, r, quarters, fill=INK, rim_stroke=INK, rim_sw=0.95))
    out.append(text(frac_x, cy + 2.7, f"{quarters}/4", size=8.0, weight="bold", fill=INK, anchor="start"))
    if len(labels) == 1:
        out.append(text(col_cx, y0 + 34.0, labels[0], size=8.0, fill=INK, anchor="middle"))
    else:
        out.append(text(col_cx, y0 + 30.8, labels[0], size=8.0, fill=INK, anchor="middle"))
        out.append(text(col_cx, y0 + 40.6, labels[1], size=8.0, fill=INK, anchor="middle"))
    return out


def draw_left_bar(x: float, y: float, w: float, h: float, rx: float, fill: str) -> str:
    """Emit a vertical flush-left stripe rounded only on its outer-left corners."""
    d = (
        f"M{x + w:.2f},{y:.2f} "
        f"L{x + rx:.2f},{y:.2f} "
        f"A{rx:.2f},{rx:.2f} 0 0 0 {x:.2f},{y + rx:.2f} "
        f"L{x:.2f},{y + h - rx:.2f} "
        f"A{rx:.2f},{rx:.2f} 0 0 0 {x + rx:.2f},{y + h:.2f} "
        f"L{x + w:.2f},{y + h:.2f} Z"
    )
    return f'<path d="{d}" fill="{fill}" stroke="none"/>'


def draw_right_bar(x: float, y: float, w: float, h: float, rx: float, fill: str) -> str:
    """Emit a vertical flush-right stripe rounded only on its outer-right corners."""
    d = (
        f"M{x:.2f},{y:.2f} "
        f"L{x + w - rx:.2f},{y:.2f} "
        f"A{rx:.2f},{rx:.2f} 0 0 1 {x + w:.2f},{y + rx:.2f} "
        f"L{x + w:.2f},{y + h - rx:.2f} "
        f"A{rx:.2f},{rx:.2f} 0 0 1 {x + w - rx:.2f},{y + h:.2f} "
        f"L{x:.2f},{y + h:.2f} Z"
    )
    return f'<path d="{d}" fill="{fill}" stroke="none"/>'


def draw() -> str:
    body: list[str] = []

    # Opaque PAPER backdrop (required for KDP compositing).
    body.append(rect(0.0, 0.0, W, H, fill=PAPER, stroke="none", sw=0))

    mx = 4.0
    xr_outer = W - mx  # 363.2 pt

    # ── Header band ──────────────────────────────────────────────────────────
    body.append(text(mx, 15.5, TITLE, size=11.2, weight="bold", fill=INK, anchor="start"))
    body.append(text(xr_outer, 15.0, EYEBROW, size=8.0, fill=GRAY_DARK, anchor="end"))
    body.append(text(mx, 27.6, SUBTITLE, size=8.2, fill=GRAY_DARK, anchor="start"))
    body.append(line(mx, 33.8, xr_outer, 33.8, stroke=INK, sw=1.10))

    # ── Top horizontal framing banners over the left and right upward rails ──
    ban_y = 40.0
    ban_h = 28.5
    ban_w = 172.0
    ban_rx = 2.4

    # Left banner: escalation rule (solid ACCENT + TINT fill + flush-left ACCENT bar).
    body.append(rect(mx, ban_y, ban_w, ban_h, fill=TINT, stroke="none", sw=0, rx=ban_rx))
    body.append(draw_left_bar(mx, ban_y, 4.4, ban_h, ban_rx, ACCENT))
    body.append(rect(mx, ban_y, ban_w, ban_h, fill="none", stroke=ACCENT, sw=1.05, rx=ban_rx))
    body.append(text(mx + 10.0, ban_y + 11.8, "Escalation rule (read bottom up)", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(mx + 10.0, ban_y + 22.3, "Climb only if eval stays red", size=8.0, fill=INK, anchor="start"))

    # Right banner: rising blast radius (PAPER fill + dashed INK border + flush-right INK bar).
    rban_x = xr_outer - ban_w  # 191.2 pt
    body.append(rect(rban_x, ban_y, ban_w, ban_h, fill=PAPER, stroke="none", sw=0, rx=ban_rx))
    body.append(draw_right_bar(rban_x + ban_w - 4.4, ban_y, 4.4, ban_h, ban_rx, INK))
    body.append(rect(rban_x, ban_y, ban_w, ban_h, fill="none", stroke=INK, sw=1.00, rx=ban_rx, dash="4.8,2.4"))
    body.append(
        text(rban_x + ban_w - 10.0, ban_y + 11.8, "Blast radius of a wrong lesson rises", size=8.0, weight="bold", fill=INK, anchor="end")
    )
    body.append(
        text(rban_x + ban_w - 10.0, ban_y + 22.3, "Wider reach per rung (Ch. 2 Fig. 2-3)", size=8.0, fill=GRAY_DARK, anchor="end")
    )

    # ── Column grid inside rung cards (x = 20.0..347.2, total width 327.2 pt) ─
    card_x = 20.0
    col_ws = (96.0, 52.0, 55.0, 61.2, 63.0)
    card_w = sum(col_ws)  # 327.2 pt
    card_r = card_x + card_w  # 347.2 pt

    col_x = [card_x]
    for cw in col_ws:
        col_x.append(col_x[-1] + cw)
    col_cx = [(col_x[i] + col_x[i + 1]) * 0.5 for i in range(len(col_ws))]

    # ── Column header strip ──────────────────────────────────────────────────
    hdr_y = 75.5
    hdr_h = 25.5
    body.append(rect(card_x, hdr_y, card_w, hdr_h, fill=TINT, stroke="none", sw=0))
    body.append(line(card_x, hdr_y, card_r, hdr_y, stroke=GRAY_DARK, sw=0.95))
    body.append(line(card_x, hdr_y + hdr_h, card_r, hdr_y + hdr_h, stroke=INK, sw=1.40))
    for vx in col_x[1:-1]:
        body.append(line(vx, hdr_y + 3.0, vx, hdr_y + hdr_h - 3.0, stroke=GRAY_LIGHT, sw=0.85))

    h_l1 = hdr_y + 10.7
    h_l2 = hdr_y + 20.5
    body.append(text(card_x + 8.5, h_l1, "Place", size=8.2, weight="bold", fill=INK, anchor="start"))
    body.append(text(card_x + 8.5, h_l2, "(Ch. 2 Fig. 2-3)", size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(text(col_cx[1], h_l1, "Change", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text(col_cx[1], h_l2, "cost", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text(col_cx[2], h_l1, "Turnaround", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text(col_cx[2], h_l2, "speed", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text(col_cx[3], h_l1, "Reversibility", size=8.0, weight="bold", fill=INK, anchor="middle"))
    body.append(text(col_cx[3], h_l2, "(how to undo)", size=8.0, fill=GRAY_DARK, anchor="middle"))
    body.append(text(col_x[4] + 6.0, h_l1, "Rights", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(text(col_x[4] + 6.0, h_l2, "needed", size=8.0, weight="bold", fill=INK, anchor="start"))

    # ── Six ascending rung cards ─────────────────────────────────────────────
    y_cursor = 106.5
    rung_gap = 5.0
    threshold_gap = 22.0
    stripe_w = 5.8
    card_rx = 2.6
    rung_mids: list[float] = []

    for rung in RUNGS:
        rh = 50.0 if rung.start_badge else 48.0
        y0 = y_cursor
        rung_mids.append(y0 + rh * 0.5)

        if rung.tier == "solver":
            card_fill = TINT
            border_color = INK
            border_sw = 1.55
            badge_fill = INK
            badge_stroke = INK
            badge_text_fill = PAPER
            div_color = GRAY_LIGHT
        elif rung.tier == "weights":
            card_fill = TINT
            border_color = ACCENT
            border_sw = 1.40
            badge_fill = ACCENT
            badge_stroke = INK
            badge_text_fill = PAPER
            div_color = GRAY_LIGHT
        elif rung.tier == "repo":
            card_fill = PAPER
            border_color = INK
            border_sw = 1.10
            badge_fill = GRAY_LIGHT
            badge_stroke = INK
            badge_text_fill = INK
            div_color = GRAY_LIGHT
        else:
            card_fill = PAPER
            border_color = GRAY_DARK
            border_sw = 0.90
            badge_fill = PAPER
            badge_stroke = GRAY_DARK
            badge_text_fill = INK
            div_color = GRAY_LIGHT

        # Card opaque fill.
        body.append(rect(card_x, y0, card_w, rh, fill=card_fill, stroke="none", sw=0, rx=card_rx))

        # Redundant monochrome-safe left vertical tier stripe on upper two rungs.
        if rung.tier == "solver":
            body.append(draw_left_bar(card_x, y0, stripe_w, rh, card_rx, INK))
        elif rung.tier == "weights":
            body.append(draw_left_bar(card_x, y0, stripe_w, rh, card_rx, PAPER))
            body.extend(
                diag_hatch_rect(card_x + 0.3, y0 + 0.6, stripe_w - 0.6, rh - 1.2, perp_step=5.0, stroke=ACCENT, sw=0.85, inset=0.2)
            )
            body.append(line(card_x + stripe_w, y0 + 0.6, card_x + stripe_w, y0 + rh - 0.6, stroke=ACCENT, sw=0.85))

        # Subtle vertical column separators inside each rung card.
        for vx in col_x[1:-1]:
            body.append(line(vx, y0 + 5.5, vx, y0 + rh - 5.5, stroke=div_color, sw=0.85))

        # Column 1: numeral badge, exact Ch. 2 place label, descriptor, chapter cue or Start here pill.
        bx = card_x + 9.0
        by = y0 + 5.4
        bsz = 12.6
        body.append(rect(bx, by, bsz, bsz, fill=badge_fill, stroke=badge_stroke, sw=0.85, rx=2.0))
        body.append(text(bx + bsz * 0.5, by + 9.1, str(rung.num), size=8.0, weight="bold", fill=badge_text_fill, anchor="middle"))
        body.append(text(bx + bsz + 3.8, by + 9.3, rung.name, size=8.6, weight="bold", fill=INK, anchor="start"))

        if rung.start_badge:
            body.append(text(bx, y0 + 27.6, rung.sub1, size=8.0, fill=GRAY_DARK, anchor="start"))
            px = bx
            py = y0 + 33.2
            pw = 47.0
            ph = 12.2
            body.append(rect(px, py, pw, ph, fill=ACCENT, stroke=INK, sw=0.85, rx=2.2))
            body.append(text(px + pw * 0.5, py + 8.8, "Start here", size=8.0, weight="bold", fill=PAPER, anchor="middle"))
        else:
            body.append(text(bx, y0 + 29.8, rung.sub1, size=8.0, fill=GRAY_DARK, anchor="start"))
            ch_fill = INK if rung.num >= 5 else GRAY_DARK
            body.append(text(bx, y0 + 40.0, rung.sub2, size=8.0, style="italic", fill=ch_fill, anchor="start"))

        # Columns 2-4: Harvey ball + exact fraction + qualitative label.
        body.extend(draw_meter_cell(col_cx[1], y0, rung.cost_q, rung.cost_lines))
        body.extend(draw_meter_cell(col_cx[2], y0, rung.speed_q, rung.speed_lines))
        body.extend(draw_meter_cell(col_cx[3], y0, rung.rev_q, rung.rev_lines))

        # Column 5: Rights needed (two balanced horizontal lines).
        rx_txt = col_x[4] + 6.0
        body.append(text(rx_txt, y0 + rh * 0.5 - 2.3, rung.rights_lines[0], size=8.0, fill=INK, anchor="start"))
        body.append(text(rx_txt, y0 + rh * 0.5 + 7.9, rung.rights_lines[1], size=8.0, fill=INK, anchor="start"))

        # Card outer outline drawn last for clean corners.
        body.append(rect(card_x, y0, card_w, rh, fill="none", stroke=border_color, sw=border_sw, rx=card_rx))

        y_cursor += rh
        if rung.num == 5:
            # Horizontal dashed re-qualification threshold with opaque PAPER knockout pill.
            ty = y_cursor + threshold_gap * 0.5
            body.append(line(card_x, ty, card_r, ty, stroke=INK, sw=1.20, dash="4.6,2.8"))
            pill_w = 270.0
            pill_h = 15.2
            pill_x = card_x + (card_w - pill_w) * 0.5
            pill_y = ty - pill_h * 0.5
            body.append(rect(pill_x - 2.0, pill_y - 0.5, pill_w + 4.0, pill_h + 1.0, fill=PAPER, stroke="none", sw=0, rx=3.2))
            body.append(rect(pill_x, pill_y, pill_w, pill_h, fill=PAPER, stroke=INK, sw=0.90, rx=2.6))
            body.append(
                text(
                    card_x + card_w * 0.5,
                    ty + 2.7,
                    "Above: re-qualify model or solver | Below: context, harness, and repo",
                    size=8.0,
                    weight="bold",
                    fill=INK,
                    anchor="middle",
                )
            )
            y_cursor += threshold_gap
        elif rung.num > 1:
            y_cursor += rung_gap

    # ── Left and right vertical upward arrow rails ───────────────────────────
    rail_tip_y = ban_y + ban_h + 1.7  # 70.2 pt (~1.2 pt ink clear below banner stroke)
    head_h = 8.0
    head_hw = 3.8
    rail_head_base_y = rail_tip_y + head_h  # 78.2 pt
    rail_bot_y = 443.4  # ~2.4 pt ink clear above bottom anchor pill border

    # Left rail: solid ACCENT upward spine with perpendicular pegs (1.0 pt clear of cards).
    lx = 11.5
    body.append(line(lx, rail_bot_y, lx, rail_head_base_y - 0.5, stroke=ACCENT, sw=1.65))
    body.append(line(lx - 4.4, rail_bot_y, lx + 4.4, rail_bot_y, stroke=ACCENT, sw=1.40))
    for ym in rung_mids:
        body.append(line(lx, ym, card_x - 1.0, ym, stroke=ACCENT, sw=0.95))
    body.append(
        filled_triangle(
            [(lx, rail_tip_y), (lx - head_hw, rail_head_base_y), (lx + head_hw, rail_head_base_y)],
            ACCENT,
        )
    )

    # Right rail: uninterrupted dashed INK upward arrow (bare shaft = 367.5 pt).
    rx = W - 11.5  # 355.7 pt
    body.append(line(rx, rail_bot_y, rx, rail_head_base_y - 0.5, stroke=INK, sw=1.35, dash="5.0,2.6"))
    body.append(line(rx - 4.4, rail_bot_y, rx + 4.4, rail_bot_y, stroke=INK, sw=1.25))
    body.append(
        filled_triangle(
            [(rx, rail_tip_y), (rx - head_hw, rail_head_base_y), (rx + head_hw, rail_head_base_y)],
            INK,
        )
    )

    # ── Bottom framing anchor pills beneath the two rails ────────────────────
    bot_y = 447.0
    bot_h = 15.4
    lp_w = 72.0
    body.append(rect(mx, bot_y, lp_w, bot_h, fill=PAPER, stroke=ACCENT, sw=1.00, rx=2.4))
    body.append(text(mx + lp_w * 0.5, bot_y + 10.3, "Start at bottom", size=8.0, weight="bold", fill=INK, anchor="middle"))

    rp_w = 94.0
    rp_x = xr_outer - rp_w  # 269.2 pt
    body.append(rect(rp_x, bot_y, rp_w, bot_h, fill=PAPER, stroke=INK, sw=0.90, rx=2.4, dash="3.4,2.0"))
    body.append(text(rp_x + rp_w * 0.5, bot_y + 10.3, "Lowest reach (next run)", size=8.0, fill=INK, anchor="middle"))

    mid_cx = ((mx + lp_w) + rp_x) * 0.5  # 172.6 pt (centered cleanly between pills)
    body.append(
        text(mid_cx, bot_y + 10.3, "Compare cost, speed, and undo before climbing", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle")
    )

    # ── Monochrome-safe two-row legend & footer ──────────────────────────────
    body.append(line(mx, 469.8, xr_outer, 469.8, stroke=GRAY_LIGHT, sw=0.85))

    # Row 1: Five-step Harvey-ball ordinal scale (flush right at ~362 pt).
    leg1_y = 482.2
    body.append(text(mx, leg1_y + 2.7, "Scale:", size=8.0, weight="bold", fill=INK, anchor="start"))
    scale_items = (
        (41.0, 0, "0/4 Lowest"),
        (112.5, 1, "1/4 Low"),
        (173.5, 2, "2/4 Moderate"),
        (252.5, 3, "3/4 High"),
        (316.5, 4, "4/4 Highest"),
    )
    for scx, q, label in scale_items:
        body.extend(harvey_ball(scx, leg1_y, 5.0, q, fill=INK, rim_stroke=INK, rim_sw=0.85))
        body.append(text(scx + 8.2, leg1_y + 2.7, label, size=8.0, fill=INK, anchor="start"))

    # Row 2: Four matched rung tier swatches (balanced gaps, flush right at ~362.5 pt).
    leg2_y = 498.5
    sw_w = 15.0
    sw_h = 9.4
    sw_y = leg2_y - sw_h * 0.5
    body.append(text(mx, leg2_y + 2.7, "Tiers:", size=8.0, weight="bold", fill=INK, anchor="start"))

    # Swatch 1: Solver (TINT + heavy INK border + flush-left solid INK bar).
    tx1 = 36.0
    body.append(rect(tx1, sw_y, sw_w, sw_h, fill=TINT, stroke="none", sw=0, rx=1.4))
    body.append(draw_left_bar(tx1, sw_y, 4.4, sw_h, 1.4, INK))
    body.append(rect(tx1, sw_y, sw_w, sw_h, fill="none", stroke=INK, sw=1.40, rx=1.4))
    body.append(text(tx1 + sw_w + 4.2, leg2_y + 2.7, "Solver (solid)", size=8.0, fill=INK, anchor="start"))

    # Swatch 2: Weights (TINT + ACCENT border + diagonal-hatched ACCENT lines).
    tx2 = 112.0
    body.append(rect(tx2, sw_y, sw_w, sw_h, fill=TINT, stroke="none", sw=0, rx=1.4))
    body.extend(diag_hatch_rect(tx2 + 0.4, sw_y + 0.4, sw_w - 0.8, sw_h - 0.8, perp_step=5.0, stroke=ACCENT, sw=0.85, inset=0.1))
    body.append(rect(tx2, sw_y, sw_w, sw_h, fill="none", stroke=ACCENT, sw=1.25, rx=1.4))
    body.append(text(tx2 + sw_w + 4.2, leg2_y + 2.7, "Weights (hatched)", size=8.0, fill=INK, anchor="start"))

    # Swatch 3: Canon / harness (PAPER + 1.10 pt INK border).
    tx3 = 206.5
    body.append(rect(tx3, sw_y, sw_w, sw_h, fill=PAPER, stroke=INK, sw=1.10, rx=1.4))
    body.append(text(tx3 + sw_w + 4.2, leg2_y + 2.7, "Canon / harness", size=8.0, fill=INK, anchor="start"))

    # Swatch 4: Skills / memory (PAPER + 0.90 pt GRAY_DARK border).
    tx4 = 292.0
    body.append(rect(tx4, sw_y, sw_w, sw_h, fill=PAPER, stroke=GRAY_DARK, sw=0.90, rx=1.4))
    body.append(text(tx4 + sw_w + 4.2, leg2_y + 2.7, "Skills / memory", size=8.0, fill=INK, anchor="start"))

    # Two-line qualitative footer note.
    body.append(
        text(
            mx,
            515.0,
            "Qualitative ordinal scale (0/4 lowest to 4/4 highest per column); exact costs vary by organization.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(
        text(
            mx,
            525.0,
            "Climb only when lower rungs miss the eval, recurrence justifies upkeep, and data rights clear.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    out = svg(W, H, body, TITLE, ALT)
    # Remove unused marker <defs> only if desired; keep theme.svg structure intact.
    assert FONT in out, "expected Linux Biolinum O typeface"
    return out


def main() -> int:
    dest = FIGURES / "ch13" / "fig-13-5-tuning-ladder"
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
    print(f"ch13_tuning_ladder: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
