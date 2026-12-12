"""Recount paired final scores in the repaired screen's frozen machine receipt."""
import argparse
import hashlib
import json
import statistics
import subprocess
from pathlib import Path

REVISION = "be2ac4f4016b8928fa3424f5d45668e26129fede"
SOURCE = "docs/results/wave4-evolution-proof-v1.json"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("clone", type=Path)
    raw = subprocess.check_output(["git", "-C", parser.parse_args().clone, "show", f"{REVISION}:{SOURCE}"])
    data = json.loads(raw)
    def scores(arm):
        rows = data["arm_outcomes"][arm]
        paired = {row["seed"]: row["final_best_kpi_score"] for row in rows}
        if len(rows) != len(paired) or any(row["total_evaluations"] != data["evaluations_per_seed_per_arm"] for row in rows):
            raise ValueError("Duplicate seed or unequal evaluation budget")
        return paired

    search = scores("B3_Wave3_Exotic3D_QD_CEI")
    control = scores("B1_Random_Search")
    if search.keys() != control.keys() or len(search) != data["n_seeds"]:
        raise ValueError("The two arms do not have the declared paired roster")
    diffs = [search[k] - control[k] for k in sorted(search)]
    print(json.dumps(dict(source_revision=REVISION, file=SOURCE, source_sha256=hashlib.sha256(raw).hexdigest(),
                          metric="final_best_kpi_score", evaluations_per_seed_per_arm=data["evaluations_per_seed_per_arm"],
                          paired_seeds=len(diffs), wins=sum(d > 0 for d in diffs), ties=sum(d == 0 for d in diffs),
                          losses=sum(d < 0 for d in diffs), average_difference=round(statistics.mean(diffs), 6)), indent=2))


if __name__ == "__main__":
    main()
