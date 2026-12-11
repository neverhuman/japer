"""Evaluate the archived isolated-builder submission and bind its result to the service bytes."""
import argparse
import hashlib
import importlib.util
import io
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile
import tempfile
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent
BOOK = HERE.parents[3]
LAB_PATH = "last-commit/companion/w17-lab"
IMAGE = "sha256:093036bacc0efdddf4965722fdbd96244d127c28a7d23b0ecdc4b60c41a43f27"
DENIED = {"service/zone_resolver.py", "service/predictor.py", "service/wire.py", "service/__init__.py"}
OUTPUTS = DENIED | {"service/sink_client.py"}


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def validate_input(rel, raw, manifest):
    if rel in DENIED or rel not in manifest or sha(raw) != manifest[rel]:
        raise ValueError("Unpermitted input " + rel)


def copy_test_dependencies(dst):
    dst.mkdir()
    for name in ("pytest", "_pytest", "py", "pluggy", "iniconfig", "packaging", "pygments", "yaml"):
        spec = importlib.util.find_spec(name)
        source = Path(spec.origin)
        if spec.submodule_search_locations:
            shutil.copytree(source.parent, dst / name, ignore=shutil.ignore_patterns("__pycache__"))
        else:
            shutil.copy2(source, dst / source.name)


def grade(lab, deps, args):
    cmd = ["docker", "run", "--rm", "--network", "none", "--read-only", "--cap-drop", "ALL",
        "--security-opt", "no-new-privileges", "--user", "1000:1000", "--pids-limit", "96",
        "--memory", "1g", "--tmpfs", "/tmp:mode=1777", "--mount",
        f"type=bind,src={lab},dst=/lab,readonly", "--mount", f"type=bind,src={deps},dst=/deps,readonly",
        "--workdir", "/lab", "--env", "PYTHONPATH=/deps:/lab", "--env", "PYTEST_DISABLE_PLUGIN_AUTOLOAD=1",
        "--env", "PYTHONDONTWRITEBYTECODE=1", "--entrypoint", "/usr/bin/python3", IMAGE,
        "-c", "import pytest,sys;from pathlib import Path;rc=pytest.main(sys.argv[1:]);"
        "print('BEGIN_XML');print(Path('/tmp/report.xml').read_text());raise SystemExit(rc)",
        "-q", "--tb=line", "-p", "no:cacheprovider", "--junitxml=/tmp/report.xml", *args]
    run = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=60)
    if "BEGIN_XML\n" not in run.stdout:
        raise RuntimeError("Evaluator did not issue XML: " + run.stdout[-900:])
    xml = ET.fromstring(run.stdout.split("BEGIN_XML\n", 1)[1])
    cells = []
    for case in xml.iter("testcase"):
        fail = case.find("failure")
        error = case.find("error")
        detail = error if error is not None else fail
        reason = None
        if detail is not None:
            reason = detail.get("message", "").splitlines()[0]
            if detail.tag == "error" and detail.text:
                reason = next((s.strip() for s in detail.text.splitlines() if s.startswith("E   ")), reason)
        cells.append(dict(name=case.get("name"), status="pass" if detail is None else detail.tag, reason=reason))
    return dict(returncode=run.returncode, cases=cells)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("output", type=Path)
    args = ap.parse_args()
    manifest = json.loads((HERE / "input-manifest.json").read_text())
    files = json.loads((HERE / "submission.json").read_text())
    if set(files) != OUTPUTS:
        raise ValueError("The builder must supply exactly the five required output modules")
    dirs = BOOK / "build"
    dirs.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="e09-verify-", dir=dirs) as tmp:
        root = Path(tmp)
        archive = subprocess.check_output(["git", "-C", BOOK.parent, "archive", manifest["source"], LAB_PATH])
        with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
            tar.extractall(root, filter="data")
        lab = root / LAB_PATH
        verified_inputs = {}
        for name in manifest["allowed_files"]:
            data = (lab / name).read_bytes()
            validate_input(name, data, manifest["allowed_files"])
            verified_inputs[name] = data.decode()
        # JSON sorting loses the original sequence, so reconstruct the recorded order.
        order = ["contracts/contract-w17.yaml", "workplans/workplan-w17.yaml", "service/models.py",
            "service/notify_ledger.py", "service/queue_reader.py", "service/csv_parity.py",
            "service/sink_client.py", "governance/rights_ledger.py", "governance/lineage_taint.py"]
        prompt = (HERE / "builder-brief.md").read_text() + "\n\n" + "\n\n".join(
            "FILE " + n + "\n" + verified_inputs[n] for n in order)
        if sha(prompt.encode()) != manifest["prompt_sha256"]:
            raise ValueError("The replay prompt differs")
        rejected = []
        for name in sorted(DENIED):
            try:
                validate_input(name, (lab / name).read_bytes(), manifest["allowed_files"])
            except ValueError:
                rejected.append(name)
            else:
                raise ValueError("Negative control admitted " + name)
        prior = {p.name: sha(p.read_bytes()) for p in (lab / "service").glob("*.py")}
        deps = root / "deps"
        copy_test_dependencies(deps)
        shutil.copy2(HERE.parent / "v2_behavior.py", lab / "tests/test_independent_v2.py")
        negative = grade(lab, deps, ["tests/test_independent_v2.py"])
        if not any(c["status"] == "failure" and "Dispatched envelope lacks v2" in c["reason"] for c in negative["cases"]):
            raise ValueError("The v1 control must fail the dispatched-envelope assertion")
        for rel, code in files.items():
            raw = code.encode()
            if sha(raw) == prior[Path(rel).name] or (rel == "service/zone_resolver.py" and b"grant-tz-helper-v1" in raw):
                raise ValueError("Withdrawn or unmodified submitted module: " + rel)
            (lab / rel).write_bytes(raw)
        shutil.copy2(HERE.parent / "archived_v2_oracle.py", lab / "tests/sealed/test_e09_v2_oracle.py")
        groups = [grade(lab, deps, [target]) for target in
                  ("tests/sealed", "tests/test_service.py", "tests/test_independent_v2.py")]
        result = dict(returncode=max(g["returncode"] for g in groups),
                      cases=[c for g in groups for c in g["cases"]])
        # Compute the revision from the exact code the grader saw. A failure or a
        # collection error must produce a blocked witness even with a high posture score.
        artifacts = {p.name: sha(p.read_bytes()) for p in sorted((lab / "service").glob("*.py"))}
        tests = sorted((lab/"tests/sealed").glob("*.py")) + [lab/"tests/test_service.py", lab/"tests/test_independent_v2.py"]
        check = {str(p.relative_to(lab)): sha(p.read_bytes()) for p in tests}
        as_hash = lambda obj: "sha256:" + sha(json.dumps(obj, sort_keys=True, separators=(",", ":")).encode())
        revision, check_digest = as_hash(artifacts), as_hash(check)
        sys.path.insert(0, str(lab))
        from verification.receipt import issue_receipt
        from verification.merge_witness import evaluate_merge_witness
        from integration.release_digest import compute_release_digest
        key = b"local-offline-reference-verifier"
        issued_at = json.loads((HERE / "run.json").read_text())["ended_at"]
        def receipt(rev, passed, count, result_hash):
            return issue_receipt(receipt_id="local-w17-v2", check_id="webhook-v2", check_digest=check_digest,
                revision=rev, executed_cases=count,result="pass" if passed else "fail", result_hash=result_hash,
                verifier_id="local-review",recorded_at_utc=issued_at,signing_key=key)
        def decide(ticket):
            return evaluate_merge_witness(witness_id="local-w17-v2",target_revision=revision,
                issuer_id="local-review", receipts=[ticket],required_checks={"webhook-v2":check_digest},
                signing_key=key, recorded_at_utc=issued_at).decision.value
        executed=sum(c["status"] in ("pass","failure") for c in result["cases"])
        fresh=receipt(revision,result["returncode"]==0,executed,as_hash(result))
        old=receipt(as_hash(prior),True,1,as_hash("stale receipt negative control"))
        if decide(old) != "block":
            raise RuntimeError("Stale revision receipt accepted")
        out=dict(original_v1_negative_control=negative, result=result, executed_cases=executed, input_rejections=rejected, artifact_digest=revision,
                 configuration_bound_digest=compute_release_digest(revision,"sha256:"+sha((lab/"contracts/contract-w17.yaml").read_bytes())),
                 fresh_receipt=fresh.to_dict(), witness=decide(fresh), stale_receipt_witness=decide(old))
        args.output.write_text(json.dumps(out,indent=2,sort_keys=True)+"\n")


if __name__ == "__main__":
    main()
