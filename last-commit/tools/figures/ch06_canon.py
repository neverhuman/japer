#!/usr/bin/env python3
"""Draw Figure 6-3: The canon on one page.

Chapter 6 dated single-page exhibit of one canon (end of section 6.4),
built strictly from records/ch06.plan.md (lines 205-225 and section 12)
and the December 10, 2026 pinned-source re-read at revision c9ad653a1c15
(R-JK-01, R-JK-02, R-JK-03, R-JK-04, R-JK-05, R-JK-06, R-JK-07, R-JK-16,
R-JK-17) using tools/figures/theme.py:

- Header identifying Jankurai standard 0.9.0 (pre-1.0), published May 12,
  2026, read at revision c9ad653a1c15 on December 10, 2026, paired with a
  two-layer reading key separating black generic slot headings (lasting)
  from lighter-gray instance values (perishable).
- Panel 1 ("What a repository must carry"): the ten contract entries required
  by section 2 for repositories claiming HL3 or higher (HL3+; MUST include).
  Each entry is labeled by role; paths appear only where they carry no vendor
  or private term (the canonical runbook root is shown by role only, never
  its directory name). Nothing from the ledger's forge-portal clause prints.
- Panel 2 ("Which rules hold it"): by section — section 2 (48 stable rule
  IDs, HLT-001-DEAD-MARKER to HLT-048-CANONICAL-CI-GAP, with 044 to 048
  advisory and experimental off the hard-cap path until promoted), section 4
  (hard size limits; example hard max Markdown agent instruction, 180 lines),
  section 12 (controlled boundary errors MUST carry 12 fields), section 14
  (failure catalog of 39 named failures, each with a hard rule; audit MUST
  detect them or require an explicit exception), and section 16 (short root
  pointers; maps in place of prose path descriptions; no vendor file names).
- Panel 3 ("What a decision can be"): pass, review, block, ratchet_fail,
  release_fail, framed as a closed set.
- Panel 4 ("How far adoption has gone"): HL0 to HL5 with the standard's own
  labels printed without quotation marks under a one-line note stating that
  the standard defines them by what the audit enforces. No adoption-versus-
  autonomy gloss prints in the figure (that book reading belongs in 6.4.4),
  and no repository's adoption is claimed or verified here.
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

TITLE = "The canon on one page"
PREFIX = "fig-06-3-canon-on-one-page"
WIDTH_PT = round(TEXT_WIDTH_IN * PT_PER_IN, 1)  # 367.2 pt (5.10 in)
HEIGHT_PT = 517.0

# Alt text deliberately omits double quotes and braces.
ALT = (
    "A dated four-panel reference exhibit titled The canon on one page, showing "
    "Jankurai standard 0.9.0, marked pre-1.0, published May 12, 2026, and read at "
    "revision c9ad653a1c15 on December 10, 2026. A reading key notes that bold black "
    "panel headers carry generic lasting slots while lighter gray panel bodies hold "
    "dated perishable instance values. "
    "Panel 1, What a repository must carry, is scoped to repositories claiming HL3 or "
    "higher under section 2, stating each MUST include ten items listed in two columns: "
    "1, Short root pointer file, AGENTS.md; "
    "2, Owner map, agent/owner-map.json; "
    "3, Test map, agent/test-map.json; "
    "4, Generated-zones manifest, agent/generated-zones.toml or equivalent; "
    "5, Standard-version file, agent/standard-version.toml; "
    "6, Copied or vendored standard, agent/JANKURAI_STANDARD.md; "
    "7, Canonical runbook root, as named by the standard (role only); "
    "8, Score file produced by CI, .jankurai/repo-score.json; "
    "9, Validation commands, one fast and one full command; and "
    "10, Pull-request audit, audit run on every pull request. "
    "Panel 2, Which rules hold it, lists five sections: "
    "section 2, 48 stable rule IDs from HLT-001-DEAD-MARKER to HLT-048-CANONICAL-CI-GAP, "
    "with HLT-044 to HLT-048 advisory and experimental and kept off the hard-cap path "
    "until promoted; "
    "section 4, hard size limits, with one example hard max of 180 lines for a Markdown "
    "agent instruction; "
    "section 12, error contract requiring that every controlled error crossing a boundary "
    "MUST carry 12 fields; "
    "section 14, failure catalog of 39 named failures, each paired with a hard rule that "
    "the audit MUST detect or require an explicit exception for; and "
    "section 16, root pointer files should stay short, using maps in place of prose path "
    "descriptions. "
    "Panel 3, What a decision can be, shows five values in order: pass, review, block, "
    "ratchet_fail, and release_fail, grouped by a bracket labeled a closed set. "
    "Panel 4, How far adoption has gone, carries a note stating these are level labels "
    "as the standard words them under section 2, defined by what the audit enforces, "
    "listing HL0 to HL5 without quotation marks: "
    "HL0, unscored or unrouted repository; "
    "HL1, advisory audit emits JSON/Markdown; "
    "HL2, guarded critical caps block merge; "
    "followed by a dashed threshold marking that claiming HL3 or higher triggers the "
    "Panel 1 contract below; "
    "HL3, standard score floor and high/critical blocking; "
    "HL4, ratchet mode prevents score regression without exception; and "
    "HL5, release contract across audit, tests, security, contracts, DB, e2e, and versions. "
    "A footer note states that this exhibit shows a normative specification only and that "
    "no repository's adoption is claimed or verified here."
)

assert '"' not in ALT and "{" not in ALT and "}" not in ALT

SPEC = """# Figure 6-3: {title}

- **Figure ID:** fig-06-3
- **Title:** {title}
- **Kind:** dated exhibit of one canon, header and four panels (`docs/04-format.md`, Figures)
- **Section:** end of 6.4 (What a Canonical Standard Is)
- **Purpose:** show the complete shape of one canonical coding standard on a single page while visually separating the four lasting generic slots (black headers) from one dated, pre-1.0 instance's perishable values (lighter-gray bodies)
- **Data:** pinned source of the Jankurai standard repository at revision `c9ad653a1c15` (standard `0.9.0`, pre-1.0, published May 12, 2026; read December 10, 2026), traced to `docs/05-evidence-ledger.md` and the December 10, 2026 re-read in `evidence/reverification.md`: `R-JK-01` (`docs/agent-native-standard.md`, version `0.9.0`, publication date May 12, 2026; ledger also lists `docs/mission.md`, corrected in the re-read because version, date, and public thesis line live in `docs/agent-native-standard.md`), `R-JK-02` (`docs/agent-native-standard.md` §2, 48 stable rule IDs `HLT-001-DEAD-MARKER` to `HLT-048-CANONICAL-CI-GAP`, with `HLT-044` to `HLT-048` advisory and experimental, off the hard-cap path until promoted), `R-JK-03` (`docs/mission.md`, closed decision enum `pass`, `review`, `block`, `ratchet_fail`, `release_fail`), `R-JK-04` (`docs/agent-native-standard.md` §2, conformance levels `HL0` to `HL5` defined by what the audit enforces; the book's adoption-versus-autonomy reading is not in the pinned standard and stays out of the figure, reserved for section 6.4.4), `R-JK-05` (`docs/agent-native-standard.md` §2, ten-item contract binding every repository claiming `HL3` or higher (`HL3+`), including the copied or vendored standard file, `.jankurai/repo-score.json`, `agent/generated-zones.toml` or equivalent, and the canonical runbook root labeled by role only without its directory name; omits the ledger's forge-portal clause per `records/ch06.plan.md` line 209), `R-JK-06` (`docs/agent-native-standard.md` §4, hard size limits; prints the Markdown agent instruction 180-line hard-max row and does not attach the words reference profile to §4), `R-JK-07` (`docs/agent-native-standard.md` §12, agent-friendly error contract requiring that every controlled exception/error crossing a boundary MUST carry twelve fields: name, purpose, reason code, message, ordered common fixes, docs link, owner, retryable, severity, correlation ID, source, contract version), `R-JK-16` (`docs/agent-native-standard.md` §14, failure catalog containing 39 named failure rows paired with hard rules that the audit MUST detect or require an explicit exception for; summarized as about forty in the ledger), and `R-JK-17` (`docs/agent-native-standard.md` §16, token minimization rules stating root pointer files should be short pointers and directing maps in place of prose path descriptions; omits all vendor instruction-file names). Figure 6-3's own labels are reported beside the chapter body word count per `records/ch06.plan.md` section 12 decision 19.
- **Elements:** top dark horizontal rule, bold title with dashed `Dated exhibit` pill, two-line dated header naming Jankurai standard 0.9.0 (pre-1.0), publication date May 12, 2026, revision `c9ad653a1c15`, and read date December 10, 2026, and a two-swatch reading key pairing the tinted black-framed panel header (generic slot, lasting) with the open gray-ink body (dated instance, perishable). Four stacked rectangular panels follow, each framed in black with an inverted white-on-black numeral rail, a narrow vertical accent bar, a bold black generic slot label, a muted right-aligned section tag, and an open white body containing lighter-gray instance entries. Panel 1 (What a repository must carry) opens with an `HL3+` marker pill (tinted fill, vertical accent stripe, black border) stating the §2 precondition that every repository claiming HL3 or higher MUST include ten items, arranged across two numbered columns (five rows per column) showing each role and safe path or requirement, leaving the canonical runbook root as a role without its directory name. Panel 2 (Which rules hold it) lists five horizontal section rows (`§2`, `§4`, `§12`, `§14`, `§16`) with bordered section tags separated by a vertical rule from normative rule summaries using capitalized `MUST` in `§12` and `§14` and normative `should` in `§16`. Panel 3 (What a decision can be) shows five uniform tinted chips (`pass`, `review`, `block`, `ratchet_fail`, `release_fail`) gathered beneath a double-capped bracket interrupted by an opaque paper knockout label reading `a closed set`. Panel 4 (How far adoption has gone) carries the one-line italic note explaining that the level labels are printed as the standard words them under §2 and are defined by what the audit enforces, then lists `HL0` to `HL5` verbatim without quotation marks: `HL0` uses a dashed open badge, `HL1` and `HL2` use solid open badges, a full-width dashed divider with an opaque paper knockout label notes that claiming HL3 or higher triggers the Panel 1 contract below, and `HL3` to `HL5` repeat Panel 1's tinted, left-striped, black-bordered badge style. A bottom footer line notes that the exhibit records a normative specification only and neither claims nor verifies any repository's adoption. Every distinction pairs tone with fill polarity, border weight, dash pattern, stripe motif, or spatial grouping so the figure remains legible in monochrome print.
- **The one thing to see:** A canon fits on one page: what a repository must carry, which rules hold it, what a decision can be, and how far adoption has gone.
- **Caption:** Figure 6-3. One canon on one page: the artifacts, rule families, decisions, and conformance levels of Jankurai standard 0.9.0, read December 10, 2026 (R-JK-02, R-JK-03, R-JK-04, R-JK-05).
<!-- R-JK-01 R-JK-02 R-JK-03 R-JK-04 R-JK-05 R-JK-06 R-JK-07 R-JK-16 R-JK-17 -->
- **Alt text:** {alt}
- **Source:** `tools/figures/ch06_canon.py`. Do not redraw or relabel; change the generator.
"""


def hl3_badge(x: float, y: float, w: float, h: float, label: str) -> list[str]:
    """Draw a monochrome-safe tinted badge with solid accent/dark left rail and crisp black outline."""
    return [
        rect(x, y, w, h, fill=TINT, stroke="none", sw=0),
        rect(x, y, 2.8, h, fill=ACCENT, stroke="none", sw=0),
        line(x + 2.8, y, x + 2.8, y + h, stroke=INK, sw=0.8),
        rect(x, y, w, h, fill="none", stroke=INK, sw=0.85),
        text(x + 2.8 + (w - 2.8) / 2.0, y + h * 0.74, label, size=8.0, weight="bold", fill=INK, anchor="middle"),
    ]


def open_badge(
    x: float, y: float, w: float, h: float, label: str, dashed: bool = False, y_ratio: float = 0.74
) -> list[str]:
    """Draw a neutral open white level/section badge (dashed for unscored HL0)."""
    dash = "2.6,1.8" if dashed else ""
    weight = "normal" if dashed else "bold"
    return [
        rect(x, y, w, h, fill=PAPER, stroke=GRAY_DARK, sw=0.8, dash=dash),
        text(x + w / 2.0, y + h * y_ratio, label, size=8.0, weight=weight, fill=GRAY_DARK, anchor="middle"),
    ]


def panel_frame(x: float, y: float, w: float, h: float, hh: float, num: str, slot_title: str, tag: str) -> list[str]:
    """Draw one framed exhibit panel: solid-black generic slot header above open white instance body."""
    num_w = 17.5
    stripe_w = 2.6
    out = [
        # Outer white body backdrop
        rect(x, y, w, h, fill=PAPER, stroke="none", sw=0),
        # Tinted generic-slot header bar
        rect(x, y, w, hh, fill=TINT, stroke="none", sw=0),
        # Inverted white-on-black panel numeral rail
        rect(x, y, num_w, hh, fill=INK, stroke="none", sw=0),
        # Narrow teal stripe (decorative identity; never the sole carrier of meaning)
        rect(x + num_w, y, stripe_w, hh, fill=ACCENT, stroke="none", sw=0),
        # Structural rules (all >= 0.8 pt for KDP print safety)
        line(x + num_w + stripe_w, y, x + num_w + stripe_w, y + hh, stroke=INK, sw=0.8),
        line(x, y + hh, x + w, y + hh, stroke=INK, sw=0.95),
        rect(x, y, w, h, fill="none", stroke=INK, sw=1.0),
        # Header typography
        text(x + num_w / 2.0, y + hh * 0.70, num, size=8.5, weight="bold", fill=PAPER, anchor="middle"),
        text(x + num_w + stripe_w + 6.0, y + hh * 0.70, slot_title, size=8.6, weight="bold", fill=INK, anchor="start"),
        text(x + w - 6.5, y + hh * 0.69, tag, size=8.0, style="italic", fill=GRAY_DARK, anchor="end"),
    ]
    return out


def draw() -> str:
    W = WIDTH_PT
    H = HEIGHT_PT
    mx = 4.0
    right = W - mx
    pw = right - mx  # 359.2 pt
    cx = W / 2.0  # 183.6 pt
    hh = 15.8
    gap = 6.2
    body: list[str] = []

    # Clean opaque paper backdrop
    body.append(rect(0, 0, W, H, fill=PAPER, stroke="none", sw=0))

    # ── Header ───────────────────────────────────────────────────────────────
    body.append(line(mx, 3.0, right, 3.0, stroke=INK, sw=1.6))
    body.append(text(mx, 16.2, TITLE, size=10.6, weight="bold", fill=INK, anchor="start"))

    # Dashed right-aligned status badge distinguishing this pinned snapshot from timeless rules
    badge_w, badge_h = 62.0, 12.2
    body.append(rect(right - badge_w, 6.2, badge_w, badge_h, fill=PAPER, stroke=GRAY_DARK, sw=0.8, dash="3,2"))
    body.append(text(right - badge_w / 2.0, 14.9, "Dated exhibit", size=8.0, fill=GRAY_DARK, anchor="middle"))

    body.append(
        text(
            mx,
            27.2,
            "One canon: Jankurai standard 0.9.0 (pre-1.0), published May 12, 2026.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(
        text(
            mx,
            36.8,
            "Read at revision c9ad653a1c15, December 10, 2026.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    # Compact two-layer reading key (lasting generic slot vs perishable instance values)
    key_y = 42.0
    sw_w, sw_h = 12.0, 7.8
    # Slot swatch
    body.append(rect(mx, key_y, sw_w, sw_h, fill=TINT, stroke="none", sw=0))
    body.append(rect(mx, key_y, 3.8, sw_h, fill=INK, stroke="none", sw=0))
    body.append(rect(mx, key_y, sw_w, sw_h, fill="none", stroke=INK, sw=0.85))
    body.append(
        text(
            mx + sw_w + 4.5,
            key_y + 6.6,
            "Black panel header: generic slot (lasting)",
            size=8.0,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )
    # Instance swatch
    kx2 = mx + 178.0
    body.append(rect(kx2, key_y, sw_w, sw_h, fill=PAPER, stroke=GRAY_DARK, sw=0.8))
    body.append(
        text(
            kx2 + sw_w + 4.5,
            key_y + 6.6,
            "Gray body: instance values (perishable)",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    # ── Panel 1: What a repository must carry (R-JK-05, HL3+ scope) ──────────
    p1_y = 54.0
    scope_h = 15.0
    p1_row_h = 21.4
    p1_rows = 5
    p1_h = hh + scope_h + p1_rows * p1_row_h + 2.0  # 139.8 pt
    body.extend(panel_frame(mx, p1_y, pw, p1_h, hh, "1", "What a repository must carry", "§2 · HL3+"))

    # Precondition banner explicitly scoping the list to HL3 or higher (HL3+)
    sc_y = p1_y + hh
    body.extend(hl3_badge(mx + 6.5, sc_y + 2.1, 29.0, 10.8, "HL3+"))
    body.append(
        text(
            mx + 40.5,
            sc_y + 10.2,
            "Required for repositories claiming HL3 or higher (§2): each MUST include:",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(line(mx, sc_y + scope_h, right, sc_y + scope_h, stroke=GRAY_LIGHT, sw=0.8))

    # Ten contract entries in exact ch06.plan.md:209 order; canonical runbook root by role only
    left_items = [
        ("1.", "Short root pointer file", "AGENTS.md", False),
        ("2.", "Owner map", "agent/owner-map.json", False),
        ("3.", "Test map", "agent/test-map.json", False),
        ("4.", "Generated-zones manifest", "agent/generated-zones.toml or equivalent", False),
        ("5.", "Standard-version file", "agent/standard-version.toml", False),
    ]
    right_items = [
        ("6.", "Copied or vendored standard", "agent/JANKURAI_STANDARD.md", False),
        ("7.", "Canonical runbook root", "as named by the standard (role only)", True),
        ("8.", "Score file produced by CI", ".jankurai/repo-score.json", False),
        ("9.", "Validation commands", "one fast and one full command", True),
        ("10.", "Pull-request audit", "audit run on every pull request", True),
    ]

    grid_y = sc_y + scope_h
    body.append(line(cx, grid_y + 2.5, cx, p1_y + p1_h - 2.5, stroke=GRAY_LIGHT, sw=0.8))

    for i in range(p1_rows):
        ry = grid_y + i * p1_row_h
        if i > 0:
            body.append(line(mx + 6.0, ry, cx - 5.0, ry, stroke=GRAY_LIGHT, sw=0.8))
            body.append(line(cx + 5.0, ry, right - 6.0, ry, stroke=GRAY_LIGHT, sw=0.8))

        for col_x, item in ((mx, left_items[i]), (cx, right_items[i])):
            idx, role_label, detail, is_italic = item
            body.append(text(col_x + 16.5, ry + 8.4, idx, size=8.0, fill=GRAY_DARK, anchor="end"))
            body.append(text(col_x + 20.0, ry + 8.4, role_label, size=8.0, weight="bold", fill=GRAY_DARK, anchor="start"))
            body.append(
                text(
                    col_x + 20.0,
                    ry + 17.3,
                    detail,
                    size=8.0,
                    style="italic" if is_italic else "normal",
                    fill=GRAY_DARK,
                    anchor="start",
                )
            )

    # ── Panel 2: Which rules hold it (R-JK-02, -06, -07, -16, -17) ───────────
    p2_y = p1_y + p1_h + gap  # 200.0 pt
    rule_rows: list[tuple[str, list[str], float]] = [
        (
            "§2",
            [
                "48 stable rule IDs: HLT-001-DEAD-MARKER to HLT-048-CANONICAL-CI-GAP.",
                "HLT-044 to HLT-048 are advisory, experimental; off the hard-cap path until promoted.",
            ],
            22.4,
        ),
        (
            "§4",
            ["Hard size limits — example hard max: Markdown agent instruction, 180 lines."],
            14.8,
        ),
        (
            "§12",
            ["Error contract: every controlled error crossing a boundary MUST carry 12 fields."],
            14.8,
        ),
        (
            "§14",
            [
                "Failure catalog: 39 named failures, each paired with a hard rule;",
                "the audit MUST detect them or require an explicit exception.",
            ],
            22.4,
        ),
        (
            "§16",
            ["Root pointer files should stay short; use maps in place of prose path descriptions."],
            14.8,
        ),
    ]
    p2_body_h = sum(rh for _, _, rh in rule_rows)  # 89.2 pt
    p2_h = hh + p2_body_h + 2.0  # 107.0 pt
    body.extend(panel_frame(mx, p2_y, pw, p2_h, hh, "2", "Which rules hold it", "by section"))

    sec_div_x = mx + 39.0
    cur_y = p2_y + hh
    body.append(line(sec_div_x, cur_y + 2.5, sec_div_x, p2_y + p2_h - 2.5, stroke=GRAY_LIGHT, sw=0.8))

    for i, (sec_lbl, lines_txt, rh) in enumerate(rule_rows):
        if i > 0:
            body.append(line(mx + 6.0, cur_y, right - 6.0, cur_y, stroke=GRAY_LIGHT, sw=0.8))
        # Vertically centered section tag pill
        pill_h = 10.6
        pill_y = cur_y + (rh - pill_h) / 2.0
        body.extend(open_badge(mx + 6.5, pill_y, 26.0, pill_h, sec_lbl, dashed=False, y_ratio=0.71))

        tx = sec_div_x + 7.0
        if len(lines_txt) == 1:
            body.append(text(tx, cur_y + 10.0, lines_txt[0], size=8.0, fill=GRAY_DARK, anchor="start"))
        else:
            body.append(text(tx, cur_y + 8.6, lines_txt[0], size=8.0, fill=GRAY_DARK, anchor="start"))
            body.append(text(tx, cur_y + 17.8, lines_txt[1], size=8.0, fill=GRAY_DARK, anchor="start"))
        cur_y += rh

    # ── Panel 3: What a decision can be (R-JK-03, closed set) ────────────────
    p3_y = p2_y + p2_h + gap  # 313.2 pt
    p3_h = 52.0
    body.extend(panel_frame(mx, p3_y, pw, p3_h, hh, "3", "What a decision can be", "mission · 5 values"))

    decisions = ["pass", "review", "block", "ratchet_fail", "release_fail"]
    chip_x0 = mx + 8.0
    chip_gap = 6.0
    chip_w = (pw - 16.0 - 4 * chip_gap) / 5.0  # 63.84 pt
    chip_h = 16.2
    chip_y = p3_y + hh + 5.2

    for i, val in enumerate(decisions):
        bx = chip_x0 + i * (chip_w + chip_gap)
        body.append(rect(bx, chip_y, chip_w, chip_h, fill=TINT, stroke=GRAY_DARK, sw=0.85))
        body.append(text(bx + chip_w / 2.0, chip_y + 10.8, val, size=8.0, weight="bold", fill=GRAY_DARK, anchor="middle"))

    # Double-capped closing bracket beneath all five values with opaque knockout label
    brk_left = chip_x0
    brk_right = chip_x0 + 5 * chip_w + 4 * chip_gap
    brk_top = chip_y + chip_h + 2.8
    brk_y = brk_top + 3.6
    body.append(
        path(
            f"M{brk_left:.2f},{brk_top:.2f} L{brk_left:.2f},{brk_y:.2f} "
            f"L{brk_right:.2f},{brk_y:.2f} L{brk_right:.2f},{brk_top:.2f}",
            stroke=GRAY_DARK,
            sw=0.85,
        )
    )
    # Inner end ticks reinforce the closed-set boundary in print
    body.append(line(brk_left + 2.4, brk_top + 0.6, brk_left + 2.4, brk_y, stroke=GRAY_DARK, sw=0.8))
    body.append(line(brk_right - 2.4, brk_top + 0.6, brk_right - 2.4, brk_y, stroke=GRAY_DARK, sw=0.8))
    halo_w = 54.0
    body.append(rect(cx - halo_w / 2.0, brk_y - 4.4, halo_w, 9.6, fill=PAPER, stroke="none", sw=0))
    body.append(text(cx, brk_y + 2.7, "a closed set", size=8.0, style="italic", fill=GRAY_DARK, anchor="middle"))

    # ── Panel 4: How far adoption has gone (R-JK-04, HL0 to HL5) ─────────────
    p4_y = p3_y + p3_h + gap  # 371.4 pt
    note_h = 13.8
    lvl_h = 14.2
    thresh_h = 13.2
    p4_h = hh + note_h + 6 * lvl_h + thresh_h + 2.2  # 130.2 pt
    body.extend(panel_frame(mx, p4_y, pw, p4_h, hh, "4", "How far adoption has gone", "§2 · HL0–HL5"))

    # Exact plan note extended strictly with the standard's audit-enforcement basis (no adoption gloss)
    note_y = p4_y + hh
    body.append(
        text(
            mx + 6.5,
            note_y + 9.6,
            "Level labels as the standard words them (§2) — defined by what the audit enforces:",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="start",
        )
    )
    body.append(line(mx, note_y + note_h, right, note_y + note_h, stroke=GRAY_LIGHT, sw=0.8))

    lower_levels = [
        ("HL0", "unscored or unrouted repository", True),
        ("HL1", "advisory audit emits JSON/Markdown", False),
        ("HL2", "guarded critical caps block merge", False),
    ]
    upper_levels = [
        ("HL3", "standard score floor and high/critical blocking"),
        ("HL4", "ratchet mode prevents score regression without exception"),
        ("HL5", "release contract across audit, tests, security, contracts, DB, e2e, and versions"),
    ]

    lbl_x = mx + 44.5
    badge_x = mx + 6.5
    lvl_bw, lvl_bh = 29.0, 10.6

    ly = note_y + note_h
    for i, (code, desc, is_dashed) in enumerate(lower_levels):
        if i > 0:
            body.append(line(mx + 6.0, ly, right - 6.0, ly, stroke=GRAY_LIGHT, sw=0.8))
        body.extend(open_badge(badge_x, ly + (lvl_h - lvl_bh) / 2.0, lvl_bw, lvl_bh, code, dashed=is_dashed))
        body.append(text(lbl_x, ly + 9.7, desc, size=8.0, fill=GRAY_DARK, anchor="start"))
        ly += lvl_h

    # Dashed HL3+ contract boundary between HL2 and HL3 with opaque knockout text
    th_mid = ly + thresh_h / 2.0 - 0.5
    body.append(line(mx + 6.0, th_mid, right - 6.0, th_mid, stroke=INK, sw=0.85, dash="3.5,2.5"))
    th_label = "Claiming HL3 or higher: Panel 1 contract applies below"
    th_halo_w = 211.0
    body.append(rect(cx - th_halo_w / 2.0, th_mid - 4.8, th_halo_w, 9.8, fill=PAPER, stroke="none", sw=0))
    body.append(text(cx, th_mid + 2.5, th_label, size=8.0, weight="bold", fill=INK, anchor="middle"))
    ly += thresh_h

    for i, (code, desc) in enumerate(upper_levels):
        if i > 0:
            body.append(line(mx + 6.0, ly, right - 6.0, ly, stroke=GRAY_LIGHT, sw=0.8))
        body.extend(hl3_badge(badge_x, ly + (lvl_h - lvl_bh) / 2.0, lvl_bw, lvl_bh, code))
        body.append(text(lbl_x, ly + 9.7, desc, size=8.0, fill=GRAY_DARK, anchor="start"))
        ly += lvl_h

    # ── Footer reading note ──────────────────────────────────────────────────
    foot_y = p4_y + p4_h + 10.2  # 511.8 pt (within 517.0 pt canvas height)
    body.append(
        text(
            mx,
            foot_y,
            "Normative specification only; no repository's adoption is claimed or verified here.",
            size=8.0,
            fill=GRAY_DARK,
            anchor="start",
        )
    )

    return svg(W, H, body, TITLE, ALT)


def main() -> int:
    dest = FIGURES / "ch06" / PREFIX
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    src.write_text(draw(), encoding="utf-8")
    finish(src)
    dest.with_name(dest.name + ".spec.md").write_text(SPEC.format(title=TITLE, alt=ALT), encoding="utf-8")
    print(f"ch06_canon: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, {dest.name}.spec.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
