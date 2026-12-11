# Reader edits by chapter

Each chapter directory contains the approved literal replacements in `edits.json` or in section files such as `edits-04.json`. The number names the section within that chapter. Files named `edits-opening.json` cover the opening before the first section. Other named sections follow the anchors in the manuscript.

The `order` field preserves the reviewed sequence across chapters and sections. Some edits revise text introduced by an earlier edit. Each `old` passage must occur exactly once at the point of application. Chapters 2 and 10 use frozen source files.

The `proposals.json` files preserve ten earlier suggestions from reader review. The assembler applies only files whose names start with `edits`.
