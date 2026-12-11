#!/usr/bin/env python3
"""The validation stack, drawn once and reused (tips/03-format-spec.md, §6.3).

Seven stacked horizontal levels matching docs/02-spine.md ("Validation stack" and
"Six Zeros"), from characters at the bottom to objectives and taste at the top. A
marker column shows the rung where a person stands at each level, using the same
evidence-vs-projection glyph convention as tools/figures/ladder.py.

    python3 tools/figures/validation_stack.py
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from ladder import status_marker  # noqa: E402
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
    rect,
    svg,
    text,
)

# Ordered bottom (lowest level inspected by a person) to top (highest).
# (level_label, what_it_means, rung_zero, unlock_short, status_kind)
LEVELS: list[tuple[str, str, str, str, str]] = [
    ("Characters", "Typing and editing lines directly", "1x", "Craft", "baseline"),
    ("Diffs", "Reading every proposed code change", "10x", "Assistance", "evidence"),
    ("Task results", "Checking finished single-agent output", "100x", "Delegation", "evidence"),
    ("Plans and merges", "Approving workplans and landing order", "1,000x", "Parallelism", "partial"),
    ("Checks", "Maintaining canon, oracles, and gates", "10,000x", "Self-verification", "partial"),
    ("Evaluators", "Guarding scores, traces, and tuning loops", "100,000x", "Self-improvement", "projection"),
    ("Objectives and taste", "Choosing what counts as a valuable solution", "1,000,000x", "Invention (peak)", "projection"),
]

TITLE = "The validation stack and where the person stands at each rung"
ALT = (
    "A vertical stack of seven equal horizontal bars showing what a person inspects, rising from Characters at the bottom "
    "to Objectives and taste at the top. A vertical axis beside the stack connects seven markers indicating the matching "
    "rung of the Six Zeros model: Characters at 1x Craft (filled black circle, baseline); "
    "Diffs at 10x Assistance (filled teal square, evidence); "
    "Task results at 100x Delegation (filled teal square, evidence); "
    "Plans and merges at 1,000x Parallelism (half-filled teal square, partial evidence); "
    "Checks at 10,000x Self-verification (half-filled teal square, partial or thin evidence); "
    "Evaluators at 100,000x Self-improvement (hollow circle, projection, dashed bar); "
    "Objectives and taste at 1,000,000x Invention peak (hollow circle, projection, dashed bar). "
    "Each bar carries a one-phrase horizontal summary. A footer notes the validation bound (leverage cannot exceed 1/h) "
    "and states that the rung exponents are a model."
)


def draw() -> str:
    W = TEXT_WIDTH_IN * PT_PER_IN  # 367.2 pt (5.1 in <= 5.5 in max)
    mx = 4.0
    stack_x = mx
    stack_w = 212.0
    spine_x = 236.0  # vertical rung-marker rail
    label_x = 247.0  # rung text to the right of marker

    y_top = 36.0
    layer_h = 28.0
    layer_gap = 4.0
    n = len(LEVELS)

    body: list[str] = [rect(0, 0, W, 320, fill=PAPER, stroke="none", sw=0)]

    # Column headers (all horizontal, sentence case, >= 8 pt).
    body.append(text(stack_x, 14.0, "What the person inspects", size=8.5, weight="bold", fill=INK, anchor="start"))
    body.append(text(spine_x - 4.0, 14.0, "Person stands here", size=8.5, weight="bold", fill=ACCENT, anchor="start"))
    body.append(line(mx, 20.0, W - mx, 20.0, stroke=GRAY_LIGHT, sw=0.7))

    # Small horizontal caption above the stack direction arrow (no rotated text).
    body.append(text(stack_x + stack_w / 2.0, 31.0, "Higher abstraction  ↑", size=8.0, style="italic", fill=GRAY_DARK))

    ys = [y_top + (n - 1 - i) * (layer_h + layer_gap) for i in range(n)]

    # Vertical rail connecting the person-position markers from bottom rung to top rung.
    y_bot_c = ys[0] + layer_h / 2.0
    y_mid_c = ys[4] + layer_h / 2.0  # top of evidence/partial rows (10,000x)
    y_top_c = ys[n - 1] + layer_h / 2.0
    body.append(line(spine_x, y_bot_c, spine_x, y_mid_c, stroke=INK, sw=1.1))
    body.append(line(spine_x, y_mid_c, spine_x, y_top_c + 4.5, stroke=GRAY_DARK, sw=1.0, dash="2.8 2.0"))

    # Stacked layers + rung markers.
    for i, (level, desc, zero, unlock_short, kind) in enumerate(LEVELS):
        y = ys[i]
        yc = y + layer_h / 2.0
        is_proj = kind == "projection"
        fill = PAPER if is_proj else TINT
        stroke = GRAY_DARK if is_proj else INK
        sw = 1.1 if kind == "evidence" else 0.85
        dash = "3.0 2.0" if is_proj else ""

        body.append(rect(stack_x, y, stack_w, layer_h, fill=fill, stroke=stroke, sw=sw, dash=dash))
        body.append(text(stack_x + 8.0, y + 11.8, f"{i + 1}. {level}", size=8.5, weight="bold", fill=INK, anchor="start"))
        body.append(text(stack_x + 8.0, y + 22.3, desc, size=8.0, fill=GRAY_DARK, anchor="start"))

        # Short pointer arrow from the rung marker pointing at the layer the person inspects.
        body.append(
            line(
                spine_x - 5.2,
                yc,
                stack_x + stack_w + 1.5,
                yc,
                stroke=GRAY_DARK if is_proj else ACCENT,
                sw=0.9,
                dash="2.0 1.6" if is_proj else "",
                marker="arrow-gray" if is_proj else "arrow-accent",
            )
        )

        # Marker glyph on the vertical rail (matches ladder.py).
        body.append(status_marker(spine_x, yc, kind, r=4.0))

        # Rung label beside the marker.
        body.append(text(label_x, y + 11.8, zero, size=8.5, weight="bold", fill=INK, anchor="start"))
        body.append(text(label_x, y + 22.3, unlock_short, size=8.0, fill=GRAY_DARK, anchor="start"))

    # Legend (shared convention with ladder.py).
    y_leg_rule = ys[0] + layer_h + 13.0
    body.append(line(mx, y_leg_rule, W - mx, y_leg_rule, stroke=GRAY_LIGHT, sw=0.7))

    yl = y_leg_rule + 13.0
    legend_items = [
        (mx + 5.0, "baseline", "Baseline"),
        (mx + 58.0, "evidence", "Evidence"),
        (mx + 114.0, "partial", "Partial / thin evidence"),
        (mx + 220.0, "projection", "Projection (dashed)"),
    ]
    for lx, lkind, llabel in legend_items:
        body.append(status_marker(lx, yl - 2.6, lkind, r=3.3))
        body.append(text(lx + 7.0, yl, llabel, size=8.0, fill=INK, anchor="start"))

    # Grounding note.
    yn = yl + 14.0
    body.append(
        text(
            mx,
            yn,
            "Each step moves human attention one layer higher; by the validation bound, leverage ≤ 1/h.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(
        text(
            mx,
            yn + 10.5,
            "Rung exponents are a labeled model. Markers match the Six Zeros ladder.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    H = yn + 17.0
    body[0] = rect(0, 0, W, H, fill=PAPER, stroke="none", sw=0)
    return svg(W, H, body, TITLE, ALT)


SPEC = """# Figure shared-validation-stack: {title}

- **Figure id:** shared-validation-stack (reused in Chapter 3 as the validation stack figure)
- **Title:** {title}
- **Kind:** diagram, drawn once and reused (tips/03-format-spec.md, §6.3)
- **Purpose:** show the seven levels of what a person inspects, stacked from characters to objectives and taste, with markers locating where the person stands at each rung of the Six Zeros model
- **Data:** docs/02-spine.md, "Definitions" (validation stack) and "Six Zeros" table; model exponents, not measurements
- **Elements:** seven stacked horizontal layers numbered 1 (Characters) at bottom to 7 (Objectives and taste) at top, each with a concise horizontal phrase; vertical rail to the right holding one shape-coded marker per rung (shared glyph legend with `figures/shared/ladder`: solid black circle = baseline, filled accent square = evidence, half-filled accent square = partial or thin evidence, hollow circle with dashed layer = projection); horizontal pointer arrows from each marker to its inspected layer; rung label and unlock name beside each marker; legend row and two-line note referencing the validation bound (1/h)
- **The one thing to see:** higher leverage does not remove human accountability; it moves human inspection up the stack from characters to objectives and taste
- **Alt text:** {alt}
- **Source:** `tools/figures/validation_stack.py`. Do not redraw or relabel; change the generator.
"""


def main() -> int:
    dest = FIGURES / "shared" / "validation-stack"
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    src.write_text(draw())
    finish(src)
    dest.with_name(dest.name + ".spec.md").write_text(SPEC.format(title=TITLE, alt=ALT))
    print(f"validation_stack: wrote {src.name}, validation-stack.svg, validation-stack.pdf, validation-stack.spec.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())
