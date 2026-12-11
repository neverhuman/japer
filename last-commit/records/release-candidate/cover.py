"""Typeset the review wrap from the measured white-paper interior."""
import argparse
from decimal import Decimal
from pathlib import Path
import re
import subprocess

from pdf_id import normalize

DESIGN = r"""
\documentclass{article}
\usepackage[paperwidth=WIDTH in,paperheight=10.25in,margin=0pt]{geometry}
\usepackage{fontspec,tikz}
\setmainfont{EB Garamond}
\setsansfont{Linux Biolinum O}
\pagestyle{empty}
\begin{document}
\noindent\begin{tikzpicture}[remember picture,overlay]
\begin{scope}[shift={(current page.south west)},x=1in,y=1in]
\node[anchor=west,inner sep=0pt,font=\fontsize{54}{58}\selectfont] at (FRONT,7.2) {The Last};
\node[anchor=west,inner sep=0pt,font=\fontsize{54}{58}\selectfont] at (FRONT,6.36) {Commit};
\draw[line width=1.3pt] (FRONT,5.78) -- ++(5.45,0);
\node[anchor=north west,align=left,inner sep=0pt,font=\sffamily\fontsize{18}{24}\selectfont] at (FRONT,5.42)
 {Agentic Engineering from the First\\Agent to the Autonomous Fleet};
\node[anchor=west,inner sep=0pt,font=\fontsize{23}{25}\selectfont] at (FRONT,1.16) {Jepson Taylor};
\node[rotate=-90,font=\fontsize{20}{22}\selectfont] at (SPINE,6.2) {The Last Commit};
\node[rotate=-90,font=\sffamily\fontsize{13}{14}\selectfont] at (SPINE,2.15) {Jepson Taylor};
\node[anchor=north west,text width=5.20in,inner sep=0pt,align=left,font=\fontsize{23}{29}\selectfont] at (.8,7.75)
 {When an agent writes the change, who decides it is ready to ship?};
\node[anchor=north west,text width=5.12in,inner sep=0pt,align=left,font=\fontsize{14}{19}\selectfont] at (.8,5.9)
 {Follow a nightly export service from a customer's request through planning, implementation, verification, release and rollback. Compare the evidence a reviewer needs at each step, then work through the decisions that change when a team operates a fleet.};
\end{scope}
\end{tikzpicture}
\end{document}
"""


def build(pdf):
    info = subprocess.check_output(["pdfinfo", pdf], text=True)
    pages = int(re.search(r"^Pages:\s+(\d+)", info, re.M)[1])
    if not re.search(r"Page size:\s+504 x 720 pts", info):
        raise ValueError("Expected a 7 by 10 inch interior")
    bound = pages + pages % 2
    spine = Decimal(bound) * Decimal("0.002252")
    width = Decimal("14.25") + spine
    art = DESIGN.replace("WIDTH", str(width)).replace("FRONT", str(Decimal("7.87") + spine))
    art = art.replace("SPINE", str(Decimal("7.125") + spine / 2))
    out = pdf.parent.parent / "cover"
    out.mkdir(exist_ok=True)
    (out / "wrap.tex").write_text(art)
    for _ in range(2):
        subprocess.run(["lualatex", "-halt-on-error", "-interaction=batchmode", "wrap.tex"],
                       cwd=out, check=True, stdout=subprocess.DEVNULL)
    result = subprocess.check_output(["pdfinfo", out / "wrap.pdf"], text=True)
    box = re.search(r"Page size:\s+([\d.]+) x ([\d.]+) pts", result)
    if abs(float(box[1]) - float(width * 72)) > .02 or float(box[2]) != 738:
        raise ValueError("Cover trim mismatch")
    fonts = subprocess.check_output(["pdffonts", out / "wrap.pdf"], text=True).splitlines()[2:]
    if not fonts or any(line.split()[-5] != "yes" for line in fonts):
        raise ValueError("Cover font embedding failed")
    normalize(out / "wrap.pdf")
    return out / "wrap.pdf"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("interior", type=Path)
    print(build(parser.parse_args().interior.resolve()))
