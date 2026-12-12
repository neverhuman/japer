"""Single source of truth for book releases."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
VERSION = (ROOT / 'VERSION').read_text().strip()
if not re.fullmatch(r'(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)', VERSION):
    raise ValueError('Expected MAJOR.MINOR.PATCH in VERSION')
EDITION = 'v' + VERSION
OUT = ROOT / (EDITION + '-review')
