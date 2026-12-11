# The Last Commit

Authoring system for a book of about 400 pages. Teaching drafts exist in the chapters named in [CHANGELOG.md](CHANGELOG.md). The manuscript is not a finished book.

Working title: *The Last Commit*. Default subtitle, until the author decides otherwise: *Agentic Engineering from the First Agent to the Autonomous Fleet*.

Start at [docs/00-authority.md](docs/00-authority.md). That file says which document wins when two of them disagree. The spine, the definitions, and the ten theses are in [docs/02-spine.md](docs/02-spine.md). The chapter map is [outline/00-book-map.md](outline/00-book-map.md).

The printable claims are the ones in [docs/05-evidence-ledger.md](docs/05-evidence-ledger.md) once that file is present, and until then in [tips/07-evidence-ledger.md](tips/07-evidence-ledger.md). A missing experiment is not a result. `tips/` is an archive of earlier outlines. It is not a second set of instructions.

From this directory:

```
python3 tools/check_outline.py
python3 tools/style_scan.py
python3 tools/audit_gaps.py
```

The first check counts chapters, sections, and word ceilings. The second flags headline phrases the ledger does not allow in running text. The third fails while any section is still ungrounded. An open row in `docs/13-audit.md` is an absence of evidence, not a result.
