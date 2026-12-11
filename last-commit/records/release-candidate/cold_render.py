"""Rebuild the four reader formats and wrap in a fresh directory and compare bytes."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile
import tempfile

RECORD = Path(__file__).resolve().parent
ROOT = RECORD.parents[1]
BUILD = ROOT / "build"
LIVE = BUILD / "author-review"


def digest(path):
    with path.open("rb") as source:
        return hashlib.file_digest(source, "sha256").hexdigest()


def compare(directory, manifest, env):
    receipt = json.loads((LIVE / "proof-receipt.json").read_text())
    if receipt["source_sha256"] != manifest["joined_sha256"]:
        raise ValueError("Build the release candidate before comparing")
    if digest(directory / "author-review.md") != receipt["source_sha256"]:
        raise ValueError("Cold render uses a different manuscript")
    if json.loads((directory / "sources.json").read_text()) != json.loads((LIVE / "sources.json").read_text()):
        raise ValueError("Cold render uses a different source manifest")
    pdf = directory / "author-review-kdp/paperback-interior-proof.pdf"
    subprocess.run([sys.executable, RECORD / "cover.py", pdf], env=env, cwd=ROOT, check=True)
    actual = {name: digest(directory / name) for name in receipt["files"]}
    for name, expected in receipt["files"].items():
        if actual[name] != expected or digest(LIVE / name) != expected:
            raise ValueError(f"Independent render differs at {name}")
    report = {"source_sha256": receipt["source_sha256"], "matched_files": actual}
    (LIVE / "cold-render.json").write_text(json.dumps(report, indent=2) + "\n")
    print("Two independent renders matched all four reader files and the cover")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--compare-existing", type=Path, help="Use a completed independent render below build/")
    args = parser.parse_args()
    manifest = json.loads((RECORD / "manifest.json").read_text())
    timestamp = subprocess.check_output(["git", "show", "-s", "--format=%ct", manifest["review"]],
                                        cwd=ROOT, text=True).strip()
    env = dict(os.environ, SOURCE_DATE_EPOCH=timestamp, EVEN_PAGES="1", PYTHONDONTWRITEBYTECODE="1")
    if args.compare_existing:
        directory = args.compare_existing.resolve()
        if directory.parent != BUILD or directory == LIVE:
            raise ValueError("Use an independent directory immediately below build/")
        compare(directory, manifest, env)
        return
    with tempfile.TemporaryDirectory(prefix="author-cold-", dir=BUILD) as tmp:
        directory = Path(tmp)
        with tarfile.open(ROOT / "records/full-edition-review/edition-replay.tar.gz") as archive:
            archive.extractall(directory, filter="data")
        subprocess.run(["patch", "--batch", "--fuzz=0", "-p1", "-i", RECORD / "recipe.patch"],
                       cwd=directory, check=True)
        for name in ("chapters.patch", "review-capacity.patch"):
            shutil.copyfile(RECORD / name, directory / "reviewed-edits" / name)
        subprocess.run(["bash", directory / "build.sh", manifest["review"]], env=env, cwd=ROOT, check=True)
        compare(directory, manifest, env)


if __name__ == "__main__":
    main()
