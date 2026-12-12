# Which campaign used eight seeds?

Chapter 16 compares two computational search campaigns. In the first, de novo search beat random search in all eight registered seed pairs at 768,384 evaluations per arm per seed. The evaluator ranked feasible outcomes ahead of infeasible ones, then compared fitness for feasible outcomes or constraint violation for infeasible ones. The registered one-sided sign test gives 1/256. The two-sided sensitivity calculation gives 2/256. [Winning aggregate and pinned registration](../../evidence/experiments/winning-screen-control.json)

In the repaired campaign, the final best screen score was lower than random search in all ten paired seeds at 450 evaluations per arm per seed. The mean paired difference was −0.804948 score units. The distinct budgets and endpoints limit each comparison to its own campaign. Both outcomes come from computational screens.

To replay the winning comparison, run the command below against the source repository.

```sh
python3 tools/experiments/winning_screen.py "$FLUID_SCREEN_CLONE" | diff - evidence/experiments/winning-screen-control.json
```

To replay with the source repository available locally, run the command below in the book directory. The [aggregate receipt](../../evidence/experiments/repaired-screen-control.json) pins the source revision and bytes. The program checks identical seed membership and each arm’s evaluation count before pairing.

```sh
python3 tools/experiments/screen_control.py "$FLUID_SCREEN_CLONE" | diff - evidence/experiments/repaired-screen-control.json
```
