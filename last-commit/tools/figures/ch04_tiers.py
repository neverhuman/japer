#!/usr/bin/env python3
"""Draw Figure 4-2: Four tiers, beside one playbook's hosted rungs.

Chapter 4 two-panel exhibit (Section 4.1.3) built using tools/figures/theme.py:
- Left panel (conceptual diagram, context only): the book's four tier classes by
  capability and cost, with what this book uses each class for (frontier, mid,
  small, and your own).
- Right panel (horizontal bar chart of dated proxy data, linear axis from 0):
  above a light horizontal divider, a dashed unbarred row for an own model in an
  example registry labeled "example data" (with no tier number); below the divider,
  three bars showing output-column credit rates relative to the cheapest hosted
  rung (1, 20, and 100; ratios only, never raw credit rates) on a per-1M-tokens,
  Standard-speed, equal-output-tokens basis from the reference harness's routing
  playbook of October 17, 2026 (21:45 MDT / 03:45 UTC on October 18, 2026).
- No lines join the two panels.
- Footer caveat box attributing the quota-ratio proxy statement to the playbook
  ("for routing (credits, not dollars)") and quoting the example registry's
  verbatim 14-word policy sentence (R-AD-08), plus source dates.

Evidence IDs: R-AD-19, R-AD-06, R-AD-08.
Complies with D-24 (zero vendor, product, provider, or model names) and Amazon
KDP paperback print rules (5.10 in = 367.2 pt width, pure vector, zero rasters,
Linux Biolinum O >= 8.0 pt everywhere, all non-zero strokes >= 0.80 pt,
monochrome-safe visual encoding with distinct fills, borders, and hatching).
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

TITLE = "Four tiers, beside one playbook's hosted rungs"

CAPTION = (
    "Figure 4-2. The four tiers and what this book uses each for, beside the "
    "output-column credit rates of three hosted rungs relative to the cheapest "
    "(per 1M tokens, Standard speed; equal output tokens; credits, not dollars) "
    "in the reference harness's routing playbook of October 17, 2026 "
    "(21:45 MDT / 03:45 UTC on October 18, 2026), alongside an unplotted "
    "example-registry row (R-AD-19, R-AD-06, R-AD-08)."
)

# NOTE: Zero double quotes or curly braces in ALT (also reused as SVG <desc>).
ALT = (
    "Two side-by-side panels with no lines connecting them. "
    "The left panel, headed Tiers: classes by capability and cost, lists four "
    "conceptual tiers from top to bottom with what this book uses each for: "
    "frontier, planning and judgment-heavy review; "
    "mid, work the cheapest tier fails; "
    "small, narrow, checked work; "
    "and your own, work your accepted changes describe, once trained, "
    "outlined with a dashed border. "
    "The right panel, headed One playbook's hosted rungs, begins above a light "
    "horizontal divider with a separate dashed unbarred row reading own model, in an "
    "example registry, marked no bar plotted and tagged example data, with no tier "
    "number shown. "
    "Below the divider is a horizontal bar chart starting at zero with gridlines "
    "every 20 units from 0 to 100 and axis title Output-column credit rate "
    "relative to cheapest rung (per 1M tokens, Standard speed; equal output tokens). "
    "Three bars show output-column credit rates relative to the cheapest hosted "
    "rung as the reference harness's routing playbook of October 17, 2026 "
    "(21:45 MDT / Oct 18 UTC) listed them in credits per million "
    "tokens at Standard speed (equal output tokens): "
    "cheapest hosted rung 1 (thin solid dark sliver at the zero baseline), "
    "mid rung 20 (light diagonally hatched bar), "
    "and top rung 100 (solid dark accent bar, also labeled 100 times the "
    "cheapest rung in white text inside the bar). "
    "Only relative ratios print, never raw credit rates. "
    "A footer caveat box states that the playbook says the provider publishes no "
    "exact per-model ratios for its plan's quota and uses published credit rates "
    "as a proxy for routing (credits, not dollars), and quotes the example "
    "registry: Tier order expresses policy, not a measured price or a claim "
    "about provider quality. "
    "A date line records the routing playbook of October 17, 2026 "
    "(21:45 MDT / Oct 18 UTC) and notes that the example registry was "
    "read on December 10, 2026."
)

SPEC = """# Figure 4-2: {title}

- **Figure ID:** fig-04-2 (`fig-4-2`, `figures/ch04/fig-04-2-tier-map.svg`)
- **Title:** {title}
- **Kind:** two-panel figure — left panel is a conceptual diagram; right panel is a horizontal bar chart of dated routing-proxy data (`docs/04-format.md`, Figures)
- **Section:** 4.1.3 (Tiers: Frontier, Mid, Small, Your Own)
- **Purpose:** show a tier as a class of model by capability and cost, what this book uses each class for, and how far apart the output-column credit rates of three hosted rungs sat in one dated routing playbook (credits, not dollars or measured prices)
- **Data:** R-AD-19 (`[@admiralty-playbook]`): output-column credit rates relative to the cheapest hosted rung — 1, 20, and 100 — from the routing playbook's table in credits per million tokens at Standard speed (equal output tokens; ratios only print, never raw credit rates, per `records/ch04.plan.md` line 182), together with the playbook's quota-proxy caveat attributed to the playbook. R-AD-06: playbook issued October 17, 2026 (21:45 MDT / 03:45 UTC on October 18, 2026). R-AD-08 (`[@admiralty-models]`): example model registry read December 10, 2026, calling its entries example data and stating "Tier order expresses policy, not a measured price or a claim about provider quality." Zero vendor, product, provider, or model names appear anywhere in the figure (D-24), and no tier numbers appear on the registry row.
- **Elements:** header with title, concise subtitle, and full-width top rule. Two side-by-side panels separated by a blank 17 pt white gutter with no horizontal lines joining them. Left panel ("Tiers: classes by capability and cost"; subhead "What this book uses each for"): four stacked neutral cards from top to bottom with monochrome-distinct left-stripe weights and borders — Frontier (tinted card, solid black border and stripe: "Planning and judgment-heavy review"), Mid (tinted card, dark gray border and stripe: "Work the cheapest tier fails"), Small (white card, dark gray border, light gray stripe: "Narrow, checked work"), and, set off by a slightly wider gap, Your own (white card, dashed dark gray border, no stripe: "Work your accepted changes describe, once trained") — plus a two-line italic context note stating that the conceptual classes are not joined row-for-row to the right panel. Right panel ("One playbook's hosted rungs"; subhead "Output-column ratios, linear from 0"): above a light horizontal divider, a separate dashed unbarred strip reading "Own model, in an example registry", labeled "No bar plotted" with a shaded tag "example data" and no tier number; below the divider, the label "Hosted rungs, routing playbook (ratios only)" and a horizontal bar chart on a linear 0-to-100 axis with light vertical gridlines at 20, 40, 60, 80, and 100 (broken by opaque paper knockouts behind row headings) and exact-width inset-stroked bars for Cheapest hosted rung (1, solid dark sliver at zero), Mid rung (20, tinted bar with 45-degree pure-vector diagonal hatching, 5.4 pt step, 0.80 pt stroke), and Top rung (100, solid dark accent bar with bold dark outline and white inverted callout "100× the cheapest rung"), each labeled directly beside its end with its numeric ratio (1, 20, 100); bottom axis title "Output-column credit rate relative to cheapest rung (per 1M tokens, Standard speed; equal output tokens)". Full-width light divider above a tinted footer caveat box with a solid dark left accent bar carrying (1) the playbook's caveat that the provider publishes no exact per-model ratios for its plan's quota and uses published credit rates as a proxy for routing (credits, not dollars), and (2) the example registry's verbatim 14-word quote ("Tier order expresses policy, not a measured price or a claim about provider quality."). Two-line date/source note beneath the box recording October 17, 2026 (21:45 MDT / Oct 18 UTC) for the routing playbook and December 10, 2026 for the example registry read, noting that only relative ratios print.
- **The one thing to see:** By the routing playbook's own proxy (credits per million tokens at Standard speed, equal output tokens; credits, not dollars), the top hosted rung's output-column credit rate was a hundred times the cheapest; the left panel is context only.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch04_tiers.py`. Do not redraw or relabel; change the generator.
"""


def clip_diag_hatch(
    x: float,
    y: float,
    w: float,
    h: float,
    step: float = 5.4,
    slope: int = 1,
    stroke: str = GRAY_DARK,
    sw: float = 0.80,
) -> list[str]:
    """Emit analytically clipped diagonal vector hatch segments inside (x, y, w, h).

    Pure line segments avoid SVG <pattern> rasterization variance across PDF/SVG
    outputs. Every stroke satisfies the KDP >= 0.75 pt floor (default 0.80 pt).
    """
    out: list[str] = []
    if w <= 0.4 or h <= 0.4:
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


def inset_rect(
    x: float,
    y: float,
    w: float,
    h: float,
    fill: str,
    stroke: str,
    sw: float,
    rx: float = 0.0,
    dash: str = "",
) -> str:
    """Draw a stroked rectangle whose outer ink edge matches (x, y, w, h) exactly."""
    half = sw / 2.0
    iw = max(0.0, w - sw)
    ih = max(0.0, h - sw)
    return rect(x + half, y + half, iw, ih, fill=fill, stroke=stroke, sw=sw, rx=rx, dash=dash)


def draw() -> str:
    assert '"' not in ALT, "ALT must not contain double quotes"
    assert "{" not in ALT and "}" not in ALT, "ALT must not contain curly braces"

    W = TEXT_WIDTH_IN * PT_PER_IN  # 367.2 pt (5.10 in)
    H = 372.0  # <= 517.7 pt (7 x 9.19 in) and <= 555.0 pt (7 x 10 in)
    mx = 5.0
    right = W - mx  # 362.2 pt
    body: list[str] = []

    # Opaque paper backdrop
    body.append(rect(0, 0, W, H, fill=PAPER, stroke="none", sw=0))

    # ── Header ───────────────────────────────────────────────────────────────
    body.append(text(mx, 16.5, TITLE, size=10.5, weight="bold", fill=INK, anchor="start"))
    body.append(
        text(
            mx,
            29.0,
            "Conceptual tier classes (left) and dated routing-proxy credit ratios (right)  ·  No lines join panels",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(line(mx, 36.0, right, 36.0, stroke=INK, sw=0.85))

    # Two-panel horizontal geometry separated by a clean 17 pt white gutter
    lx0 = mx  # 5.0
    lw = 144.0  # 5.0 .. 149.0
    lx1 = lx0 + lw
    gutter = 17.0
    rx_panel = lx1 + gutter  # 166.0
    rw_panel = right - rx_panel  # 196.2 (166.0 .. 362.2)

    # Panel headers & subheads (independent rules; nothing crosses the gutter)
    hdr_y = 51.0
    sub_y = 61.5
    rule_y = 67.5

    body.append(
        text(lx0, hdr_y, "Tiers: classes by capability and cost", size=8.45, weight="bold", fill=INK, anchor="start")
    )
    body.append(text(lx0, sub_y, "What this book uses each for", size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(line(lx0, rule_y, lx1, rule_y, stroke=GRAY_DARK, sw=0.85))

    body.append(
        text(rx_panel, hdr_y, "One playbook's hosted rungs", size=8.45, weight="bold", fill=INK, anchor="start")
    )
    body.append(text(rx_panel, sub_y, "Output-column ratios, linear from 0", size=8.0, fill=GRAY_DARK, anchor="start"))
    body.append(line(rx_panel, rule_y, right, rule_y, stroke=INK, sw=1.15))

    # ── Left Panel: Four conceptual tiers (context only; neutral monochrome) ─
    tiers = [
        {
            "name": "Frontier",
            "lines": ["Planning and", "judgment-heavy review"],
            "y": 76.5,
            "h": 37.0,
            "fill": TINT,
            "stroke": INK,
            "sw": 0.95,
            "dash": "",
            "stripe_fill": INK,
            "stripe_stroke": "none",
        },
        {
            "name": "Mid",
            "lines": ["Work the cheapest tier fails"],
            "y": 121.0,
            "h": 31.0,
            "fill": TINT,
            "stroke": GRAY_DARK,
            "sw": 0.85,
            "dash": "",
            "stripe_fill": GRAY_DARK,
            "stripe_stroke": "none",
        },
        {
            "name": "Small",
            "lines": ["Narrow, checked work"],
            "y": 159.5,
            "h": 31.0,
            "fill": PAPER,
            "stroke": GRAY_DARK,
            "sw": 0.85,
            "dash": "",
            "stripe_fill": GRAY_LIGHT,
            "stripe_stroke": GRAY_DARK,
        },
        {
            "name": "Your own",
            "lines": ["Work your accepted changes", "describe, once trained"],
            "y": 201.5,
            "h": 37.0,
            "fill": PAPER,
            "stroke": GRAY_DARK,
            "sw": 0.85,
            "dash": "3.5,2.5",
            "stripe_fill": "",
            "stripe_stroke": "none",
        },
    ]

    stripe_w = 3.8
    for tier in tiers:
        ty = tier["y"]
        th = tier["h"]
        body.append(
            inset_rect(
                lx0,
                ty,
                lw,
                th,
                fill=tier["fill"],
                stroke=tier["stroke"],
                sw=tier["sw"],
                dash=tier["dash"],
            )
        )
        if tier["stripe_fill"]:
            if tier["stripe_stroke"] == "none":
                body.append(rect(lx0, ty, stripe_w, th, fill=tier["stripe_fill"], stroke="none", sw=0))
            else:
                body.append(
                    inset_rect(lx0, ty, stripe_w, th, fill=tier["stripe_fill"], stroke=tier["stripe_stroke"], sw=0.80)
                )
        tx = lx0 + 10.2
        if len(tier["lines"]) == 2:
            body.append(text(tx, ty + 11.4, tier["name"], size=8.4, weight="bold", fill=INK, anchor="start"))
            body.append(text(tx, ty + 21.4, tier["lines"][0], size=8.0, fill=GRAY_DARK, anchor="start"))
            body.append(text(tx, ty + 30.7, tier["lines"][1], size=8.0, fill=GRAY_DARK, anchor="start"))
        else:
            body.append(text(tx, ty + 12.6, tier["name"], size=8.4, weight="bold", fill=INK, anchor="start"))
            body.append(text(tx, ty + 23.4, tier["lines"][0], size=8.0, fill=GRAY_DARK, anchor="start"))

    # Bottom context note aligned with the right panel's axis title baselines
    body.append(
        text(lx0, 254.0, "Context only: conceptual classes", size=8.0, style="italic", fill=GRAY_DARK, anchor="start")
    )
    body.append(
        text(lx0, 263.8, "are not linked row-for-row to right.", size=8.0, style="italic", fill=GRAY_DARK, anchor="start")
    )

    # ── Right Panel: Unbarred example-registry row (above dashed divider) ────
    reg_y = 76.5
    reg_h = 32.5
    body.append(
        inset_rect(rx_panel, reg_y, rw_panel, reg_h, fill=PAPER, stroke=GRAY_DARK, sw=0.80, dash="3.0,2.4")
    )
    body.append(
        text(
            rx_panel + 6.5,
            reg_y + 12.2,
            "Own model, in an example registry",
            size=8.0,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        text(rx_panel + 6.5, reg_y + 25.0, "No bar plotted", size=8.0, style="italic", fill=GRAY_DARK, anchor="start")
    )
    pill_w = 54.0
    pill_h = 12.2
    pill_x = right - pill_w - 6.0
    pill_y = reg_y + 16.4
    body.append(
        inset_rect(pill_x, pill_y, pill_w, pill_h, fill=TINT, stroke=GRAY_DARK, sw=0.80, rx=1.4, dash="2.4,1.8")
    )
    body.append(
        text(
            pill_x + pill_w / 2.0,
            pill_y + 8.7,
            "example data",
            size=8.0,
            style="italic",
            fill=INK,
            anchor="middle",
        )
    )

    # Light solid divider strictly inside the right panel separating registry from playbook
    div_y = 116.0
    body.append(line(rx_panel, div_y, right, div_y, stroke=GRAY_LIGHT, sw=0.80))
    body.append(
        text(
            rx_panel,
            127.0,
            "Hosted rungs, routing playbook (ratios only):",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    # ── Right Panel: Horizontal bar chart (linear 0..100, ratios only) ───────
    # Center the 1.0 pt zero baseline at rx_panel + 0.5 so its left ink edge sits flush with rx_panel
    bx0 = rx_panel + 0.5  # 166.5
    bx1 = 336.5
    bw = bx1 - bx0  # 170.0 pt (1.70 pt per relative unit)
    max_val = 100.0

    def sx(val: float) -> float:
        return bx0 + (val / max_val) * bw

    gy_top = 134.0
    ax_y = 229.0
    bar_h = 15.0

    # Light vertical gridlines at multiples of 20 (all strokes >= 0.80 pt)
    for tick in (20, 40, 60, 80, 100):
        gx = sx(tick)
        body.append(line(gx, gy_top, gx, ax_y, stroke=GRAY_LIGHT, sw=0.80))

    rungs = [
        ("Cheapest hosted rung", 1, 146.5, 84.0, "cheap"),
        ("Mid rung", 20, 177.5, 38.5, "mid"),
        ("Top rung", 100, 208.5, 38.0, "top"),
    ]

    for label, val, by, halo_w, kind in rungs:
        # Opaque paper knockout halo behind row label so gridlines never strike text
        # (and extend row 1 halo cleanly past gy_top so no stub peeks above its heading)
        lbl_y = by - 3.6
        halo_top = gy_top - 0.8 if kind == "cheap" else lbl_y - 7.8
        halo_bot = lbl_y + 2.4
        body.append(rect(bx0 + 1.2, halo_top, halo_w, halo_bot - halo_top, fill=PAPER, stroke="none", sw=0))
        body.append(text(bx0 + 3.0, lbl_y, label, size=8.0, weight="bold", fill=INK, anchor="start"))

        vw = (val / max_val) * bw
        if kind == "cheap":
            # Exact 1/100th proportional sliver (1.70 pt wide) in solid dark ink
            body.append(rect(bx0, by, vw, bar_h, fill=INK, stroke="none", sw=0))
        elif kind == "mid":
            # Light fill + 45-degree pure-vector hatching for clear B&W distinction
            sw_b = 0.85
            body.append(rect(bx0, by, vw, bar_h, fill=TINT, stroke="none", sw=0))
            body.extend(
                clip_diag_hatch(
                    bx0 + sw_b,
                    by + sw_b,
                    vw - 2.0 * sw_b,
                    bar_h - 2.0 * sw_b,
                    step=5.4,
                    slope=1,
                    stroke=GRAY_DARK,
                    sw=0.80,
                )
            )
            body.append(inset_rect(bx0, by, vw, bar_h, fill="none", stroke=INK, sw=sw_b))
        else:
            # Focal bar: solid accent with bold ink frame and white inverted callout
            body.append(inset_rect(bx0, by, vw, bar_h, fill=ACCENT, stroke=INK, sw=1.0))
            body.append(
                text(
                    bx0 + vw / 2.0,
                    by + 10.2,
                    "100× the cheapest rung",
                    size=8.0,
                    weight="bold",
                    fill=PAPER,
                    anchor="middle",
                )
            )

        # Direct numeric ratio label right of bar end (clear of all gridlines)
        val_x = bx0 + vw + 4.8
        body.append(text(val_x, by + 10.4, str(val), size=8.5, weight="bold", fill=INK, anchor="start"))

    # Crisp zero baseline and horizontal axis line on top of gridlines/bar edges
    body.append(line(bx0, gy_top, bx0, ax_y, stroke=INK, sw=1.0))
    body.append(line(bx0, ax_y, bx1, ax_y, stroke=INK, sw=0.85))

    for tick in (0, 20, 40, 60, 80, 100):
        tx = sx(tick)
        body.append(line(tx, ax_y, tx, ax_y + 3.5, stroke=INK, sw=0.80))
        anc = "start" if tick == 0 else "middle"
        body.append(text(tx, ax_y + 12.2, str(tick), size=8.0, fill=GRAY_DARK, anchor=anc))

    # Axis title (exact R-AD-19 Wave 2 wording, flush with right panel left edge)
    body.append(
        text(
            rx_panel,
            254.0,
            "Output-column credit rate relative to cheapest rung",
            size=8.0,
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        text(
            rx_panel,
            263.8,
            "(per 1M tokens, Standard speed; equal output tokens)",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    # ── Footer caveat box & dated source line ────────────────────────────────
    body.append(line(mx, 276.0, right, 276.0, stroke=GRAY_LIGHT, sw=0.80))

    box_y = 283.5
    box_h = 54.0
    body.append(inset_rect(mx, box_y, right - mx, box_h, fill=TINT, stroke=GRAY_LIGHT, sw=0.80))
    body.append(rect(mx, box_y, 2.8, box_h, fill=INK, stroke="none", sw=0))

    fx = mx + 9.0
    # Footer line 1: playbook quota-proxy caveat attributed to the playbook
    body.append(
        text(
            fx,
            box_y + 12.0,
            "The playbook says the provider publishes no exact per-model ratios for its",
            size=8.0,
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        text(
            fx,
            box_y + 22.0,
            "plan's quota, and uses published credit rates as a proxy for routing (credits, not dollars).",
            size=8.0,
            fill=INK,
            anchor="start",
        )
    )
    # Footer line 2: example registry's verbatim 14-word sentence (R-AD-08)
    body.append(
        text(
            fx,
            box_y + 36.2,
            "Example registry: “Tier order expresses policy, not a measured price or a claim",
            size=8.0,
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        text(
            fx,
            box_y + 46.2,
            "about provider quality.”",
            size=8.0,
            fill=INK,
            anchor="start",
        )
    )

    # Dated source line (local MDT and companion UTC per decision log)
    src_y = box_y + box_h + 12.2
    body.append(
        text(
            mx,
            src_y,
            "Sources: Reference harness's routing playbook, October 17, 2026 (21:45 MDT / Oct 18 UTC);",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(
        text(
            mx,
            src_y + 10.2,
            "example registry read December 10, 2026. Only relative ratios print; raw credit rates are omitted.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    return svg(W, H, body, TITLE, ALT)


def main() -> int:
    dest = FIGURES / "ch04" / "fig-04-2-tier-map"
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    src.write_text(draw(), encoding="utf-8")
    finish(src)
    dest.with_name(dest.name + ".spec.md").write_text(
        SPEC.format(title=TITLE, caption=CAPTION, alt=ALT),
        encoding="utf-8",
    )
    print(f"ch04_tiers: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
