"""Freeze and score corrected E-7 best-of-four choices from original emissions."""

import argparse
import ast
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

from replay import BOOK, FIELDS, PIN, read_bundle


def checksum(data):
    return hashlib.sha256(data).hexdigest()


def candidates():
    rows = {}
    for row in read_bundle("artifacts.jsonl.gz"):
        if row["arm"] != "best_of_4":
            continue
        choices = sorted(row["alternatives"], key=lambda c: c["role"])
        if [c["role"] for c in choices] != [f"Bo4-{i}" for i in range(1, 5)]:
            raise ValueError(f"Incomplete four-way choice for {row['task']}")
        if any(checksum(c["code"].encode()) != c["sha256"] for c in choices):
            raise ValueError("Candidate digest mismatch")
        rows[row["task"]] = choices
    if sorted(rows) != [f"E7-{i:02}" for i in range(1, 13)]:
        raise ValueError("The correction requires all 12 frozen families")
    return rows


def ranked(choice, entrypoint, catalog):
    from novelty import catalog_novelty

    code = choice["code"]
    try:
        nodes = ast.walk(ast.parse(code))
    except SyntaxError:
        return False, -1.0, len(code)
    if not any(isinstance(n, ast.FunctionDef) and n.name == entrypoint for n in nodes):
        return False, -0.5, len(code)
    return True, catalog_novelty(code, catalog)["min_ast_distance"], len(code)


def freeze(path, rows):
    from suite import CATALOG, get_family

    selected = {}
    for task, choices in sorted(rows.items()):
        rank = [ranked(c, get_family(task).entrypoint, CATALOG) for c in choices]
        index = max(range(len(choices)), key=rank.__getitem__)
        selected[task] = {
            "sha256": choices[index]["sha256"],
            "role": choices[index]["role"],
            "ranks": [
                {"sha256": c["sha256"], "rank": r} for c, r in zip(choices, rank)
            ],
        }
    data = (json.dumps(selected, sort_keys=True, indent=2) + "\n").encode()
    if path.exists():
        if path.read_bytes() != data:
            raise ValueError("Existing selection manifest differs")
    else:
        with path.open("xb") as fh:
            fh.write(data)
            fh.flush()
            os.fsync(fh.fileno())


def score(path, rows, out):
    from barrier import evaluate_committed

    manifest_bytes = path.read_bytes()
    manifest = json.loads(manifest_bytes)
    if set(manifest) != set(rows):
        raise ValueError("Incomplete selection manifest")
    results = []
    for task in sorted(rows):
        choice = next(c for c in rows[task] if c["sha256"] == manifest[task]["sha256"])
        r = evaluate_committed(task, choice["code"].encode())
        if r["sha256"] != manifest[task]["sha256"]:
            raise ValueError("Scored bytes differ from commitment")
        results.append(
            {"task": task, "sha256": r["sha256"], **{f: r[f] for f in FIELDS}}
        )
    out.write_text(
        json.dumps(
            {"manifest_sha256": checksum(manifest_bytes), "results": results},
            sort_keys=True,
            indent=2,
        )
        + "\n"
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["freeze", "score"])
    parser.add_argument("manifest", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if (args.output is None) != (args.mode == "freeze"):
        parser.error("Supply --output only with score")
    rows = candidates()
    (BOOK / "build").mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=BOOK / "build", prefix="e7-rank-") as root:
        sys.path.insert(0, root)
        modules = ["novelty.py", "suite.py"]
        if args.mode == "score":
            modules.append("barrier.py")
        for name in modules:
            source = f"{PIN}:last-commit/experiments/e07_first_artifact/{name}"
            (Path(root) / name).write_bytes(
                subprocess.check_output(["git", "show", source], cwd=BOOK)
            )
        if args.mode == "freeze":
            freeze(args.manifest, rows)
        else:
            score(args.manifest, rows, args.output)


if __name__ == "__main__":
    main()
