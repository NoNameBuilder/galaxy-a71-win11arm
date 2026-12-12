# RUNNER1-AUDIT — scripts/run-host-tests.py + scripts/test-runner1.py

Caps: host-only, Python stdlib only, `nice -n 10`, no QEMU/emulation/builds
by this lane. Scratch only `tmp/phase-runner1/`.

## Design

- Discovery: sorted glob `scripts/test-*.py` minus hardcoded EXCLUDED
  (`test-guide35.py`, `test-outcome4.py`, `test-specx2.py`,
  `test-guide33.py`), always printed. Excluded never run.
- `*fuzz*` harnesses included like any other `test-*.py` (per-test
  timeout guards them). Fuzz-audit wall times (harness runtime, not
  rerun here): FUZZ1 23.6s, FUZZ2 33.3s, FUZZ3 38.3s, FUZZ4 36.2s,
  FUZZ5 7.3s, FUZZ6 3.8s, FUZZ8 24.7s fuzz wall — hence `--timeout 30`
  for the full run below and default 60.
- Run: sequential `[sys.executable, test]` (absolute path), plain
  invocation only (no `--seed` or other args — harnesses' own default
  mode is their contract: rc0 PASS / rc1 FAIL per headers, e.g.
  `scripts/test-safety1.py`, `scripts/test-fuzz1.py`), cwd=repo root,
  env inherited, stdin DEVNULL, output captured (first fail line kept).
- `--list` prints DISCOVERED / RUN lines / SKIP-EXCLUDED lines, runs none.
  `--only PATTERN` substring, repeatable; no runnable match -> clean rc2.
- `--timeout N` per test (default 60, positive int; bad -> rc2 clean).
- Report rule: stdout by default. `--report PATH` only on explicit
  request and only under repo root (resolved); outside -> rc2 before
  any test runs. JSON: per-test name/rc/status/duration_s/fail_head_line
  plus discovered/excluded/summary/wall.
- Summary line: `SUMMARY PASS=.. FAIL=.. TIMEOUT=.. SKIP-EXCLUDED=.. RUN=.. DISCOVERED=..`.
  Exit 0 iff FAIL+TIMEOUT==0 else 1. Runner-own errors: clean rc2, no traceback.

## Counts (live at lane start, before test-runner1.py existed)

- Discovered `scripts/test-*.py`: N=2794.
- Excluded present on disk: 4/4 (`test-guide35.py` True, `test-outcome4.py`
  True, `test-specx2.py` True, `test-guide33.py` True).
- Runnable at lane start: 2790. After adding `scripts/test-runner1.py`:
  discovered 2795, runnable 2791 (harness asserts live, not hardcoded).

## Unit tests (scripts/test-runner1.py, fast, no full suite)

- `--list`: RUN set == live glob-minus-excluded (before/after snapshot),
  contains `test-runner1.py`, SKIP-EXCLUDED == present excluded,
  excluded ∩ run set empty.
- `--only test-safety1` (+ report in scratch): exactly 1 result, PASS,
  summary PASS=1 FAIL=0 TIMEOUT=0; report JSON parses.
- `--only nonexistent-runner1-zzz`: rc2 clean, no traceback.
- `--only test-guide35.py`: rc2 clean, excluded never run.
- `--timeout abc` / `--timeout 0`: rc2 clean.
- `--report` outside repo root: rc2 clean, file not created.
- Seed: `test-runner1.py --seed` flips `test-guide35.py` token in a
  scratch copy of the runner -> validation rejects -> rc1 (expected).
- If `tmp/phase-runner1/full-report.json` is complete, harness asserts
  its counts match the `full_summary` line below and every FAIL/TIMEOUT
  name appears in this audit; a complete report <=1MB is retained as
  deliverable, larger is deleted after summarising here.

Outcomes: see `logs/phase-runner1-*.log` (seed rc1 + unit PASS appended
pre-full-run; final post-audit harness run appended after FULL-SUITE).

## FULL-SUITE

PENDING at draft time; replaced with actuals after the run:
`nice -n 10 python3 scripts/run-host-tests.py --timeout 30 --report tmp/phase-runner1/full-report.json`
Fuzz audits above + HARNSWEEP-AUDIT (187 run in 803.2s, avg ~4.3s incl.
120s timeouts) suggested roughly 1-3h worst case; actual wall below.
Snapshot-scoped FAILs expected (stale tokens etc.) — listed honestly,
not fixed in this lane.

full_summary PENDING

## Appendix — full report summary

PENDING (summary copied from report JSON; full JSON retained in
scratch only if <=1MB, else deleted after this summary).
