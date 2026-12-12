# FUZZ37-AUDIT — fresh seeded fuzz of scripts/run-host-tests.py

Caps honored: PYTHON-ONLY, `nice -n 10`, fuzz wall ≤45s/run
(22.0–30.7s observed), per-case ≤2s list-scale (tiny-run vehicle
verified ≤10s first: `test-accfix1` 1.36s via runner, `test-statusrc1`
0.12s, `test-photoform3` 0.11s; `test-safety1` avoided — live FAIL per
RUNNERSKIP1 note). NO emulation/QEMU, NO builds, NO full-suite run
(list-scale + tiny `--only` runs only). Reports into scratch only.
Scratch only `tmp/phase-fuzzfix37/`. SUITERUN4 lane's suite process
was live throughout (started 17:03, loaded start sha below; this
lane's edits do not affect its in-flight process — state caveat);
its report path was never used as a `--report` target here.

## Target snapshot

- Start sha256 `scripts/run-host-tests.py`:
  `728632f5f595130f0f744645d5c2c383e8cc1e9161e5e2ba655bbbd09b31809e`
  (SUITETRIAGE2 sync state; discovery = sorted glob `scripts/test-*.py`
  minus EXCLUDED-4 `test-guide35.py, test-outcome4.py, test-specx2.py,
  test-guide33.py`; `--only` substring repeatable, empty refused;
  `--timeout` cap 86400; `_validate_report` pre-run refusals per
  docstring; `--skip-snapshot` prefixes copied from suite-report).
- End sha256 (after FUZZFIX37 fix): see FUZZFIX37-AUDIT.md
  (`32b7149c...`). `scripts/suite-report.py` unchanged all lane:
  `1d287e8f424d104c52f4c328996a9ab7edebea7f1f82bd73e9ddccb42cf3a05c`.
- Live counts move under concurrent lanes (start of final run:
  `discovered=2866 plain=2862 skip=1379 snap=1483`); oracle recomputes
  from live glob per case, never hardcodes.

## Method / oracle

Deterministic RNG seed 20261249 (shuffle of 181 generated cases +
2 parity recounts = 183): A-list patterns 70 (28 patterns × plain/skip
+ 14 multi-`--only`), A-flag junk 22, A-abbrev 10, A-timeout forms
28 + 2 run-mode huge, B-report refuse 33, B-report valid 8, C-tiny
integrity 8, D-parity 2. Per case: rc ∈ {0,1,2}, no `Traceback`,
list RUN sets == live recount (glob − EXCLUDED-4, pool by mode),
snapshot-skip never runs snapshot-matched, excluded never runs,
report refusals prove pre-run (rc2 **and** no `DISCOVERED`/`PASS`
line in stdout — validation sits before discovery print and before
any exec), FIFO/other hang classes killed by driver timeout,
retained reports hash-compared start/end.

## Violations (pre-fix, one class, 5 cases)

All in `_validate_report`: shape/writability of the report target
and its parent chain were never checked pre-run. Tests executed,
then the end-of-run write failed rc2 (or hung). Minimized repros
(vehicle `--only test-statusrc1`, 0.12s):

- B30 readonly parent: `--report tmp/phase-fuzzfix37/rodir/r.json`
  (rodir chmod 555) → pre-fix rc2 but stdout shows
  `PASS test-statusrc1.py rc=0` + SUMMARY first; err
  `ERROR: cannot write report ... [Errno 13] Permission denied`.
- B29 readonly target file (chmod 444): same shape, Errno 13 post-run.
- B31 FIFO target (`mkfifo fifo.json`): `PASS test-statusrc1.py`
  printed, then blocked ≥4s in `write_text` open — no SUMMARY
  (driver-killed hang).
- B15 symlink-loop parent (`loopa→loopb→loopa`,
  `--report .../loopa/r.json`): PASS+SUMMARY, then rc2
  `[Errno 17] File exists` from write-time `mkdir`.
- B41 symlink-loop final component (`--report .../loopa`): PASS+
  SUMMARY, then rc2 `[Errno 40] Too many levels of symbolic links`.
  (Found at intermediate-fix rerun; same class.)

Evidence: `logs/phase-fuzzfix37-fuzz.log` (B15/B29/B30/B31 pre-fix),
`logs/phase-fuzzfix37-rerun.log` (B41 at intermediate fix),
`logs/phase-fuzzfix37-rerun2.log` + `rerun3.log` (0 violations).
Fix: FUZZFIX37-AUDIT.md.

## Driver artifacts in first run (not runner bugs, fixed in driver v2)

First run (182 cases) printed 9 lines = 4 runner cases above +
5 artifact lines: D01 false parity (driver unpacked runner's plain
string prefixes as tuples → `('t',)×8`; real sets equal, see
FUZZFIX37), D04/D05 retained-hash mismatch (driver constant typo'd
to 65 chars; start/end hashes in log are identical =
untouched), B38 wrong expectation (`~ghost37zz/x.json` actually
refuses clean pre-run rc2: `ERROR: Could not determine home
directory.` — RuntimeError from `expanduser` caught; runner
correct), C08 vehicle choice (`test-accfix1` + `PATH=""` fails in
the child harness needing the external `patch` binary:
`FileNotFoundError: [Errno 2] No such file or directory: 'patch'`
recorded faithfully as FAIL/mined head line by runner; vehicle
switched to `test-statusrc1`). Driver v2 fixed all four; reruns
are the authoritative counts.

## Non-violations / state-actual (fresh classes)

- Patterns are literal substrings (no fnmatch): `*`, `?`, `[a-z`,
  `[a-z]*.py`, backslash forms, unicode (`é-test`, `тест-push`),
  10KB `x…` pattern, case-mismatched `TEST-PUSH`, padded/dash
  variants → nomatch rc2 clean; `.py` matches all (rc0 list);
  empty pattern in any position/multi → rc2; excluded-only
  (all 4 names individually) → rc2 both modes; snapshot-only
  pattern → rc0 plain, rc2 skip; union semantics for repeated
  `--only` (incl. snapshot+real under skip runs real only).
- `--timeout` parsing is CPython `int()`-permissive (state actual,
  precedent RUNNERFUZZ1 left unicode digits as-is): `+60`, ` 60`,
  `60 `, `6_0`, `0060`, `000086400`, `١٢٣` accepted rc0 list;
  `0/-1/-0/1.5/1e3/60.0/0x10/abc`, `86401`, `2147483648`,
  `99999999999999999999`, `1_000_000`, 30-digit and 5000-digit
  forms (incl. `--timeout=` forms and run-mode huge values) →
  rc2 clean pre-run, no Traceback, no OverflowError leak — the
  RUNNERFUZZ1 cap class stays closed.
- `--skip-snapshot` duplicate ×2/×3 rc0; `=true`, `=`, separate
  `true` positional → rc2. Flag-after-`--`, unknown flags,
  positionals, missing values (`--only/--timeout/--report` at end
  or before another flag) → rc2 clean. `--list --list` rc0.
- Abbreviated long flags accepted (argparse `allow_abbrev`
  default; state actual, no fix): `--skip`, `--on`, `--o`, `--t`,
  `--ti`, `--s`, `--li`, `--h` rc0 with correct semantics;
  `--rep` proven parsed (list-combo rc2, target not created);
  `--r` creates the report. No baseline asserts refusal.
- Report validation (refuse classes beyond the violation group,
  all rc2 pre-run, targets byte-identical): `scripts/*.py` incl.
  runner itself (hash-guarded), uppercase `.PY`, existing dirs
  (`scripts`, `.`, `tmp`, scratch dir, symlink-to-dir),
  symlink→scripts-py/runner/outside-file/outside-dir escapes,
  parent-is-regular-file, 257B component, `é`×128 (261B),
  `/dev/null`, `../` escape, `scripts/../scripts/*.py` traversal,
  empty (`--report ""` and `--report=`), list-combo, `~` /
  `~user` outside forms.
- Report valid/state classes (rc0, JSON strict-parses, RUN=1):
  missing deep parent auto-created; exactly-255B component;
  `é`×125 (255B); `x.py.json`; file literally named `.py`;
  spaces in name; symlink→nonexistent in-root target (write-
  through creates target JSON). **Overwrite semantics (state
  actual): no refuse-overwrite exists** — an existing writable
  in-root `.json` report path is overwritten after the run
  (scratch sentinel B37; the SUITERUN4 report name was never
  targeted by this lane, per caps).
- Tiny integrity (C01–C08): skip+`test-accfix1`+report rc0 with
  `skip_snapshot=true`, `skipped_snapshot` == live recount,
  suite-report (sha `1d287e8f…`) `--json` parses rc0; plain
  mirror rc0 (`skip_snapshot=false`, `[]`, no summary key);
  skip-union (`--only test-accfix1 --only test-push`) runs only
  accfix1; `--timeout 1` on accfix1 → `TIMEOUT rc=1` (1.134s);
  cwd=scratch rc0; `PATH=""` + statusrc1 rc0.

## Counts

Pre-fix runner violations: 5 cases / 1 class (above). Post-fix
rerun same seed: 183 cases, violations=0 (FUZZFIX37-AUDIT.md).
