"""Single source of truth for book releases."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
VERSION = (ROOT / 'VERSION').read_text().strip()
if not re.fullmatch(r'(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)', VERSION):
    raise ValueError('Expected MAJOR.MINOR.PATCH in VERSION')
EDITION = 'v' + VERSION
OUT = ROOT / (EDITION + '-review')

BOOK_NAME = f'{EDITION}-The-Last-Commit'
EXPORTS = {f'{BOOK_NAME}.{ext}' for ext in ('pdf', 'docx', 'epub', 'html')} | {
    f'{EDITION}-{name}' for name in ('Chapters.zip', 'Companion.zip', 'Paperback.pdf', 'Cover.pdf')
}
