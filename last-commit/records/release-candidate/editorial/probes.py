"""Run registered claim mutations and test the frozen Chapter 10 owner edit on a copy."""
import importlib.util
import json
from pathlib import Path
import subprocess
import sys


def main():
    edition, book, results, inputs = map(Path, sys.argv[1:])
    sys.path.insert(0, str(inputs / "tools"))
    from manuscript_lib import box_body, count_words, load_chapter, parse_blocks
    from verify_manuscript import Verifier
    tests = book / "tools/experiments/chapter_claim_mutations.py"
    spec = importlib.util.spec_from_file_location("chapter_claim_mutations", tests)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    src = (edition / "ch02.md").read_text()
    keys = ("L09", "L10", "L21", "L22")
    observations = {}
    # The edition moved A-18 onto the target sentence. Keep that owner token
    # in both mutation controls while changing only the designated trace/cite.
    cases = dict(module.CASES)
    trace = module.TRACE.replace("]. ", "] [A-18]. ")
    cases["missing trace and citation"] = [(module.VERIFY + trace, module.VERIFY + " [A-18].")]
    cases["unrelated ledger identifier"] = [(module.VERIFY + trace,
                                              module.VERIFY + trace.replace("R-AD-09", "R-JY-07"))]
    for name, edits in cases.items():
        text = src
        for before, after in edits:
            if text.count(before) != 1:
                raise ValueError(f"Mutation target changed for {name}")
            text = text.replace(before, after)
        report = Verifier(load_chapter(2), text, False, None).run()
        observations[name] = {k: len(report["checks"][k]["items"]) for k in keys}
    baseline = observations["baseline"]
    differences = {name: {k:v-baseline[k] for k,v in counts.items() if v != baseline[k]}
                   for name, counts in observations.items()}
    historical = [json.loads(row) for row in (book / "evidence/experiments/ch02-claim-mutations.jsonl").read_text().splitlines()]
    historic_base = historical[0]["checks"]
    expected = {r["case"]:{k: r["checks"][k]["findings"] - historic_base[k]["findings"] for k in keys
                           if r["checks"][k]["findings"] != historic_base[k]["findings"]} for r in historical}
    if differences != expected:
        raise ValueError("Mutation responses at consuming revision differ from the archived experiment")
    proposal = results / "owner-copy.md"
    patch = book / "records/full-edition-review/chapter10-snapshot.patch"
    subprocess.run(["patch", "--batch", "--fuzz=0", "-o", str(proposal), str(edition / "ch10.md"), str(patch)],
                   check=True, capture_output=True)
    edited = proposal.read_text()
    verified = Verifier(load_chapter(10), edited, False, None).run()
    thesis, = [count_words(box_body(b.text)) for b in parse_blocks(edited) if b.box == "thesis"]
    if (verified["words"], thesis) != (7499, 148):
        raise ValueError("Chapter 10 proposal failed chapter or Thesis count")
    (results / "probes.json").write_text(json.dumps({"chapter_02_mutation_deltas":differences,
            "chapter_10_proposal":{"chapter_words":verified["words"], "thesis_words":thesis}}, indent=2) + "\n")


if __name__ == "__main__":
    main()
