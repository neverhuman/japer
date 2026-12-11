"""Build a local paperback proof from the book's generated TeX and vector figures.

Usage: python3 tools/kdp_proof.py build/anchors.tex build/kdp
The output directory is dedicated to the proof. Author decisions remain visible.
"""
import argparse
import math
import re
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.etree import ElementTree as ET

from kdp_full_fonts import embed_full_fonts
from kdp_pagination import validate_pagination


PRINT_SETTINGS = r"""
\setstocksize{10in}{7in}
\settrimmedsize{\stockheight}{\stockwidth}{*}
\settypeblocksize{8in}{5.1in}{*}
\setulmargins{1in}{*}{*}
\checkandfixthelayout[fixed]
\linespread{1}
\setlength{\parindent}{0.2in}
\setlength{\parskip}{0pt}
\setlength{\heavyrulewidth}{0.85bp}
\setlength{\lightrulewidth}{0.8bp}
\setlength{\cmidrulewidth}{0.8bp}
\setlength{\arrayrulewidth}{0.8bp}
\renewcommand{\footnoterule}{\kern-3pt{\color{gray2}\hrule width 0.85in height 0.8bp}\kern2.2pt}
\definecolor{ink}{gray}{0}
\definecolor{accent}{gray}{0.16}
\definecolor{gray1}{gray}{0.40}
\definecolor{gray2}{gray}{0.75}
\definecolor{boxbg}{gray}{0.89}
\color{ink}
\makeatletter
% At 0.78 of the surrounding size a mono release path in a footnote can fall below 7 bp.
\DeclareTextFontCommand{\texttt}{\ifdim\f@size pt<9.25pt\relax\fontsize{9.25}{\f@baselineskip}\selectfont\fi\ttfamily}
% Register PGF's uncolored RGB pattern space only when such a pattern is painted.
\edef\lc@pgfdefault{\space\space/pgfprgb [/Pattern /DeviceRGB]\space}
\ifx\pgf@sys@pgf@resource@list@colorspaces\lc@pgfdefault
  \let\pgf@sys@pgf@resource@list@colorspaces\pgfutil@empty
  \let\lc@setpatternuncolored\pgfsys@setpatternuncolored
  \def\pgfsys@setpatternuncolored{%
    \pgfutil@addpdfresource@colorspaces{ /pgfprgb [/Pattern /DeviceRGB] }%
    \global\let\pgfsys@setpatternuncolored\lc@setpatternuncolored
    \lc@setpatternuncolored}
\fi
\renewcommand{\@makefnmark}{\hbox{\raisebox{0.45ex}{\normalfont\fontsize{7.5bp}{9bp}\selectfont\@thefnmark}}}
\makeatother
"""


def print_figure(pdf: Path, target: Path):
    source = pdf.with_suffix(".src.svg")
    tree = ET.parse(source)
    root = tree.getroot()
    width = float(root.attrib["width"].removesuffix("pt"))
    scale = min(1, 5.1 * 72 / width)
    palette = {"#1a1a1a": 0, "#16697a": 41, "#5e5e5e": 102}
    # SVG tspans can inherit their family's weight and change only the style.
    # Biolinum has no bold italic cut; select the companion family's real cut.
    def resolve_faces(node, family=None, weight=None, style=None, parent_face=None):
        family = node.get("font-family", family)
        weight = node.get("font-weight", weight)
        style = node.get("font-style", style)
        face = family
        if family == "Linux Biolinum O" and weight == "bold" and style == "italic":
            face = "Linux Libertine O"
        if face is not None and node.get("font-family", parent_face) != face:
            node.set("font-family", face)
        for child in node:
            resolve_faces(child, family, weight, style, face)

    resolve_faces(root)
    for node in root.iter():
        if "stroke-width" in node.attrib:
            weight = float(node.attrib["stroke-width"])
            if weight > 0:
                node.set("stroke-width", str(max(weight, 0.8 / scale)))
        # Keep the accent distinct from dark-gray guides after conversion to black ink.
        for key in ("fill", "stroke", "stop-color"):
            paint = node.get(key, "").lower()
            if re.fullmatch(r"#[0-9a-f]{6}", paint):
                red, green, blue = (int(paint[i:i + 2], 16) for i in (1, 3, 5))
                gray = palette.get(paint, round(0.2126 * red + 0.7152 * green + 0.0722 * blue))
                if gray < 255:
                    gray = min(gray, 229)
                node.set(key, "#" + f"{gray:02x}" * 3)
    svg = target.with_suffix(".svg")
    tree.write(svg, encoding="utf-8")
    color_pdf = target.with_suffix(".cairo.pdf")
    subprocess.run(["rsvg-convert", "--background-color=white", "-f", "pdf", "-o", color_pdf, svg], check=True)
    subprocess.run(["mutool", "recolor", "-c", "gray", "-o", target, color_pdf], check=True)


def validate_print(pdf: Path):
    """Measure the glyphs, stroked paths and image placements at their printed scale."""
    def output(*args):
        return subprocess.check_output([*args, str(pdf)], text=True)

    if pdf.stat().st_size > 650_000_000:
        raise SystemExit("Interior exceeds the 650 MB upload limit")
    structured_text = ET.fromstring(output("mutool", "draw", "-q", "-F", "stext"))
    sizes = [float(f.attrib["size"]) for f in structured_text.iter("font")]
    trace = ET.fromstring(output("mutool", "draw", "-q", "-F", "trace"))
    if any(n.tag in {"group", "mask"} or float(n.get("alpha", 1)) != 1 for n in trace.iter()):
        raise SystemExit("Transparency requires flattening in the source artwork")
    for mark in trace.iter():
        if "colorspace" in mark.attrib and mark.get("colorspace") != "DeviceGray":
            raise SystemExit("Color artwork reached the black-ink interior")
    pages = list(trace.iter("page"))
    widths = []
    for line in trace.iter("stroke_path"):
        a, b, c, d, _, _ = map(float, line.attrib["transform"].split())
        # Smallest singular value of the placement matrix, including rotated figures.
        scale = (math.hypot(a + d, b - c) - math.hypot(a - d, b + c)) / 2
        widths.append(float(line.attrib["linewidth"]) * abs(scale))
    rasters = output("pdfimages", "-list").splitlines()[2:]
    fonts = output("pdffonts").splitlines()[2:]
    if not fonts or any(row.split()[-5:-3] != ["yes", "no"] for row in fonts):
        raise SystemExit("Print fonts must be fully embedded")
    if any(min(map(float, row.split()[12:14])) < 300 for row in rasters):
        raise SystemExit("Image resolution below 300 pixels per printed inch")
    if not sizes or min(sizes) < 7 or any(w < 0.75 for w in widths):
        raise SystemExit("Type below 7 points or a stroke below 0.75 point")
    # Ghostscript measures all printed marks, including page furniture and chart paths.
    bounds = subprocess.run(["gs", "-q", "-dBATCH", "-dNOPAUSE", "-sDEVICE=bbox", pdf],
                            capture_output=True, text=True, check=True)
    boxes = re.findall(r"^%%HiResBoundingBox: (.*)$", bounds.stderr, re.M)
    if len(boxes) != len(pages):
        raise SystemExit("Could not measure every page's ink bounds")
    try:
        blanks, folios = validate_pagination(structured_text, boxes)
    except ValueError as error:
        raise SystemExit(str(error)) from error
    gutter_tiers = [(150, 27), (300, 36), (500, 45), (700, 54), (828, 63)]
    gutter = next((points for limit, points in gutter_tiers if len(pages) <= limit), None)
    if gutter is None or len(pages) < 24:
        raise SystemExit("Page count outside the 24–828 paperback range")
    for index, line in enumerate(boxes):
        x0, y0, x1, y1 = map(float, line.split())
        if x1 <= x0 or y1 <= y0:
            continue
        inside, outside = (x0, 504 - x1) if index % 2 == 0 else (504 - x1, x0)
        if inside < gutter or min(outside, y0, 720 - y1) < 18:
            raise SystemExit(f"Insufficient no-bleed margin on page {index + 1}")
    for page in pages:
        box = list(map(float, page.attrib["mediabox"].split()))
        if any(abs(x - y) > 0.02 for x, y in zip(box, (0, 0, 504, 720))):
            raise SystemExit("Expected 7 by 10 inch no-bleed paperback trim")
    print(f"{len(pages)} pages; smallest type {min(sizes):.2f} pt; "
          f"{len(rasters)} raster placements; {len(fonts)} embedded fonts; "
          f"{blanks} blank pages; {folios} printed folios")
    if widths:
        print(f"Thinnest stroked line {min(widths):.3f} pt")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tex", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--even-pages", action="store_true", help="End a full wrap proof on a verso")
    args = parser.parse_args()
    out = args.output.resolve()
    out.mkdir(parents=True, exist_ok=True)
    tex = args.tex.read_text()
    if tex.count(r"\begin{document}") != 1:
        raise SystemExit("Expected one complete document generated by the book PDF build")
    assets = out / "figures"
    assets.mkdir(exist_ok=True)

    script = out / "print-pages.js"
    script.write_text("""
var source = new PDFDocument(scriptArgs[0]), dest = new PDFDocument();
var map = dest.newGraftMap();
for (var i = 0; i < source.countPages(); ++i) {
    source.findPage(i).delete("Annots");
    map.graftPage(-1, source, i);
    var page = dest.findPage(i);
    page.put("TrimBox", page.getInheritable("MediaBox"));
}
for (var i = 1; i < dest.countObjects(); ++i) {
    var obj = dest.newIndirect(i, 0);
    if (!obj.isDictionary()) continue;
    obj.delete("PTEX.InfoDict");
    obj.delete("PTEX.FileName");
    obj.delete("PTEX.PageNumber");
    var group = obj.get("Group");
    if (group && group.get("S") && group.get("S").asName() === "Transparency") {
        obj.delete("Group");
    }
}
dest.save(scriptArgs[1], "garbage=deduplicate,compress");
""")

    def figure(match):
        original = (args.tex.resolve().parent / match[1]).resolve()
        target = assets / original.name
        with TemporaryDirectory(dir=assets) as work:
            raw = Path(work) / original.name
            print_figure(original, raw)
            trace = subprocess.check_output(["mutool", "draw", "-q", "-F", "trace", raw])
            for node in ET.fromstring(trace).iter():
                if (node.tag == "mask" or float(node.get("alpha", 1)) != 1
                        or node.get("blendmode", "Normal") != "Normal"):
                    raise SystemExit(f"Artwork requires source flattening: {original.name}")
            subprocess.run(["mutool", "run", script, raw, target], check=True)
        return r"\includegraphics{" + target.as_posix() + "}"

    tex = re.sub(r"\\includegraphics\{([^{}]+\.pdf)\}", figure, tex)
    tex = tex.replace(r"borderline south={0.5pt}", r"borderline south={0.8bp}")
    tex = r"\pdfvariable minorversion 7" + "\n" + tex
    tex = tex.replace(r"\begin{document}", PRINT_SETTINGS + "\n" + r"\begin{document}", 1)
    if args.even_pages:
        # Folio parity is checked against physical page parity by validate_print.
        tex = tex.replace(r"\end{document}",
                          r"\clearpage\ifodd\value{page}\else\thispagestyle{empty}\null\newpage\fi"
                          + "\n" + r"\end{document}")
    source = out / "paperback-proof.tex"
    source.write_text(tex)
    with (out / "typesetting.log").open("w") as log:
        subprocess.run(["latexmk", "-lualatex", "-interaction=nonstopmode", "-halt-on-error", source.name],
                       cwd=out, stdout=log, stderr=subprocess.STDOUT, check=True)
    final_log = source.with_suffix(".log").read_text()
    if re.search(r"^Overfull \\vbox", final_log, re.M):
        raise SystemExit("Content exceeds the available vertical space in the paperback")
    if "LaTeX Warning: Float too large for page" in final_log:
        raise SystemExit("A figure and its caption exceed the paperback text block")
    # Select the page tree only. The review PDF's outlines, links and document information
    # are unnecessary for print. Garbage collection discards the unreachable objects.
    result = out / "paperback-interior-proof.pdf"
    original = source.with_suffix(".pdf")
    with TemporaryDirectory(dir=out) as work:
        candidate = Path(work) / result.name
        subprocess.run(["mutool", "run", script, original, candidate], check=True)
        embed_full_fonts(candidate, candidate)
        validate_print(candidate)

        def page_hashes(path):
            run = subprocess.run(["mutool", "draw", "-s", "5", "-r", "144", path],
                                 capture_output=True, text=True, check=True)
            return re.findall(r" ([0-9a-f]{32})$", run.stderr + run.stdout, re.M)

        original_pages = page_hashes(original)
        if not original_pages or page_hashes(candidate) != original_pages:
            raise SystemExit("Removing PDF review features changed the rendered page images")
        candidate.replace(result)
    print(result)


if __name__ == "__main__":
    main()
