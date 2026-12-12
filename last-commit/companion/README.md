# The Last Commit · reader exercises

Check VERSION at the archive root. Start there with the preface commands. The rehearsal compares two mornings at the export station. The cache campaign replaces audit-v5/traffic.csv with fresh deterministic results. Compare the output with audit-v5/results.txt. For a lost acknowledgement after an interruption, follow [the recovery exercise](recovery/README.md). It uses two local SQLite databases and a simulated mailbox.

## Four factory exercises

From this directory, use Python 3.11+, PyYAML, pytest and the IANA time-zone database. No live agent, credentials or network required.

1. Run `(cd w17-lab && python3 factory.py)`. Inspect the owner of CSV parity. The first audit deliberately removes its edge in memory. The second reads the intact plan. Each distinct failing hard rule costs one point of eleven. The public auditor has a different scoring system.
2. Inspect the next line. Three minutes cannot buy a four-minute review. An extra write is denied, an incorrect value needs repair, and a base change requires fresh context. Try a new base in tests/test_factory.py. The trusted controller holds the manifest. A digest identifies inputs and confers no authority.
3. Read the last line. Retain both decisions for C. Record base, candidate, tested tree, incumbent and shadow verdicts, reason, queue and service seconds, reviewer minutes, rollback and incidents at day 14. Compare only paired eligible arrivals. Stop on a false acceptance, an unexplained disagreement or a failed restore.
4. Run `python3 cache-campaign/trials.py`. Each arm prints prefix size, development score, independent recount and held-out reads. The trailing value is LRU. A missing score means quarantine. Freeze new streams before tuning.

Run `(cd w17-lab && python3 -m pytest -q)` and `python3 -m pytest -q cache-campaign`. These local checks include deliberate faults. They establish neither process isolation nor external replication.

## Rechecking the static audit

The separate, optional audit needs Jankurai 1.7.6. From a Git checkout of the book, in last-commit, run the commands below. The scratch directory must be new. Copy only source files into the fixture so an earlier run cannot change the comparison.

```sh
mkdir -p build
out=$(mktemp -d "build/observations.XXXXXXXX")
mkdir "$out/lab"
git archive HEAD:last-commit/companion/w17-lab | tar -x -C "$out/lab" --exclude=AGENTS.md
jankurai rules export "$out/lab" --out "$PWD/$out/rules.json"
for case in report after
do
  if test "$case" = after; then cp companion/w17-lab/AGENTS.md "$out/lab/"; fi
  jankurai audit "$out/lab" --json "$PWD/$out/$case.json" --md "$PWD/$out/$case.md" \
    --repair-queue-jsonl "$PWD/$out/$case.queue" --score-history "$PWD/$out/history" || test -s "$out/$case.json" || exit 1
done
python3 companion/audit/extract.py "$out" > "$out/comparison.json"
diff -u companion/audit/fixture.json "$out/comparison.json"
```

Both original decisions failed conformance. The captured observations use the working lab directory. Compare findings and environment if the fixture differs. Keep raw reports local. A queue line from this binary can lack rerun_command. Validate before consuming it as a record under the public schema in §6.8.

The archived copy scores 48 both times with 11 then 10 findings. The working tree scored 41 and 48 with 28 then 27 findings. Git visibility and generated files are potential confounders. Inspect the dimensions before comparing a tracked repository with an extracted directory.
