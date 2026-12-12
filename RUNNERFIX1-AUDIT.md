# RUNNERFIX1-AUDIT — minimal fixes to scripts/run-host-tests.py

Fuzz evidence: RUNNERFUZZ1-AUDIT.md (145 seeded cases, seed 20261222).
Start sha `119cc2b853fd3b166146fc404e819d9d01fd3561a53d0c984a1340d0d66aa3a5`
-> end sha `b8556b5a083e5a5f6ef79c1da23cec83037f1e56d11ab008702f4cbd747e45bb`.
Pre-fix: 20 violations in 3 groups. Post-fix rerun (same seed/driver):
145 cases, 0 violations, rc0 (`logs/phase-runnerfuzz1-rerun.log`).
Stdlib only, no interface changes, happy paths untouched.

## Fixes (by fuzz group)

- A. Empty `--only` pattern (was: `""` substring matched all runnable):
  `main()` rejects any empty pattern via `parser.error("--only pattern
  must not be empty")` (line 113), clean rc2 before discovery.
  Whitespace-only patterns already fell through to no-match rc2.
- B. `--report` pre-run validation (`_validate_report`, lines 59-92;
  call sites lines 115/119 switched `args.report` -> `is not None` so
  explicit `--report ''` is validated instead of silently ignored):
  empty -> refuse; `Path.expanduser()` (`~/...` resolves to home,
  outside root -> refuse; no more literal `<root>/~/` pollution);
  existing directory -> refuse; `.py` suffix (case-insensitive,
  post-`resolve()` so symlinks to `.py` also refused) -> refuse, so a
  report can never overwrite the runner or any test file; any path
  component >255 UTF-8 bytes -> refuse; existing non-directory in the
  parent chain -> refuse. All raise `ValueError` -> existing handler
  prints `ERROR: ...` rc2 before any test runs. Outside-root and
  traversal/symlink refusal unchanged (resolve-first). Docstring
  report rule updated (lines 12-16).
- C. Huge `--timeout` (was: accepted, then `OverflowError` mid-run
  rc2 after DISCOVERED): `_pos_int` rejects `value > 86400` with
  `timeout too large (max 86400)` (lines 44-46), clean argparse rc2
  pre-run in both run and `--list` modes. 86400s = 24h per test, far
  above default 60 and any lane usage (30/60); values that previously
  OverflowErrored in `subprocess.run` cannot reach it.

## Verification

- Rerun: `nice -n 10 python3 tmp/phase-runnerfuzz1/fuzz.py` (seed
  20261222) -> `FUZZ cases=145 violations=0`, rc0, runner sha constant
  during run. Pre-fix log: `logs/phase-runnerfuzz1-fuzz.log` (20 viol).
- Baseline `scripts/test-runner1.py` post-fix: 22 PASS / 0 FAIL rc0
  (harness rev `e8931ed1...`; see RUNNERFUZZ1-AUDIT baselines section
  for the pre-fix 16/6 run under the older harness rev + safety1
  snapshot staleness). Runner tokens (`default=60`, excluded set,
  flags) preserved; `--list` token end `DISCOVERED 2816 RUNNABLE 2812`
  with own harness (+1), `SKIP-EXCLUDED 4` unchanged.
- Persistent harness `scripts/test-runnerfuzz1.py`: seed flip rc1
  (`logs/phase-runnerfuzz1-seed.log`); post-cleanup default PASS
  (`logs/phase-runnerfuzz1-harness.log`).
- `py_compile` clean.

## In-flight caveat

RUNNER1's background full-suite process already loaded the start sha;
edits do not affect it. Its results/report describe pre-fix code.
All new invocations use end sha `b8556b5a...`. No full-suite rerun by
this lane (caps); happy-path compatibility is covered by the 145-case
rerun (valid list/only/run/report/timeout paths all still pass) and
`test-runner1.py` 22/22.
