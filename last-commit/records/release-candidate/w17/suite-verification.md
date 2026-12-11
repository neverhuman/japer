# Registered-suite readiness at 877f5c9

| Study | Local tests passed | Scope of this run |
|---|---:|---|
| E-1 routing | 69 | Thirty starters failed the sealed checks and thirty references passed across five task classes. The routing workers were not run in this check. |
| E-2 planning | 42 | Twelve multi-file starters, their references, visible smoke checks and the plan linter were exercised. There are 60 planned parent-arm evaluations. |
| E-3 repository design | 79 | Twelve tasks across three repository profiles were checked with baseline and reference patches, including the C/Node/Python profile. There are 36 planned worker evaluations. |
| E-4 training | 21 | License filters, deduplication, split rules, factorial scoring and cost arithmetic passed fixture tests. On this host a live hardware query found a GeForce RTX 3090 with 24,576 MiB. The historical status file's claim that the authoring host lacks a GPU is stale. A licensed corpus, chosen checkpoint, allocation and measured training budget remain open. |
| E-5 forge parity | 16 | Local mock capability checks and Git migration/restore fixtures passed. Production client parity and a measured costliest missing operation remain open. |
| E-6 voice | 26 | Fixture power and acoustic analyses passed. Physical paired-device and acoustic-loopback measurements remain open. |
| E-7 artifacts | 31 | Twelve families exercised reference utility, novelty scoring and selection commitments. The registered 48 worker selections, human comparator and independent replay remain open. |
| E-9 archive | 1 | Both archived attempt records were present. The separate executable replay in this folder checks the deployed modules. |

To replay, export `last-commit/experiments` from Git commit `877f5c9` into a new directory under the current lane's build directory. Give scratch subprocesses a fresh `TMPDIR` there. From each respective experiment directory run `PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 python3 -m pytest -q -p no:cacheprovider test_*.py`. E-3 also requires a C compiler, make and Node. E-5 requires Git and a local loopback listener. E-1's slowest negative controls include deliberately timed-out evaluators.
