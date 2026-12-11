#!/usr/bin/env python3
"""The Six Zeros leverage ladder, drawn once and reused (tips/03-format-spec.md, §6.2).

Seven stepped rows matching docs/02-spine.md ("Six Zeros"): the bottleneck removed
appears on each riser between consecutive rungs. Evidence status is carried by both
marker shape/fill and explicit text labels so meaning never depends on color alone.
Labeled clearly as a model, not a measurement.

    python3 tools/figures/ladder.py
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
    rect,
    svg,
    text,
)

# (zero, unlock, bottleneck_removed_on_riser, chapters, status_kind, status_short)
# Ordered top (highest) to bottom (baseline) so the ladder ascends left to right.
RUNGS: list[tuple[str, str, str, str, str, str]] = [
    ("1x", "Craft", "", "Ch. 1", "baseline", "Baseline"),
    ("10x", "Assistance", "Removes typing", "Ch. 1, 4", "evidence", "Evidence, mixed"),
    ("100x", "Delegation: one agent", "Removes watching steps", "Ch. 7, 9", "evidence", "Evidence (verifiable)"),
    ("1,000x", "Parallelism: a fleet", "Removes one-at-a-time", "Ch. 8, 10", "partial", "Partial evidence"),
    ("10,000x", "Self-verification: forge", "Removes reading diffs", "Ch. 6, 11, 12", "partial", "Thin outcome evidence"),
    ("100,000x", "Self-improvement: tuning", "Removes static system", "Ch. 13, 14", "projection", "Projection"),
    ("1,000,000x", "Invention: search / one-shot", "Removes human-only ideas", "Ch. 15–17", "projection", "Projection (peak only)"),
]

TITLE = "The Six Zeros leverage ladder (model, not a measurement)"
ALT = (
    "A seven-step ascending diagram labeled as a model, not a measurement, running from 1x Craft at bottom left "
    "to 1,000,000x Invention: search or one-shot at top right. Each step shows its unlock, chapter reference, "
    "and evidence status with both a shape marker and text: 1x Craft (filled black circle, baseline, Ch. 1); "
    "10x Assistance (filled teal square, evidence mixed, Ch. 1 and 4, riser removes typing); "
    "100x Delegation (filled teal square, evidence on verifiable work, Ch. 7 and 9, riser removes watching steps); "
    "1,000x Parallelism (half-filled teal square, partial evidence, Ch. 8 and 10, riser removes one-at-a-time); "
    "10,000x Self-verification (half-filled teal square, thin outcome evidence, Ch. 6, 11, and 12, riser removes reading diffs); "
    "100,000x Self-improvement (hollow circle, projection, Ch. 13 and 14, riser removes static system); "
    "1,000,000x Invention (hollow circle, projection peak only, Ch. 15 to 17, riser removes human-only ideas). "
    "A footer notes that Voice (Ch. 18) is not a rung and protects the denominator of human attention."
)


def status_marker(cx: float, cy: float, kind: str, r: float = 3.8) -> str:
    """Distinct glyph per evidence class (never relies on color alone)."""
    if kind == "baseline":
        return f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{INK}" stroke="{INK}" stroke-width="0.9"/>'
    if kind == "evidence":
        return rect(cx - r, cy - r, 2 * r, 2 * r, fill=ACCENT, stroke=INK, sw=0.9)
    if kind == "partial":
        # Left half filled with accent, right half paper, full dark frame.
        return (
            rect(cx - r, cy - r, 2 * r, 2 * r, fill=PAPER, stroke="none", sw=0)
            + rect(cx - r, cy - r, r, 2 * r, fill=ACCENT, stroke="none", sw=0)
            + rect(cx - r, cy - r, 2 * r, 2 * r, fill="none", stroke=INK, sw=0.9)
        )
    # projection
    return f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{PAPER}" stroke="{INK}" stroke-width="1.1"/>'


def draw() -> str:
    W = TEXT_WIDTH_IN * PT_PER_IN  # 367.2 pt (5.1 in <= 5.5 in max)
    mx = 4.0
    y_top = 34.0
    row_h = 26.0
    row_gap = 13.0  # space for riser and bottleneck-removed label
    # Draw stair cards within [mx, x_stat - 8], with a fixed right column for status labels.
    x_stat = 262.0
    card_w = 180.0
    step_dx = (x_stat - 8.0 - mx - card_w) / 6.0  # 12.33 pt per step

    body: list[str] = [rect(0, 0, W, 360, fill=PAPER, stroke="none", sw=0)]

    # Header framing (all horizontal, sentence case, >= 8 pt).
    body.append(text(mx, 14.0, "Model exponents, not measurements", size=8.5, weight="bold", fill=INK, anchor="start"))
    body.append(text(x_stat, 14.0, "Status (Ch.)", size=8.5, weight="bold", fill=GRAY_DARK, anchor="start"))
    body.append(line(mx, 20.0, W - mx, 20.0, stroke=GRAY_LIGHT, sw=0.7))

    n = len(RUNGS)
    # Compute bottom-up row positions (i=0 -> 1x at bottom, i=6 -> 1Mx at top).
    ys = [y_top + (n - 1 - i) * (row_h + row_gap) for i in range(n)]
    xs = [mx + i * step_dx for i in range(n)]

    # Riser connectors between rung i-1 and rung i (bottleneck removed sits on the riser).
    for i in range(1, n):
        x_rise = xs[i] + 10.0
        y_from = ys[i - 1]
        y_to = ys[i] + row_h
        is_proj = RUNGS[i][4] == "projection"
        body.append(
            line(
                x_rise,
                y_from,
                x_rise,
                y_to + 1.0,
                stroke=GRAY_DARK if is_proj else INK,
                sw=0.9,
                dash="2.6 2.0" if is_proj else "",
                marker="arrow-gray" if is_proj else "arrow",
            )
        )
        # Horizontal bottleneck label directly to the right of the riser arrow.
        body.append(
            text(
                x_rise + 5.0,
                (y_from + y_to) / 2.0 + 2.8,
                RUNGS[i][2],
                size=8.0,
                style="italic",
                fill=GRAY_DARK,
                anchor="start",
            )
        )

    # Seven rung steps and right-hand status annotations.
    for i, (zero, unlock, _riser, chs, kind, status_short) in enumerate(RUNGS):
        x = xs[i]
        y = ys[i]
        is_proj = kind == "projection"
        fill = PAPER if is_proj else TINT
        stroke = GRAY_DARK if is_proj else INK
        dash = "3.0 2.0" if is_proj else ""
        body.append(rect(x, y, card_w, row_h, fill=fill, stroke=stroke, sw=0.9, dash=dash))

        # Status marker inside left edge of rung card.
        body.append(status_marker(x + 10.5, y + row_h / 2.0, kind, r=3.6))

        # Zero label + unlock description (two compact horizontal runs, >= 8 pt).
        body.append(text(x + 20.0, y + 11.2, zero, size=8.5, weight="bold", fill=INK, anchor="start"))
        body.append(text(x + 20.0, y + 21.5, unlock, size=8.0, fill=INK, anchor="start"))

        # Subtle horizontal guide rule from card right edge to status column.
        yc = y + row_h / 2.0
        body.append(line(x + card_w + 2.0, yc, x_stat - 3.0, yc, stroke=GRAY_LIGHT, sw=0.6, dash="1.5 2.0"))

        # Right-hand explicit status text and home chapters (zero overlap with card).
        body.append(text(x_stat, y + 11.2, status_short, size=8.0, fill=INK if not is_proj else GRAY_DARK, anchor="start"))
        body.append(text(x_stat, y + 21.5, chs, size=8.0, fill=GRAY_DARK, anchor="start"))

    # Legend row at bottom (horizontal, >= 8 pt).
    y_leg_rule = ys[0] + row_h + 14.0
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

    # Scope note matching docs/02-spine.md verbatim constraints.
    yn = yl + 14.0
    body.append(
        text(
            mx,
            yn,
            "1Mx is a peak on searchable, machine-checkable work, never a job average.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(
        text(
            mx,
            yn + 10.5,
            "Voice (Ch. 18) is not a rung; it protects the denominator (human attention).",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    H = yn + 17.0
    body[0] = rect(0, 0, W, H, fill=PAPER, stroke="none", sw=0)
    return svg(W, H, body, TITLE, ALT)


SPEC = """# Figure shared-ladder: {title}

- **Figure id:** shared-ladder (reused in Chapter 3 as the Six Zeros ladder figure)
- **Title:** {title}
- **Kind:** diagram, drawn once and reused (tips/03-format-spec.md, §6.2)
- **Purpose:** show the seven-rung Six Zeros leverage model ascending from craft (1x) to invention (1,000,000x), the bottleneck removed on each riser, and which rungs rest on evidence versus projection
- **Data:** docs/02-spine.md, "Six Zeros" table; conceptual model exponents, not empirical measurements
- **Elements:** seven stepped horizontal cards ascending left to right (1x Craft through 1,000,000x Invention: search / one-shot); vertical riser arrows between rungs labeled horizontally with the bottleneck removed; right-hand status and chapter column connected by faint leader lines; four distinct shape/fill markers (solid black circle = baseline, filled accent square = evidence, half-filled accent square = partial or thin outcome evidence, hollow circle with dashed card border = projection); legend row; two-line scope note stating 1Mx is a peak on machine-checkable work and Voice (Ch. 18) protects the attention denominator
- **The one thing to see:** each step targets a specific bottleneck, and the top two rungs (100,000x and 1,000,000x) are projections rather than measured gains
- **Alt text:** {alt}
- **Source:** `tools/figures/ladder.py`. Do not redraw or relabel; change the generator.
"""


def main() -> int:
    dest = FIGURES / "shared" / "ladder"
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    src.write_text(draw())
    finish(src)
    dest.with_name(dest.name + ".spec.md").write_text(SPEC.format(title=TITLE, alt=ALT))
    print(f"ladder: wrote {src.name}, ladder.svg, ladder.pdf, ladder.spec.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())
