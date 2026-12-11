#!/usr/bin/env python3
"""Draw every figure: the shared figures (lifecycle, ladder, validation stack) and each chapter's module.

A chapter's figures live in tools/figures/chNN.py (or chNN_<name>.py) with a main() that writes
figures/chNN/fig-NN-K-<slug>.src.svg (or draws a chart straight to .svg) and a
.spec.md beside each. theme.finish() turns a .src.svg into the outlined .svg
used on screen and the .pdf used in print.

    python3 tools/figures/build.py
"""

from __future__ import annotations

import importlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))


def main() -> int:
    # The shared figures first (docs/04-format.md: drawn once, reused), then each chapter's module.
    shared = ["lifecycle", "ladder", "validation_stack"]
    modules = shared + sorted(p.stem for p in HERE.glob("ch[0-9][0-9]*.py"))
    for name in modules:
        mod = importlib.import_module(name)
        rc = mod.main()
        if rc:
            return rc
    return 0


if __name__ == "__main__":
    sys.exit(main())
