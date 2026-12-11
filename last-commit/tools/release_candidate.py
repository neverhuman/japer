"""Render all four review formats from the release manifest."""
import fcntl
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import tarfile

ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "records/release-candidate"
OUT = ROOT / "build/author-review"
ARCHIVE = ROOT / "records/full-edition-review/edition-replay.tar.gz"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def require_hash(path, expected):
    if digest(path) != expected:
        raise ValueError(f"Release input changed: {path.name}")


def build():
    manifest = json.loads((RECORD / "manifest.json").read_text())
    require_hash(ARCHIVE, manifest["historical_recipe_sha256"])
    for name, expected in (manifest["tools"] | manifest["inputs"]).items():
        require_hash(ROOT / name, expected)
    with tarfile.open(ARCHIVE) as archive:
        archive.extractall(OUT, filter="data")
    subprocess.run(["patch", "--batch", "--fuzz=0", "-p1", "-i", RECORD / "recipe.patch"],
                   cwd=OUT, check=True)
    for patch in ("chapters.patch", "review-capacity.patch"):
        shutil.copyfile(RECORD / patch, OUT / "reviewed-edits" / patch)
    timestamp = subprocess.check_output(["git", "show", "-s", "--format=%ct", manifest["review"]],
                                        cwd=ROOT, text=True).strip()
    env = dict(os.environ, SOURCE_DATE_EPOCH=timestamp, EVEN_PAGES="1", PYTHONDONTWRITEBYTECODE="1")
    subprocess.run(["bash", OUT / "build.sh", manifest["review"]], cwd=ROOT, env=env, check=True)
    changed = {name: manifest["changes"].get(name) for name, baseline in manifest["baseline_chapters"].items()
               if digest(OUT / name) != baseline}
    if changed != manifest["changes"]:
        raise ValueError(f"Unexpected chapter change set: {sorted(changed)}")
    (OUT / "changed-chapters.json").write_text(json.dumps(changed, indent=2) + "\n")
    require_hash(OUT / "author-review.md", manifest["joined_sha256"])
    require_hash(OUT / "union-bibliography.yaml", manifest["bibliography_sha256"])
    proof = OUT / "author-review-kdp/paperback-interior-proof.pdf"
    for script, args in (("reassemble.py", []), ("cover.py", [proof]), ("proof_receipt.py", []),
                         ("editorial/review.py", [OUT]), ("package.py", [])):
        subprocess.run(["python3", RECORD / script, *args], cwd=ROOT, env=env, check=True)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    with (OUT / ".build.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        build()
