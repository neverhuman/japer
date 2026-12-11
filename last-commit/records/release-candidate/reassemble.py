"""Verify that an empty directory reproduces the registered typesetting inputs."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile
import tempfile


def verify():
    record = Path(__file__).resolve().parent
    root = record.parents[1]
    live = root / "build/author-review"
    manifest = json.loads((record / "manifest.json").read_text())
    timestamp = subprocess.check_output(
        ["git", "show", "-s", "--format=%ct", manifest["review"]], cwd=root, text=True
    ).strip()
    env = dict(os.environ, SOURCE_DATE_EPOCH=timestamp, PYTHONDONTWRITEBYTECODE="1")
    with tempfile.TemporaryDirectory(prefix="rc-reassembly-", dir=root / "build") as tmp:
        clean = Path(tmp)
        with tarfile.open(root / "records/full-edition-review/edition-replay.tar.gz") as archive:
            archive.extractall(clean, filter="data")
        subprocess.run(["patch", "-p1", "--fuzz=0", "--batch", "-i", record / "recipe.patch"],
                       cwd=clean, check=True, stdout=subprocess.DEVNULL)
        for name in ("chapters.patch", "review-capacity.patch"):
            shutil.copyfile(record / name, clean / "reviewed-edits" / name)
        subprocess.run([sys.executable, clean / "prepare.py", manifest["review"]],
                       cwd=clean, env=env, check=True)
        sources = json.loads((clean / "sources.json").read_text())
        if sources != json.loads((live / "sources.json").read_text()):
            raise ValueError("Fresh assembly source manifest differs")
        chapters = sorted(p.name for p in clean.glob("ch??.md"))
        files = ["author-review.md", "union-bibliography.yaml", *chapters, *sources["assets"]]
        for name in files:
            if (clean / name).read_bytes() != (live / name).read_bytes():
                raise ValueError(f"Fresh assembly differs at {name}")
        if sources["joined_md_sha256"] != manifest["joined_sha256"]:
            raise ValueError("Fresh manuscript differs from its pin")
        receipt = dict(matched_files=len(files), chapter_files=len(chapters), asset_files=len(sources["assets"]),
                       joined_sha256=manifest["joined_sha256"], source_manifest_matched=True,
                       bibliography_sha256=hashlib.sha256((clean / files[1]).read_bytes()).hexdigest())
        (live / "fresh-reassembly.json").write_text(json.dumps(receipt, indent=2) + "\n")


if __name__ == "__main__":
    verify()
