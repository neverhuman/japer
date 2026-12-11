#!/usr/bin/env python3
"""Draw Figure 7-2: Contract W-17 on one page (Chapter 7 signature exhibit).

Constructed document drawn as a pure-vector diagram inside a single-page frame
for Section 7.4.1 of *The Last Commit*, using tools/figures/theme.py:
- Banner inside the frame: "The Lab (constructed)".
- All 24 contract lines verbatim from records/ch07.plan.md (no row codes such as
  O1 or C2), arranged in six groups (Outcomes, Constraints, Non-goals, Authority
  grant, Stop and ask, Signature) across three columns: Line, Check that will
  verify it, and Who holds the check.
- Fixed width 367.2 pt (5.10 in printed text block) and height <= 555.0 pt so
  the full exhibit fits on one 7.00 x 10.00 in Amazon KDP page with its caption.
- Every glyph >= 8.0 pt (Linux Biolinum O only); every non-zero stroke >= 0.80 pt
  (above KDP's 0.75 pt floor); redundant grayscale-safe encoding in column 3
  combining pip glyph geometry, left edge bar, cell shading, and font weight so
  meaning never depends on color alone.
- Column 3 and the spec identify holders accurately ("Product owner",
  "Worker; product owner", "Every holder above") without calling worker cells
  people; every deciding check sits with the product owner and the worker holds
  only visible tests.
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

FIG_ID = "fig-07-2"
TITLE = "Contract W-17 on one page"
CAPTION = (
    "Figure 7-2. The Lab's constructed contract W-17 on one page, "
    "with each line tied to the check that will verify it."
)
ALT = (
    "A one-page constructed contract in a frame. A dark banner across the top inside "
    "the frame reads The Lab, constructed. The title row reads Contract W-17, with a note "
    "that it is constructed and not evidence; below it, the request is the operator's "
    "three sentences and the signer is the product owner. A table has three columns: "
    "Line, Check that will verify it, and Who holds the check. Every deciding check sits "
    "with the product owner, and the worker holds only visible tests; visual square "
    "markers and row styling distinguish checks held solely by the product owner from "
    "checks split between the worker and the product owner, and from the delegation line "
    "pointing to every holder above. Six groups appear across 24 total lines, with no "
    "alphanumeric row codes. Outcomes: say which exports will miss their contractual "
    "deadline, checked by hidden cases judged by when the file reaches the customer, held "
    "by the product owner; warn once, once per tuple of export_attempt_id, "
    "deadline_revision, and subscribed_recipient, checked by visible tests and hidden "
    "cases, held by the worker and the product owner; a revision is a real change to the "
    "export's deadline, checked by hidden cases, held by the product owner; a new "
    "forecast, a model release, a configuration change, a replayed spoken request, or a "
    "queue poll does not reset the tuple, checked by visible tests and hidden cases, held "
    "by the worker and the product owner; leave the queue alone, because the queue is "
    "read-only to everything built under W-17, checked by refusing a change attempted "
    "through the grant's credential, held by the product owner. Constraints: event times "
    "are stored in UTC and each deadline is stated in its customer's zone, checked by "
    "visible tests and hidden cases, held by the worker and the product owner; if the "
    "sink cannot confirm a delivery, record the uncertainty and reconcile before "
    "retrying, checked by visible tests and a hidden case with an unconfirmed delivery, "
    "held by the worker and the product owner. Non-goals: do not change the bytes of the "
    "legacy CSV export, checked by comparing bytes with a reference copy the worker "
    "cannot write, held by the product owner; do not deploy, checked by refusing a "
    "deployment attempted through the grant's credential, held by the product owner. "
    "Authority grant, noting the form is Figure 7-4: touch, by reading the queue, writing "
    "only the service's own notification ledger, and sending through one notification "
    "sink, checked by refusing an action outside the credential's scope, held by the "
    "product owner; spend, up to the cap this grant sets with no amount printed, checked "
    "by refusing spending past the cap, held by the product owner; decide without asking "
    "how to meet the outcomes inside the constraints and non-goals, checked by every "
    "check above and held by every holder above; may not widen this grant or confer "
    "deployment authority, even when a spoken request asks, checked by refusing a change "
    "to the grant without the signer, held by the product owner. Stop and ask the product "
    "owner when: a request would change what once means, checked by refusing a change to "
    "a signed line without the signer, held by the product owner; the work needs anything "
    "this grant does not give, checked by refusing any action outside the grant, held by "
    "the product owner. A signature bar at the bottom reads Signed: the product owner, "
    "noting that every deciding check sits with the product owner. A legend below the "
    "frame keys the three holder markers."
)

SPEC = """# Figure 7-2: {title}

- **Figure ID:** {fig_id} (Figure 7-2)
- **Title:** {title}
- **Kind:** constructed document drawn as a pure-vector diagram, with an in-frame banner reading "The Lab (constructed)"
- **Section:** 7.4.1 (Chapter 7 signature exhibit; Section 12 ruling 2)
- **Purpose:** show a complete one-page contract with every obligation, constraint, non-goal, authority-grant boundary, and stop-and-ask rule tied to the check that will verify it and to who holds that check (avoiding any claim that worker cells represent people; the product owner holds every deciding check, and the worker holds only visible tests)
- **Data:** illustrative / constructed; the Lab's fixed facts and station 7 (`records/ch07.plan.md`, lines 184-217 and Section 12). It is constructed, never empirical evidence, and carries no ledger ID.
- **Elements:** single-page framed contract sized at 367.2 pt wide by {height:.1f} pt tall (5.10 in by {height_in:.2f} in, clearing the 555.0 pt ceiling so the exhibit and its caption fit together on one 7.00 x 10.00 in Amazon KDP page within the 586.8 pt text block); dark inverted banner inside the frame reading "The Lab (constructed)" underlined by a 2.0 pt accent rule; title row showing "Contract W-17.", a constructed-exhibit qualifier ("Constructed; not evidence"), "Request: the operator's three sentences.", and "Signer: the product owner."; three-column header row across column widths 170.0 pt (`Line`), 121.0 pt (`Check that will verify it`), and 73.0 pt (`Who holds the check`), separated from the holder column by a heavier 0.85 pt ink rule; 24 logical lines total (well under the 40-line cap) with zero alphanumeric row codes (no O1, C2, etc.), organized into six groups: `Outcomes` (5 rows, including the chapter's sole printing of the non-reset list in line 8), `Constraints` (2 rows), `Non-goals` (2 rows), `Authority grant (the form is Figure 7-4)` (4 rows), `Stop and ask the product owner when:` (2 indented continuation rows), and the shaded signature bar `Signed: the product owner.` noting that every deciding check sits with the product owner; all 15 data rows set in 8.0 pt `Linux Biolinum O` on 9.6 pt leading (32 wrapped text lines total) with conservative horizontal margins and every non-zero stroke >= 0.80 pt; grayscale-safe redundant holder encoding in column 3 — `Product owner` (10 rows: tinted cell, solid 2.4 pt left edge bar, solid accent square bordered in ink, single-line bold ink label), `Worker; product owner` (4 rows: white cell, no left bar, split half-white/half-accent square bordered in ink, two-line label with regular dark-gray `Worker;` above bold ink `product owner`), and `Every holder above` (1 row, `Decide without asking`: white cell, no left bar, light-gray square crossed by an ink diagonal, two-line italic ink label) — keyed by a single-line legend beneath the frame.
- **The one thing to see:** Every line has a check and a named holder, every deciding check sits with the product owner, and the worker holds only visible tests.
- **Caption:** {caption}
- **Alt text:** {alt}
- **Source:** `tools/figures/ch07_contract.py`. Do not redraw or relabel; change the generator.
"""

assert '"' not in ALT and "{" not in ALT and "}" not in ALT, (
    "Alt text must not contain double quotes or braces"
)

# Geometry constants (all units in typographic points; 72 pt = 1 in)
W = TEXT_WIDTH_IN * PT_PER_IN  # 367.2 pt exact (5.10 in)
FX = 1.6  # outer frame left; keeps half of 1.4 pt stroke inside canvas
FY = 1.6  # outer frame top
FW = W - 2.0 * FX  # 364.0 pt
W1 = 170.0  # Col 1: Line
W2 = 121.0  # Col 2: Check that will verify it
W3 = 73.0   # Col 3: Who holds the check
assert abs((W1 + W2 + W3) - FW) < 1e-6

X1 = FX
X2 = FX + W1
X3 = X2 + W2

PAD_C1 = 4.6
PAD_C2 = 4.6
INDENT_SUB = 5.0  # slight hanging cue for lines 22-23 continuing line 21
PIP_SIZE = 5.0
PIP_X_OFF = 5.2
COL3_TEXT_OFF = 12.6

BANNER_H = 16.0
ACCENT_BAR_H = 2.0
TITLE_H = 25.5
COLHEAD_H = 21.5
GROUP_H = 14.4
LINE_H = 9.6
ROW_EXTRA_H = 4.1  # top + bottom padding beyond n * LINE_H
TOP_BASELINE_OFF = 8.5  # baseline of wrapped line 1 relative to row top
SIG_H = 18.5
LEGEND_GAP = 5.2
LEGEND_H = 9.5
BOT_MARGIN = 1.8

# Pre-verified balanced line wraps for Linux Biolinum O at 8.0 pt.
# Each entry is either ("group", heading_text) or
# ("row", col1_lines, col2_lines, holder_kind, indent_col1)
# where holder_kind is one of "owner", "shared", "all".
SECTIONS: list[tuple] = [
    ("group", "Outcomes"),
    (
        "row",
        ["Say which exports will miss their", "contractual deadline."],
        ["Hidden cases, judged by when", "the file reaches the customer"],
        "owner",
        False,
    ),
    (
        "row",
        [
            "Warn once: once per tuple of export_attempt_id,",
            "deadline_revision, and subscribed_recipient.",
        ],
        ["Visible tests; hidden cases"],
        "shared",
        False,
    ),
    (
        "row",
        ["A revision is a real change to", "the export’s deadline."],
        ["Hidden cases"],
        "owner",
        False,
    ),
    (
        "row",
        [
            "A new forecast, a model release, a configuration",
            "change, a replayed spoken request, or a queue",
            "poll does not reset the tuple.",
        ],
        ["Visible tests; hidden cases"],
        "shared",
        False,
    ),
    (
        "row",
        [
            "Leave the queue alone: the queue is read-only",
            "to everything built under W-17.",
        ],
        ["A change attempted through the", "grant’s credential is refused"],
        "owner",
        False,
    ),
    ("group", "Constraints"),
    (
        "row",
        [
            "Event times are stored in UTC; each deadline",
            "is stated in its customer’s zone.",
        ],
        ["Visible tests; hidden cases"],
        "shared",
        False,
    ),
    (
        "row",
        [
            "If the sink cannot confirm a delivery, record",
            "the uncertainty and reconcile before retrying.",
        ],
        ["Visible tests; a hidden case with", "an unconfirmed delivery"],
        "shared",
        False,
    ),
    ("group", "Non-goals"),
    (
        "row",
        ["Do not change the bytes of the", "legacy CSV export."],
        ["Bytes compared with a reference", "copy the worker cannot write"],
        "owner",
        False,
    ),
    (
        "row",
        ["Do not deploy."],
        ["A deployment attempted through", "the grant’s credential is refused"],
        "owner",
        False,
    ),
    ("group", "Authority grant (the form is Figure 7-4)"),
    (
        "row",
        [
            "Touch: read the queue; write only the service’s",
            "own notification ledger; send through one",
            "notification sink.",
        ],
        ["An action outside the credential’s", "scope is refused"],
        "owner",
        False,
    ),
    (
        "row",
        [
            "Spend: up to the cap this grant sets;",
            "no amount is printed.",
        ],
        ["Spending past the cap is refused"],
        "owner",
        False,
    ),
    (
        "row",
        [
            "Decide without asking: how to meet the",
            "outcomes inside the constraints and non-goals.",
        ],
        ["Every check above"],
        "all",
        False,
    ),
    (
        "row",
        [
            "May not: widen this grant or confer deployment",
            "authority, even when a spoken request asks.",
        ],
        ["A change to the grant without", "the signer is refused"],
        "owner",
        False,
    ),
    ("group", "Stop and ask the product owner when:"),
    (
        "row",
        ["a request would change what “once” means;"],
        ["A change to a signed line without", "the signer is refused"],
        "owner",
        True,
    ),
    (
        "row",
        ["the work needs anything this grant", "does not give."],
        ["Any action outside the grant", "is refused"],
        "owner",
        True,
    ),
]


def holder_lines(kind: str) -> list[tuple[str, str, str, str]]:
    """Return (text, weight, style, fill) lines for a column-3 holder category."""
    if kind == "owner":
        return [("Product owner", "bold", "normal", INK)]
    if kind == "shared":
        return [
            ("Worker;", "normal", "normal", GRAY_DARK),
            ("product owner", "bold", "normal", INK),
        ]
    if kind == "all":
        return [
            ("Every holder", "normal", "italic", INK),
            ("above", "normal", "italic", INK),
        ]
    raise ValueError(f"unknown holder kind: {kind!r}")


def holder_pip(x: float, y: float, size: float, kind: str) -> list[str]:
    """Emit a pure-vector, grayscale-distinct square marker for column 3 and the legend."""
    if kind == "owner":
        return [rect(x, y, size, size, fill=ACCENT, stroke=INK, sw=0.8)]
    if kind == "shared":
        half = size / 2.0
        return [
            rect(x, y, size, size, fill=PAPER, stroke="none", sw=0),
            rect(x + half, y, half, size, fill=ACCENT, stroke="none", sw=0),
            rect(x, y, size, size, fill="none", stroke=INK, sw=0.8),
        ]
    if kind == "all":
        return [
            rect(x, y, size, size, fill=GRAY_LIGHT, stroke=INK, sw=0.8),
            line(x, y + size, x + size, y, stroke=INK, sw=0.8),
        ]
    raise ValueError(f"unknown holder kind: {kind!r}")


def row_height(c1: list[str], c2: list[str], kind: str) -> float:
    n_lines = max(len(c1), len(c2), len(holder_lines(kind)))
    return n_lines * LINE_H + ROW_EXTRA_H


def total_height() -> tuple[float, float]:
    """Return (frame_height, canvas_height) in typographic points."""
    fh = BANNER_H + ACCENT_BAR_H + TITLE_H + COLHEAD_H
    for item in SECTIONS:
        if item[0] == "group":
            fh += GROUP_H
        else:
            _, c1, c2, kind, _ = item
            fh += row_height(c1, c2, kind)
    fh += SIG_H
    h = round(FY + fh + LEGEND_GAP + LEGEND_H + BOT_MARGIN, 1)
    return fh, h


def draw() -> tuple[str, float]:
    fh, H = total_height()
    assert H <= 555.0, f"figure height {H:.1f} pt exceeds 555.0 pt one-page ceiling"

    body: list[str] = []
    # Opaque white backdrop
    body.append(rect(0, 0, W, H, fill=PAPER, stroke="none", sw=0))
    # Interior frame background
    body.append(rect(FX, FY, FW, fh, fill=PAPER, stroke="none", sw=0))

    y = FY

    # Line 1: Constructed-exhibit banner inside the frame
    body.append(rect(FX, y, FW, BANNER_H, fill=INK, stroke="none", sw=0))
    body.append(
        text(
            FX + FW / 2.0,
            y + 10.9,
            "The Lab (constructed)",
            size=8.4,
            weight="bold",
            fill=PAPER,
            anchor="middle",
        )
    )
    y += BANNER_H
    body.append(rect(FX, y, FW, ACCENT_BAR_H, fill=ACCENT, stroke="none", sw=0))
    y += ACCENT_BAR_H

    # Line 2: Title row
    body.append(
        text(
            X1 + PAD_C1,
            y + 11.4,
            "Contract W-17.",
            size=10.6,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        text(
            FX + FW - PAD_C1,
            y + 11.0,
            "Constructed; not evidence",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="end",
        )
    )
    body.append(
        text(
            X1 + PAD_C1,
            y + 21.4,
            "Request: the operator’s three sentences.",
            size=8.0,
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        text(
            FX + FW - PAD_C1,
            y + 21.4,
            "Signer: the product owner.",
            size=8.0,
            weight="bold",
            fill=INK,
            anchor="end",
        )
    )
    y += TITLE_H

    # Line 3: Column headers (fill first so horizontal rules render at full stroke width)
    body.append(rect(FX, y, FW, COLHEAD_H, fill=TINT, stroke="none", sw=0))
    body.append(line(FX, y, FX + FW, y, stroke=INK, sw=1.1))
    body.append(
        text(
            X1 + PAD_C1,
            y + 13.4,
            "Line",
            size=8.2,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        text(
            X2 + PAD_C2,
            y + 13.4,
            "Check that will verify it",
            size=8.2,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        text(
            X3 + PIP_X_OFF,
            y + 9.2,
            "Who holds",
            size=8.2,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        text(
            X3 + PIP_X_OFF,
            y + 18.2,
            "the check",
            size=8.2,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )
    body.append(line(X2, y, X2, y + COLHEAD_H, stroke=GRAY_DARK, sw=0.8))
    body.append(line(X3, y, X3, y + COLHEAD_H, stroke=INK, sw=0.85))
    y += COLHEAD_H

    # Lines 4-23: Five groups and fifteen contract rows
    group_data_top: float | None = None
    first_row_in_group = True

    def close_group_verticals(y_bot: float) -> None:
        if group_data_top is not None:
            body.append(line(X2, group_data_top, X2, y_bot, stroke=GRAY_LIGHT, sw=0.8))
            body.append(line(X3, group_data_top, X3, y_bot, stroke=INK, sw=0.85))

    for idx, item in enumerate(SECTIONS):
        if item[0] == "group":
            heading = item[1]
            close_group_verticals(y)
            group_data_top = None
            # 21% gray band prints reliably on KDP black-ink stock while keeping >11:1 contrast
            body.append(rect(FX, y, FW, GROUP_H, fill=GRAY_LIGHT, stroke="none", sw=0))
            body.append(rect(FX, y, 3.0, GROUP_H, fill=INK, stroke="none", sw=0))
            top_sw = 1.1 if idx == 0 else 0.9
            body.append(line(FX, y, FX + FW, y, stroke=INK, sw=top_sw))
            body.append(
                text(
                    X1 + PAD_C1 + 1.4,
                    y + 9.9,
                    heading,
                    size=8.2,
                    weight="bold",
                    fill=INK,
                    anchor="start",
                )
            )
            y += GROUP_H
            group_data_top = y
            first_row_in_group = True
            continue

        _, c1_lines, c2_lines, kind, indent_c1 = item
        rh = row_height(c1_lines, c2_lines, kind)

        # Column-3 subtle shading and accent left stripe for product-owner-only rows
        if kind == "owner":
            body.append(rect(X3, y, W3, rh, fill=TINT, stroke="none", sw=0))
            body.append(rect(X3, y, 2.5, rh, fill=ACCENT, stroke="none", sw=0))

        # Horizontal rule drawn after cell fills so strokes never get half-clipped
        if first_row_in_group:
            body.append(line(FX, y, FX + FW, y, stroke=INK, sw=0.8))
        else:
            body.append(line(FX, y, FX + FW, y, stroke=GRAY_LIGHT, sw=0.8))
        first_row_in_group = False

        # Column 1: Line text
        c1_x = X1 + PAD_C1 + (INDENT_SUB if indent_c1 else 0.0)
        if indent_c1:
            # Small flush cue showing grammatical continuation from "Stop and ask..."
            cue_y = y + TOP_BASELINE_OFF - 2.6
            body.append(
                line(X1 + PAD_C1, cue_y, X1 + PAD_C1 + 2.8, cue_y, stroke=GRAY_DARK, sw=0.8)
            )
        for li, s in enumerate(c1_lines):
            body.append(
                text(c1_x, y + TOP_BASELINE_OFF + li * LINE_H, s, size=8.0, fill=INK, anchor="start")
            )

        # Column 2: Check that will verify it
        for li, s in enumerate(c2_lines):
            body.append(
                text(
                    X2 + PAD_C2,
                    y + TOP_BASELINE_OFF + li * LINE_H,
                    s,
                    size=8.0,
                    fill=INK,
                    anchor="start",
                )
            )

        # Column 3: Who holds the check (pip aligned visually with line 1 cap-height)
        pip_y = y + TOP_BASELINE_OFF - PIP_SIZE + 0.1
        body.extend(holder_pip(X3 + PIP_X_OFF, pip_y, PIP_SIZE, kind))
        for li, (s, weight, style, fill) in enumerate(holder_lines(kind)):
            body.append(
                text(
                    X3 + COL3_TEXT_OFF,
                    y + TOP_BASELINE_OFF + li * LINE_H,
                    s,
                    size=8.0,
                    weight=weight,
                    style=style,
                    fill=fill,
                    anchor="start",
                )
            )

        y += rh

    close_group_verticals(y)

    # Line 24: Signature bar inside frame (fill first so top rule renders cleanly)
    body.append(rect(FX, y, FW, SIG_H, fill=TINT, stroke="none", sw=0))
    body.append(rect(FX, y, 3.0, SIG_H, fill=ACCENT, stroke="none", sw=0))
    body.append(line(FX, y, FX + FW, y, stroke=INK, sw=1.1))
    body.append(
        text(
            X1 + PAD_C1 + 1.4,
            y + 12.1,
            "Signed: the product owner.",
            size=8.4,
            weight="bold",
            fill=INK,
            anchor="start",
        )
    )
    body.append(
        text(
            FX + FW - PAD_C1,
            y + 12.0,
            "Every deciding check sits with the product owner",
            size=8.0,
            style="italic",
            fill=GRAY_DARK,
            anchor="end",
        )
    )
    y += SIG_H
    assert abs((y - FY) - fh) < 1e-6

    # Crisp outer contract border drawn last so every corner miter stays sharp
    body.append(rect(FX, FY, FW, fh, fill="none", stroke=INK, sw=1.4))

    # Compact single-line legend beneath the frame, balanced across the inner text grid
    leg_base = FY + fh + LEGEND_GAP + 5.8
    leg_pip_y = leg_base - PIP_SIZE + 0.1
    legend_items = [
        (FX + PAD_C1, "owner", "Product owner only"),
        (95.6, "shared", "Worker (visible tests); product owner (hidden cases)"),
        (290.0, "all", "Every holder above"),
    ]
    for lx, kind, label in legend_items:
        body.extend(holder_pip(lx, leg_pip_y, PIP_SIZE, kind))
        body.append(text(lx + PIP_SIZE + 3.2, leg_base, label, size=8.0, fill=INK, anchor="start"))

    return svg(W, H, body, TITLE, ALT), H


def main() -> int:
    dest = FIGURES / "ch07" / "fig-07-2-contract-w17"
    dest.parent.mkdir(parents=True, exist_ok=True)
    src = dest.with_name(dest.name + ".src.svg")
    markup, height = draw()
    src.write_text(markup, encoding="utf-8")
    finish(src)
    spec_text = SPEC.format(
        fig_id=FIG_ID,
        title=TITLE,
        caption=CAPTION,
        alt=ALT,
        height=height,
        height_in=height / PT_PER_IN,
    )
    dest.with_name(dest.name + ".spec.md").write_text(spec_text, encoding="utf-8")
    print(
        f"ch07_contract: wrote {src.name}, {dest.name}.svg, {dest.name}.pdf, "
        f"{dest.name}.spec.md ({W:.1f} x {height:.1f} pt)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
