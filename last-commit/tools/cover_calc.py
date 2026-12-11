#!/usr/bin/env python3
"""Exact Amazon KDP paperback wraparound cover dimension calculator.

Uses Amazon KDP's four verified paperback paper thickness constants (inches per
page) and exact Decimal arithmetic, computing full wraparound dimensions, spine
width (unrounded, displayed to 4 decimal places plus PDF points), gutter
minimums, safe live areas, ISBN barcode keep-out coordinates, trim-tier notes,
Expanded Distribution notes, and optional standalone SVG press template guides.

Stdlib-only Python 3.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path
from typing import Any
from xml.sax.saxutils import escape

PTS_PER_INCH = Decimal("72")
BLEED_IN = Decimal("0.125")
COVER_SAFE_INSET_IN = Decimal("0.25")
SPINE_TEXT_MIN_PAGES = 79
SPINE_TEXT_MARGIN_IN = Decimal("0.0625")
BARCODE_WIDTH_IN = Decimal("2.0")
BARCODE_HEIGHT_IN = Decimal("1.2")
BARCODE_BOTTOM_OFFSET_IN = Decimal("0.25")
BARCODE_SPINE_OFFSET_IN = Decimal("0.25")

CUSTOM_MIN_W = Decimal("4.0")
CUSTOM_MAX_W = Decimal("8.5")
CUSTOM_MIN_H = Decimal("6.0")
CUSTOM_MAX_H = Decimal("11.69")

# KDP paperback large-trim printing cost tier begins above 6.12 x 9.0 in.
REGULAR_MAX_W = Decimal("6.12")
REGULAR_MAX_H = Decimal("9.0")

HARDCOVER_MIN_PAGES = 75
HARDCOVER_MAX_PAGES = 550
KDP_COVER_CALCULATOR_URL = "https://kdp.amazon.com/cover-calculator"

QUANT_4 = Decimal("0.0001")
QUANT_2 = Decimal("0.01")


@dataclass(frozen=True)
class PaperStock:
    key: str
    label: str
    caliper_in: Decimal
    min_pages: int
    max_pages: int


PAPER_STOCKS: tuple[PaperStock, ...] = (
    PaperStock(
        key="white",
        label="B&W on white (50-61 lb / 74-90 GSM)",
        caliper_in=Decimal("0.002252"),
        min_pages=24,
        max_pages=828,
    ),
    PaperStock(
        key="cream",
        label="B&W on cream (50-61 lb / 74-90 GSM)",
        caliper_in=Decimal("0.0025"),
        min_pages=24,
        max_pages=776,
    ),
    PaperStock(
        key="standard-color",
        label="Standard Color on white",
        caliper_in=Decimal("0.002252"),
        min_pages=72,
        max_pages=600,
    ),
    PaperStock(
        key="premium-color",
        label="Premium Color on white (60-71 lb / 88-105 GSM)",
        caliper_in=Decimal("0.002347"),
        min_pages=24,
        max_pages=828,
    ),
)

PAPER_BY_KEY: dict[str, PaperStock] = {stock.key: stock for stock in PAPER_STOCKS}

STANDARD_TRIMS: tuple[tuple[str, Decimal, Decimal], ...] = (
    ("5x8", Decimal("5"), Decimal("8")),
    ("5.25x8", Decimal("5.25"), Decimal("8")),
    ("5.5x8.5", Decimal("5.5"), Decimal("8.5")),
    ("6x9", Decimal("6"), Decimal("9")),
    ("6.14x9.21", Decimal("6.14"), Decimal("9.21")),
    ("6.69x9.61", Decimal("6.69"), Decimal("9.61")),
    ("7x10", Decimal("7"), Decimal("10")),
    ("7.44x9.69", Decimal("7.44"), Decimal("9.69")),
    ("7.5x9.25", Decimal("7.5"), Decimal("9.25")),
    ("8x10", Decimal("8"), Decimal("10")),
    ("8.5x11", Decimal("8.5"), Decimal("11")),
)

HARDCOVER_TRIMS: tuple[tuple[str, Decimal, Decimal], ...] = (
    ("5.5x8.5", Decimal("5.5"), Decimal("8.5")),
    ("6x9", Decimal("6"), Decimal("9")),
    ("6.14x9.21", Decimal("6.14"), Decimal("9.21")),
    ("7x10", Decimal("7"), Decimal("10")),
    ("8.25x11", Decimal("8.25"), Decimal("11")),
)

GUTTER_TIERS: tuple[tuple[int, int, Decimal], ...] = (
    (24, 150, Decimal("0.375")),
    (151, 300, Decimal("0.5")),
    (301, 500, Decimal("0.625")),
    (501, 700, Decimal("0.75")),
    (701, 828, Decimal("0.875")),
)

TRIM_RE = re.compile(r"^\s*([0-9]+(?:\.[0-9]+)?)\s*[xX×]\s*([0-9]+(?:\.[0-9]+)?)\s*$")


@dataclass(frozen=True)
class TrimSpec:
    label: str
    width_in: Decimal
    height_in: Decimal
    is_standard: bool
    tier: str
    hardcover_supported: bool


def fmt_dec(value: Decimal, quantum: Decimal = QUANT_4) -> str:
    """Format Decimal with explicit half-up rounding to fixed places."""
    return str(value.quantize(quantum, rounding=ROUND_HALF_UP))


def fmt_compact(value: Decimal) -> str:
    """Format Decimal without trailing insignificant zeros."""
    normalized = value.normalize()
    text = format(normalized, "f")
    return text if "." not in text else text.rstrip("0").rstrip(".")


def to_pt(inches: Decimal) -> Decimal:
    return inches * PTS_PER_INCH


def parse_trim(raw: str) -> TrimSpec:
    """Parse a standard or custom WxH trim specification in inches."""
    match = TRIM_RE.match(raw)
    if not match:
        raise ValueError(
            f"Invalid trim {raw!r}: expected WxH in inches (for example 7x10)."
        )
    try:
        width = Decimal(match.group(1))
        height = Decimal(match.group(2))
    except InvalidOperation as exc:
        raise ValueError(f"Invalid numeric trim {raw!r}.") from exc

    if not (CUSTOM_MIN_W <= width <= CUSTOM_MAX_W and CUSTOM_MIN_H <= height <= CUSTOM_MAX_H):
        raise ValueError(
            f"Trim {fmt_compact(width)}x{fmt_compact(height)} in is outside KDP "
            f"paperback limits ({CUSTOM_MIN_W}-{CUSTOM_MAX_W} x "
            f"{CUSTOM_MIN_H}-{CUSTOM_MAX_H} in)."
        )

    canonical_label = f"{fmt_compact(width)}x{fmt_compact(height)}"
    is_standard = False
    for std_label, std_w, std_h in STANDARD_TRIMS:
        if width == std_w and height == std_h:
            canonical_label = std_label
            is_standard = True
            break

    tier = (
        "regular"
        if width <= REGULAR_MAX_W and height <= REGULAR_MAX_H
        else "large"
    )
    hardcover_supported = any(
        width == hc_w and height == hc_h for _, hc_w, hc_h in HARDCOVER_TRIMS
    )
    return TrimSpec(
        label=canonical_label,
        width_in=width,
        height_in=height,
        is_standard=is_standard,
        tier=tier,
        hardcover_supported=hardcover_supported,
    )


def round_bound_pages(requested_pages: int) -> int:
    """Round an odd interior page count up to an even bound count."""
    if requested_pages <= 0:
        raise ValueError(f"Page count must be a positive integer, got {requested_pages}.")
    return requested_pages + (requested_pages % 2)


def min_gutter_in(bound_pages: int) -> Decimal | None:
    """Return minimum KDP paperback inside margin (inches), or None if out of range."""
    for low, high, gutter in GUTTER_TIERS:
        if low <= bound_pages <= high:
            return gutter
    return None


def expanded_distribution_note(trim: TrimSpec, stock: PaperStock) -> tuple[str, str]:
    """Return (status, note) for KDP Expanded Distribution eligibility."""
    if not trim.is_standard:
        return (
            "ineligible",
            "Custom trim sizes are ineligible for KDP Expanded Distribution.",
        )
    if trim.label == "7x10":
        if stock.key in ("white", "standard-color", "premium-color"):
            return (
                "eligible",
                "7x10 is eligible for Expanded Distribution on white, standard-color, "
                "and premium-color stocks (verify final page-count caps in KDP).",
            )
        return (
            "verify",
            "7x10 on cream paper is not listed among confirmed 7x10 Expanded "
            "Distribution stocks here; verify eligibility in KDP before selection.",
        )
    return (
        "verify",
        f"Standard trim {trim.label} in — confirm ink/paper and page-count "
        "eligibility in KDP's Expanded Distribution table.",
    )


def hardcover_info(trim: TrimSpec, bound_pages: int) -> dict[str, Any]:
    """Summarize KDP case-laminate hardcover support without fabricating board wrap math."""
    pages_ok = HARDCOVER_MIN_PAGES <= bound_pages <= HARDCOVER_MAX_PAGES
    supported_list = ", ".join(label for label, _, _ in HARDCOVER_TRIMS)
    if trim.hardcover_supported and pages_ok:
        status = "eligible_trim_and_pages"
        note = (
            f"{trim.label} in at {bound_pages} pp falls within KDP case-laminate "
            f"hardcover bounds ({HARDCOVER_MIN_PAGES}-{HARDCOVER_MAX_PAGES} pp). "
            "Do not reuse paperback wraparound dimensions: fetch exact hardcover "
            f"board, spine, and hinge wrap dimensions from KDP's online Cover "
            f"Calculator ({KDP_COVER_CALCULATOR_URL})."
        )
    elif trim.hardcover_supported:
        status = "pages_out_of_range"
        note = (
            f"{trim.label} in is a KDP case-laminate hardcover trim, but {bound_pages} pp "
            f"is outside the hardcover range ({HARDCOVER_MIN_PAGES}-{HARDCOVER_MAX_PAGES} pp). "
            f"Fetch exact hardcover board/hinge wrap dimensions from {KDP_COVER_CALCULATOR_URL} "
            "if pagination changes."
        )
    else:
        status = "trim_unsupported"
        note = (
            f"{trim.label} in is not a KDP case-laminate hardcover trim "
            f"(supported trims: {supported_list}; {HARDCOVER_MIN_PAGES}-{HARDCOVER_MAX_PAGES} pp). "
            f"For hardcover layouts, use KDP's online Cover Calculator ({KDP_COVER_CALCULATOR_URL})."
        )
    return {
        "trim_supported": trim.hardcover_supported,
        "pages_in_range": pages_ok,
        "supported_trims": [label for label, _, _ in HARDCOVER_TRIMS],
        "page_range": [HARDCOVER_MIN_PAGES, HARDCOVER_MAX_PAGES],
        "status": status,
        "note": note,
    }


def calculate_cover(trim: TrimSpec, requested_pages: int, stock: PaperStock) -> dict[str, Any]:
    """Calculate exact KDP paperback cover dimensions for one paper stock."""
    bound_pages = round_bound_pages(requested_pages)
    in_range = stock.min_pages <= bound_pages <= stock.max_pages
    gutter = min_gutter_in(bound_pages)

    spine_in = Decimal(bound_pages) * stock.caliper_in
    full_width_in = Decimal("2") * trim.width_in + spine_in + Decimal("2") * BLEED_IN
    full_height_in = trim.height_in + Decimal("2") * BLEED_IN

    spine_text_eligible = bound_pages >= SPINE_TEXT_MIN_PAGES
    usable_spine_text_in = (
        spine_in - Decimal("2") * SPINE_TEXT_MARGIN_IN
        if spine_text_eligible
        else None
    )

    # Canvas coordinates with origin (0, 0) at top-left of outer bleed edge.
    back_trim_x0 = BLEED_IN
    spine_left_x = BLEED_IN + trim.width_in
    spine_center_x = spine_left_x + spine_in / Decimal("2")
    spine_right_x = spine_left_x + spine_in
    front_trim_x1 = full_width_in - BLEED_IN
    trim_y0 = BLEED_IN
    trim_y1 = full_height_in - BLEED_IN

    back_live_x0 = back_trim_x0 + COVER_SAFE_INSET_IN
    back_live_x1 = spine_left_x - COVER_SAFE_INSET_IN
    front_live_x0 = spine_right_x + COVER_SAFE_INSET_IN
    front_live_x1 = front_trim_x1 - COVER_SAFE_INSET_IN
    live_y0 = trim_y0 + COVER_SAFE_INSET_IN
    live_y1 = trim_y1 - COVER_SAFE_INSET_IN

    barcode_x1 = spine_left_x - BARCODE_SPINE_OFFSET_IN
    barcode_x0 = barcode_x1 - BARCODE_WIDTH_IN
    barcode_y1 = trim_y1 - BARCODE_BOTTOM_OFFSET_IN
    barcode_y0 = barcode_y1 - BARCODE_HEIGHT_IN
    barcode_bottom_from_bleed = BLEED_IN + BARCODE_BOTTOM_OFFSET_IN

    ed_status, ed_note = expanded_distribution_note(trim, stock)
    safe_from_bleed = BLEED_IN + COVER_SAFE_INSET_IN

    return {
        "paper": stock.key,
        "paper_label": stock.label,
        "caliper_in": fmt_compact(stock.caliper_in),
        "page_range": [stock.min_pages, stock.max_pages],
        "in_page_range": in_range,
        "requested_pages": requested_pages,
        "bound_pages": bound_pages,
        "rounded_up_to_even": bound_pages != requested_pages,
        "gutter_min_in": fmt_dec(gutter, QUANT_4) if gutter is not None else None,
        "bleed_in": fmt_dec(BLEED_IN, QUANT_4),
        "spine_in": fmt_dec(spine_in, QUANT_4),
        "spine_in_exact": fmt_compact(spine_in),
        "spine_pt": fmt_dec(to_pt(spine_in), QUANT_2),
        "full_width_in": fmt_dec(full_width_in, QUANT_4),
        "full_width_in_exact": fmt_compact(full_width_in),
        "full_width_pt": fmt_dec(to_pt(full_width_in), QUANT_2),
        "full_height_in": fmt_dec(full_height_in, QUANT_4),
        "full_height_in_exact": fmt_compact(full_height_in),
        "full_height_pt": fmt_dec(to_pt(full_height_in), QUANT_2),
        "spine_text_eligible": spine_text_eligible,
        "spine_text_margin_each_side_in": fmt_dec(SPINE_TEXT_MARGIN_IN, QUANT_4),
        "usable_spine_text_in": (
            fmt_dec(usable_spine_text_in, QUANT_4)
            if usable_spine_text_in is not None
            else None
        ),
        "usable_spine_text_pt": (
            fmt_dec(to_pt(usable_spine_text_in), QUANT_2)
            if usable_spine_text_in is not None
            else None
        ),
        "cover_safe_inset_from_trim_in": fmt_dec(COVER_SAFE_INSET_IN, QUANT_4),
        "cover_safe_inset_from_bleed_in": fmt_dec(safe_from_bleed, QUANT_4),
        "coordinates_top_left_in": {
            "back_trim": {
                "x0": fmt_dec(back_trim_x0),
                "y0": fmt_dec(trim_y0),
                "x1": fmt_dec(spine_left_x),
                "y1": fmt_dec(trim_y1),
            },
            "spine": {
                "x0": fmt_dec(spine_left_x),
                "center_x": fmt_dec(spine_center_x),
                "x1": fmt_dec(spine_right_x),
                "y0": fmt_dec(trim_y0),
                "y1": fmt_dec(trim_y1),
            },
            "front_trim": {
                "x0": fmt_dec(spine_right_x),
                "y0": fmt_dec(trim_y0),
                "x1": fmt_dec(front_trim_x1),
                "y1": fmt_dec(trim_y1),
            },
            "back_live": {
                "x0": fmt_dec(back_live_x0),
                "y0": fmt_dec(live_y0),
                "x1": fmt_dec(back_live_x1),
                "y1": fmt_dec(live_y1),
                "width": fmt_dec(back_live_x1 - back_live_x0),
                "height": fmt_dec(live_y1 - live_y0),
            },
            "front_live": {
                "x0": fmt_dec(front_live_x0),
                "y0": fmt_dec(live_y0),
                "x1": fmt_dec(front_live_x1),
                "y1": fmt_dec(live_y1),
                "width": fmt_dec(front_live_x1 - front_live_x0),
                "height": fmt_dec(live_y1 - live_y0),
            },
            "barcode_keepout": {
                "x0": fmt_dec(barcode_x0),
                "y0": fmt_dec(barcode_y0),
                "x1": fmt_dec(barcode_x1),
                "y1": fmt_dec(barcode_y1),
                "width": fmt_dec(BARCODE_WIDTH_IN),
                "height": fmt_dec(BARCODE_HEIGHT_IN),
                "above_bottom_trim_in": fmt_dec(BARCODE_BOTTOM_OFFSET_IN),
                "above_bottom_bleed_in": fmt_dec(barcode_bottom_from_bleed),
                "left_of_spine_fold_in": fmt_dec(BARCODE_SPINE_OFFSET_IN),
            },
        },
        "expanded_distribution_status": ed_status,
        "expanded_distribution_note": ed_note,
        # Exact Decimals retained solely for unrounded SVG generation (stripped from JSON).
        "_exact": {
            "full_w": full_width_in,
            "full_h": full_height_in,
            "bleed": BLEED_IN,
            "trim_w": trim.width_in,
            "trim_h": trim.height_in,
            "spine": spine_in,
            "back_trim_x0": back_trim_x0,
            "spine_left_x": spine_left_x,
            "spine_center_x": spine_center_x,
            "spine_right_x": spine_right_x,
            "trim_y0": trim_y0,
            "back_live_x0": back_live_x0,
            "back_live_w": back_live_x1 - back_live_x0,
            "front_live_x0": front_live_x0,
            "front_live_w": front_live_x1 - front_live_x0,
            "live_y0": live_y0,
            "live_h": live_y1 - live_y0,
            "barcode_x0": barcode_x0,
            "barcode_y0": barcode_y0,
            "barcode_w": BARCODE_WIDTH_IN,
            "barcode_h": BARCODE_HEIGHT_IN,
            "usable_spine_w": usable_spine_text_in,
        },
    }


def public_result(row: dict[str, Any]) -> dict[str, Any]:
    return {k: v for k, v in row.items() if not k.startswith("_")}


def render_svg(trim: TrimSpec, row: dict[str, Any]) -> str:
    """Build a standalone physical-scale vector press template SVG guide."""
    ex = row["_exact"]

    def pt(val: Decimal) -> str:
        return fmt_dec(to_pt(val), QUANT_2)

    full_w_in = fmt_dec(ex["full_w"], QUANT_4)
    full_h_in = fmt_dec(ex["full_h"], QUANT_4)
    full_w_pt = pt(ex["full_w"])
    full_h_pt = pt(ex["full_h"])

    bleed_pt = pt(ex["bleed"])
    trim_total_w_pt = pt(Decimal("2") * ex["trim_w"] + ex["spine"])
    trim_h_pt = pt(ex["trim_h"])
    spine_x_pt = pt(ex["spine_left_x"])
    spine_r_pt = pt(ex["spine_right_x"])
    spine_c_pt = pt(ex["spine_center_x"])
    spine_w_pt = pt(ex["spine"])
    trim_y0_pt = pt(ex["trim_y0"])
    trim_y1_pt = pt(ex["trim_y0"] + ex["trim_h"])

    back_live_x_pt = pt(ex["back_live_x0"])
    back_live_w_pt = pt(ex["back_live_w"])
    front_live_x_pt = pt(ex["front_live_x0"])
    front_live_w_pt = pt(ex["front_live_w"])
    live_y_pt = pt(ex["live_y0"])
    live_h_pt = pt(ex["live_h"])

    bc_x_pt = pt(ex["barcode_x0"])
    bc_y_pt = pt(ex["barcode_y0"])
    bc_w_pt = pt(ex["barcode_w"])
    bc_h_pt = pt(ex["barcode_h"])
    bc_cx_pt = pt(ex["barcode_x0"] + ex["barcode_w"] / Decimal("2"))
    bc_cy_pt = pt(ex["barcode_y0"] + ex["barcode_h"] / Decimal("2"))

    back_cx_pt = pt(ex["back_trim_x0"] + ex["trim_w"] / Decimal("2"))
    front_cx_pt = pt(ex["spine_right_x"] + ex["trim_w"] / Decimal("2"))
    mid_y_pt = pt(ex["full_h"] / Decimal("2"))
    title_y_pt = pt(ex["live_y0"] + Decimal("0.55"))
    sub_y_pt = pt(ex["live_y0"] + Decimal("0.82"))

    pages_note = (
        f"{row['bound_pages']} pp (rounded from {row['requested_pages']})"
        if row["rounded_up_to_even"]
        else f"{row['bound_pages']} pp"
    )
    status_tag = "" if row["in_page_range"] else " [OUT OF STOCK PAGE RANGE]"
    title_text = (
        f"KDP Paperback Cover Guide — {trim.label} in | {pages_note} | "
        f"{row['paper']}{status_tag}"
    )

    if row["spine_text_eligible"] and ex["usable_spine_w"] is not None:
        st_x_pt = pt(ex["spine_left_x"] + SPINE_TEXT_MARGIN_IN)
        st_w_pt = pt(ex["usable_spine_w"])
        spine_safe_svg = (
            f'    <rect x="{st_x_pt}" y="{live_y_pt}" width="{st_w_pt}" '
            f'height="{live_h_pt}" fill="#d9edf7" fill-opacity="0.55" '
            f'stroke="#2b6cb0" stroke-width="0.6" stroke-dasharray="3,2"/>\n'
            f'    <text x="{spine_c_pt}" y="{mid_y_pt}" text-anchor="middle" '
            f'dominant-baseline="central" font-size="8" fill="#1a365d" '
            f'transform="rotate(90 {spine_c_pt} {mid_y_pt})">'
            f"SPINE {row['spine_in']} in (text safe {row['usable_spine_text_in']} in)"
            f"</text>"
        )
    else:
        spine_safe_svg = (
            f'    <text x="{spine_c_pt}" y="{mid_y_pt}" text-anchor="middle" '
            f'dominant-baseline="central" font-size="7" fill="#9b2c2c" '
            f'transform="rotate(90 {spine_c_pt} {mid_y_pt})">'
            f"NO SPINE TEXT (&lt; {SPINE_TEXT_MIN_PAGES} pp)"
            f"</text>"
        )

    legend_y = ex["live_y0"] + Decimal("1.35")
    legend_x = ex["back_live_x0"] + Decimal("0.20")
    legend_lines = [
        f"Full bleed: {row['full_width_in']} x {row['full_height_in']} in "
        f"({row['full_width_pt']} x {row['full_height_pt']} pt)",
        f"Trim size: {trim.label} in ({trim.tier} trim; "
        f"{'standard' if trim.is_standard else 'custom'})",
        f"Paper: {row['paper']} ({row['caliper_in']} in/page) — {pages_note}",
        f"Spine width: {row['spine_in']} in ({row['spine_pt']} pt)",
        f"Outer bleed: {row['bleed_in']} in all four sides (pink band)",
        f"Cover live inset: {row['cover_safe_inset_from_trim_in']} in from trim "
        f"({row['cover_safe_inset_from_bleed_in']} in from bleed)",
        f"Spine text margin: {row['spine_text_margin_each_side_in']} in each side "
        f"({'usable ' + row['usable_spine_text_in'] + ' in' if row['usable_spine_text_in'] else 'ineligible < 79 pp'})",
        f"Interior gutter min: {row['gutter_min_in'] + ' in' if row['gutter_min_in'] else 'out of KDP range'}",
    ]
    legend_svg_parts = []
    for idx, line in enumerate(legend_lines):
        ly = pt(legend_y + Decimal(idx) * Decimal("0.22"))
        legend_svg_parts.append(
            f'    <text x="{pt(legend_x)}" y="{ly}" font-size="9" fill="#2d3748">'
            f"{escape(line)}</text>"
        )
    legend_svg = "\n".join(legend_svg_parts)

    return "\n".join(
        [
            '<?xml version="1.0" encoding="UTF-8"?>',
            f'<svg xmlns="http://www.w3.org/2000/svg" version="1.1" '
            f'width="{full_w_in}in" height="{full_h_in}in" '
            f'viewBox="0 0 {full_w_pt} {full_h_pt}">',
            f"  <title>{escape(title_text)}</title>",
            "  <desc>Vector press template guide generated by cover_calc.py. "
            "Remove guide layers before exporting print-ready cover art.</desc>",
            '  <g id="bleed-layer">',
            f'    <rect x="0" y="0" width="{full_w_pt}" height="{full_h_pt}" '
            f'fill="#fed7d7" stroke="#c53030" stroke-width="1"/>',
            "  </g>",
            '  <g id="trim-layer">',
            f'    <rect x="{bleed_pt}" y="{bleed_pt}" width="{trim_total_w_pt}" '
            f'height="{trim_h_pt}" fill="#ffffff" stroke="#1a202c" stroke-width="1"/>',
            f'    <rect x="{spine_x_pt}" y="{trim_y0_pt}" width="{spine_w_pt}" '
            f'height="{trim_h_pt}" fill="#edf2f7" stroke="none"/>',
            f'    <line x1="{spine_x_pt}" y1="0" x2="{spine_x_pt}" y2="{full_h_pt}" '
            f'stroke="#1a202c" stroke-width="0.8" stroke-dasharray="6,3"/>',
            f'    <line x1="{spine_r_pt}" y1="0" x2="{spine_r_pt}" y2="{full_h_pt}" '
            f'stroke="#1a202c" stroke-width="0.8" stroke-dasharray="6,3"/>',
            f'    <line x1="{spine_c_pt}" y1="{trim_y0_pt}" x2="{spine_c_pt}" '
            f'y2="{trim_y1_pt}" stroke="#718096" stroke-width="0.5" '
            f'stroke-dasharray="2,3"/>',
            "  </g>",
            '  <g id="safe-live-layer">',
            f'    <rect x="{back_live_x_pt}" y="{live_y_pt}" width="{back_live_w_pt}" '
            f'height="{live_h_pt}" fill="none" stroke="#2f855a" stroke-width="0.75" '
            f'stroke-dasharray="4,3"/>',
            f'    <rect x="{front_live_x_pt}" y="{live_y_pt}" width="{front_live_w_pt}" '
            f'height="{live_h_pt}" fill="none" stroke="#2f855a" stroke-width="0.75" '
            f'stroke-dasharray="4,3"/>',
            spine_safe_svg,
            "  </g>",
            '  <g id="barcode-keepout-layer">',
            f'    <rect x="{bc_x_pt}" y="{bc_y_pt}" width="{bc_w_pt}" '
            f'height="{bc_h_pt}" fill="#fefcbf" stroke="#b7791f" stroke-width="0.9"/>',
            f'    <text x="{bc_cx_pt}" y="{pt(ex["barcode_y0"] + Decimal("0.50"))}" '
            f'text-anchor="middle" font-size="9" font-weight="bold" fill="#744210">'
            "ISBN BARCODE KEEP-OUT</text>",
            f'    <text x="{bc_cx_pt}" y="{pt(ex["barcode_y0"] + Decimal("0.72"))}" '
            f'text-anchor="middle" font-size="8" fill="#744210">'
            "2.0000 x 1.2000 in (0.25 in margin)</text>",
            "  </g>",
            '  <g id="annotations-layer" font-family="sans-serif">',
            f'    <text x="{back_cx_pt}" y="{title_y_pt}" text-anchor="middle" '
            f'font-size="14" font-weight="bold" fill="#1a202c">BACK COVER</text>',
            f'    <text x="{front_cx_pt}" y="{title_y_pt}" text-anchor="middle" '
            f'font-size="14" font-weight="bold" fill="#1a202c">FRONT COVER</text>',
            f'    <text x="{front_cx_pt}" y="{sub_y_pt}" text-anchor="middle" '
            f'font-size="9.5" fill="#4a5568">{escape(title_text)}</text>',
            legend_svg,
            "  </g>",
            "</svg>",
            "",
        ]
    )


def render_markdown(
    trim: TrimSpec,
    requested_pages: int,
    bound_pages: int,
    rows: list[dict[str, Any]],
    hc: dict[str, Any],
    svg_info: dict[str, str] | None,
) -> str:
    """Render cover dimensions as GitHub-flavored Markdown with >=4-dash separators."""
    lines: list[str] = [
        "# KDP Paperback Wraparound Cover Dimensions",
        "",
        "| Parameter | Value |",
        "| -------- | -------- |",
        f"| Trim size | {trim.label} in ({fmt_dec(to_pt(trim.width_in), QUANT_2)} x {fmt_dec(to_pt(trim.height_in), QUANT_2)} pt) |",
        f"| Trim classification | {'Standard' if trim.is_standard else 'Custom'} ({trim.tier} trim tier) |",
        f"| Requested pages | {requested_pages} |",
        f"| Bound pages (even) | {bound_pages}{' (rounded up from odd)' if bound_pages != requested_pages else ''} |",
    ]
    gutter = min_gutter_in(bound_pages)
    lines.extend(
        [
            f"| Interior gutter minimum | {fmt_dec(gutter, QUANT_4) + ' in' if gutter is not None else 'Out of KDP range (24-828 pp)'} |",
            f"| Outer bleed (each side) | {fmt_dec(BLEED_IN, QUANT_4)} in ({fmt_dec(to_pt(BLEED_IN), QUANT_2)} pt) |",
            f"| Cover safe text inset | {fmt_dec(COVER_SAFE_INSET_IN, QUANT_4)} in inside trim ({fmt_dec(BLEED_IN + COVER_SAFE_INSET_IN, QUANT_4)} in from bleed edge) |",
            f"| Spine text rule | {'Eligible (>= 79 pp); 0.0625 in margin each side' if bound_pages >= SPINE_TEXT_MIN_PAGES else 'Ineligible (< 79 pp); leave spine blank'} |",
            "| Back-cover ISBN barcode box | 2.0000 x 1.2000 in (0.2500 in above bottom trim, 0.2500 in left of spine fold) |",
            "",
            "## Dimensions by paper stock",
            "",
            "| Paper | Caliper (in/pp) | Page range | Status | Spine (in) | Spine (pt) | Full W x H (in) | Full W x H (pt) | Usable spine text (in) | Expanded Distribution |",
            "| -------- | -------- | -------- | -------- | -------- | -------- | -------- | -------- | -------- | -------- |",
        ]
    )

    for row in rows:
        status = "OK" if row["in_page_range"] else "OUT OF RANGE"
        page_range = f"{row['page_range'][0]}-{row['page_range'][1]}"
        usable = row["usable_spine_text_in"] if row["usable_spine_text_in"] is not None else "n/a (<79 pp)"
        lines.append(
            f"| `{row['paper']}` ({row['paper_label']}) | {row['caliper_in']} | {page_range} | "
            f"{status} | {row['spine_in']} | {row['spine_pt']} | "
            f"{row['full_width_in']} x {row['full_height_in']} | "
            f"{row['full_width_pt']} x {row['full_height_pt']} | "
            f"{usable} | {row['expanded_distribution_status']} |"
        )

    lines.extend(
        [
            "",
            "## Panel and barcode coordinates (top-left bleed origin, inches)",
            "",
            "| Paper | Spine fold X0-X1 | Back live W x H | Front live X0-X1 | Barcode box X0-X1, Y0-Y1 |",
            "| -------- | -------- | -------- | -------- | -------- |",
        ]
    )
    for row in rows:
        c = row["coordinates_top_left_in"]
        sp = c["spine"]
        bl = c["back_live"]
        fl = c["front_live"]
        bc = c["barcode_keepout"]
        lines.append(
            f"| `{row['paper']}` | {sp['x0']}-{sp['x1']} | {bl['width']} x {bl['height']} | "
            f"{fl['x0']}-{fl['x1']} | {bc['x0']}-{bc['x1']}, {bc['y0']}-{bc['y1']} |"
        )

    lines.extend(["", "## Notes", ""])
    lines.append(
        "- Spine width and PDF point values are computed from unrounded "
        "`bound_pages * caliper` and rounded only at display time."
    )
    seen_ed: set[str] = set()
    for row in rows:
        note = row["expanded_distribution_note"]
        if note not in seen_ed:
            seen_ed.add(note)
            lines.append(f"- **Expanded Distribution:** {note}")
    lines.append(f"- **Case-laminate hardcover:** {hc['note']}")
    if svg_info is not None:
        lines.append(
            f"- **SVG guide:** written for paper stock `{svg_info['paper']}` to `{svg_info['path']}`."
        )
    lines.append(
        f"- Recheck final production cover templates against Amazon KDP's online "
        f"Cover Calculator ({KDP_COVER_CALCULATOR_URL}) before uploading press files."
    )
    return "\n".join(lines) + "\n"


def run_self_test() -> int:
    """Verify paper calipers, rounding, tiers, gutter brackets, output, and SVG XML."""
    assert set(PAPER_BY_KEY) == {"white", "cream", "standard-color", "premium-color"}
    assert len(STANDARD_TRIMS) == 11

    trim_7x10 = parse_trim("7x10")
    assert trim_7x10.is_standard and trim_7x10.tier == "large" and trim_7x10.hardcover_supported
    trim_7x10_dec = parse_trim("7.0 x 10.0")
    assert trim_7x10_dec == trim_7x10
    trim_6x9 = parse_trim("6x9")
    assert trim_6x9.is_standard and trim_6x9.tier == "regular" and trim_6x9.hardcover_supported
    trim_custom = parse_trim("6.25x9.5")
    assert not trim_custom.is_standard and trim_custom.tier == "large" and not trim_custom.hardcover_supported
    trim_hc_only = parse_trim("8.25x11")
    assert not trim_hc_only.is_standard and trim_hc_only.hardcover_supported

    for bad in ("3.9x8", "8.6x8", "6x5.9", "6x11.7", "not-a-trim"):
        try:
            parse_trim(bad)
        except ValueError:
            pass
        else:
            raise AssertionError(f"Expected ValueError for invalid trim {bad!r}")

    assert round_bound_pages(419) == 420
    assert round_bound_pages(420) == 420

    assert min_gutter_in(22) is None
    assert min_gutter_in(24) == Decimal("0.375")
    assert min_gutter_in(150) == Decimal("0.375")
    assert min_gutter_in(152) == Decimal("0.5")
    assert min_gutter_in(300) == Decimal("0.5")
    assert min_gutter_in(302) == Decimal("0.625")
    assert min_gutter_in(420) == Decimal("0.625")
    assert min_gutter_in(500) == Decimal("0.625")
    assert min_gutter_in(502) == Decimal("0.75")
    assert min_gutter_in(700) == Decimal("0.75")
    assert min_gutter_in(702) == Decimal("0.875")
    assert min_gutter_in(828) == Decimal("0.875")
    assert min_gutter_in(830) is None

    r_white = calculate_cover(trim_7x10, 420, PAPER_BY_KEY["white"])
    assert r_white["spine_in_exact"] == "0.94584"
    assert r_white["spine_in"] == "0.9458"
    assert r_white["spine_pt"] == "68.10"
    assert r_white["full_width_in"] == "15.1958"
    assert r_white["full_height_in"] == "10.2500"
    assert r_white["usable_spine_text_in"] == "0.8208"
    assert r_white["expanded_distribution_status"] == "eligible"
    bc = r_white["coordinates_top_left_in"]["barcode_keepout"]
    assert (bc["x0"], bc["x1"], bc["y0"], bc["y1"]) == ("4.8750", "6.8750", "8.6750", "9.8750")

    r_cream = calculate_cover(trim_7x10, 420, PAPER_BY_KEY["cream"])
    assert r_cream["spine_in"] == "1.0500"
    assert r_cream["full_width_in"] == "15.3000"

    r_prem = calculate_cover(trim_7x10, 420, PAPER_BY_KEY["premium-color"])
    assert r_prem["spine_in_exact"] == "0.98574"
    assert r_prem["spine_in"] == "0.9857"

    r_no_spine = calculate_cover(trim_7x10, 78, PAPER_BY_KEY["white"])
    assert not r_no_spine["spine_text_eligible"]
    assert r_no_spine["usable_spine_text_in"] is None

    r_min_spine = calculate_cover(trim_7x10, 79, PAPER_BY_KEY["white"])
    assert r_min_spine["bound_pages"] == 80
    assert r_min_spine["spine_text_eligible"]

    r_custom = calculate_cover(trim_custom, 200, PAPER_BY_KEY["white"])
    assert r_custom["expanded_distribution_status"] == "ineligible"

    r_oob_sc = calculate_cover(trim_7x10, 620, PAPER_BY_KEY["standard-color"])
    assert not r_oob_sc["in_page_range"]

    hc_ok = hardcover_info(trim_7x10, 420)
    assert hc_ok["status"] == "eligible_trim_and_pages"
    assert KDP_COVER_CALCULATOR_URL in hc_ok["note"]
    assert hardcover_info(trim_7x10, 600)["status"] == "pages_out_of_range"

    md = render_markdown(trim_7x10, 420, 420, [r_white], hc_ok, None)
    for line in md.splitlines():
        if line.startswith("|") and set(line.replace("|", "").replace(" ", "")) == {"-"}:
            cells = [cell.strip() for cell in line.strip("|").split("|")]
            assert all(len(cell) >= 4 for cell in cells), f"Short separator: {line}"

    json.dumps(public_result(r_white))

    svg_xml = render_svg(trim_7x10, r_white)
    root = ET.fromstring(svg_xml)
    assert root.tag.endswith("svg")
    assert root.attrib["width"] == "15.1958in"
    assert root.attrib["height"] == "10.2500in"

    svg_thin = render_svg(trim_7x10, r_no_spine)
    assert ET.fromstring(svg_thin).tag.endswith("svg")

    print("cover_calc.py self-test: PASS (all assertions succeeded)")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Amazon KDP paperback wraparound cover dimension calculator."
    )
    parser.add_argument(
        "--trim",
        default="7x10",
        help="Trim width x height in inches (default: 7x10).",
    )
    parser.add_argument(
        "--pages",
        type=int,
        help="Interior page count (odd counts are rounded up to even).",
    )
    parser.add_argument(
        "--paper",
        choices=[stock.key for stock in PAPER_STOCKS],
        default="white",
        help="Paper stock key (default: white).",
    )
    parser.add_argument(
        "--all-papers",
        action="store_true",
        help="Report dimensions for all four verified KDP paper stocks.",
    )
    parser.add_argument(
        "--format",
        choices=("md", "json"),
        default="md",
        help="Output format (default: md).",
    )
    parser.add_argument(
        "--svg-out",
        type=Path,
        help="Optional path to write a physical-scale SVG cover template guide "
        "(uses --paper when --all-papers is set).",
    )
    parser.add_argument(
        "--self-test",
        action="store_true",
        help="Run built-in verification assertions and exit.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.self_test:
        return run_self_test()

    if args.pages is None:
        parser.error("--pages is required unless --self-test is given.")

    try:
        trim = parse_trim(args.trim)
        bound_pages = round_bound_pages(args.pages)
    except ValueError as exc:
        parser.error(str(exc))

    stocks = list(PAPER_STOCKS) if args.all_papers else [PAPER_BY_KEY[args.paper]]
    rows = [calculate_cover(trim, args.pages, stock) for stock in stocks]
    hc = hardcover_info(trim, bound_pages)

    svg_info: dict[str, str] | None = None
    if args.svg_out is not None:
        svg_row = next(
            (row for row in rows if row["paper"] == args.paper),
            rows[0],
        )
        args.svg_out.parent.mkdir(parents=True, exist_ok=True)
        args.svg_out.write_text(render_svg(trim, svg_row), encoding="utf-8")
        svg_info = {"paper": svg_row["paper"], "path": args.svg_out.name}

    if args.format == "json":
        payload: dict[str, Any] = {
            "trim": {
                "label": trim.label,
                "width_in": fmt_compact(trim.width_in),
                "height_in": fmt_compact(trim.height_in),
                "width_pt": fmt_dec(to_pt(trim.width_in), QUANT_2),
                "height_pt": fmt_dec(to_pt(trim.height_in), QUANT_2),
                "is_standard": trim.is_standard,
                "tier": trim.tier,
            },
            "requested_pages": args.pages,
            "bound_pages": bound_pages,
            "rounded_up_to_even": bound_pages != args.pages,
            "hardcover": hc,
            "stocks": [public_result(row) for row in rows],
        }
        if svg_info is not None:
            payload["svg_guide"] = {
                "paper": svg_info["paper"],
                "path": str(args.svg_out),
            }
        print(json.dumps(payload, indent=2))
    else:
        print(render_markdown(trim, args.pages, bound_pages, rows, hc, svg_info), end="")

    if not args.all_papers and not rows[0]["in_page_range"]:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
