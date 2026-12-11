#!/usr/bin/env python3
"""Draw Figure 5-1: Twelve principles, each with its violation smell.

One-page architecture review reference card for Chapter 5, Section 5.2 of
The Last Commit. Pairs the twelve principles verbatim from docs/02-spine.md
(lines 115-126) with their violation smells per the Chapter 5 plan wording
("piece" in row 3; "unchanged checkout" in row 11).

Encodes principle versus violation smell redundantly across position, fill,
border style, marker shape, polarity, and type weight so nothing relies on
color alone in black-and-white print.

    python3 tools/figures/ch05_principles.py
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

TITLE = "Twelve principles, each with its violation smell"
CAPTION = "Figure 5-1. Twelve principles, each beside the smell that gives its violation away."
ALT = (
    "Twelve numbered rows, each principle beside its violation smell. "
    "1, Autonomy follows verification: a green board on a change nobody independent has scored. "
    "2, Make intent executable: a prompt with no non-goals and no oracle. "
    "3, Decompose until the cheapest capable model can pass the check: a piece with no check, "
    "or a piece that still needs the strongest model because the task was not decomposed. "
    "4, Treat context as a budget: a window that holds the repository, the chat, "
    "and the oracle the worker should not see. "
    "5, Constrain the action space: a menu no one can name the worst action for. "
    "6, Design for blast radius: a token that can deploy, comment, and merge "
    "because one credential was convenient. "
    "7, Separate the doer from the judge: a visible test the author of the patch also authored. "
    "8, One accountable human per change: a shared service account and no person "
    "who can say why the grant existed. "
    "9, Reduce variety: a new helper for every task and no map of who owns the old one. "
    "10, Trace everything: a sentence that says done and a tree nobody can rebuild. "
    "11, Fix the harness, not the output: a second sample from the same unchanged checkout. "
    "12, Price every loop: a fleet with no meter and a definition of done that changes between reports."
)

# (number, wrapped_principle_lines_verbatim, wrapped_violation_smell_lines)
# Line breaks are balanced explicitly against Linux Biolinum O advance widths.
ROWS: list[tuple[int, tuple[str, ...], tuple[str, ...]]] = [
    (
        1,
        ("Autonomy follows verification.",),
        ("A green board on a change", "nobody independent has scored."),
    ),
    (
        2,
        ("Make intent executable.",),
        ("A prompt with no non-goals and no oracle.",),
    ),
    (
        3,
        ("Decompose until the", "cheapest capable model", "can pass the check."),
        (
            "A piece with no check, or a piece that",
            "still needs the strongest model because",
            "the task was not decomposed.",
        ),
    ),
    (
        4,
        ("Treat context as a budget.",),
        (
            "A window that holds the repository, the chat,",
            "and the oracle the worker should not see.",
        ),
    ),
    (
        5,
        ("Constrain the action space.",),
        ("A menu no one can name the worst action for.",),
    ),
    (
        6,
        ("Design for blast radius.",),
        (
            "A token that can deploy, comment, and merge",
            "because one credential was convenient.",
        ),
    ),
    (
        7,
        ("Separate the doer", "from the judge."),
        ("A visible test the author of", "the patch also authored."),
    ),
    (
        8,
        ("One accountable", "human per change."),
        (
            "A shared service account and no person",
            "who can say why the grant existed.",
        ),
    ),
    (
        9,
        ("Reduce variety.",),
        ("A new helper for every task and", "no map of who owns the old one."),
    ),
    (
        10,
        ("Trace everything.",),
        ("A sentence that says done and", "a tree nobody can rebuild."),
    ),
    (
        11,
        ("Fix the harness, not the output.",),
        ("A second sample from the", "same unchanged checkout."),
    ),
    (
        12,
        ("Price every loop.",),
        (
            "A fleet with no meter and a definition",
            "of done that changes between reports.",
        ),
    ),
]

SPEC = """# Figure 5-1: {title}

- **Figure ID:** fig-05-1
- **Title:** {title}
- **Kind:** one-page architecture reference card diagram (docs/04-format.md, Figures)
- **Section:** 5.2 (Principles of Good Agentic Architecture)
- **Purpose:** present the twelve principles of good agentic architecture verbatim alongside a concrete violation smell for each so a reviewer can run a design review as twelve checks
- **Data:** none; teaching reference card pairing the twelve principles verbatim from `docs/02-spine.md` (lines 115–126) with the violation smells adopted in `records/ch05.plan.md` (lines 117–122)
- **Elements:** header block with title, concise subtitle, and full-width horizontal rule; two column header bars distinguishing Principle (bold white text and number mark on solid accent fill framed in solid black) from Violation smell (bold black text with italic parenthetical cue and hollow diamond marker on open white fill framed with a dashed black border); twelve numbered horizontal rows (1 through 12), each joining a tinted, solid-bordered principle card (full-height solid accent numeral rail carrying an inverted bold white number, internal vertical divider, and bold verbatim principle text) by a centered right-pointing horizontal arrow with clear gaps at both box edges to an open white, dashed-bordered violation smell card (centered hollow diamond marker and regular-weight smell text, reading piece in row 3 and unchanged checkout in row 11 per the Chapter 5 plan ruling); bottom light hairline separator, monochrome-safe legend row explaining the principle card, arrow cue, and violation smell card, and a one-line footer reading note. Polarity, fill tint, border pattern, marker shape, position, and font weight reinforce color so every distinction holds in black-and-white print.
- **The one thing to see:** Each principle has a sign a reviewer can look for, so a review is twelve checks.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch05_principles.py`. Do not redraw or relabel; change the generator.
"""

ROW_HEIGHTS = {1: 20.5, 2: 28.5, 3: 38.5}


def diamond(cx: float, cy: float, r: float, stroke: str = INK, fill: str = PAPER, sw: float = 0.80) -> str:
    """Emit a crisp closed hollow-or-filled diamond centered at (cx, cy)."""
    d = f"M{cx:.2f},{cy - r:.2f} L{cx + r:.2f},{cy:.2f} L{cx:.2f},{cy + r:.2f} L{cx - r:.2f},{cy:.2f} Z"
    return path(d, stroke=stroke, sw=sw, fill=fill)


def multiline_centered(
    x: float,
    yc: float,
    lines: tuple[str, ...],
    size: float,
    leading: float,
    weight: str = "normal",
    fill: str = INK,
    cap_ratio: float = 0.65,
) -> list[str]:
    """Emit left-anchored lines optically centered around vertical midline yc."""
    n = len(lines)
    y0 = yc - ((n - 1) * leading) / 2.0 + (cap_ratio * size) * 0.5
    return [
        text(x, y0 + i * leading, line_txt, size=size, weight=weight, fill=fill, anchor="start")
        for i, line_txt in enumerate(lines)
    ]


def verify_copy() -> None:
    """Guard alt-text hygiene and row-to-alt-text parity at generation time."""
    assert '"' not in ALT and "{" not in ALT and "}" not in ALT, "Alt text contains forbidden quotes or braces"
    rebuilt = ["Twelve numbered rows, each principle beside its violation smell."]
    for num, p_lines, s_lines in ROWS:
        principle = " ".join(p_lines).rstrip(".")
        smell_full = " ".join(s_lines)
        smell = smell_full[0].lower() + smell_full[1:]
        rebuilt.append(f"{num}, {principle}: {smell}")
    assert " ".join(rebuilt) == ALT, "Row text drifted from Figure 5-1 alt text"


def draw() -> str:
    verify_copy()

    W = TEXT_WIDTH_IN * PT_PER_IN  # 367.2 pt (5.10 in)
    mx = 4.0
    right = W - mx  # 363.2 pt

    # Horizontal column grid (all coordinates within [mx, right])
    p_x = mx
    num_w = 18.5
    p_w = 152.0  # principle card right edge = 156.0 pt
    p_right = p_x + p_w
    p_text_x = p_x + num_w + 6.5  # 29.0 pt (leaves >= 10.7 pt right pad at 8.2 pt bold)

    # 22.0 pt gutter; arrow marker has markerWidth=7, refX=9 (extends +0.7 past x2, 6.3 behind x2).
    # Shaft length is (176.1 - 6.3) - 157.2 = 12.6 pt (>= 12 pt) with >= 0.77 pt ink clearance each side.
    gutter = 22.0
    s_x = p_right + gutter  # 178.0 pt
    s_w = right - s_x  # 185.2 pt
    arr_x1 = p_right + 1.2  # 157.2 pt
    arr_x2 = s_x - 1.9  # 176.1 pt (tip at 176.8 pt, box left stroke ink starts at 177.6 pt)

    dia_x = s_x + 8.5  # 186.5 pt
    dia_r = 2.55
    s_text_x = s_x + 16.5  # 194.5 pt (leaves >= 14.2 pt right pad at 8.1 pt regular)

    p_size = 8.2
    s_size = 8.1
    leading = 9.7
    row_gap = 3.7

    rows_y0 = 61.5
    total_rows_h = sum(ROW_HEIGHTS[max(len(p), len(s))] for _, p, s in ROWS) + row_gap * (len(ROWS) - 1)
    rows_bot = rows_y0 + total_rows_h
    leg_rule_y = rows_bot + 7.5
    leg_cy = leg_rule_y + 11.5
    foot_y = leg_cy + 14.0
    H = round(foot_y + 6.5, 1)  # 478.0 pt (<= 545 pt one-page target)

    body: list[str] = [rect(0, 0, W, H, fill=PAPER, stroke="none", sw=0)]

    # ── Header ───────────────────────────────────────────────────────────────
    body.append(text(mx, 14.8, TITLE, size=10.6, weight="bold", fill=INK, anchor="start"))
    body.append(
        text(
            mx,
            26.2,
            "One-page architecture review card  ·  Twelve checks a reviewer can inspect",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(line(mx, 32.0, right, 32.0, stroke=INK, sw=1.0))

    # ── Column headers ───────────────────────────────────────────────────────
    hdr_y = 37.5
    hdr_h = 18.0
    hdr_yc = hdr_y + hdr_h / 2.0

    # Left column header: solid accent bar with white inverted typography
    body.append(rect(p_x, hdr_y, p_w, hdr_h, fill=ACCENT, stroke=INK, sw=0.85))
    body.append(line(p_x + num_w, hdr_y + 0.4, p_x + num_w, hdr_y + hdr_h - 0.4, stroke=PAPER, sw=0.80))
    body.append(text(p_x + num_w / 2.0, hdr_yc + 2.65, "#", size=8.2, weight="bold", fill=PAPER, anchor="middle"))
    body.append(text(p_text_x, hdr_yc + 2.7, "Principle", size=8.3, weight="bold", fill=PAPER, anchor="start"))

    # Right column header: open white bar with dashed dark frame + hollow diamond
    body.append(rect(s_x, hdr_y, s_w, hdr_h, fill=PAPER, stroke=INK, sw=0.85, dash="3.8,2.2"))
    body.append(diamond(dia_x, hdr_yc, dia_r, stroke=INK, fill=PAPER, sw=0.80))
    body.append(text(s_text_x, hdr_yc + 2.7, "Violation smell", size=8.3, weight="bold", fill=INK, anchor="start"))
    body.append(
        text(
            s_text_x + 60.5,
            hdr_yc + 2.65,
            "(sign a reviewer looks for)",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    # ── Twelve paired rows ───────────────────────────────────────────────────
    y = rows_y0
    for num, p_lines, s_lines in ROWS:
        n_lines = max(len(p_lines), len(s_lines))
        rh = ROW_HEIGHTS[n_lines]
        yc = y + rh / 2.0

        # Principle card: tinted field, solid accent number rail, solid black outline
        body.append(rect(p_x, y, p_w, rh, fill=TINT, stroke="none", sw=0))
        body.append(rect(p_x, y, num_w, rh, fill=ACCENT, stroke="none", sw=0))
        body.append(line(p_x + num_w, y, p_x + num_w, y + rh, stroke=INK, sw=0.80))
        body.append(rect(p_x, y, p_w, rh, fill="none", stroke=INK, sw=0.85))
        body.append(text(p_x + num_w / 2.0, yc + 2.65, str(num), size=8.2, weight="bold", fill=PAPER, anchor="middle"))
        body.extend(multiline_centered(p_text_x, yc, p_lines, size=p_size, leading=leading, weight="bold", fill=INK, cap_ratio=0.645))

        # Horizontal connector arrow (clear gaps outside both card borders)
        body.append(line(arr_x1, yc, arr_x2, yc, stroke=GRAY_DARK, sw=0.85, marker="arrow-gray"))

        # Violation smell card: open paper field, dashed dark border, hollow diamond marker
        body.append(rect(s_x, y, s_w, rh, fill=PAPER, stroke=GRAY_DARK, sw=0.80, dash="3.8,2.2"))
        body.append(diamond(dia_x, yc, dia_r, stroke=INK, fill=PAPER, sw=0.80))
        body.extend(multiline_centered(s_text_x, yc, s_lines, size=s_size, leading=leading, weight="normal", fill=INK, cap_ratio=0.658))

        y += rh + row_gap

    # ── Legend and footer note ───────────────────────────────────────────────
    body.append(line(mx, leg_rule_y, right, leg_rule_y, stroke=GRAY_LIGHT, sw=0.80))

    # Legend 1: Principle card swatch
    l1_x = mx
    sw_h = 9.0
    sw_y = leg_cy - sw_h / 2.0
    body.append(rect(l1_x, sw_y, 15.0, sw_h, fill=TINT, stroke="none", sw=0))
    body.append(rect(l1_x, sw_y, 5.2, sw_h, fill=ACCENT, stroke="none", sw=0))
    body.append(line(l1_x + 5.2, sw_y, l1_x + 5.2, sw_y + sw_h, stroke=INK, sw=0.80))
    body.append(rect(l1_x, sw_y, 15.0, sw_h, fill="none", stroke=INK, sw=0.80))
    body.append(text(l1_x + 19.5, leg_cy + 2.6, "Principle (verbatim rule)", size=8.0, fill=INK, anchor="start"))

    # Legend 2: Arrow cue (same 18.9 pt line -> 12.6 pt visible shaft >= 12 pt)
    l2_x = 132.0
    body.append(line(l2_x, leg_cy, l2_x + 18.9, leg_cy, stroke=GRAY_DARK, sw=0.85, marker="arrow-gray"))
    body.append(text(l2_x + 24.0, leg_cy + 2.6, "breaks as", size=8.0, fill=GRAY_DARK, anchor="start"))

    # Legend 3: Violation smell swatch
    l3_x = 216.0
    body.append(rect(l3_x, sw_y, 15.0, sw_h, fill=PAPER, stroke=GRAY_DARK, sw=0.80, dash="3.0,1.6"))
    body.append(diamond(l3_x + 7.5, leg_cy, 2.05, stroke=INK, fill=PAPER, sw=0.80))
    body.append(text(l3_x + 19.5, leg_cy + 2.6, "Violation smell (watch-for sign)", size=8.0, fill=INK, anchor="start"))

    # Single-line reading note
    body.append(
        text(
            mx,
            foot_y,
            "Read each row as a review check: the rule on the left, the sign of a break on the right.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    return svg(W, H, body, TITLE, ALT)


def main() -> int:
    dest = FIGURES / "ch05" / "fig-05-1-twelve-principles"
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    src.write_text(draw(), encoding="utf-8")
    finish(src)
    dest.with_name(dest.name + ".spec.md").write_text(
        SPEC.format(title=TITLE, caption=CAPTION, alt=ALT),
        encoding="utf-8",
    )
    print(f"ch05_principles: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
