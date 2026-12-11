#!/usr/bin/env python3
"""Draw Figure 6-4: An owner map and a test map, excerpted.

Chapter 6 (sections 6.5.1 to 6.5.2, plus 6.5.3 generated-zone entry) constructed
four-panel diagram built from ch06.plan.md lines 237 to 243 using tools/figures/theme.py:
- Panel 1 (Root pointer): three-line entry file naming the owner map, test map,
  and generated-zone map, with horizontal arrows referencing Panels 2 to 4.
- Panel 2 (Owner map, visual focus): three generic directories, one with a single
  owner (valid), one with no owner listed ("no owner: defect"), and one claimed by
  two owners ("two owners: defect"), evaluated mechanically with count = 1, 0, 2.
- Panel 3 (Test map): the same three generic directories, each routed to a fast
  lane (on edit) and a full lane (before merge).
- Panel 4 (Generated zone): a single entry naming a generated directory, its source
  file, and its regeneration command, paired with a hatched caution card reading
  "do not edit by hand".

Uses generic paths from a constructed repository only (no real repository, no real
tool or language names, and no person names or account handles). Pure vector,
Linux Biolinum O only (>= 8.0 pt), all non-zero strokes >= 0.75 pt, diagonal vector
hatching with step >= 5.0 pt, and redundant non-color encodings (bar multiplicity,
hatching, dashed vs. solid borders, inverted dark vs. double-bordered pills, and
geometric vector icons) for monochrome Amazon KDP print.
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

TITLE = "An owner map and a test map, excerpted"
CAPTION = (
    "Figure 6-4. A constructed owner map, test map, and generated-zone entry, "
    "with one ownerless path and one path claimed twice."
)
ALT = (
    "Four small panels from a constructed repository. "
    "A root file points to three maps. "
    "An owner map lists three directories: the first has one owner, "
    "the second is flagged as having no owner, and the third as claimed by two owners. "
    "A test map routes each directory to a fast lane and a full lane. "
    "A generated-zone entry names a directory of generated files, its source, "
    "and the command that regenerates it, with the note do not edit by hand."
)

SPEC = """# Figure 6-4: {title}

- **Figure ID:** fig-06-4
- **Title:** {title}
- **Kind:** constructed four-panel repository-map diagram, generic paths (docs/04-format.md, Figures)
- **Section:** 6.5.1 to 6.5.2 (The owner map; The test map and proof lanes), with 6.5.3 generated-zone entry
- **Purpose:** show how machine-readable repository map files let a tool resolve path ownership, route each directory to fast and full check lanes, and fence generated output without asking a person, immediately flagging zero-owner and two-owner paths as defects
- **Data:** none; illustrative diagram from a constructed repository using generic paths (per ch06.plan.md lines 237 to 243, no real repository and not drawn from the chapter's Lab station)
- **Elements:** full-width header and subtitle noting a constructed repository with generic paths, above four stacked full-width panels. Panel 1 (Root pointer, `repo.map`, GRAY_LIGHT tab) displays a three-line recessed file excerpt (`owners: maps/owners`, `tests: maps/tests`, `generated: maps/generated`), with three horizontal filled-head vector arrows linking each line to a reference badge naming Panel 2 (Owner map, 3 paths), Panel 3 (Test map, 3 routes), and Panel 4 (Generated zone, 1 entry). A centered downward vector arrow connects Panel 1 to the referenced maps below. Panel 2 (Owner map, `maps/owners`, visual focus framed in TINT with bold 1.35 pt INK border and inverted white-on-ACCENT title tab, stating the rule of exactly one owner role per path) shows a four-column table (Directory, Owner field, Count, Tool check result) containing three generic directory row cards: `src/billing/` assigned to `billing-lead` (count 1, single solid ACCENT left bar, solid 0.80 pt border, tinted badge with geometric checkmark icon labeled one owner: valid); `src/reports/` with `(none listed)` (count 0, hollow diagonal-hatched left strip, dashed 1.20 pt INK row frame, high-contrast inverted white-on-INK badge with barred-circle icon labeled no owner: defect); and `src/accounts/` assigned to `auth-lead, core-lead` (count 2, double solid INK vertical left bars, solid 1.20 pt INK row frame, stark double-bordered PAPER badge with overlapping twin-circle icon labeled two owners: defect), plus a summary verdict strip noting that the tool check fails with two defects flagged without asking anyone. Panel 3 (Test map, `maps/tests`, GRAY_LIGHT tab) maps the same three directories in order across horizontal filled-head vector arrows to open-white fast-lane pills (on edit: `billing-unit`, `reports-unit`, `accounts-unit`) and heavier TINT full-lane pills with solid ACCENT left bars (before merge: `billing-integration`, `reports-integration`, `accounts-integration`). Panel 4 (Generated zone, `maps/generated`, GRAY_LIGHT tab) pairs a three-row structured entry card (`directory: gen/api-client/`, `source: schemas/api.spec`, `command: generate api-client`) with a bold-bordered caution card trimmed top and bottom with pure-vector diagonal hatch bands (step 5.5 pt, stroke 0.75 pt), a geometric stop-circle icon, bold text reading do not edit by hand, and the instruction Edit source; regenerate. A compact legend below Panel 4 maps the four monochrome-safe markers (single solid bar for valid single owner, dashed hatched box for no owner defect, double solid bar for two owners defect, and hatched tint box for generated zone), followed by a two-line note stating that the excerpt uses generic constructed paths and that maps sit outside a worker's write path.
- **The one thing to see:** A tool can tell, without asking anyone, which path has no owner and which has two.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch06_maps.py`. Do not redraw or relabel; change the generator.
"""


def clip_diag_hatch(
    x: float,
    y: float,
    w: float,
    h: float,
    step: float = 5.5,
    slope: int = 1,
    stroke: str = GRAY_DARK,
    sw: float = 0.75,
) -> list[str]:
    """Emit analytically clipped diagonal vector hatch segments inside (x, y, w, h).

    Pure vector line segments avoid SVG <pattern> rasterization variance across backends.
    slope=1 draws bottom-left to top-right (/); slope=-1 draws top-left to bottom-right (\\).
    """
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
            if ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5 >= 1.2:
                out.append(line(x + x1, y + y1, x + x2, y + y2, stroke=stroke, sw=sw))
            c += step
    else:
        c = -h + step * 0.5
        while c < w:
            x1 = max(0.0, c)
            y1 = x1 - c
            x2 = min(w, c + h)
            y2 = x2 - c
            if ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5 >= 1.2:
                out.append(line(x + x1, y + y1, x + x2, y + y2, stroke=stroke, sw=sw))
            c += step
    return out


def filled_triangle(pts: list[tuple[float, float]], fill: str) -> str:
    """Emit a pure filled vector triangle arrowhead with no stroke."""
    p0, p1, p2 = pts
    d = f"M{p0[0]:.2f},{p0[1]:.2f} L{p1[0]:.2f},{p1[1]:.2f} L{p2[0]:.2f},{p2[1]:.2f} Z"
    return f'<path d="{d}" fill="{fill}" stroke="none"/>'


def arrow_right(
    x1: float,
    x2: float,
    y: float,
    stroke: str = INK,
    sw: float = 0.90,
    dash: str = "",
    head_len: float = 5.8,
    head_w: float = 4.8,
) -> list[str]:
    """Draw a clean horizontal right-pointing arrow with tip exactly at x2."""
    base_x = x2 - head_len
    assert base_x - x1 >= 12.0, f"arrow shaft too short: {base_x - x1:.2f} pt"
    shaft_end = base_x + (0.8 if not dash else -0.5)
    hw = head_w / 2.0
    return [
        line(x1, y, shaft_end, y, stroke=stroke, sw=sw, dash=dash),
        filled_triangle([(base_x, y - hw), (base_x, y + hw), (x2, y)], stroke),
    ]


def arrow_down(
    x: float,
    y1: float,
    y2: float,
    stroke: str = INK,
    sw: float = 0.95,
    head_len: float = 6.0,
    head_w: float = 5.2,
) -> list[str]:
    """Draw a clean vertical downward arrow with tip exactly at y2."""
    base_y = y2 - head_len
    assert base_y - y1 >= 12.0, f"arrow shaft too short: {base_y - y1:.2f} pt"
    hw = head_w / 2.0
    return [
        line(x, y1, x, base_y + 0.8, stroke=stroke, sw=sw),
        filled_triangle([(x - hw, base_y), (x + hw, base_y), (x, y2)], stroke),
    ]


def icon_check(cx: float, cy: float, stroke: str = ACCENT, sw: float = 1.25) -> str:
    """Small pure-vector checkmark centered at (cx, cy)."""
    d = f"M{cx - 3.3:.2f},{cy + 0.1:.2f} L{cx - 1.0:.2f},{cy + 2.5:.2f} L{cx + 3.5:.2f},{cy - 2.6:.2f}"
    return (
        f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="{sw}" '
        f'stroke-linecap="round" stroke-linejoin="round"/>'
    )


def icon_barred_circle(cx: float, cy: float, r: float = 3.5, stroke: str = PAPER, sw: float = 1.0) -> list[str]:
    """Small geometric empty barred circle (zero / prohibited) centered at (cx, cy)."""
    off = r * 0.69
    return [
        f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="none" stroke="{stroke}" stroke-width="{sw}"/>',
        line(cx - off, cy + off, cx + off, cy - off, stroke=stroke, sw=sw),
    ]


def icon_twin_circles(cx: float, cy: float, r: float = 2.75, stroke: str = INK, sw: float = 0.90) -> list[str]:
    """Small pair of overlapping open circles denoting duplicate ownership."""
    sep = 1.85
    return [
        f'<circle cx="{cx - sep:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="none" stroke="{stroke}" stroke-width="{sw}"/>',
        f'<circle cx="{cx + sep:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="none" stroke="{stroke}" stroke-width="{sw}"/>',
    ]


def panel_tab(
    x: float,
    y: float,
    w: float,
    h: float,
    label: str,
    fill: str,
    text_fill: str,
    stroke: str = INK,
    sw: float = 0.95,
    font_size: float = 8.3,
) -> list[str]:
    """Top-left rectangular title tab anchored flush inside a panel frame."""
    return [
        rect(x, y, w, h, fill=fill, stroke=stroke, sw=sw),
        text(x + w / 2.0, y + h * 0.69, label, size=font_size, weight="bold", fill=text_fill, anchor="middle"),
    ]


def draw() -> str:
    W = TEXT_WIDTH_IN * PT_PER_IN  # 367.2 pt (5.10 in)
    H = 532.0  # comfortably <= 555.0 pt to leave room for the printed caption
    mx = 5.0
    right = W - mx
    pw = right - mx  # 357.2 pt

    body: list[str] = []
    # Clean opaque paper backdrop
    body.append(rect(0, 0, W, H, fill=PAPER, stroke="none", sw=0))

    # ── Header ───────────────────────────────────────────────────────────────
    body.append(text(mx, 15.2, TITLE, size=10.5, weight="bold", fill=INK, anchor="start"))
    body.append(
        text(
            mx,
            26.2,
            "Constructed repository  ·  generic paths  ·  four machine-readable excerpts",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(line(mx, 32.5, right, 32.5, stroke=INK, sw=1.0))

    # ── Panel 1: Root pointer (three lines naming the three maps) ────────────
    p1_y = 40.5
    p1_h = 77.0
    tab_h = 16.5
    body.append(rect(mx, p1_y, pw, p1_h, fill=PAPER, stroke=INK, sw=0.95))
    body.extend(panel_tab(mx, p1_y, 82.0, tab_h, "1. Root pointer", fill=GRAY_LIGHT, text_fill=INK, sw=0.95))
    body.append(text(mx + 89.5, p1_y + 11.4, "repo.map", size=8.1, weight="bold", fill=INK, anchor="start"))
    body.append(
        text(
            right - 8.0,
            p1_y + 11.4,
            "Three-line entry file at root",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="end",
        )
    )

    # Recessed three-line file excerpt on the left
    code_x = mx + 9.0
    code_y = p1_y + 22.0
    code_w = 148.0
    code_h = 49.0
    body.append(rect(code_x, code_y, code_w, code_h, fill=TINT, stroke=GRAY_DARK, sw=0.80))

    root_rows = [
        ("owners:", "maps/owners", "Panel 2  ·  Owner map", "3 paths", "accent"),
        ("tests:", "maps/tests", "Panel 3  ·  Test map", "3 routes", "dark"),
        ("generated:", "maps/generated", "Panel 4  ·  Generated zone", "1 entry", "hatch"),
    ]
    ref_x = code_x + code_w + 40.0  # 202.0 pt -> generous 38.4 pt arrow span
    ref_w = right - 9.0 - ref_x  # 151.2 pt
    ref_h = 13.6
    row_step = code_h / 3.0

    for i, (key, val, target_lbl, meta_lbl, style_kind) in enumerate(root_rows):
        ry_mid = code_y + (i + 0.5) * row_step
        if i > 0:
            sep_y = code_y + i * row_step
            body.append(line(code_x + 6.0, sep_y, code_x + code_w - 6.0, sep_y, stroke=GRAY_LIGHT, sw=0.75))
        body.append(text(code_x + 9.0, ry_mid + 2.8, key, size=8.0, weight="bold", fill=GRAY_DARK, anchor="start"))
        body.append(text(code_x + 58.5, ry_mid + 2.8, val, size=8.1, fill=INK, anchor="start"))

        # Arrow from right edge of recessed file box to right reference pill
        arr_stroke = ACCENT if style_kind == "accent" else INK
        body.extend(arrow_right(code_x + code_w + 1.1, ref_x - 1.1, ry_mid, stroke=arr_stroke, sw=0.85))

        # Target reference badge (stripe filled beneath border stroke for crisp corners)
        pill_y = ry_mid - ref_h / 2.0
        if style_kind == "accent":
            body.append(rect(ref_x, pill_y, ref_w, ref_h, fill=TINT, stroke="none", sw=0))
            body.append(rect(ref_x, pill_y, 4.0, ref_h, fill=ACCENT, stroke="none", sw=0))
            body.append(rect(ref_x, pill_y, ref_w, ref_h, fill="none", stroke=ACCENT, sw=0.90))
            lbl_weight = "bold"
        elif style_kind == "dark":
            body.append(rect(ref_x, pill_y, ref_w, ref_h, fill=PAPER, stroke="none", sw=0))
            body.append(rect(ref_x, pill_y, 4.0, ref_h, fill=GRAY_DARK, stroke="none", sw=0))
            body.append(rect(ref_x, pill_y, ref_w, ref_h, fill="none", stroke=GRAY_DARK, sw=0.80))
            lbl_weight = "normal"
        else:
            body.append(rect(ref_x, pill_y, ref_w, ref_h, fill=PAPER, stroke="none", sw=0))
            body.append(rect(ref_x, pill_y, 5.4, ref_h, fill=TINT, stroke="none", sw=0))
            body.extend(clip_diag_hatch(ref_x, pill_y, 5.4, ref_h, step=5.2, slope=1, stroke=GRAY_DARK, sw=0.75))
            body.append(line(ref_x + 5.4, pill_y, ref_x + 5.4, pill_y + ref_h, stroke=GRAY_DARK, sw=0.75))
            body.append(rect(ref_x, pill_y, ref_w, ref_h, fill="none", stroke=GRAY_DARK, sw=0.80))
            lbl_weight = "normal"
        body.append(text(ref_x + 10.0, ry_mid + 2.7, target_lbl, size=8.0, weight=lbl_weight, fill=INK, anchor="start"))
        body.append(text(ref_x + ref_w - 6.0, ry_mid + 2.7, meta_lbl, size=8.0, fill=GRAY_DARK, anchor="end"))

    # Downward transition connector (explicit clearance outside both border strokes; shaft > 12 pt)
    p1_bot = p1_y + p1_h
    p2_y = p1_bot + 22.0
    cx = W / 2.0
    body.extend(arrow_down(cx, p1_bot + 1.3, p2_y - 1.5, stroke=INK, sw=0.95, head_len=6.0, head_w=5.2))
    body.append(
        text(
            cx + 8.5,
            (p1_bot + p2_y) / 2.0 + 2.7,
            "tool reads the three maps below",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    # ── Panel 2: Owner map (HERO PANEL — single vs. zero vs. two owners) ─────
    p2_h = 138.5
    p2_tab_h = 17.5
    body.append(rect(mx, p2_y, pw, p2_h, fill=TINT, stroke=INK, sw=1.35))
    body.extend(panel_tab(mx, p2_y, 82.0, p2_tab_h, "2. Owner map", fill=ACCENT, text_fill=PAPER, sw=1.15, font_size=8.4))
    body.append(text(mx + 89.5, p2_y + 12.0, "maps/owners", size=8.1, weight="bold", fill=INK, anchor="start"))
    body.append(
        text(
            right - 8.0,
            p2_y + 12.0,
            "Rule: exactly one owner role per path",
            size=8.0,
            style="italic",
            fill=INK,
            anchor="end",
        )
    )

    # Column headings
    card_x = mx + 8.0
    card_w = pw - 16.0  # 341.2 pt
    col_dir_x = card_x + 15.0
    col_own_x = card_x + 88.0
    col_cnt_x = card_x + 201.0
    pill_x = card_x + 225.5
    pill_w = 109.0
    col_chk_cx = pill_x + pill_w / 2.0

    hdr2_y = p2_y + 29.0
    body.append(text(col_dir_x, hdr2_y, "Directory", size=8.0, weight="bold", fill=GRAY_DARK, anchor="start"))
    body.append(text(col_own_x, hdr2_y, "Owner field", size=8.0, weight="bold", fill=GRAY_DARK, anchor="start"))
    body.append(text(col_cnt_x, hdr2_y, "Count", size=8.0, weight="bold", fill=GRAY_DARK, anchor="middle"))
    body.append(text(col_chk_cx, hdr2_y, "Tool check result", size=8.0, weight="bold", fill=GRAY_DARK, anchor="middle"))
    body.append(line(card_x, hdr2_y + 3.8, card_x + card_w, hdr2_y + 3.8, stroke=GRAY_DARK, sw=0.75))

    owner_rows = [
        ("src/billing/", "billing-lead", "1", "one owner: valid", "valid"),
        ("src/reports/", "(none listed)", "0", "no owner: defect", "none"),
        ("src/accounts/", "auth-lead, core-lead", "2", "two owners: defect", "two"),
    ]
    r2_y0 = p2_y + 37.5
    r2_h = 24.0
    r2_gap = 5.5
    badge_h = 17.6

    for i, (dirpath, owner_txt, count_txt, badge_txt, status) in enumerate(owner_rows):
        ry = r2_y0 + i * (r2_h + r2_gap)
        ym = ry + r2_h / 2.0
        by = ym - badge_h / 2.0

        if status == "valid":
            body.append(rect(card_x, ry, card_w, r2_h, fill=PAPER, stroke=GRAY_DARK, sw=0.80))
            # Single solid ACCENT vertical bar = 1 accountable owner
            body.append(rect(card_x, ry, 5.2, r2_h, fill=ACCENT, stroke=INK, sw=0.75))
            body.append(text(col_dir_x, ym + 2.9, dirpath, size=8.2, weight="bold", fill=INK, anchor="start"))
            body.append(text(col_own_x, ym + 2.9, owner_txt, size=8.1, fill=INK, anchor="start"))
            body.append(text(col_cnt_x, ym + 2.9, count_txt, size=8.4, weight="bold", fill=ACCENT, anchor="middle"))
            # Quiet tinted badge with solid ACCENT outline and checkmark icon
            body.append(rect(pill_x, by, pill_w, badge_h, fill=TINT, stroke=ACCENT, sw=0.85, rx=2.5))
            body.append(icon_check(pill_x + 11.5, ym, stroke=ACCENT, sw=1.25))
            body.append(text(pill_x + 20.5, ym + 2.8, badge_txt, size=8.0, fill=INK, anchor="start"))

        elif status == "none":
            # Dashed bold INK row frame = missing owner
            body.append(rect(card_x, ry, card_w, r2_h, fill=PAPER, stroke=INK, sw=1.15, dash="3.8,2.2"))
            # Hollow diagonal-hatched vertical strip = 0 owners
            body.append(rect(card_x, ry, 7.6, r2_h, fill=PAPER, stroke=INK, sw=0.75))
            body.extend(clip_diag_hatch(card_x, ry, 7.6, r2_h, step=5.0, slope=1, stroke=GRAY_DARK, sw=0.75))
            body.append(text(col_dir_x, ym + 2.9, dirpath, size=8.2, weight="bold", fill=INK, anchor="start"))
            body.append(text(col_own_x, ym + 2.9, owner_txt, size=8.1, style="italic", fill=GRAY_DARK, anchor="start"))
            body.append(text(col_cnt_x, ym + 2.9, count_txt, size=8.4, weight="bold", fill=INK, anchor="middle"))
            # High-contrast inverted white-on-INK badge with barred empty circle
            body.append(rect(pill_x, by, pill_w, badge_h, fill=INK, stroke=INK, sw=0.95, rx=2.5))
            body.extend(icon_barred_circle(pill_x + 11.5, ym, r=3.5, stroke=PAPER, sw=1.0))
            body.append(text(pill_x + 20.5, ym + 2.8, badge_txt, size=8.0, weight="bold", fill=PAPER, anchor="start"))

        else:
            # Solid bold INK row frame = conflicting duplicate claim (bars under frame stroke)
            body.append(rect(card_x, ry, card_w, r2_h, fill=PAPER, stroke="none", sw=0))
            # Double solid vertical bars = 2 owners
            body.append(rect(card_x, ry, 3.0, r2_h, fill=INK, stroke="none", sw=0))
            body.append(rect(card_x + 4.6, ry, 3.0, r2_h, fill=INK, stroke="none", sw=0))
            body.append(rect(card_x, ry, card_w, r2_h, fill="none", stroke=INK, sw=1.15))
            body.append(text(col_dir_x, ym + 2.9, dirpath, size=8.2, weight="bold", fill=INK, anchor="start"))
            body.append(text(col_own_x, ym + 2.9, owner_txt, size=8.1, fill=INK, anchor="start"))
            body.append(text(col_cnt_x, ym + 2.9, count_txt, size=8.4, weight="bold", fill=INK, anchor="middle"))
            # Stark double-bordered PAPER badge with overlapping twin circles
            body.append(rect(pill_x, by, pill_w, badge_h, fill=PAPER, stroke=INK, sw=1.20, rx=2.5))
            body.append(rect(pill_x + 2.2, by + 2.2, pill_w - 4.4, badge_h - 4.4, fill="none", stroke=INK, sw=0.75, rx=1.2))
            body.extend(icon_twin_circles(pill_x + 12.2, ym, r=2.65, stroke=INK, sw=0.90))
            body.append(text(pill_x + 21.5, ym + 2.8, badge_txt, size=8.0, weight="bold", fill=INK, anchor="start"))

    # Bottom verdict strip inside hero panel
    verdict_y = p2_y + p2_h - 6.8
    body.append(text(card_x, verdict_y, "Check fails:", size=8.0, weight="bold", fill=INK, anchor="start"))
    body.append(
        text(
            card_x + 44.5,
            verdict_y,
            "two defects flagged without asking anyone (missing owner; duplicate claim).",
            size=8.0,
            fill=INK,
            anchor="start",
        )
    )

    # ── Panel 3: Test map (routes each directory to fast and full lanes) ─────
    p3_y = p2_y + p2_h + 9.5
    p3_h = 106.0
    body.append(rect(mx, p3_y, pw, p3_h, fill=PAPER, stroke=INK, sw=0.95))
    body.extend(panel_tab(mx, p3_y, 70.0, tab_h, "3. Test map", fill=GRAY_LIGHT, text_fill=INK, sw=0.95))
    body.append(text(mx + 77.5, p3_y + 11.4, "maps/tests", size=8.1, weight="bold", fill=INK, anchor="start"))
    body.append(
        text(
            right - 8.0,
            p3_y + 11.4,
            "Map picks the lane, not the worker",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="end",
        )
    )

    t_dir_x = mx + 9.0
    t_dir_w = 84.0
    t_fast_x = t_dir_x + t_dir_w + 23.0  # 121.0 -> 21.4 pt arrow span
    t_fast_w = 94.0
    t_full_x = t_fast_x + t_fast_w + 23.0  # 238.0 -> 21.4 pt arrow span
    t_full_w = right - 9.0 - t_full_x  # 115.2 pt

    hdr3_y = p3_y + 27.2
    body.append(text(t_dir_x + 8.0, hdr3_y, "Directory", size=8.0, weight="bold", fill=GRAY_DARK, anchor="start"))
    body.append(text(t_fast_x + t_fast_w / 2.0, hdr3_y, "Fast lane (on edit)", size=8.0, weight="bold", fill=GRAY_DARK, anchor="middle"))
    body.append(text(t_full_x + t_full_w / 2.0, hdr3_y, "Full lane (before merge)", size=8.0, weight="bold", fill=GRAY_DARK, anchor="middle"))
    body.append(line(t_dir_x, hdr3_y + 3.6, right - 9.0, hdr3_y + 3.6, stroke=GRAY_LIGHT, sw=0.75))

    test_rows = [
        ("src/billing/", "billing-unit", "billing-integration"),
        ("src/reports/", "reports-unit", "reports-integration"),
        ("src/accounts/", "accounts-unit", "accounts-integration"),
    ]
    r3_y0 = p3_y + 35.0
    r3_h = 18.2
    r3_gap = 4.6

    for i, (dirpath, fast_lane, full_lane) in enumerate(test_rows):
        ry = r3_y0 + i * (r3_h + r3_gap)
        ym = ry + r3_h / 2.0
        # Directory pill (rectilinear frame for crisp print corners)
        body.append(rect(t_dir_x, ry, t_dir_w, r3_h, fill=TINT, stroke=GRAY_DARK, sw=0.80))
        body.append(text(t_dir_x + 8.0, ym + 2.8, dirpath, size=8.1, weight="bold", fill=INK, anchor="start"))

        # Solid arrow -> fast lane (explicit clearance from outer box strokes)
        body.extend(arrow_right(t_dir_x + t_dir_w + 1.1, t_fast_x - 1.1, ym, stroke=INK, sw=0.85))

        # Fast lane pill (open white, crisp thin border = lighter check)
        body.append(rect(t_fast_x, ry, t_fast_w, r3_h, fill=PAPER, stroke=GRAY_DARK, sw=0.85))
        body.append(text(t_fast_x + t_fast_w / 2.0, ym + 2.8, fast_lane, size=8.1, fill=INK, anchor="middle"))

        # Dashed arrow -> full lane
        body.extend(arrow_right(t_fast_x + t_fast_w + 1.1, t_full_x - 1.3, ym, stroke=GRAY_DARK, sw=0.85, dash="3.0,2.0"))

        # Full lane pill (tinted fill, solid ACCENT stripe laid beneath heavier INK border stroke)
        body.append(rect(t_full_x, ry, t_full_w, r3_h, fill=TINT, stroke="none", sw=0))
        body.append(rect(t_full_x, ry, 4.0, r3_h, fill=ACCENT, stroke="none", sw=0))
        body.append(rect(t_full_x, ry, t_full_w, r3_h, fill="none", stroke=INK, sw=1.10))
        body.append(text(t_full_x + (t_full_w + 4.0) / 2.0, ym + 2.8, full_lane, size=8.1, weight="bold", fill=INK, anchor="middle"))

    # ── Panel 4: Generated-zone entry ────────────────────────────────────────
    p4_y = p3_y + p3_h + 9.5
    p4_h = 80.5
    body.append(rect(mx, p4_y, pw, p4_h, fill=PAPER, stroke=INK, sw=0.95))
    body.extend(panel_tab(mx, p4_y, 96.0, tab_h, "4. Generated zone", fill=GRAY_LIGHT, text_fill=INK, sw=0.95))
    body.append(text(mx + 103.5, p4_y + 11.4, "maps/generated", size=8.1, weight="bold", fill=INK, anchor="start"))
    body.append(
        text(
            right - 8.0,
            p4_y + 11.4,
            "Check fails if output differs",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="end",
        )
    )

    g_y = p4_y + 21.5
    g_h = 52.5
    g_left_x = mx + 9.0
    g_left_w = 188.0
    g_right_x = g_left_x + g_left_w + 13.0
    g_right_w = right - 9.0 - g_right_x  # 138.2 pt

    # Structured entry card (directory, source file, regeneration command)
    body.append(rect(g_left_x, g_y, g_left_w, g_h, fill=TINT, stroke=GRAY_DARK, sw=0.80))
    gen_fields = [
        ("directory:", "gen/api-client/", True),
        ("source:", "schemas/api.spec", False),
        ("command:", "generate api-client", False),
    ]
    g_step = g_h / 3.0
    for i, (k, v, is_bold) in enumerate(gen_fields):
        ym = g_y + (i + 0.5) * g_step
        if i > 0:
            sy = g_y + i * g_step
            body.append(line(g_left_x + 7.0, sy, g_left_x + g_left_w - 7.0, sy, stroke=GRAY_LIGHT, sw=0.75))
        body.append(text(g_left_x + 10.0, ym + 2.8, k, size=8.0, weight="bold", fill=GRAY_DARK, anchor="start"))
        body.append(
            text(
                g_left_x + 62.0,
                ym + 2.8,
                v,
                size=8.1,
                weight="bold" if is_bold else "normal",
                fill=INK,
                anchor="start",
            )
        )

    # Caution policy card with top/bottom diagonal vector hatch strips
    band_h = 6.2
    body.append(rect(g_right_x, g_y, g_right_w, g_h, fill=PAPER, stroke=INK, sw=1.20))
    body.append(rect(g_right_x, g_y, g_right_w, band_h, fill=TINT, stroke=INK, sw=0.75))
    body.extend(clip_diag_hatch(g_right_x, g_y, g_right_w, band_h, step=5.6, slope=1, stroke=GRAY_DARK, sw=0.75))
    body.append(rect(g_right_x, g_y + g_h - band_h, g_right_w, band_h, fill=TINT, stroke=INK, sw=0.75))
    body.extend(
        clip_diag_hatch(g_right_x, g_y + g_h - band_h, g_right_w, band_h, step=5.6, slope=1, stroke=GRAY_DARK, sw=0.75)
    )
    gcx = g_right_x + g_right_w / 2.0
    body.extend(icon_barred_circle(gcx, g_y + 15.0, r=4.4, stroke=INK, sw=1.15))
    body.append(text(gcx, g_y + 30.0, "do not edit by hand", size=8.4, weight="bold", fill=INK, anchor="middle"))
    body.append(text(gcx, g_y + 40.2, "Edit source; regenerate", size=8.0, fill=GRAY_DARK, anchor="middle"))

    # ── Compact monochrome-safe legend and footer note ───────────────────────
    leg_rule_y = p4_y + p4_h + 8.0
    body.append(line(mx, leg_rule_y, right, leg_rule_y, stroke=GRAY_LIGHT, sw=0.75))

    ly = leg_rule_y + 6.0
    sh = 9.0
    lbase = ly + 7.2

    # 1. Valid single owner
    x1 = mx + 1.0
    body.append(rect(x1, ly, 4.8, sh, fill=ACCENT, stroke=INK, sw=0.75))
    body.append(text(x1 + 9.2, lbase, "Valid (1 owner)", size=8.0, fill=INK, anchor="start"))

    # 2. No owner defect
    x2 = mx + 86.0
    body.append(rect(x2, ly, 7.6, sh, fill=PAPER, stroke=INK, sw=0.80, dash="2.4,1.4"))
    body.extend(clip_diag_hatch(x2, ly, 7.6, sh, step=5.0, slope=1, stroke=GRAY_DARK, sw=0.75))
    body.append(text(x2 + 12.0, lbase, "No owner (defect)", size=8.0, fill=INK, anchor="start"))

    # 3. Two owners defect
    x3 = mx + 183.0
    body.append(rect(x3, ly, 2.8, sh, fill=INK, stroke="none", sw=0))
    body.append(rect(x3 + 4.4, ly, 2.8, sh, fill=INK, stroke="none", sw=0))
    body.append(text(x3 + 11.6, lbase, "Two owners (defect)", size=8.0, fill=INK, anchor="start"))

    # 4. Generated zone
    x4 = mx + 286.0
    body.append(rect(x4, ly, 10.5, sh, fill=TINT, stroke=INK, sw=0.75))
    body.extend(clip_diag_hatch(x4, ly, 10.5, sh, step=5.2, slope=1, stroke=GRAY_DARK, sw=0.75))
    body.append(text(x4 + 14.8, lbase, "Generated zone", size=8.0, fill=INK, anchor="start"))

    # Two-line explanatory footer note
    fn_y = ly + sh + 11.0
    body.append(
        text(
            mx,
            fn_y,
            "Constructed excerpt with generic paths; no real repository is shown. Lanes run repository-local checks.",
            size=8.0,
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        text(
            mx,
            fn_y + 10.2,
            "Maps sit outside a worker's write path so no worker can reassign owners or skip a required lane.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    return svg(W, H, body, TITLE, ALT)


def main() -> int:
    dest = FIGURES / "ch06" / "fig-06-4-owner-and-test-maps"
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    src.write_text(draw(), encoding="utf-8")
    finish(src)
    dest.with_name(dest.name + ".spec.md").write_text(
        SPEC.format(title=TITLE, caption=CAPTION, alt=ALT),
        encoding="utf-8",
    )
    print(f"ch06_maps: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
