# Style baseline

The measured targets in `docs/03-style.md` were taken from *Fundamentals of Data Engineering* (ledger M-01). `tools/verify_manuscript.py` (L04) measures every drafted chapter the same way, over running text only: paragraphs and list items, outside boxes, tables, captions, figures, notes, hidden traces and the Additional Resources list.

## How each measure is computed

| Measure | Target | Computation |
|---|---|---|
| Mean sentence length | 17 to 21 words | Sentences split at a full stop, question mark or exclamation mark followed by a capital, a digit or an opening quote; abbreviations such as "e.g." do not split. Words are runs of non-space characters containing a letter or digit. |
| Short sentences | 22% to 32% at 12 words or fewer | Same split |
| Long sentences | 12% at most at 30 words or more | Same split |
| Median paragraph | 60 to 110 words; 3 to 6 sentences | Paragraph blocks only |
| "you" and "your" | 6 to 11 per 1,000 words | Also "yours", "yourself", "you'll", "you're", "you've", "you'd"; quotations excluded |
| "I" | 1 to 4 per 1,000, outside boxes | "Part I" excluded |
| Questions | 6% of sentences at most | Questions to Ask boxes are boxes, so they are outside the count |
| Heading every | 200 to 450 words | Running words divided by A-, B- and C-heads |
| Cross-references | 2 to 5 per chapter | "Chapter N" in running text, N other than this chapter |

## Measured chapters

Filled in from `records/chNN.checks.json` at each chapter's handoff.

| Chapter | Words | Mean sentence | Short | Long | Median paragraph | you /1,000 | I /1,000 | Questions | Words per heading |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
