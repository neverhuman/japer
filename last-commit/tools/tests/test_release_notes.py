"""Check references at the paths an author gets after extracting the review ZIP."""
from io import BytesIO
from pathlib import Path
import sys
from zipfile import ZipFile

import pytest

RECORD = Path(__file__).resolve().parents[2] / "records/release-candidate"
sys.path.insert(0, str(RECORD))
from portable_notes import add_notes, verify_links


def test_worked_examples_keep_their_source_notes_in_the_extracted_packet():
    with ZipFile(BytesIO(), "w") as package:
        add_notes(package)
        assert verify_links(package) > 0
        report = package.read("editorial/reader-review.md").decode()
        assert "](../records/ch01-07-reader-development-codex.md)" in report
        assert "editorial/chapters/ch18/edits.json" in package.namelist()


def test_reject_link_that_only_resolves_in_the_editing_checkout():
    with ZipFile(BytesIO(), "w") as package:
        package.writestr("editorial/reader-review.md", "[Worked answers](../../records/worked.md)")
        with pytest.raises(ValueError, match="Broken packet link"):
            verify_links(package)
