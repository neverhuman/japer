#!/usr/bin/env python3
"""Draw Figure 6-6: Public-repository agent-readiness scan (GAP-09).

Chapter 6 pure-vector two-panel empirical figure built strictly with
tools/figures/theme.py from experiments/gap09_public_scan/summary.json:
- Top badge: PRE-REGISTERED SCAN (N = 60)
- Panel A (top): Horizontal bar chart of the 10 static structural readiness
  checks across all 60 public OSS repositories (sorted high to low from CI
  workflow config at 100.0% down to bounded file size p95 <= 600L at 41.7%),
  plotted on a zero-based 0% to 100% axis with 95% Wilson CI error bars,
  exact rate and k/60 counts, B&W-distinct styling separating prevalent checks
  (>= 70%, solid accent) from structural gaps (< 60%, diagonally hatched tint),
  and a callout box unpacking the guidance-doc check (CONTRIBUTING doc 73.3%
  [44/60], dedicated agent doc AGENTS.md/CLAUDE.md 23.3% [14/60], and
  architecture doc 3.3% [2/60]).
- Panel B (bottom): Horizontal dot-and-interval plot of repositories scoring
  >= 8/10 by language (n = 10 per language: Python 90%, C++ 90%, TypeScript
  80%, Java 80%, Go 60%, Rust 30%) aligned on the same 0% to 100% axis,
  with 95% Wilson CI whiskers, B&W-distinct markers (filled teal circle for
  >= overall vs. hollow white square for < overall), an Overall 71.7%
  [59.2%, 81.5%] dashed reference line over a diagonally hatched 95% CI band,
  and a concise note explaining why Rust library crates score lower (omitted
  Cargo.lock, cohesive long modules, and inline unit tests).
- Footer note: Dated Dec 11, 2026; 60 public GitHub repos (10/language).
  See experiments/gap09_public_scan/ and caption.

Pure vector, Linux Biolinum O only (every label >= 8.0 pt), every non-zero
stroke >= 0.85 pt, zero Unicode em dashes, zero rasters, zero ledger IDs
inside the artwork.

    SOURCE_DATE_EPOCH=1765411200 python3 tools/figures/ch06_readiness_scan.py
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any
from xml.sax.saxutils import escape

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
    ROOT,
    TEXT_WIDTH_IN,
    TINT,
    finish,
    line,
    path,
    rect,
    svg,
    text,
)

LEQ = "\u2264"
GEQ = "\u2265"
MIDDOT = "\u00b7"

FIG_ID = "fig-06-6"
SLUG = "fig-06-6-public-readiness-scan"
TITLE = "Public-repository agent-readiness scan"
SUBTITLE = f"10 static structural checks across 6 languages  {MIDDOT}  95% Wilson intervals"
BADGE = "PRE-REGISTERED SCAN (N = 60)"

CAPTION = (
    "Figure 6-6. Pre-registered GAP-09 static agent-readiness scan of 60 public "
    "open-source repositories across six languages on December 11, 2026, showing "
    "per-check pass rates with 95% Wilson intervals (Panel A) and language shares "
    "scoring at least 8 of 10 against the 71.7% overall baseline (Panel B)."
)

ALT = (
    "Two-panel horizontal empirical chart titled Public-repository agent-readiness "
    "scan with an inverted dark top-right badge reading PRE-REGISTERED SCAN (N = 60), "
    "summarizing 60 public open-source repositories across six languages scanned on "
    "December 11, 2026. Panel A at the top is a horizontal bar chart starting at 0 "
    "percent and running to 100 percent for all 10 static structural readiness checks "
    "sorted from highest to lowest, with capped 95 percent Wilson confidence intervals "
    "and exact percentages and k of 60 counts aligned on the right. Eight prevalent "
    "checks at 70 percent or above use solid teal bars: CI workflow config 100.0 "
    "percent (60 of 60), Test directory or files 100.0 percent (60 of 60), "
    "Single-command entry 96.7 percent (58 of 60), Type discipline 91.7 percent "
    "(55 of 60), Test ratio at least 0.25 at 88.3 percent (53 of 60), Lint or format "
    "config 81.7 percent (49 of 60), Agent, arch, or contrib doc 78.3 percent "
    "(47 of 60), and Pinned lockfile 71.7 percent (43 of 60). Two lower structural "
    "gap checks below 60 percent use tinted bars with diagonal vector hatching: "
    "Security or CODEOWNERS 51.7 percent (31 of 60) and Bounded file size p95 at "
    "most 600 lines 41.7 percent (25 of 60). A bordered callout box below Panel A "
    "explains that the 78.3 percent guidance-doc check mostly reflects CONTRIBUTING "
    "docs at 73.3 percent (44 of 60), while dedicated agent docs AGENTS.md or "
    "CLAUDE.md appear in 23.3 percent (14 of 60) and architecture docs in 3.3 percent "
    "(2 of 60). Panel B at the bottom is a horizontal dot-and-interval plot on the "
    "same 0 to 100 percent axis showing the share of repositories scoring at least "
    "8 of 10 in each language (n equals 10 per language), alongside each language's "
    "median score and exact k of 10 count. A vertical dashed reference line marks "
    "the overall pass share of 71.7 percent (43 of 60) centered inside a diagonally "
    "hatched 95 percent Wilson interval band from 59.2 to 81.5 percent. Four "
    "languages at or above overall use filled teal circles with horizontal 95 percent "
    "Wilson whiskers: Python 90 percent (9 of 10, median 9.0, interval 59.6 to 98.2 "
    "percent), C++ 90 percent (9 of 10, median 9.0, interval 59.6 to 98.2 percent), "
    "TypeScript 80 percent (8 of 10, median 8.0, interval 49.0 to 94.3 percent), and "
    "Java 80 percent (8 of 10, median 9.0, interval 49.0 to 94.3 percent). Two "
    "languages below overall use hollow white squares with black rims and horizontal "
    "95 percent Wilson whiskers: Go 60 percent (6 of 10, median 8.0, interval 31.3 "
    "to 83.2 percent) and Rust 30 percent (3 of 10, median 6.5, interval 10.8 to 60.3 "
    "percent). A bordered note below Panel B explains that Rust library crates score "
    "lower because they omit Cargo.lock by convention (3 of 10), keep cohesive long "
    "modules (1 of 10 within 600 lines), and inline unit tests inside source files "
    "(5 of 10). An italic footer dates the scan to Dec 11, 2026 across 60 "
    "public GitHub repos (10 per language) and points to experiments/gap09_public_scan/ "
    "and the caption."
)

SPEC = """# Figure 6-6: {title}

- **Figure ID:** {fig_id} (Figure 6-6)
- **Title:** {title}
- **Kind:** Two-panel empirical chart (Panel A horizontal bar chart with 95% Wilson intervals; Panel B aligned horizontal dot-and-interval plot with overall reference line and CI band)
- **Section:** 6.8 Scoring and Deciding / Open Problems (GAP-09 dated public-repository baseline)
- **Purpose:** Report the pre-registered December 11, 2026 static agent-readiness scan of 60 established open-source repositories across six languages, separating widespread baseline engineering hygiene from structural readiness bottlenecks and language-convention effects.
- **Data:** Pre-registered study `GAP-09` (`experiments/PREREGISTRATION.md`, frozen roster `experiments/gap09_public_scan/roster.json`, per-repo records `experiments/gap09_public_scan/results.jsonl`, aggregated statistics `experiments/gap09_public_scan/summary.json`, completed December 11, 2026; N = 60 public GitHub repositories, 10 per language, 60/60 cloned cleanly). Overall composite readiness (`score >= 8/10`): 43/60 = 71.7% (95% Wilson CI 59.2% to 81.5%, below the pre-registered 75% disconfirming threshold; median score 8.0, IQR 2.0, mean 8.02, range 5 to 10). Per-check pass rates (N = 60, 95% Wilson CI): `has_ci` 60/60 = 100.0% [94.0%, 100.0%], `has_test_dir` 60/60 = 100.0% [94.0%, 100.0%], `has_single_cmd_entry` 58/60 = 96.7% [88.6%, 99.1%], `has_type_discipline` 55/60 = 91.7% [81.9%, 96.4%], `healthy_test_ratio` (>= 0.25) 53/60 = 88.3% [77.8%, 94.2%], `has_lint_or_format` 49/60 = 81.7% [70.1%, 89.4%], `has_agent_or_arch_doc` 47/60 = 78.3% [66.4%, 86.9%] (subtypes: `contributing_doc` 44/60 = 73.3% [61.0%, 82.9%], `dedicated_agent_doc` `AGENTS.md`/`CLAUDE.md` 14/60 = 23.3% [14.4%, 35.4%], `architecture_doc` 2/60 = 3.3% [0.9%, 11.4%]), `has_lockfile` 43/60 = 71.7% [59.2%, 81.5%], `has_security_or_codeowners` 31/60 = 51.7% [39.3%, 63.8%], and `bounded_file_size` (p95 source lines <= 600) 25/60 = 41.7% [30.1%, 54.3%]. By language (`score >= 8/10`, n = 10 each, 95% Wilson CI): Python 9/10 = 90.0% [59.6%, 98.2%] (median 9.0), C++ 9/10 = 90.0% [59.6%, 98.2%] (median 9.0), TypeScript 8/10 = 80.0% [49.0%, 94.3%] (median 8.0), Java 8/10 = 80.0% [49.0%, 94.3%] (median 9.0), Go 6/10 = 60.0% [31.3%, 83.2%] (median 8.0), and Rust 3/10 = 30.0% [10.8%, 60.3%] (median 6.5; lockfile 3/10, bounded file size 1/10, test ratio 5/10).
- **Elements:** Opaque white `367.2 x 522.0 pt` backdrop; header carrying bold display title `Public-repository agent-readiness scan`, subtitle naming 10 static structural checks across 6 languages and 95% Wilson intervals, an inverted dark pill badge on the top right reading `PRE-REGISTERED SCAN (N = 60)`, and a `1.00 pt` horizontal ink rule. Panel A (top) opens with an inverted `A` badge and bold panel title, a three-item horizontal legend pairing solid accent fill (`>= 70% pass`), diagonally hatched tint (`< 60% gap`, pure-vector hatch `step = 5.4 pt`, `sw = 0.85 pt`), and a capped 95% Wilson CI whisker, plus a right-aligned `Rate (k/60)` header. Ten horizontal bars starting at 0% on a 0% to 100% scale (ticks and light-gray `0.85 pt` vertical gridlines at 0%, 25%, 50%, 75%, 100%) display each check sorted high to low with white-haloed capped ink 95% Wilson CI error bars (`1.20 pt` shaft, `1.10 pt` caps) and exact percentage plus `k/60` counts aligned in the right margin. Beneath Panel A sits an accent-railed tinted callout box unpacking the asterisked `Agent / arch / contrib doc` check (`CONTRIBUTING` doc 73.3% [44/60], dedicated agent doc `AGENTS.md/CLAUDE.md` 23.3% [14/60], architecture doc 3.3% [2/60]). Panel B (bottom) opens with an inverted `B` badge and bold panel title, a three-item horizontal legend pairing filled teal circles (`>= overall`), hollow black-rimmed white squares (`< overall`), and a dashed line over hatched tint (`Overall 71.7% [59.2%, 81.5%]`), followed by aligned column headers (`Language`, `Median`, `Overall 71.7%`, and `Rate (k/10)`). Six language rows aligned to the exact same 0% to 100% horizontal axis plot each language's `score >= 8/10` share with horizontal capped 95% Wilson CI whiskers over the vertical dashed overall reference line (`1.35 pt`, dash `4.4,2.8`) and diagonally hatched overall 95% CI band (`step = 6.8 pt`, `sw = 0.85 pt`, `59.2%` to `81.5%`). Below the axis title (`Repositories scoring >= 8/10 (%)`), an ink-railed tinted note box explains why Rust library crates score lower (omitted `Cargo.lock` 3/10, cohesive long modules p95 <= 600L 1/10, inline unit tests 5/10). A light horizontal divider and italic footer date the scan to Dec 11, 2026 across 60 public GitHub repos (10/language) and refer to `experiments/gap09_public_scan/` and the caption. All labels are horizontal in `Linux Biolinum O` at `>= 8.0 pt`, every non-zero stroke is `>= 0.85 pt`, and redundant fill, hatch, marker shape, and dash encodings maintain full legibility in monochrome KDP print.
- **The one thing to see:** Established open-source repositories nearly universally carry CI, tests, build entrypoints, and type discipline, yet most still fail bounded file sizes (41.7%), nearly half lack security or ownership boundaries (51.7%), dedicated agent documentation remains rare (23.3%), and overall readiness (71.7%) varies sharply with language conventions such as Rust library crates omitting Cargo.lock.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch06_readiness_scan.py`. Do not redraw or relabel; change the generator.
"""

assert '"' not in ALT and "\u201c" not in ALT and "\u201d" not in ALT, "Alt text must not contain double quotes"
assert "{" not in ALT and "}" not in ALT, "Alt text must not contain braces"
assert "\u2014" not in TITLE and "\u2014" not in CAPTION and "\u2014" not in ALT, "No em dashes allowed"

SUMMARY_PATH = ROOT / "experiments" / "gap09_public_scan" / "summary.json"

CHECK_ORDER_AND_LABELS: tuple[tuple[str, str], ...] = (
    ("has_ci", "CI workflow config"),
    ("has_test_dir", "Test directory or files"),
    ("has_single_cmd_entry", "Single-command entry"),
    ("has_type_discipline", "Type discipline"),
    ("healthy_test_ratio", f"Test ratio ({GEQ} 0.25)"),
    ("has_lint_or_format", "Lint or format config"),
    ("has_agent_or_arch_doc", "Agent / arch / contrib doc *"),
    ("has_lockfile", "Pinned lockfile"),
    ("has_security_or_codeowners", "Security or CODEOWNERS"),
    ("bounded_file_size", f"Bounded file size (p95 {LEQ} 600L)"),
)

LANG_ORDER: tuple[str, ...] = ("Python", "C++", "TypeScript", "Java", "Go", "Rust")
X_TICKS: tuple[int, ...] = (0, 25, 50, 75, 100)


def fill_rect(x: float, y: float, w: float, h: float, fill: str, rx: float = 0.0) -> str:
    rx_attr = f' rx="{rx:.2f}"' if rx > 0 else ""
    return f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}"{rx_attr} fill="{fill}" stroke="none"/>'


def stroked_rect(
    x: float,
    y: float,
    w: float,
    h: float,
    fill: str = PAPER,
    stroke: str = INK,
    sw: float = 0.90,
    rx: float = 0.0,
    dash: str = "",
) -> str:
    assert sw >= 0.85, f"stroke-width below 0.85 pt: {sw}"
    return rect(x, y, w, h, fill=fill, stroke=stroke, sw=sw, rx=rx, dash=dash)


def circle(cx: float, cy: float, r: float, fill: str, stroke: str = INK, sw: float = 1.05) -> str:
    if stroke == "none":
        return f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{fill}" stroke="none"/>'
    assert sw >= 0.85, f"stroke-width below 0.85 pt: {sw}"
    return f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw:.2f}"/>'


def rich_text(
    x: float,
    y: float,
    spans: list[tuple[str, str]],
    size: float = 8.0,
    fill: str = INK,
    anchor: str = "start",
    style: str = "normal",
) -> str:
    """Emit a <text> element containing mixed regular/bold <tspan> runs in Linux Biolinum O."""
    assert size >= 8.0, f"text below 8.0 pt: {spans!r}"
    parts: list[str] = []
    for content, weight in spans:
        if weight == "bold":
            assert style == "normal", "Do not combine bold + italic in Linux Biolinum O"
            parts.append(f'<tspan font-weight="bold">{escape(content)}</tspan>')
        else:
            parts.append(escape(content))
    return (
        f'<text x="{x:.2f}" y="{y:.2f}" xml:space="preserve" font-family="{FONT}" font-size="{size}" '
        f'font-style="{style}" fill="{fill}" text-anchor="{anchor}">{"".join(parts)}</text>'
    )


def clip_diag_hatch(
    x: float,
    y: float,
    w: float,
    h: float,
    step: float = 5.4,
    slope: int = 1,
    stroke: str = GRAY_DARK,
    sw: float = 0.85,
) -> list[str]:
    """Emit analytically clipped pure-vector diagonal hatch segments inside (x, y, w, h)."""
    assert step >= 5.0, f"hatch step below 5.0 pt: {step}"
    assert sw >= 0.85, f"hatch stroke-width below 0.85 pt: {sw}"
    out: list[str] = []
    if w <= 0.6 or h <= 0.6:
        return out
    if slope == 1:
        c = step * 0.5
        while c < w + h:
            x1 = max(0.0, c - h)
            y1 = c - x1
            x2 = min(w, c)
            y2 = c - x2
            if abs(x2 - x1) > 0.25 or abs(y2 - y1) > 0.25:
                out.append(line(x + x1, y + y1, x + x2, y + y2, stroke=stroke, sw=sw))
            c += step
    else:
        c = -h + step * 0.5
        while c < w:
            x1 = max(0.0, c)
            y1 = x1 - c
            x2 = min(w, c + h)
            y2 = x2 - c
            if abs(x2 - x1) > 0.25 or abs(y2 - y1) > 0.25:
                out.append(line(x + x1, y + y1, x + x2, y + y2, stroke=stroke, sw=sw))
            c += step
    return out


def panel_tag(x: float, y: float, letter: str) -> list[str]:
    """Draw a compact inverted monochrome panel badge (A / B)."""
    size = 13.0
    return [
        stroked_rect(x, y, size, size, fill=INK, stroke=INK, sw=0.85, rx=1.5),
        text(x + size / 2.0, y + 9.8, letter, size=8.5, weight="bold", fill=PAPER, anchor="middle"),
    ]


def load_summary() -> dict[str, Any]:
    data = json.loads(SUMMARY_PATH.read_text(encoding="utf-8"))
    assert data["total_repos"] == 60, f"Expected 60 repos, got {data['total_repos']}"
    assert data["clone_ok_count"] == 60, f"Expected 60 cloned ok, got {data['clone_ok_count']}"
    assert data["overall"]["ready_ge_8"]["passed"] == 43, "Expected 43/60 overall ready"
    # Confirm Panel A ordering is strictly non-increasing by pass rate
    rates = [data["per_check"][k]["rate"] for k, _ in CHECK_ORDER_AND_LABELS]
    assert rates == sorted(rates, reverse=True), f"Checks not sorted high-to-low: {rates}"
    # Confirm Panel B ordering is strictly non-increasing by ready_ge_8 rate
    lrates = [data["by_language"][lang]["ready_ge_8"]["rate"] for lang in LANG_ORDER]
    assert lrates == sorted(lrates, reverse=True), f"Languages not sorted high-to-low: {lrates}"
    return data


def draw(data: dict[str, Any]) -> str:
    W = TEXT_WIDTH_IN * PT_PER_IN  # 367.2 pt (5.1 in)
    H = 522.0  # <= 545.0 pt KDP single-page height ceiling
    mx = 6.0
    right = W - mx  # 361.2 pt
    content_w = right - mx  # 355.2 pt

    # Shared horizontal plot coordinates for Panel A and Panel B (exact vertical alignment)
    px0 = 126.0
    px1 = 298.0
    plot_w = px1 - px0  # 172.0 pt (1.72 pt per percentage point)

    def sx(pct: float) -> float:
        return px0 + (pct / 100.0) * plot_w

    body: list[str] = []

    # Opaque white KDP backdrop (no stroke)
    body.append(fill_rect(0.0, 0.0, W, H, PAPER))

    # ------------------------------------------------------------------ Header
    body.append(text(mx, 17.5, TITLE, size=10.8, weight="bold", fill=INK, anchor="start"))
    body.append(text(mx, 30.2, SUBTITLE, size=8.1, fill=GRAY_DARK, anchor="start"))

    badge_w = 136.0
    badge_h = 15.6
    badge_x = right - badge_w
    badge_y = 5.4
    body.append(stroked_rect(badge_x, badge_y, badge_w, badge_h, fill=INK, stroke=INK, sw=0.85, rx=2.0))
    body.append(
        text(
            badge_x + badge_w / 2.0,
            badge_y + 10.6,
            BADGE,
            size=8.0,
            weight="bold",
            fill=PAPER,
            anchor="middle",
        )
    )
    body.append(line(mx, 37.5, right, 37.5, stroke=INK, sw=1.00))

    # ------------------------------------------------------------------ Panel A
    body.extend(panel_tag(mx, 44.5, "A"))
    body.append(
        text(
            mx + 17.5,
            54.3,
            "Pass rate by structural check (N = 60 repos, sorted high to low)",
            size=8.6,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )

    # Panel A legend row + right readout column header
    leg_a_y = 67.8
    # Swatch 1: >= 70% solid accent
    body.append(stroked_rect(mx, leg_a_y - 6.4, 10.0, 6.8, fill=ACCENT, stroke=INK, sw=0.85))
    body.append(text(mx + 13.5, leg_a_y, f"{GEQ} 70% pass", size=8.0, fill=INK, anchor="start"))

    # Swatch 2: < 60% structural gap (hatched tint)
    sw2_x = mx + 72.0
    body.append(fill_rect(sw2_x, leg_a_y - 6.4, 10.0, 6.8, TINT))
    body.extend(clip_diag_hatch(sw2_x, leg_a_y - 6.4, 10.0, 6.8, step=5.0, slope=1, stroke=GRAY_DARK, sw=0.85))
    body.append(stroked_rect(sw2_x, leg_a_y - 6.4, 10.0, 6.8, fill="none", stroke=INK, sw=0.85))
    body.append(text(sw2_x + 13.5, leg_a_y, "< 60% gap", size=8.0, fill=INK, anchor="start"))

    # Swatch 3: 95% Wilson CI whisker
    sw3_x = mx + 142.0
    wy = leg_a_y - 3.0
    body.append(line(sw3_x, wy, sw3_x + 14.0, wy, stroke=INK, sw=1.20))
    body.append(line(sw3_x, wy - 2.6, sw3_x, wy + 2.6, stroke=INK, sw=1.10))
    body.append(line(sw3_x + 14.0, wy - 2.6, sw3_x + 14.0, wy + 2.6, stroke=INK, sw=1.10))
    body.append(text(sw3_x + 17.5, leg_a_y, "95% Wilson CI", size=8.0, fill=INK, anchor="start"))

    # Right column header
    body.append(text(right, leg_a_y, "Rate (k/60)", size=8.0, weight="bold", fill=GRAY_DARK, anchor="end"))

    # Panel A plot frame & vertical gridlines
    py0_a = 75.5
    row_pitch_a = 15.6
    bar_h = 9.8
    first_cy_a = py0_a + 9.2
    py1_a = first_cy_a + 9 * row_pitch_a + 9.2  # 234.3

    for tv in X_TICKS:
        tx = sx(float(tv))
        if tv == 0:
            body.append(line(tx, py0_a, tx, py1_a, stroke=INK, sw=1.05))
        else:
            body.append(line(tx, py0_a, tx, py1_a, stroke=GRAY_LIGHT, sw=0.85))

    per_check = data["per_check"]
    for idx, (key, label) in enumerate(CHECK_ORDER_AND_LABELS):
        item = per_check[key]
        passed = int(item["passed"])
        n_tot = int(item["n"])
        pct = float(item["rate"]) * 100.0
        lo = float(item["ci95_lower"]) * 100.0
        hi = float(item["ci95_upper"]) * 100.0

        cy = first_cy_a + idx * row_pitch_a
        by = cy - bar_h / 2.0
        bw = sx(pct) - px0
        is_gap = pct < 60.0

        # Row label on left
        body.append(
            text(
                px0 - 5.5,
                cy + 2.8,
                label,
                size=8.0,
                weight="bold" if is_gap else "normal",
                fill=INK,
                anchor="end",
            )
        )

        # Bar fill + monochrome-redundant hatching for structural gaps
        if is_gap:
            body.append(fill_rect(px0, by, bw, bar_h, TINT))
            body.extend(clip_diag_hatch(px0, by, bw, bar_h, step=5.4, slope=1, stroke=GRAY_DARK, sw=0.85))
            body.append(stroked_rect(px0, by, bw, bar_h, fill="none", stroke=INK, sw=0.90))
        else:
            body.append(stroked_rect(px0, by, bw, bar_h, fill=ACCENT, stroke=INK, sw=0.85))

        # 95% Wilson CI whisker with white halo so it reads crisply on dark teal and hatched bars
        x_lo = sx(lo)
        x_hi = sx(hi)
        cap_half = 2.8
        halo_hi = min(x_hi, px1 - 0.6)
        body.append(line(x_lo, cy, halo_hi, cy, stroke=PAPER, sw=2.60))
        body.append(line(x_lo, cy - cap_half - 0.5, x_lo, cy + cap_half + 0.5, stroke=PAPER, sw=2.30))
        if x_hi < px1 - 0.5:
            body.append(line(x_hi, cy - cap_half - 0.5, x_hi, cy + cap_half + 0.5, stroke=PAPER, sw=2.30))
        body.append(line(x_lo, cy, x_hi, cy, stroke=INK, sw=1.20))
        body.append(line(x_lo, cy - cap_half, x_lo, cy + cap_half, stroke=INK, sw=1.10))
        body.append(line(x_hi, cy - cap_half, x_hi, cy + cap_half, stroke=INK, sw=1.10))

        # Right-aligned exact rate and count
        readout = f"{pct:.1f}% ({passed}/{n_tot})"
        body.append(
            text(
                right,
                cy + 2.8,
                readout,
                size=8.0,
                weight="bold" if is_gap else "normal",
                fill=INK,
                anchor="end",
            )
        )

    # Panel A bottom x-axis + ticks
    body.append(line(px0, py1_a, px1, py1_a, stroke=INK, sw=1.05))
    for tv in X_TICKS:
        tx = sx(float(tv))
        body.append(line(tx, py1_a, tx, py1_a + 3.8, stroke=INK, sw=0.90))
        body.append(text(tx, py1_a + 12.6, f"{tv}%", size=8.0, fill=INK, anchor="middle"))

    # Panel A callout box: doc subtype breakdown
    doc_sub = data["diagnostics"]["doc_subtypes"]
    contrib_p = int(doc_sub["contributing_doc"]["passed"])
    contrib_pct = float(doc_sub["contributing_doc"]["rate"]) * 100.0
    agent_p = int(doc_sub["dedicated_agent_doc"]["passed"])
    agent_pct = float(doc_sub["dedicated_agent_doc"]["rate"]) * 100.0
    arch_p = int(doc_sub["architecture_doc"]["passed"])
    arch_pct = float(doc_sub["architecture_doc"]["rate"]) * 100.0

    cb_a_y = 253.5
    cb_a_h = 28.0
    body.append(stroked_rect(mx, cb_a_y, content_w, cb_a_h, fill=TINT, stroke=GRAY_DARK, sw=0.85))
    body.append(fill_rect(mx, cb_a_y, 3.2, cb_a_h, ACCENT))
    body.append(
        rich_text(
            mx + 8.5,
            cb_a_y + 11.4,
            [
                ("* Doc check breakdown (47/60 = 78.3%):", "bold"),
                (f" mostly CONTRIBUTING doc ({contrib_pct:.1f}%, {contrib_p}/60).", "normal"),
            ],
            size=8.0,
        )
    )
    body.append(
        rich_text(
            mx + 8.5,
            cb_a_y + 22.8,
            [
                ("Dedicated agent doc (AGENTS.md/CLAUDE.md): ", "normal"),
                (f"{agent_pct:.1f}% ({agent_p}/60)", "bold"),
                ("; architecture doc: ", "normal"),
                (f"{arch_pct:.1f}% ({arch_p}/60).", "bold"),
            ],
            size=8.0,
        )
    )

    # ------------------------------------------------------------------ Panel B
    overall = data["overall"]["ready_ge_8"]
    ov_passed = int(overall["passed"])
    ov_n = int(overall["n"])
    ov_pct = float(overall["rate"]) * 100.0
    ov_lo = float(overall["ci95_lower"]) * 100.0
    ov_hi = float(overall["ci95_upper"]) * 100.0

    body.extend(panel_tag(mx, 291.5, "B"))
    body.append(
        text(
            mx + 17.5,
            301.3,
            f"Repositories scoring {GEQ} 8/10 by language (n = 10 per language)",
            size=8.6,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )

    # Panel B legend row
    leg_b_y = 314.8
    # Swatch 1: filled circle (>= overall)
    body.append(circle(mx + 4.2, leg_b_y - 2.9, 3.6, fill=ACCENT, stroke=INK, sw=1.00))
    body.append(text(mx + 11.5, leg_b_y, f"{GEQ} overall", size=8.0, fill=INK, anchor="start"))

    # Swatch 2: hollow square (< overall)
    sq_x = mx + 64.0
    body.append(stroked_rect(sq_x, leg_b_y - 6.3, 6.8, 6.8, fill=PAPER, stroke=INK, sw=1.25))
    body.append(text(sq_x + 10.5, leg_b_y, "< overall", size=8.0, fill=INK, anchor="start"))

    # Swatch 3: overall dashed line + hatched 95% CI band
    ov_sw_x = mx + 123.0
    body.append(fill_rect(ov_sw_x, leg_b_y - 7.0, 14.0, 8.2, TINT))
    body.extend(clip_diag_hatch(ov_sw_x, leg_b_y - 7.0, 14.0, 8.2, step=5.0, slope=-1, stroke=GRAY_LIGHT, sw=0.85))
    body.append(line(ov_sw_x + 7.0, leg_b_y - 7.2, ov_sw_x + 7.0, leg_b_y + 1.4, stroke=INK, sw=1.25, dash="3.0,2.0"))
    body.append(
        text(
            ov_sw_x + 18.0,
            leg_b_y,
            f"Overall {ov_pct:.1f}% ({ov_passed}/{ov_n}) [{ov_lo:.1f}%, {ov_hi:.1f}%]",
            size=8.0,
            fill=INK,
            anchor="start",
        )
    )

    # Panel B column subheaders
    hdr_b_y = 328.8
    body.append(text(mx + 2.0, hdr_b_y, "Language", size=8.0, weight="bold", fill=GRAY_DARK, anchor="start"))
    body.append(text(px0 - 6.5, hdr_b_y, "Median", size=8.0, weight="bold", fill=GRAY_DARK, anchor="end"))
    body.append(text(right, hdr_b_y, "Rate (k/10)", size=8.0, weight="bold", fill=GRAY_DARK, anchor="end"))

    # Panel B plot frame
    py0_b = 334.0
    row_pitch_b = 16.0
    first_cy_b = py0_b + 10.5
    py1_b = first_cy_b + 5 * row_pitch_b + 10.5  # 435.0

    # Shaded & diagonally hatched Overall 95% Wilson CI band (behind gridlines & dots)
    ov_x = sx(ov_pct)
    ov_x0 = sx(ov_lo)
    ov_x1 = sx(ov_hi)
    body.append(fill_rect(ov_x0, py0_b, ov_x1 - ov_x0, py1_b - py0_b, TINT))
    body.extend(clip_diag_hatch(ov_x0, py0_b, ov_x1 - ov_x0, py1_b - py0_b, step=6.8, slope=-1, stroke=GRAY_LIGHT, sw=0.85))

    # Top frame hairline + vertical gridlines
    body.append(line(px0, py0_b, px1, py0_b, stroke=GRAY_LIGHT, sw=0.85))
    for tv in X_TICKS:
        tx = sx(float(tv))
        if tv == 0:
            body.append(line(tx, py0_b, tx, py1_b, stroke=INK, sw=1.05))
        else:
            body.append(line(tx, py0_b, tx, py1_b, stroke=GRAY_LIGHT, sw=0.85))

    # Vertical dashed Overall 71.7% reference line + header tag
    body.append(line(ov_x, py0_b - 2.0, ov_x, py1_b, stroke=INK, sw=1.35, dash="4.4,2.8"))
    body.append(text(ov_x, hdr_b_y, f"Overall {ov_pct:.1f}%", size=8.0, weight="bold", fill=INK, anchor="middle"))

    # Language rows: horizontal guide, 95% Wilson CI whisker, B&W-distinct marker, labels
    by_lang = data["by_language"]
    for idx, lang in enumerate(LANG_ORDER):
        d = by_lang[lang]
        r = d["ready_ge_8"]
        passed = int(r["passed"])
        n_lang = int(r["n"])
        pct = float(r["rate"]) * 100.0
        lo = float(r["ci95_lower"]) * 100.0
        hi = float(r["ci95_upper"]) * 100.0
        med = float(d["score_median"])

        cy = first_cy_b + idx * row_pitch_b
        below_ov = pct < ov_pct

        # Subtle horizontal row guide
        body.append(line(px0, cy, px1, cy, stroke=GRAY_LIGHT, sw=0.85, dash="1.6,2.8"))

        # Language name (left) and median score (right-aligned before axis)
        body.append(
            text(
                mx + 2.0,
                cy + 2.8,
                lang,
                size=8.2,
                weight="bold" if lang == "Rust" else "normal",
                fill=INK,
                anchor="start",
            )
        )
        body.append(
            text(
                px0 - 6.5,
                cy + 2.8,
                f"{med:.1f}/10",
                size=8.0,
                fill=GRAY_DARK,
                anchor="end",
            )
        )

        # Horizontal 95% Wilson CI whisker with white halo
        x_lo = sx(lo)
        x_hi = sx(hi)
        x_pt = sx(pct)
        cap_half = 3.1
        body.append(line(x_lo, cy, x_hi, cy, stroke=PAPER, sw=2.90))
        body.append(line(x_lo, cy - cap_half - 0.5, x_lo, cy + cap_half + 0.5, stroke=PAPER, sw=2.50))
        body.append(line(x_hi, cy - cap_half - 0.5, x_hi, cy + cap_half + 0.5, stroke=PAPER, sw=2.50))
        body.append(line(x_lo, cy, x_hi, cy, stroke=INK, sw=1.40))
        body.append(line(x_lo, cy - cap_half, x_lo, cy + cap_half, stroke=INK, sw=1.15))
        body.append(line(x_hi, cy - cap_half, x_hi, cy + cap_half, stroke=INK, sw=1.15))

        # Point marker (filled teal circle for >= overall, hollow black-rimmed white square for < overall)
        if below_ov:
            ms = 7.4
            body.append(fill_rect(x_pt - ms / 2.0 - 0.9, cy - ms / 2.0 - 0.9, ms + 1.8, ms + 1.8, PAPER))
            body.append(stroked_rect(x_pt - ms / 2.0, cy - ms / 2.0, ms, ms, fill=PAPER, stroke=INK, sw=1.35))
        else:
            body.append(circle(x_pt, cy, 4.9, fill=PAPER, stroke="none"))
            body.append(circle(x_pt, cy, 3.9, fill=ACCENT, stroke=INK, sw=1.05))

        # Right readout: rate (k/10)
        body.append(
            text(
                right,
                cy + 2.8,
                f"{pct:.0f}% ({passed}/{n_lang})",
                size=8.0,
                weight="bold" if lang == "Rust" else "normal",
                fill=INK,
                anchor="end",
            )
        )

    # Panel B bottom x-axis, ticks, and axis title
    body.append(line(px0, py1_b, px1, py1_b, stroke=INK, sw=1.05))
    for tv in X_TICKS:
        tx = sx(float(tv))
        body.append(line(tx, py1_b, tx, py1_b + 3.8, stroke=INK, sw=0.90))
        body.append(text(tx, py1_b + 12.6, f"{tv}%", size=8.0, fill=INK, anchor="middle"))

    body.append(
        text(
            (px0 + px1) / 2.0,
            py1_b + 24.4,
            f"Repositories scoring {GEQ} 8/10 (%)",
            size=8.2,
            weight="bold",
            fill=INK,
            anchor="middle",
        )
    )

    # Panel B note box: why Rust library crates score lower
    rust_pc = by_lang["Rust"]["per_check_passed"]
    rust_lock = int(rust_pc["has_lockfile"])
    rust_bnd = int(rust_pc["bounded_file_size"])
    rust_tr = int(rust_pc["healthy_test_ratio"])
    rust_med = float(by_lang["Rust"]["score_median"])

    cb_b_y = 467.5
    cb_b_h = 28.0
    body.append(stroked_rect(mx, cb_b_y, content_w, cb_b_h, fill=TINT, stroke=GRAY_DARK, sw=0.85))
    body.append(fill_rect(mx, cb_b_y, 3.2, cb_b_h, INK))
    body.append(
        rich_text(
            mx + 8.5,
            cb_b_y + 11.4,
            [
                (f"Why Rust scores lower (3/10, median {rust_med:.1f}):", "bold"),
                (f" library crates omit Cargo.lock ({rust_lock}/10),", "normal"),
            ],
            size=8.0,
        )
    )
    body.append(
        rich_text(
            mx + 8.5,
            cb_b_y + 22.8,
            [
                (
                    f"keep cohesive long modules (p95 {LEQ} 600L: {rust_bnd}/10), "
                    f"and inline unit tests ({rust_tr}/10).",
                    "normal",
                ),
            ],
            size=8.0,
        )
    )

    # ------------------------------------------------------------------ Footer
    body.append(line(mx, 503.0, right, 503.0, stroke=GRAY_LIGHT, sw=0.85))
    body.append(
        text(
            mx,
            515.0,
            "Dated Dec 11, 2026; 60 public GitHub repos (10/language). See experiments/gap09_public_scan/ and caption.",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    return svg(W, H, body, TITLE, ALT)


def validate_svg_source(src_text: str) -> None:
    assert "\u2014" not in src_text, "Em dash found in source SVG"
    assert "<image" not in src_text.lower(), "Raster <image> element forbidden"
    assert not re.search(r"\b(?:GAP-\d+|[RXL]-[A-Z0-9-]+)\b", src_text), "Ledger ID leaked into source SVG"
    for m in re.finditer(r'font-size="([0-9.]+)"', src_text):
        fs = float(m.group(1))
        assert fs >= 8.0, f"Font size below 8.0 pt: {fs}"
    for m in re.finditer(r'stroke-width="([0-9.]+)"', src_text):
        sw = float(m.group(1))
        assert sw == 0.0 or sw >= 0.85, f"Non-zero stroke-width below 0.85 pt: {sw}"


def main() -> int:
    data = load_summary()
    dest = FIGURES / "ch06" / SLUG
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    src_text = draw(data)
    validate_svg_source(src_text)
    src.write_text(src_text, encoding="utf-8")
    finish(src)

    spec_text = SPEC.format(fig_id=FIG_ID, title=TITLE, caption=CAPTION, alt=ALT)
    assert "\u2014" not in spec_text, "Em dash found in spec.md"
    dest.with_name(dest.name + ".spec.md").write_text(spec_text, encoding="utf-8")
    print(f"ch06_readiness_scan: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
