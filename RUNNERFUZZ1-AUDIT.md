# RUNNERFUZZ1-AUDIT — seeded fuzz of scripts/run-host-tests.py

Caps: PYTHON-ONLY, `nice -n 10`, fuzz wall ≤45s/run, per-case ≤2s
(designated timeout cases ≤4s), no emulation/QEMU, no builds, no
full-suite/unbounded run by this lane (broad `--only` patterns probed
via `--list` only; run-mode patterns limited to tiny fast harnesses
`test-statusrc1`/`test-photoform3` + nonexistent/excluded patterns).
Scratch only `tmp/phase-runnerfuzz1/` (removed at end, verified absent).

## Target snapshot

- Start sha256 `scripts/run-host-tests.py`:
  `119cc2b853fd3b166146fc404e819d9d01fd3561a53d0c984a1340d0d66aa3a5`
- End sha256 (after RUNNERFIX1 fixes):
  `b8556b5a083e5a5f6ef79c1da23cec83037f1e56d11ab008702f4cbd747e45bb`
- `--list` token at start: `DISCOVERED 2807 RUNNABLE 2803 SKIP-EXCLUDED 4`
  (excluded present: test-guide35.py, test-outcome4.py, test-specx2.py,
  test-guide33.py — 4/4).
- `--list` token after fixes, before own harness existed:
  `DISCOVERED 2815 RUNNABLE 2811` (+8 from concurrent lanes adding
  `scripts/test-*.py` during this lane; counts are a moving target).
  After adding `scripts/test-runnerfuzz1.py`:
  `DISCOVERED 2816 RUNNABLE 2812 SKIP-EXCLUDED 4` (+1 = own harness).
- Contract (RUNNER1-AUDIT.md + code): `--list` runs none; `--only`
  substring repeatable, no runnable match -> clean rc2, quoted code
  text: `--only matched no runnable tests: ... (excluded tests are
  never run)` for `test-outcome4` -> 0 run, refuse rc2.
  `--timeout` default 60 positive int; `--report` explicit only, under
  repo root resolved, outside -> rc2 before any test runs; exit 0 iff
  FAIL+TIMEOUT==0 else 1; runner-own errors clean rc2, no traceback.

## Method / oracle

Deterministic RNG seed 20261222 (shuffle + 24 seeded combos with
rule-precedence expectations). 145 cases: argparse garbage 30
(unknown flags, missing values, positionals, bad `--timeout`
0/-1/abc/1.5/1e3/0x10/5000-digit, `--help`), `--list` probes 27
(incl. excluded-only ×7, empty/repeat/union patterns, timeout forms),
tiny run-mode 29 (incl. excluded-only ×9, nomatch ×4, cwd elsewhere ×2,
`PATH=""`/unset ×2, safety1 known-flaky rc∈{0,1} ×2 with strict report
check), designated timeout ×2, valid `--report` ×9 (abs/relative/`=`/
nested/internal-traversal/spaces/overwrite-json), refused `--report`
×17 (empty ×2, directory ×4, parent-is-file, >255B component, `.py`
victim, `~`, outside abs/tmp/relative, symlink-dir escape, symlink-file
escape, `--list` combo, `/dev/null`), huge `--timeout` run ×5, seeded
combos ×24. Per case: rc∈{0,1,2}, no `Traceback` in runner output,
excluded-execution regex on result lines + report `results`, report
JSON strict `json.loads` + summary/result consistency when written,
must-not-create targets checked absent, ≤2s (timeout cases ≤4s).
Empty-pattern cases probed via `--list` only (run-mode `--only ""`
would launch the full suite; the `--list` probe proves the selection
bug without executing anything).

Timeout vehicle substitutions (snapshot churn in sibling harnesses,
evidence in logs): brief vehicle `test-fuzz9` (`--timeout 1`) worked
at lane start (TIMEOUT 1.007s, rc1) then snapshot-changed to fast rc1
(0.075s, stale audit token); fallback `test-fuzzfix8` (2.01s) likewise
fast-fails when its scratch `tmp/phase-fuzzfix8/` is present. Final
designated vehicle: `test-release9.py` exact suffix (contains
`time.sleep(1)` + token work; TIMEOUT rc1 3/3 probed, ~1.01s).

## Results (pre-fix run, logs/phase-runnerfuzz1-fuzz.log)

145 cases, **20 violations**, 3 groups (minimized repros):

- A. Empty `--only` matches everything (3 cases):
  `run-host-tests.py --list --only ''` -> rc0, `RUNNABLE <all>`
  (also `--only=`, and `--only '' --only test-statusrc1`).
  Exact `""` is a substring of every filename; no guard existed.
- B. `--report` validation lax/late (10 cases): all should be clean
  rc2 **before any test runs** (no DISCOVERED, no result line):
  - `--report ''` / `--report=` silently ignored (falsy check), test
    runs, rc0/1 — explicit empty report not refused.
  - `--report <existing dir>` (`tmp`, scratch, reports, `.`): test
    runs, then rc2 write failure (`Is a directory`).
  - `--report <regular-file>/r.json` (parent-is-file) and
    `--report <300-byte component>.json`: test runs, then rc2.
  - `--report <scratch>/victim.py`: rc0, sentinel `.py` **overwritten
    with JSON** (by extrapolation `--report scripts/run-host-tests.py`
    would destroy the runner after a passing run).
  - `--report ~/runnerfuzz1-tilde.json`: `~` not expanded; creates
    literal `<root>/~/runnerfuzz1-tilde.json`, rc0.
- C. Huge `--timeout` fails mid-run (7 cases): `86401`/`999999999`
  accepted; `2147483648` -> rc2 `ERROR: timeout is too large`,
  `9999999999999999999999` -> rc2 `ERROR: timestamp out of range for
  C PyTime_t` — both after `DISCOVERED` printed, no result/SUMMARY
  (uncaught `OverflowError` from `subprocess.run` swallowed by the
  top-level rc2 handler). `--list --timeout 999999999` rc0 (value
  never validated against any bound).

Non-violations observed: symlink-dir and symlink-file `--report`
escapes refused pre-run rc2; absolute/relative traversal outside root
refused; `/dev/null` refused; excluded-only patterns (run + list)
refuse rc2 with 0 executed in all 16 cases; argparse/only-nomatch rc2
clean, no traceback in 125/145 cases; unicode-digit `--timeout ١٢٣`
accepted as 123 by `int()` (permissive parsing, rc0 list — left as-is);
5000-digit timeout rc2 clean (`int()` digit limit caught); cwd=`/` and
cwd=scratch runs fine (ROOT from `__file__`); `PATH` empty/unset fine
(runner children exec absolute `sys.executable`; driver used absolute
`nice` path); valid reports (abs/relative/`=`/nested/internal
`../`/spaces/dotdot-name) strict-parse with consistent summaries;
TIMEOUT path records `TIMEOUT rc=None`, rc1, no hang.

Fixes: see RUNNERFIX1-AUDIT.md (same lane). Rerun same seed post-fix:
145 cases, **0 violations** (`logs/phase-runnerfuzz1-rerun.log`, rc0).

## Baselines

- `scripts/test-runner1.py` verbatim, pre-fix run (harness rev at lane
  start, sha `9c1ab983...`): 16 PASS / 6 FAIL, rc1 — 4 fails from
  `test-safety1` snapshot staleness (its census tokens vs live docs,
  runner faithfully recorded FAIL rc1) + 2 from RUNNER1-AUDIT
  `full_summary PENDING` at that moment. Not runner bugs.
- `scripts/test-runner1.py` verbatim, post-fix run (harness rev
  updated mid-lane by RUNNER1 lane, sha `e8931ed1...`, 22 checks):
  **22 PASS / 0 FAIL, rc0** (`logs/phase-runnerfuzz1-postfix-runner1.log`).
  All runner-facing checks (tokens, `--list` live set, only/report/
  timeout refusals, full-report consistency) pass against fixed runner.
- Persistent harness `scripts/test-runnerfuzz1.py`: `--seed` flips
  `test-outcome4.py` token in scratch copy -> rc1 expected
  (`logs/phase-runnerfuzz1-seed.log`); default post-cleanup PASS
  (`logs/phase-runnerfuzz1-harness.log`), scratch absent after.

## In-flight suite caveat

RUNNER1 lane's background full-suite run loaded the **start** sha
`119cc2b8...` when it began; this lane's edits do not affect that
already-running python process. Its retained report
(`tmp/phase-runner1/full-report.json`, discovered=2797) and summary
`PASS=1713 FAIL=1063 TIMEOUT=17` reflect the old sha's code. The fixed
sha `b8556b5a...` governs all new invocations; no behavior change for
its documented happy paths (`--timeout 30` full run unaffected:
cap 86400, report `.json` under root valid).
