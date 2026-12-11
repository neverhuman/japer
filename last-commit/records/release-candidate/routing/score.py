"""Re-evaluate submitted E-1 or E-3 artifacts using the corresponding frozen suite."""
import argparse
import concurrent.futures
import gzip
import hashlib
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tarfile
import tempfile

HERE = Path(__file__).resolve().parent
BOOK = HERE.parents[2]
SUITES = {
    "E1": ("bd78404", "e01_cheapest_tier", "submissions.jsonl.gz"),
    "E3": ("f744cda", "e03_canon_outcomes", "e03-submissions.jsonl.gz"),
}


def score_e01(row):
    from evaluator import evaluate_candidate
    from suite import get_worker_task
    code = row.pop("code")
    if hashlib.sha256(code.encode()).hexdigest() != row["candidate_sha256"]:
        raise ValueError("Invalid candidate digest")
    result = evaluate_candidate(row["task_id"], code)
    if result["error_type"] == "no_tests_collected":
        raise RuntimeError("Sealed scorer did not collect tests")
    del result["elapsed_ms"]
    return {**row, "task_class": get_worker_task(row["task_id"])["task_class"], **result}


def score_e03(row):
    from evaluator import evaluate_arm
    files = row.pop("files")
    encoded = json.dumps(files, sort_keys=True, separators=(",", ":")).encode()
    if hashlib.sha256(encoded).hexdigest() != row["candidate_sha256"]:
        raise ValueError("Invalid patch digest")
    outcome = evaluate_arm(row["task_id"], row["arm"], files)
    return {**row, **{k: outcome[k] for k in ("passed", "localized_ok", "baseline_ok", "sealed_ok", "error_type")}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--study", choices=SUITES, default="E1")
    args = parser.parse_args()
    revision, folder, filename = SUITES[args.study]
    directory = "last-commit/experiments/" + folder
    build = BOOK / "build"
    build.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="routing-", dir=build) as work:
        archive = subprocess.check_output(["git", "-C", BOOK.parent, "archive", revision, directory])
        with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
            tar.extractall(work, filter="data")
        os.environ["TMPDIR"] = work
        tempfile.tempdir = work
        sys.path.insert(0, str(Path(work) / directory))
        data = gzip.decompress((HERE / filename).read_bytes()).decode()
        rows = [json.loads(s) for s in data.splitlines()]
        import evaluator  # Load the frozen suite once before workers start.
        with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
            score = score_e01 if args.study == "E1" else score_e03
            scored = list(pool.map(score, rows))
    args.output.write_text("".join(json.dumps(r, sort_keys=True) + "\n" for r in scored))


if __name__ == "__main__":
    main()
