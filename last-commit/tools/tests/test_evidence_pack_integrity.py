"""Regression checks for evidence-pack redaction and availability."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import manuscript_lib
import verify_manuscript as verifier


def test_redaction_handles_terms_joined_with_underscores(tmp_path, monkeypatch):
    patterns = tmp_path / "terms.txt"
    patterns.write_text("syntheticname\tproject\n")
    monkeypatch.setenv("LC_PRIVATE_TERMS", str(patterns))
    monkeypatch.setattr(verifier, "PRIVATE", verifier.private_terms())
    text = "runs/SyntheticName_trial/log _syntheticname syntheticnames"
    assert verifier.redact(text) == "runs/[project]_trial/log _[project] syntheticnames"


def test_missing_pack_warns_during_drafting_and_fails_full_review(tmp_path, monkeypatch):
    monkeypatch.setattr(manuscript_lib, "RECORDS", tmp_path)
    monkeypatch.setattr(verifier, "RECORDS", tmp_path)
    chapter = manuscript_lib.load_chapter(2)
    for partial, status in [(True, "warn"), (False, "fail")]:
        review = verifier.Verifier(chapter, "", partial=partial, only_section=None)
        review.trace_checks()
        check = review.checks["L10"]
        assert check.status == status
        assert "ch02.evidence.md is missing" in check.items[0]["msg"]
