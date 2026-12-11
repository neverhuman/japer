#!/usr/bin/env python3
"""Replay the W-17 lab with attributed mutations and the archived E-9 candidate."""
import argparse
import hashlib
import io
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile
import tempfile

BOOK = Path(__file__).resolve().parents[1]
REV = "877f5c9b21a1d5b82417f611a20a4e38e99537d9"
RECORD = BOOK / "records/release-candidate/w17"


def command(args, cwd, env=None, check=True):
    return subprocess.run(args, cwd=cwd, env=env, stdout=subprocess.PIPE,
                          stderr=subprocess.STDOUT, check=check, text=True)


def tests(cwd, env, *args, expected_failures=()):
    proc = command([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", *args],
                   cwd, env, check=False)
    failed = [line.split()[1] for line in proc.stdout.splitlines() if line.startswith("FAILED ")]
    if sorted(failed) != sorted(expected_failures) or proc.returncode != int(bool(expected_failures)):
        raise RuntimeError(proc.stdout)
    return proc.stdout.splitlines()[-1].split(" in ")[0]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    build = BOOK / "build"
    build.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=build, prefix="w17-") as tmp:
        root = Path(tmp)
        env = dict(os.environ, TMPDIR=tmp, PYTEST_DISABLE_PLUGIN_AUTOLOAD="1", PYTHONDONTWRITEBYTECODE="1")
        archive = subprocess.check_output(["git", "-C", BOOK.parent, "archive", REV,
            "last-commit/companion/w17-lab", "last-commit/experiments/e09_regen_drill"])
        with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
            tar.extractall(root, filter="data")
        lab = root / "last-commit/companion/w17-lab"
        attempts = root / "last-commit/experiments/e09_regen_drill"
        command(["patch", "-p1", "-i", str(RECORD / "fault-attribution.patch")], lab)
        shutil.copy2(RECORD / "broken_factory_control.py", lab / "tests/test_broken_factory.py")
        command(["make", "lint-plan"], lab, env)
        result = {"source": REV, "plan_lint": "pass", "lab_and_negative_control": tests(lab, env)}
        for target in ("witness", "drill"):
            out = command(["make", "--silent", target], lab, env).stdout
            result[target] = json.loads(out)
        # These files form an evaluation assembly for the existing candidate. It has
        # access to the protected checks and is never given to a regeneration builder.
        for number, directory in [(1, "regenerated_files"), (2, "regenerated_files_attempt2")]:
            for filename in ["sink_client.py", "zone_resolver.py"]:
                shutil.copy2(attempts / directory / filename, lab / "service" / filename)
            if number == 1:
                proc = command([sys.executable, "-c", "import service"], lab, env, check=False)
                if not proc.returncode or "cannot import name 'COMPONENT_ID'" not in proc.stdout:
                    raise RuntimeError("failed to reproduce attempt 1")
                result["attempt_1"] = "import failed at COMPONENT_ID"
        result["attempt_2_modules"] = {
            p.name: hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted((attempts / "regenerated_files_attempt2").glob("*.py"))
        }
        shutil.copy2(RECORD / "archived_v2_oracle.py", lab / "tests/sealed/test_e09_v2_oracle.py")
        shutil.copy2(RECORD / "v2_behavior.py", lab / "tests/test_v2_behavior.py")
        result["attempt_2_v2_dispatch"] = tests(lab, env, "tests/test_v2_behavior.py")
        result["attempt_2_service"] = tests(lab, env, "tests/test_service.py")
        result["attempt_2_oracle"] = tests(lab, env, "tests/sealed")
        result["attempt_2_original_suite"] = tests(
            lab, env, "--ignore=tests/test_broken_factory.py", "--ignore=tests/test_v2_behavior.py", expected_failures=[
                "tests/test_governance.py::test_rights_ledger_5_layers_csh_statuses_and_grant_withdrawal",
                "tests/test_governance.py::test_lineage_taint_propagates_withdrawn_zone_resolver_grant_and_emits_manifest",
            ])
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")


if __name__ == "__main__":
    main()
