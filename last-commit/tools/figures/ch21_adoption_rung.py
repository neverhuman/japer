#!/usr/bin/env python3
"""Draw Figure 21-2: Adoption by rung (prerequisites, validation focus, status).

Pure-vector, Amazon KDP-compliant horizontal seven-row stepped readiness matrix
for Chapter 21, Section 21.3.1 (What Must Exist Before Each Rung) of
The Last Commit. Turns the book's qualitative seven-rung ladder model (no
numeric multipliers or multiplier bars) into an adoption gate chart:

  Current support rungs (rounded cards, solid borders, shaded stepped stubs):
    1. Craft              | Characters           | Version control and build        | [B]  Baseline
    2. Assistance         | Diffs                | Review discipline on diffs       | [E]  Evidence, mixed
    3. Delegation         | Task results         | Contract and task-level check    | [E]  Evidence on verifiable work
    4. Parallelism        | Plans and merges     | Linted plan and serialized gate  | [P]  Partial evidence
    5. Self-verification  | Checks               | Canon, protected oracle, forge   | [M]  Mechanisms; thin outcome evidence

  --- Projection boundary: projections below may not be scheduled as active pilot rungs ---

  Projection rungs (sharp cards, dashed borders, diagonal-hatched left stripes):
    6. Self-improvement   | Evaluators           | Sealed evals, traces, and rights | [Pr] Projection
    7. Invention          | Objectives and taste | Budgeted search, held-out utility| [Pr] Projection (peak cases only)

  Recurring pilot review checkpoints (review checkpoints, not dated outcomes):
    Day 30: List unknown cells -> Day 60: Check rung prerequisite -> Day 90: Re-check agreement scope

Geometry: 367.2 pt (5.10 in) wide by 476.0 pt tall (<= 545.0 pt KDP single-page
budget including caption), opaque PAPER backdrop rect (stroke="none"), zero
transparency, zero raster images.
Typography: Linux Biolinum O only; every text element >= 8.0 pt; zero em dashes;
zero ledger IDs or bracket tokens inside visible labels or caption.
Strokes: every non-zero stroke-width >= 0.85 pt (clearing KDP's 0.75 pt floor
and staying >= 0.80 pt after Cairo PDF-to-SVG conversion).
Arrows: both review-cadence arrows have 13.50 pt visible bare shafts, stopping
0.85 pt clear of adjacent box borders.
Monochrome safety: redundant encoding across fills (10.3% Rec.601 warm gray
tint #E5E5E2 so shaded fills hold on KDP black-ink presses), inverted column
headers, rounded vs. sharp corners, solid vs. dashed borders, double-framed
and split-fill status badges, distinct badge letter codes (B, E, P, M, Pr),
twin-track dashed projection barrier with knockout pill, and analytically
clipped 45-degree diagonal hatching (step = 5.0 pt, sw = 0.85 pt).

    python3 tools/figures/ch21_adoption_rung.py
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
    GRAY_DARK,
    GRAY_LIGHT,
    INK,
    PAPER,
    PT_PER_IN,
    TEXT_WIDTH_IN,
    finish,
    line,
    rect,
    svg,
    text,
)

FIG_ID = "fig-21-2"
SLUG = "fig-21-2-adoption-by-rung"
W = round(TEXT_WIDTH_IN * PT_PER_IN, 1)  # 367.2 pt (5.10 in printed text block)
H = 476.0  # 6.61 in (<= 545.0 pt single-page KDP budget with caption)

MX = 2.0
RIGHT = W - MX  # 365.2 pt
UW = RIGHT - MX  # 363.2 pt
CLEAR = 0.85  # gap between arrow extremities and card outer ink

# Warm neutral tint of GRAY_LIGHT (#C9C9C6) at 10.3% Rec.601 black-ink density
# so shaded cells reproduce reliably on Amazon KDP black-ink paperbacks.
PRINT_TINT = "#E5E5E2"

# Column partitions spanning [MX, RIGHT] = [2.0, 365.2] (total 363.2 pt).
C1_X, C1_W = 2.0, 117.0      # Rung (left edge steps right by 3.0 pt per rung)
C2_X, C2_W = 119.0, 64.0     # Person validates
C3_X, C3_W = 183.0, 83.5     # Minimum prerequisite
C4_X, C4_W = 266.5, 98.7     # Spine status
assert abs((C1_W + C2_W + C3_W + C4_W) - UW) < 1e-6

STEP_DX = 3.0  # equal qualitative ordinal step per rung (no multiplier scale)

TITLE_SPEC = "Adoption by rung: prerequisites, validation focus, and evidence status"
HEADER_TITLE = "Adoption by rung: prerequisites, validation, and status"
PILL_TEXT = "Model (not measured)"
SUBTITLE = (
    "Qualitative ladder model (no multiplier bars); "
    "claim a rung only after its prerequisite exists."
)
BOUNDARY_TEXT = "Boundary: projections below may not be scheduled as active pilot rungs"
FOOTER_TEXT = (
    "Qualitative model, not a measurement; spine status dated December 10, 2026. "
    "See the sources in the caption."
)
CAPTION = (
    "Figure 21-2. Seven rungs of the adoption model showing what a person validates, "
    "the minimum prerequisite for each rung, and its December 10, 2026 spine evidence "
    "status, above three recurring review checkpoints."
)

# Zero double quotes, curly quotes, braces, or Unicode em dashes in ALT or SVG <desc>.
ALT = (
    "A horizontal seven-row stepped readiness matrix titled adoption by rung: "
    "prerequisites, validation focus, and evidence status, flagged as a qualitative "
    "model and not a measurement, with no multiplier bars. Four column headers read "
    "Rung 1 to 7 stepped in inverted black, Person validates in shaded gray, Minimum "
    "prerequisite in shaded gray, and Spine status badge and label in inverted teal. "
    "Each successive row shifts its left edge inward by an equal small step to show "
    "cumulative prerequisites while keeping the text columns aligned. Five rounded "
    "solid-bordered rows sit above a projection boundary under the label Current "
    "support rungs. Row 1, Craft, validates Characters, requires Version control and "
    "build, and carries capsule badge B in solid black labeled Baseline. Row 2, "
    "Assistance, validates Diffs, requires Review discipline on diffs, and carries "
    "double-bordered solid teal badge E labeled Evidence, mixed. Row 3, Delegation, "
    "validates Task results, requires Contract and task-level check, and carries "
    "double-bordered solid teal badge E labeled Evidence on verifiable work. Row 4, "
    "Parallelism, validates Plans and merges, requires Linted plan and serialized "
    "gate, and carries split dark-gray and white badge P labeled Partial evidence. "
    "Row 5, Self-verification, validates Checks, requires Canon, protected oracle, "
    "and forge, and carries sharp light-gray solid-bordered badge M labeled "
    "Mechanisms; thin outcome evidence. A prominent twin-track dashed horizontal "
    "barrier spans the full width with vertical black end caps and a centered "
    "double-framed white knockout banner containing a stop-bar icon and reading "
    "Boundary: projections below may not be scheduled as active pilot rungs. Below "
    "the boundary sit two sharp-cornered white rows with dashed dark-gray borders "
    "and diagonally hatched left stripes under the label Projection rungs. Row 6, "
    "Self-improvement, validates Evaluators, requires Sealed evals, traces, and "
    "rights, and carries sharp diagonally hatched dashed badge Pr labeled Projection. "
    "Row 7, Invention, validates Objectives and taste, requires Budgeted search, "
    "held-out utility, and carries sharp diagonally hatched dashed badge Pr labeled "
    "Projection (peak cases only). Beneath the matrix sits a shaded strip titled "
    "Recurring pilot review checkpoints, noted as Review intervals, not dated "
    "outcomes, holding three white boxes joined by rightward arrows: Day 30 List "
    "unknown cells, Day 60 Check rung prerequisite, and Day 90 Re-check agreement "
    "scope. A compact bottom status key reproduces the five monochrome-distinct "
    "badges B, E, P, M, and Pr above a footer stating this is a qualitative model, "
    "not a measurement, with spine status dated December 10, 2026, and referring to "
    "the sources in the caption."
)


@dataclass(frozen=True)
class RungRow:
    num: int
    name: str
    validates: tuple[str, ...]
    prerequisite: tuple[str, str]
    tier: str  # "B", "E", "P", "M", "Pr"
    status: tuple[str, ...]
    is_projection: bool = False


ROWS: tuple[RungRow, ...] = (
    RungRow(
        num=1,
        name="Craft",
        validates=("Characters",),
        prerequisite=("Version control", "and build"),
        tier="B",
        status=("Baseline",),
    ),
    RungRow(
        num=2,
        name="Assistance",
        validates=("Diffs",),
        prerequisite=("Review discipline", "on diffs"),
        tier="E",
        status=("Evidence, mixed",),
    ),
    RungRow(
        num=3,
        name="Delegation",
        validates=("Task results",),
        prerequisite=("Contract and", "task-level check"),
        tier="E",
        status=("Evidence on", "verifiable work"),
    ),
    RungRow(
        num=4,
        name="Parallelism",
        validates=("Plans and", "merges"),
        prerequisite=("Linted plan and", "serialized gate"),
        tier="P",
        status=("Partial evidence",),
    ),
    RungRow(
        num=5,
        name="Self-verification",
        validates=("Checks",),
        prerequisite=("Canon, protected", "oracle, and forge"),
        tier="M",
        status=("Mechanisms; thin", "outcome evidence"),
    ),
    RungRow(
        num=6,
        name="Self-improvement",
        validates=("Evaluators",),
        prerequisite=("Sealed evals,", "traces, and rights"),
        tier="Pr",
        status=("Projection",),
        is_projection=True,
    ),
    RungRow(
        num=7,
        name="Invention",
        validates=("Objectives", "and taste"),
        prerequisite=("Budgeted search,", "held-out utility"),
        tier="Pr",
        status=("Projection", "(peak cases only)"),
        is_projection=True,
    ),
)

CHECKPOINTS: tuple[tuple[str, str], ...] = (
    ("Day 30", "List unknown cells"),
    ("Day 60", "Check rung prerequisite"),
    ("Day 90", "Re-check agreement scope"),
)

SPEC = """# Figure 21-2: {title}

- **Figure ID:** fig-21-2 (`figures/ch21/fig-21-2-adoption-by-rung.svg`)
- **Title:** {title}
- **Kind:** horizontal seven-row stepped readiness matrix (four aligned columns with equal ordinal left-edge stepping, twin-track dashed projection barrier, and three-stage recurring review-checkpoint strip; horizontal sentence-case labels throughout)
- **Section:** 21.3.1 (Section 21.3 Adoption by Rung, subsection 21.3.1 What Must Exist Before Each Rung)
- **Purpose:** Turn the book's seven-rung ladder model into an adoption gate chart separating baseline, evidenced, partial, and mechanism-only rungs from projection rungs that a pilot may not schedule as present.
- **Data:** `spine` (`docs/02-spine.md` Six Zeros status table, December 10, 2026; qualitative rung progression: model, not a measurement; no numeric exponents or multiplier bar chart; zero ledger metrics or unframed peak multipliers; aligns with section teaching constraints and Principles 1, 5, and 8)
- **Elements:** Opaque white `PAPER` backdrop sized at {w:.1f} pt wide by {h:.1f} pt tall (5.10 in by {h_in:.2f} in, leaving 69.0 pt of vertical margin under the 545.0 pt single-page Amazon KDP paperback limit including caption). All labels use horizontal `Linux Biolinum O` at 8.0 to 9.4 pt, every non-zero stroke measures 0.85 to 1.50 pt, and the source contains zero em dashes, zero opacity attributes, zero raster images, zero multiplier bars, and zero ledger IDs in visible labels. Header displays the bold sentence-case title beside a right-aligned dashed warm-tint pill (`#E5E5E2`, 10.3-percent Rec.601 black-ink density) reading `Model (not measured)`, a one-line framing subtitle (`Qualitative ladder model (no multiplier bars); claim a rung only after its prerequisite exists.`), and a full-width 1.15 pt solid ink divider rule. Four column headers (`24.5 pt` tall) align cleanly across `363.2 pt`: inverted solid ink `Rung` / `1 to 7, stepped` (`117.0 pt`), warm-tint solid-bordered `Person` / `validates` (`64.0 pt`), warm-tint solid-bordered `Minimum` / `prerequisite` (`83.5 pt`), and inverted solid accent `Spine status` / `badge and label` (`98.7 pt`) accented by a crisp inset white bottom seam for monochrome contrast. Under the group heading `Current support rungs (baseline, evidence, or mechanism; gate each step)`, rows 1 through 5 (`30.0 pt` tall, `4.0 pt` vertical gap, `rx = 2.0 pt`, `1.00 pt` solid ink borders) shift their left edges rightward by an equal `3.0 pt` qualitative step per rung (`x = 2.0` to `14.0 pt`) while preserving fixed right-hand column boundaries; each row pairs a warm-tint `Rung` compartment, a tier-matched flush left rail, a bordered white ordinal chip (`1` to `5`) stepping on the same uniform `3.0 pt` diagonal, and bold rung name with crisp white content cells separated by `0.85 pt` light-gray rules: (1) `Craft` | `Characters` | `Version control and build` | `[B]` `Baseline`; (2) `Assistance` | `Diffs` | `Review discipline on diffs` | `[E]` `Evidence, mixed`; (3) `Delegation` | `Task results` | `Contract and task-level check` | `[E]` `Evidence on verifiable work`; (4) `Parallelism` | `Plans and merges` | `Linted plan and serialized gate` | `[P]` `Partial evidence`; (5) `Self-verification` | `Checks` | `Canon, protected oracle, and forge` | `[M]` `Mechanisms; thin outcome evidence`. Five monochrome-distinct badge encodings ensure ink-density and shape redundancy without relying on teal versus dark gray alone: `B` solid near-black rounded capsule (`#1A1A1A`, white text), `E` double-bordered tight-rounded rectangle (outer `1.00 pt` ink frame, white moat, solid `#16697A` core, white text), `P` split two-tone rectangle (left dark-gray block `#5E5E5E` with `0.85 pt` ink seam, white text zone, black text), `M` sharp uniform warm-tint rectangle (`#E5E5E2`, solid `1.00 pt` ink border, black text), and `Pr` sharp diagonally hatched white rectangle (`45`-degree lines, `5.0 pt` perpendicular spacing, `0.85 pt` dark-gray stroke, dashed `0.95 pt` ink frame, opaque white text knockout, black text). Between rows 5 and 6 spans a full-width twin-track dashed horizontal barrier (`1.20 pt` ink above `1.20 pt` accent, `6.4,3.2` dash, capped by `1.50 pt` vertical solid ink stop bars) interrupted by an opaque white knockout halo and a centered bordered pill carrying a solid accent stop-bar emblem cap and bold label `Boundary: projections below may not be scheduled as active pilot rungs`. Under the heading `Projection rungs (unverified at pilot scale; do not schedule as present)`, rows 6 and 7 continue the `3.0 pt` left step (`x = 17.0` and `20.0 pt`) as sharp-cornered (`rx = 0`) all-white cards with `1.05 pt` dashed dark-gray borders, `0.85 pt` dashed light-gray seams, dashed ordinal chips, and `6.5 pt` analytically clipped diagonal-hatched left stripes (`5.0 pt` step, `0.85 pt` stroke): (6) `Self-improvement` | `Evaluators` | `Sealed evals, traces, and rights` | `[Pr]` `Projection`; (7) `Invention` | `Objectives and taste` | `Budgeted search, held-out utility` | `[Pr]` `Projection (peak cases only)`. Beneath the matrix sits a warm-tint bordered strip (`Recurring pilot review checkpoints`, right note `Review intervals, not dated outcomes`) holding three equal `103.0 pt` rounded white cards with solid ink left tabs (`Day 30: List unknown cells`, `Day 60: Check rung prerequisite`, `Day 90: Re-check agreement scope`) joined across `20.1 pt` gutters by two solid `1.00 pt` ink rightward filled-head arrows (each with a `13.50 pt` visible bare shaft stopping `0.85 pt` clear of box borders). A thin light-gray rule separates a single-row five-badge monochrome legend and a one-line footer pointing readers to the caption sources.
- **The one thing to see:** Only the upper five rungs carry baseline, empirical, or mechanism support; a hard twin-track dashed barrier separates them from the two hatched projection rungs below, which cannot be scheduled as active pilot work.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch21_adoption_rung.py`. Do not redraw or relabel; change the generator.
"""


def left_rounded_bar(x: float, y: float, w: float, h: float, r: float, fill: str) -> str:
    """Emit a filled rectangle rounded only on the top-left and bottom-left corners."""
    r = min(r, w, h / 2.0)
    if r <= 0:
        return rect(x, y, w, h, fill=fill, stroke="none", sw=0)
    d = (
        f"M{x + r:.2f},{y:.2f} "
        f"L{x + w:.2f},{y:.2f} "
        f"L{x + w:.2f},{y + h:.2f} "
        f"L{x + r:.2f},{y + h:.2f} "
        f"A{r:.2f},{r:.2f} 0 0 1 {x:.2f},{y + h - r:.2f} "
        f"L{x:.2f},{y + r:.2f} "
        f"A{r:.2f},{r:.2f} 0 0 1 {x + r:.2f},{y:.2f} Z"
    )
    return f'<path d="{d}" fill="{fill}" stroke="none"/>'


def top_left_rounded_bar(x: float, y: float, w: float, h: float, r: float, fill: str) -> str:
    """Emit a filled rectangle rounded only on the top-left corner."""
    r = min(r, w, h)
    d = (
        f"M{x + r:.2f},{y:.2f} "
        f"L{x + w:.2f},{y:.2f} "
        f"L{x + w:.2f},{y + h:.2f} "
        f"L{x:.2f},{y + h:.2f} "
        f"L{x:.2f},{y + r:.2f} "
        f"A{r:.2f},{r:.2f} 0 0 1 {x + r:.2f},{y:.2f} Z"
    )
    return f'<path d="{d}" fill="{fill}" stroke="none"/>'


def bot_left_rounded_bar(x: float, y: float, w: float, h: float, r: float, fill: str) -> str:
    """Emit a filled rectangle rounded only on the bottom-left corner."""
    r = min(r, w, h)
    d = (
        f"M{x:.2f},{y:.2f} "
        f"L{x + w:.2f},{y:.2f} "
        f"L{x + w:.2f},{y + h:.2f} "
        f"L{x + r:.2f},{y + h:.2f} "
        f"A{r:.2f},{r:.2f} 0 0 1 {x:.2f},{y + h - r:.2f} Z"
    )
    return f'<path d="{d}" fill="{fill}" stroke="none"/>'


def hatch_rect_45(
    x: float,
    y: float,
    w: float,
    h: float,
    perp_step: float = 5.0,
    stroke: str = GRAY_DARK,
    sw: float = 0.85,
    inset: float = 0.45,
    phase: float = 0.42,
) -> list[str]:
    """Emit analytically clipped 45-degree '/' hatch lines inside [x, x+w] x [y, y+h].

    Maintains perpendicular spacing >= 5.0 pt and stroke-width >= 0.85 pt so diagonal
    hatching reproduces crisply in KDP monochrome print without filling in.
    """
    assert perp_step >= 5.0, f"hatch spacing below 5.0 pt: {perp_step}"
    assert sw >= 0.85, f"hatch stroke below 0.85 pt: {sw}"
    x0, y0 = x + inset, y + inset
    x1, y1 = x + w - inset, y + h - inset
    stride = perp_step * math.sqrt(2.0)
    out: list[str] = []
    c = x0 + y0 + stride * phase
    c_max = x1 + y1 - stride * 0.20
    while c <= c_max:
        px_a = max(x0, c - y1)
        px_b = min(x1, c - y0)
        if (px_b - px_a) * math.sqrt(2.0) >= 1.1:
            out.append(line(px_a, c - px_a, px_b, c - px_b, stroke=stroke, sw=sw))
        c += stride
    return out


def arrow_right_filled(
    x_left_edge: float,
    x_right_edge: float,
    y: float,
    stroke: str = INK,
    sw: float = 1.00,
    head_len: float = 4.90,
    head_half_h: float = 2.95,
    clear: float = CLEAR,
) -> list[str]:
    """Emit a rightward solid arrow with bare shaft >= 12.0 pt and >= 0.70 pt clearance."""
    x_start = x_left_edge + clear
    x_tip = x_right_edge - clear
    x_base = x_tip - head_len
    bare = x_base - x_start
    assert clear >= 0.70, f"arrow clearance below 0.70 pt: {clear}"
    assert bare >= 12.0, f"arrow bare shaft below 12.0 pt: {bare:.2f}"
    # Tuck shaft slightly behind triangle base so PDF/SVG rasterizers show zero seam.
    shaft = line(x_start, y, x_base + 0.50, y, stroke=stroke, sw=sw)
    head = (
        f'<path d="M{x_base:.2f},{y - head_half_h:.2f} '
        f'L{x_tip:.2f},{y:.2f} L{x_base:.2f},{y + head_half_h:.2f} Z" '
        f'fill="{stroke}" stroke="none"/>'
    )
    return [shaft, head]


def multiline_text(
    x: float,
    yc: float,
    lines: tuple[str, ...],
    size: float = 8.0,
    weight: str = "normal",
    fill: str = INK,
    anchor: str = "start",
    leading: float = 9.7,
) -> list[str]:
    """Emit one or more horizontally centered-in-y lines of Linux Biolinum O text."""
    # Baseline offset ~0.33 * font_size optically centers mixed-case Biolinum glyphs.
    baseline_shift = size * 0.33
    n = len(lines)
    top_center = yc - (n - 1) * leading / 2.0
    return [
        text(x, top_center + idx * leading + baseline_shift, s, size=size, weight=weight, fill=fill, anchor=anchor)
        for idx, s in enumerate(lines)
    ]


def status_badge(x: float, yc: float, w: float, h: float, tier: str) -> list[str]:
    """Emit one of five monochrome-distinct evidence-status badges (B, E, P, M, Pr)."""
    y = yc - h / 2.0
    cx = x + w / 2.0
    by = yc + 2.68
    out: list[str] = []

    if tier == "B":
        # Solid near-black stadium capsule (~90% ink) with bold white B.
        rx = round(h / 2.0, 2)
        out.append(rect(x, y, w, h, fill=INK, stroke=INK, sw=0.95, rx=rx))
        out.append(text(cx, by, "B", size=8.0, weight="bold", fill=PAPER, anchor="middle"))
    elif tier == "E":
        # Double-bordered tight-rounded rect: outer ink frame, white moat, solid accent core.
        out.append(rect(x, y, w, h, fill=PAPER, stroke=INK, sw=1.00, rx=1.8))
        pad = 1.95
        out.append(rect(x + pad, y + pad, w - 2 * pad, h - 2 * pad, fill=ACCENT, stroke="none", sw=0, rx=0.7))
        out.append(text(cx, by - 0.05, "E", size=8.0, weight="bold", fill=PAPER, anchor="middle"))
    elif tier == "P":
        # Vertically split single-bordered rect: dark-gray left block + clean white label pane.
        split_w = round(w * 0.34, 2)
        out.append(rect(x, y, w, h, fill=PAPER, stroke="none", sw=0, rx=1.6))
        out.append(left_rounded_bar(x, y, split_w, h, 1.6, fill=GRAY_DARK))
        out.append(line(x + split_w, y + 0.3, x + split_w, y + h - 0.3, stroke=INK, sw=0.85))
        out.append(rect(x, y, w, h, fill="none", stroke=INK, sw=1.00, rx=1.6))
        px = x + split_w + (w - split_w) / 2.0
        out.append(text(px, by, "P", size=8.0, weight="bold", fill=INK, anchor="middle"))
    elif tier == "M":
        # Sharp-cornered uniform warm-tint box (10.3% ink) with solid ink border.
        out.append(rect(x, y, w, h, fill=PRINT_TINT, stroke=INK, sw=1.00, rx=0))
        out.append(text(cx, by, "M", size=8.0, weight="bold", fill=INK, anchor="middle"))
    elif tier == "Pr":
        # Sharp-cornered white hatched box (step 5.0 pt, sw 0.85 pt) + dashed border + halo.
        out.append(rect(x, y, w, h, fill=PAPER, stroke="none", sw=0, rx=0))
        out.extend(hatch_rect_45(x, y, w, h, perp_step=5.0, stroke=GRAY_DARK, sw=0.85, inset=0.45, phase=0.35))
        ko_w = min(12.2, w - 5.4)
        ko_h = min(9.4, h - 3.6)
        out.append(rect(cx - ko_w / 2.0, yc - ko_h / 2.0, ko_w, ko_h, fill=PAPER, stroke="none", sw=0))
        out.append(rect(x, y, w, h, fill="none", stroke=INK, sw=0.95, rx=0, dash="3.0,1.7"))
        out.append(text(cx, by - 0.02, "Pr", size=8.0, weight="bold", fill=INK, anchor="middle"))
    else:
        raise ValueError(f"unknown status tier: {tier!r}")

    return out


def draw_left_rail(x: float, y: float, h: float, tier: str, rx: float) -> tuple[list[str], float]:
    """Draw a tier-coded flush left rail inside a row card; return (elements, rail_span)."""
    out: list[str] = []
    if tier == "B":
        rw = 4.8
        out.append(left_rounded_bar(x, y, rw, h, rx, fill=INK))
        return out, rw
    if tier == "E":
        rw = 4.8
        out.append(left_rounded_bar(x, y, rw, h, rx, fill=ACCENT))
        out.append(line(x + rw, y + 0.4, x + rw, y + h - 0.4, stroke=INK, sw=0.85))
        out.append(rect(x + rw + 0.42, y + 0.4, 1.55, h - 0.8, fill=PAPER, stroke="none", sw=0))
        out.append(line(x + rw + 2.35, y + 0.4, x + rw + 2.35, y + h - 0.4, stroke=ACCENT, sw=0.85))
        return out, rw + 2.75
    if tier == "P":
        rw = 4.8
        half = h / 2.0
        out.append(top_left_rounded_bar(x, y, rw, half, rx, fill=GRAY_DARK))
        out.append(bot_left_rounded_bar(x, y + half, rw, half, rx, fill=PAPER))
        out.append(line(x + 0.3, y + half, x + rw, y + half, stroke=INK, sw=0.85))
        out.append(line(x + rw, y + 0.4, x + rw, y + h - 0.4, stroke=INK, sw=0.85))
        return out, rw
    if tier == "M":
        rw = 4.8
        out.append(left_rounded_bar(x, y, rw, h, rx, fill=GRAY_LIGHT))
        out.append(line(x + rw, y + 0.4, x + rw, y + h - 0.4, stroke=INK, sw=0.85))
        return out, rw
    if tier == "Pr":
        rw = 6.5
        out.append(rect(x, y, rw, h, fill=PAPER, stroke="none", sw=0))
        out.extend(hatch_rect_45(x, y, rw, h, perp_step=5.0, stroke=GRAY_DARK, sw=0.85, inset=0.40, phase=0.45))
        out.append(line(x + rw, y + 0.4, x + rw, y + h - 0.4, stroke=GRAY_DARK, sw=0.85, dash="2.8,1.8"))
        return out, rw
    raise ValueError(f"unknown rail tier: {tier!r}")


def draw_row(row: RungRow, y: float, row_h: float) -> list[str]:
    """Emit a single stepped horizontal readiness card spanning [x_left, RIGHT]."""
    out: list[str] = []
    idx = row.num - 1
    x_left = MX + idx * STEP_DX
    card_w = RIGHT - x_left
    yc = y + row_h / 2.0
    rx = 0.0 if row.is_projection else 2.0

    # Card fills: shaded Rung stub on current-support rungs; all-white on projection rungs.
    out.append(rect(x_left, y, card_w, row_h, fill=PAPER, stroke="none", sw=0, rx=rx))
    if not row.is_projection:
        stub_w = C2_X - x_left
        out.append(left_rounded_bar(x_left, y, stub_w, row_h, rx, fill=PRINT_TINT))

    # Flush tier-coded left rail.
    rail_elems, _rail_span = draw_left_rail(x_left, y, row_h, row.tier, rx)
    out.extend(rail_elems)

    # Subtle internal vertical column seams.
    if row.is_projection:
        out.append(line(C2_X, y + 0.5, C2_X, y + row_h - 0.5, stroke=GRAY_DARK, sw=0.85, dash="2.6,2.0"))
        out.append(line(C3_X, y + 0.5, C3_X, y + row_h - 0.5, stroke=GRAY_LIGHT, sw=0.85, dash="2.6,2.0"))
        out.append(line(C4_X, y + 0.5, C4_X, y + row_h - 0.5, stroke=GRAY_LIGHT, sw=0.85, dash="2.6,2.0"))
    else:
        out.append(line(C2_X, y + 0.4, C2_X, y + row_h - 0.4, stroke=INK, sw=0.90))
        out.append(line(C3_X, y + 0.5, C3_X, y + row_h - 0.5, stroke=GRAY_LIGHT, sw=0.85))
        out.append(line(C4_X, y + 0.5, C4_X, y + row_h - 0.5, stroke=GRAY_LIGHT, sw=0.85))

    # Outer card outline drawn over fills and seams so corners stay razor-sharp.
    if row.is_projection:
        out.append(rect(x_left, y, card_w, row_h, fill="none", stroke=GRAY_DARK, sw=1.05, rx=0, dash="4.4,2.4"))
    else:
        out.append(rect(x_left, y, card_w, row_h, fill="none", stroke=INK, sw=1.00, rx=rx))

    # Column 1: ordinal rung chip fixed relative to x_left for an exact 3.0 pt step diagonal.
    chip_s = 12.4
    chip_x = x_left + 10.8
    chip_y = yc - chip_s / 2.0
    if row.is_projection:
        out.append(rect(chip_x, chip_y, chip_s, chip_s, fill=PAPER, stroke=GRAY_DARK, sw=0.90, rx=0, dash="2.4,1.5"))
        out.append(text(chip_x + chip_s / 2.0, yc + 2.65, str(row.num), size=8.0, weight="bold", fill=GRAY_DARK))
    else:
        out.append(rect(chip_x, chip_y, chip_s, chip_s, fill=PAPER, stroke=INK, sw=0.90, rx=1.8))
        out.append(text(chip_x + chip_s / 2.0, yc + 2.65, str(row.num), size=8.0, weight="bold", fill=INK))

    name_x = chip_x + chip_s + 3.8
    out.append(text(name_x, yc + 2.68, row.name, size=8.0, weight="bold", fill=INK, anchor="start"))

    # Column 2: what a person validates.
    out.extend(multiline_text(C2_X + 5.8, yc, row.validates, size=8.0, fill=INK, anchor="start", leading=9.6))

    # Column 3: minimum prerequisite before claiming the rung.
    out.extend(multiline_text(C3_X + 5.8, yc, row.prerequisite, size=8.0, fill=INK, anchor="start", leading=9.6))

    # Column 4: B&W-distinct status badge + explicit spine status phrasing.
    badge_x = C4_X + 5.0
    badge_w = 22.6
    badge_h = 15.6
    out.extend(status_badge(badge_x, yc, badge_w, badge_h, row.tier))
    stat_x = badge_x + badge_w + 5.0
    out.extend(multiline_text(stat_x, yc, row.status, size=8.0, fill=INK, anchor="start", leading=9.5))

    return out


def draw_stop_emblem(cx: float, cy: float, r: float = 5.2) -> list[str]:
    """Emit a crisp inverted white no-entry ring with horizontal stop bar."""
    return [
        f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="none" stroke="{PAPER}" stroke-width="1.15"/>',
        rect(cx - 2.9, cy - 0.95, 5.8, 1.90, fill=PAPER, stroke="none", sw=0, rx=0.3),
    ]


def draw_boundary(y_bnd: float) -> list[str]:
    """Emit the full-width twin-track dashed projection barrier with knockout pill."""
    out: list[str] = []
    # Twin-track dashed horizontal rail (ink + accent) with solid vertical end-cap bars.
    out.append(line(MX, y_bnd - 1.55, RIGHT, y_bnd - 1.55, stroke=INK, sw=1.20, dash="6.4,3.2"))
    out.append(line(MX, y_bnd + 1.55, RIGHT, y_bnd + 1.55, stroke=ACCENT, sw=1.20, dash="6.4,3.2"))
    out.append(line(MX + 0.75, y_bnd - 5.6, MX + 0.75, y_bnd + 5.6, stroke=INK, sw=1.50))
    out.append(line(RIGHT - 0.75, y_bnd - 5.6, RIGHT - 0.75, y_bnd + 5.6, stroke=INK, sw=1.50))

    # Centered knockout pill leaving ~29 pt of visible twin-track rail on each flank.
    pill_w = 304.0
    pill_h = 19.8
    pill_x = (W - pill_w) / 2.0
    pill_y = y_bnd - pill_h / 2.0
    halo_pad = 3.2
    out.append(
        rect(
            pill_x - halo_pad,
            pill_y - 1.6,
            pill_w + 2 * halo_pad,
            pill_h + 3.2,
            fill=PAPER,
            stroke="none",
            sw=0,
        )
    )
    out.append(rect(pill_x, pill_y, pill_w, pill_h, fill=PAPER, stroke="none", sw=0, rx=2.2))

    cap_w = 18.4
    out.append(left_rounded_bar(pill_x, pill_y, cap_w, pill_h, 2.2, fill=ACCENT))
    out.append(line(pill_x + cap_w, pill_y + 0.4, pill_x + cap_w, pill_y + pill_h - 0.4, stroke=INK, sw=0.95))
    out.extend(draw_stop_emblem(pill_x + cap_w / 2.0, y_bnd))

    out.append(rect(pill_x, pill_y, pill_w, pill_h, fill="none", stroke=INK, sw=1.20, rx=2.2))
    label_cx = pill_x + cap_w + (pill_w - cap_w) / 2.0
    out.append(text(label_cx, y_bnd + 2.68, BOUNDARY_TEXT, size=8.0, weight="bold", fill=INK, anchor="middle"))
    return out


def draw() -> str:
    """Assemble the complete Figure 21-2 live-text SVG."""
    body: list[str] = [rect(0.0, 0.0, W, H, fill=PAPER, stroke="none", sw=0)]

    # 1. Header block: title, right-aligned qualitative-model badge, subtitle, rule.
    body.append(text(MX, 16.0, HEADER_TITLE, size=9.4, weight="bold", fill=INK, anchor="start"))
    tag_w = 84.5
    tag_h = 14.8
    tag_x = RIGHT - tag_w
    tag_y = 5.6
    body.append(rect(tag_x, tag_y, tag_w, tag_h, fill=PRINT_TINT, stroke=GRAY_DARK, sw=0.85, rx=2.0, dash="2.8,1.8"))
    body.append(text(tag_x + tag_w / 2.0, tag_y + 10.0, PILL_TEXT, size=8.0, fill=INK, anchor="middle"))
    body.append(text(MX, 30.8, SUBTITLE, size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(line(MX, 37.6, RIGHT, 37.6, stroke=INK, sw=1.15))

    # 2. Four aligned column headers with redundant inverted vs. tinted styling.
    hdr_y = 43.8
    hdr_h = 24.4
    hdr_yc = hdr_y + hdr_h / 2.0

    body.append(rect(C1_X, hdr_y, C1_W, hdr_h, fill=INK, stroke=INK, sw=0.95))
    body.append(text(C1_X + C1_W / 2.0, hdr_y + 10.1, "Rung", size=8.2, weight="bold", fill=PAPER))
    body.append(text(C1_X + C1_W / 2.0, hdr_y + 19.8, "1 to 7, stepped", size=8.0, fill=PAPER))

    body.append(rect(C2_X, hdr_y, C2_W, hdr_h, fill=PRINT_TINT, stroke=INK, sw=0.95))
    body.extend(multiline_text(C2_X + C2_W / 2.0, hdr_yc, ("Person", "validates"), size=8.0, weight="bold", anchor="middle", leading=9.4))

    body.append(rect(C3_X, hdr_y, C3_W, hdr_h, fill=PRINT_TINT, stroke=INK, sw=0.95))
    body.extend(multiline_text(C3_X + C3_W / 2.0, hdr_yc, ("Minimum", "prerequisite"), size=8.0, weight="bold", anchor="middle", leading=9.4))

    body.append(rect(C4_X, hdr_y, C4_W, hdr_h, fill=ACCENT, stroke=INK, sw=0.95))
    body.append(line(C4_X + 1.6, hdr_y + hdr_h - 2.1, C4_X + C4_W - 1.6, hdr_y + hdr_h - 2.1, stroke=PAPER, sw=0.85))
    body.append(text(C4_X + C4_W / 2.0, hdr_y + 9.6, "Spine status", size=8.2, weight="bold", fill=PAPER))
    body.append(text(C4_X + C4_W / 2.0, hdr_y + 19.0, "badge and label", size=8.0, fill=PAPER))

    # 3. Upper readiness zone label + rows 1 to 5.
    z1_y = 78.6
    body.append(rect(MX, z1_y - 5.4, 6.0, 6.0, fill=INK, stroke=INK, sw=0.85, rx=1.0))
    body.append(text(MX + 9.4, z1_y + 0.2, "Current support rungs", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(
        text(
            MX + 95.0,
            z1_y + 0.2,
            "(baseline, evidence, or mechanism; gate each step)",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    row_h = 30.0
    row_gap = 4.0
    y_upper_start = 84.0
    for idx in range(5):
        y_row = y_upper_start + idx * (row_h + row_gap)
        body.extend(draw_row(ROWS[idx], y_row, row_h))
    # Upper block terminates at y = 84.0 + 4 * 34.0 + 30.0 = 250.0 pt.

    # 4. Prominent projection boundary band (y = 250.0 to 290.0, center 270.0 pt).
    body.extend(draw_boundary(270.0))

    # 5. Lower projection zone label + rows 6 and 7 (aligned to row 6 left step x = 17.0).
    z2_x = MX + 5 * STEP_DX  # 17.0 pt
    z2_y = 299.6
    body.append(rect(z2_x, z2_y - 5.6, 6.4, 6.4, fill=PAPER, stroke="none", sw=0))
    body.append(line(z2_x + 1.0, z2_y - 0.1, z2_x + 5.5, z2_y - 4.6, stroke=GRAY_DARK, sw=0.85))
    body.append(rect(z2_x, z2_y - 5.6, 6.4, 6.4, fill="none", stroke=GRAY_DARK, sw=0.85, dash="2.2,1.2"))
    body.append(text(z2_x + 9.6, z2_y + 0.2, "Projection rungs", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(
        text(
            z2_x + 73.6,
            z2_y + 0.2,
            "(unverified at pilot scale; do not schedule as present)",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    y_lower_start = 305.0
    for offset in range(2):
        y_row = y_lower_start + offset * (row_h + row_gap)
        body.extend(draw_row(ROWS[5 + offset], y_row, row_h))
    # Lower block terminates at y = 305.0 + 34.0 + 30.0 = 369.0 pt.

    # 6. Bottom recurring pilot review-cadence strip (3 equal cards joined by arrows).
    strip_y = 381.5
    strip_h = 54.0
    body.append(rect(MX, strip_y, UW, strip_h, fill=PRINT_TINT, stroke=INK, sw=0.95, rx=2.0))
    body.append(
        text(MX + 7.0, strip_y + 12.2, "Recurring pilot review checkpoints", size=8.0, weight="bold", fill=INK, anchor="start")
    )
    body.append(
        text(
            RIGHT - 7.0,
            strip_y + 12.2,
            "Review intervals, not dated outcomes",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="end",
        )
    )

    inner_pad = 7.0
    gutter = 20.1
    card_w = (UW - 2.0 * inner_pad - 2.0 * gutter) / 3.0  # 103.0 pt
    card_y = strip_y + 18.2
    card_h = 29.2
    card_yc = card_y + card_h / 2.0
    tab_w = 3.4

    for idx, (day_label, action_label) in enumerate(CHECKPOINTS):
        cx0 = MX + inner_pad + idx * (card_w + gutter)
        body.append(rect(cx0, card_y, card_w, card_h, fill=PAPER, stroke="none", sw=0, rx=1.8))
        body.append(left_rounded_bar(cx0, card_y, tab_w, card_h, 1.8, fill=INK))
        body.append(rect(cx0, card_y, card_w, card_h, fill="none", stroke=INK, sw=0.90, rx=1.8))
        tcx = cx0 + tab_w + (card_w - tab_w) / 2.0
        body.append(text(tcx, card_y + 11.6, day_label, size=8.2, weight="bold", fill=INK, anchor="middle"))
        body.append(text(tcx, card_y + 22.4, action_label, size=8.0, fill=INK, anchor="middle"))
        if idx < 2:
            # Bare shaft = 20.1 - 2 * 0.85 - 4.90 = 13.50 pt (>= 12.0 pt floor).
            body.extend(arrow_right_filled(cx0 + card_w, cx0 + card_w + gutter, card_yc, stroke=INK, sw=1.00))

    # 7. Single-row monochrome-safe badge legend reproducing exact status badges.
    leg_rule_y = 442.8
    body.append(line(MX, leg_rule_y, RIGHT, leg_rule_y, stroke=GRAY_LIGHT, sw=0.85))
    leg_yc = 454.2
    leg_h = 13.2
    legend_items: tuple[tuple[float, float, str, str], ...] = (
        (2.0, 17.5, "B", "Baseline"),
        (62.4, 18.8, "E", "Evidence"),
        (125.8, 19.2, "P", "Partial"),
        (182.1, 17.5, "M", "Mechanisms"),
        (256.5, 20.5, "Pr", "Projection (unscheduled)"),
    )
    for lx, lbw, ltier, ltext in legend_items:
        body.extend(status_badge(lx, leg_yc, lbw, leg_h, ltier))
        body.append(text(lx + lbw + 3.8, leg_yc + 2.65, ltext, size=8.0, fill=INK, anchor="start"))

    # 8. Footer framing and caption pointer.
    body.append(text(MX, 470.8, FOOTER_TEXT, size=8.0, fill=GRAY_DARK, anchor="start"))

    return svg(W, H, body, TITLE_SPEC, ALT)


def main() -> int:
    """Write source SVG, rendered PDF and outlined SVG, and sidecar spec."""
    out_dir = FIGURES / "ch21"
    out_dir.mkdir(parents=True, exist_ok=True)
    src_svg = out_dir / f"{SLUG}.src.svg"
    spec_md = out_dir / f"{SLUG}.spec.md"

    src_svg.write_text(draw(), encoding="utf-8")
    finish(src_svg)
    spec_md.write_text(
        SPEC.format(
            title=TITLE_SPEC,
            w=W,
            h=H,
            h_in=H / PT_PER_IN,
            caption=CAPTION,
            alt=ALT,
        ),
        encoding="utf-8",
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
