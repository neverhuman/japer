"""KDP blank-page and printed-folio checks for this book's mirrored memoir layout."""

import re
from xml.etree.ElementTree import Element


ROMAN = re.compile(r"M{0,3}(CM|CD|D?C{0,3})(XC|XL|L?X{0,3})(IX|IV|V?I{0,3})", re.I)
ROMAN_VALUES = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}


def _folio(page: Element) -> tuple[str, int] | None:
    """Read this template's outside running-head number or centered opening footer."""
    width = float(page.attrib["width"])
    height = float(page.attrib["height"])
    for line in page.iter("line"):
        fonts = line.findall("font")
        # Folios are small regular Biolinum. Large chapter numbers and tiny
        # superscript note numbers also occur as isolated numeric text runs.
        if not fonts or not all(f.get("name", "").split("+")[-1] == "LinBiolinumO"
                                and 7 <= float(f.attrib["size"]) <= 9 for f in fonts):
            continue
        left, top, right, bottom = map(float, line.attrib["bbox"].split())
        mid_y = (top + bottom) / 2
        running_head = (36 <= mid_y <= 60 and (right < width / 4 or left > 3 * width / 4))
        opening_footer = (36 <= height - mid_y <= 60 and abs((left + right - width) / 2) <= 15)
        if not (running_head or opening_footer):
            continue
        chars = list(line.iter("char"))
        # Running titles share the folio's typeface but print in gray.
        if any(c.get("color", "").lower() != "#000000" for c in chars):
            continue
        value = "".join(c.get("c", "") for c in chars).strip()
        if re.fullmatch(r"[0-9]+", value):
            return "arabic", int(value)
        if value and ROMAN.fullmatch(value):
            digits = [ROMAN_VALUES[c] for c in value.upper()]
            return "roman", sum(-v if i + 1 < len(digits) and v < digits[i + 1] else v
                                for i, v in enumerate(digits))
    return None


def validate_pagination(structured_text: Element, ink_boxes: list[str]) -> tuple[int, int]:
    """Return counts of inkless pages and recognized folios, or raise ValueError."""
    pages = structured_text.findall("page")
    if not pages or len(ink_boxes) != len(pages):
        raise ValueError("Pagination requires text and ink bounds for every physical page")
    blank_run = blank_total = folios = 0
    previous = None
    for page_number, (page, bounds) in enumerate(zip(pages, ink_boxes), 1):
        left, bottom, right, top = map(float, bounds.split())
        if right <= left or top <= bottom:
            blank_run += 1
            blank_total += 1
            continue
        if blank_run > 4:
            raise ValueError(f"{blank_run} consecutive blank pages before page {page_number}; maximum 4")
        blank_run = 0

        folio = _folio(page)
        if folio is None:
            continue
        style, value = folio
        if value % 2 != page_number % 2:
            raise ValueError(f"Printed folio on physical page {page_number} has the wrong parity")
        if previous is not None:
            prior_style, prior_value, prior_page = previous
            if prior_style == style and value - prior_value != page_number - prior_page:
                raise ValueError(f"Printed folio on physical page {page_number} is out of sequence")
        previous = style, value, page_number
        folios += 1
    if blank_run > 10:
        raise ValueError(f"{blank_run} consecutive blank pages at end of book; maximum 10")
    return blank_total, folios
