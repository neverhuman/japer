"""Recount the winning screen's preregistered primary endpoint from pinned Git objects."""
import argparse
from collections import Counter
import hashlib
import json
from math import comb, isfinite
from pathlib import Path
import subprocess


REGISTRATION = "75b069e51f31ff3e0866dbfedfb149bb122222af"
RESULT = "452246cf588a67120d1ebacdd4b727fc841a5ca3"
PROTOCOL = "docs/forge/results/forge-v2-fleet-preregistration.json"
SUMMARY = "docs/results/forge-v2-fleet-summary-v1.json"
RUN = "docs/forge/results/forge-v2-fleet-run-receipt.json"


def read(repo, revision, path):
    payload = subprocess.check_output(["git", "-C", repo, "show", f"{revision}:{path}"])
    return json.loads(payload), hashlib.sha256(payload).hexdigest()


def rank(record):
    feasible = record["feasible"]
    value = record["fitness"] if feasible else -record["violation"]
    if type(feasible) is not bool or not isfinite(value):
        raise ValueError("Non-comparable primary endpoint")
    return feasible, value


def recount(repo):
    protocol, protocol_hash = read(repo, REGISTRATION, PROTOCOL)
    summary, summary_hash = read(repo, RESULT, SUMMARY)
    run, run_hash = read(repo, RESULT, RUN)
    if run["source"]["registration_commit"] != REGISTRATION or run["outputs_sha256"][SUMMARY] != summary_hash:
        raise ValueError("Run receipt does not authenticate the registration and summary")
    rows = summary["replicates"]
    seeds = [r["seed"] for r in rows]
    if (len(seeds) != len(set(seeds)) or len(seeds) != 8
            or sorted(seeds) != sorted(protocol["replicates"]["seeds"])):
        raise ValueError("Seed membership differs from the eight registered pairs")
    counts = Counter()
    for row in rows:
        search, random = row["de_novo"], row["random"]
        if (search["campaign_sha256"] != random["campaign_sha256"]
                or search["evaluations"] != 768384 or random["evaluations"] != 768384):
            raise ValueError("Campaign identity or evaluation budget differs within a pair")
        left, right = rank(search["best"]), rank(random["best"])
        result = "first_better" if left > right else "second_better" if left < right else "ties_or_not_comparable"
        if row["search_vs_random"] != result:
            raise ValueError("Recalculated outcome differs from the recorded pair")
        counts[result] += 1
    n, wins = len(rows), counts["first_better"]
    one_sided = sum(comb(n, k) for k in range(wins, n + 1)) / 2 ** n
    total = summary["search_vs_random"]
    if (total["replicates"] != n or total["p_one_sided"] != one_sided
            or any(total[k] != counts[k] for k in ("first_better", "second_better", "ties_or_not_comparable"))):
        raise ValueError("Aggregate differs from the registered summary")
    if counts["ties_or_not_comparable"] or wins != n:
        raise ValueError("Two-sided all-wins sensitivity requires untied wins in every pair")
    return {
        "registration": {"revision": REGISTRATION, "path": PROTOCOL, "sha256": protocol_hash},
        "results": {"revision": RESULT, "path": SUMMARY, "sha256": summary_hash},
        "run_receipt": {"revision": RESULT, "path": RUN, "sha256": run_hash},
        "endpoint": "best de novo search versus best equal-budget random search by screen rank",
        "evaluations_per_seed_per_arm": 768384,
        "paired_seeds": n,
        "wins": wins,
        "ties": counts["ties_or_not_comparable"],
        "losses": counts["second_better"],
        "registered_one_sided_sign_test": one_sided,
        "two_sided_sign_test_sensitivity": 2 * one_sided,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repository", type=Path)
    args = parser.parse_args()
    print(json.dumps(recount(args.repository), indent=2))
