# HEALTH9-AUDIT — harness health snapshot #9 (feedrestore4, feedhash, tmprm1, shafix31 ABSENT-SKIP→triage1 substitute, health6, health7, push72, push73, guide28, runbook5, pitparse4, pitparse5)

Lane HEALTH9 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential, one run each;
scratch only `tmp/phase-health9/`, removed at end). Evidence:
`logs/phase-health9-*.log`, never staged by this lane.

## HEAD (start/end, landing noted)

- HEAD start: `2e0f16eafe1389e96840382ed7554c31eccbd681`
  (`logs/phase-health9-head-start.log`, 2026-12-12T01:20:45+02:00)
- HEAD end: `75489cfd59bcef1c8ba4b6279cdfa7fda0392e7c`
  (`logs/phase-health9-head-end.log`)
- Landing-vs-runs: PUSH74 may land mid-lane (noted); the landing that
  occurred mid-lane was PUSH73 (`75489cf work: protocol gate+G lines,
  stock-ready gates, triage1, tmp cleanups, feedrestore4+feedhash,
  push73 record`, parent `2e0f16eafe1389e96840382ed7554c31eccbd681`).
  Pre-landing runs (trailing log SHA `2e0f16ea...`): feedrestore4,
  feedhash, tmprm1, triage1 substitute, health6, health7. Landing
  observed during/just after the push72 run (its internal lines record
  `HEAD=2e0f16ea...`, its trailing log SHA is `75489cf...`) and before
  push73/guide28/runbook5/pitparse4/pitparse5 (trailing `75489cf...`).
  push73 failed `remote-eq-HEAD` (remote still `2e0f16ea...`) — a
  landing-race sub-assert — but push73 also failed
  `excluded-absent-tree`, so it is not `remote==HEAD`-only and does not
  qualify as TRANSIENT (HEALTH2 rule); neither push harness was rerun
  (one run each, no retry >1): zero TRANSIENT, zero reruns. No timeout
  (rc 124) and no env error in any run: zero ENV.

## Results (13 table rows: 12 executed runs incl. 1 substitute + 1 ABSENT-SKIP; fail asserts verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-feedrestore4.py | 0 | (none) | logs/phase-health9-test-feedrestore4.py.log |
| scripts/test-feedhash.py | 0 | (none) | logs/phase-health9-test-feedhash.py.log |
| scripts/test-tmprm1.py | 0 | (none) | logs/phase-health9-test-tmprm1.py.log |
| scripts/test-shafix31.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-shafix31.py` absent at `ls scripts` pre-run (no such file); substituted `scripts/test-triage1.py` present | (none — absent, not run) |
| scripts/test-triage1.py (substitute for test-shafix31.py) | 0 | (none) | logs/phase-health9-test-triage1.py.log |
| scripts/test-health6.py | 0 | (none) | logs/phase-health9-test-health6.py.log |
| scripts/test-health7.py | 0 | (none) | logs/phase-health9-test-health7.py.log |
| scripts/test-push72.py | 1 | `FAIL excluded-absent-tree bad=['RELEASE3-AUDIT.md', 'SHAFIX30-AUDIT.md', 'STATUS2-AUDIT.md', 'scripts/test-release3.py', 'scripts/test-status2.py']`; `OVERALL FAIL (1 fail)` | logs/phase-health9-test-push72.py.log |
| scripts/test-push73.py | 1 | `FAIL excluded-absent-tree bad=['FEEDHASH-AUDIT.md', 'FEEDRESTORE4-AUDIT.md', 'GUIDE27-AUDIT.md', 'GUIDE30-AUDIT.md', 'GUIDE31-AUDIT.md', 'TMPIMAGE3-AUDIT.md', 'TMPRM2-AUDIT.md', 'TMPRM3-AUDIT.md', 'TRIAGE1-AUDIT.md', 'scripts/test-feedhash.py', 'scripts/test-feedrestore4.py', 'scripts/test-guide27.py', 'scripts/test-guide30.py', 'scripts/test-guide31.py', 'scripts/test-tmpimage3.py', 'scripts/test-tmprm2.py', 'scripts/test-tmprm3.py', 'scripts/test-triage1.py']`; `FAIL remote-eq-HEAD remote=2e0f16eafe1389e96840382ed7554c31eccbd681 HEAD=75489cfd59bcef1c8ba4b6279cdfa7fda0392e7c COMMIT=2e0f16eafe1389e96840382ed7554c31eccbd681`; `OVERALL FAIL (2 fail)` | logs/phase-health9-test-push73.py.log |
| scripts/test-guide28.py | 0 | (none) | logs/phase-health9-test-guide28.py.log |
| scripts/test-runbook5.py | 0 | (none) | logs/phase-health9-test-runbook5.py.log |
| scripts/test-pitparse4.py | 0 | (none) | logs/phase-health9-test-pitparse4.py.log |
| scripts/test-pitparse5.py | 0 | (none) | logs/phase-health9-test-pitparse5.py.log |

Per-log overall lines: feedrestore4 `RESULT PASS`; feedhash `RESULT
PASS`; tmprm1 `RESULT PASS 7/7`; triage1 (substitute) `OVERALL PASS (11
pushable, 2 hold, 0 revert-spec, 13 rows)`; health6 `PASS`; health7
`PASS`; push72 `OVERALL FAIL (1 fail)`; push73 `OVERALL FAIL (2 fail)`;
guide28 `RESULT passes=32 fails=0`; runbook5 `RESULT passes=11 fails=0`;
pitparse4 `RESULT PASS: 0 failure(s), 30 checks`; pitparse5 `RESULT
PASS: 0 failure(s), 26 checks`. Each log ends with its `rc=` line and
the HEAD SHA observed at log-append time.

FAIL classification:

- `scripts/test-push72.py` — FAIL-STATE (rc 1, deterministic stale
  tree pin): sole fail `excluded-absent-tree` bad list (RELEASE3/
  SHAFIX30/STATUS2 audits + test-release3/test-status2) is legitimately
  in the HEAD tree by run time (push72's successor `2e0f16ea...` =
  PUSH73-record parent committed them); its `remote-eq-HEAD` check
  PASSed internally at `2e0f16ea...`. Not transient, not env.
- `scripts/test-push73.py` — FAIL-STATE (rc 1, deterministic stale
  tree pin + landing-race sub-assert): `excluded-absent-tree` bad list
  (FEEDHASH/FEEDRESTORE4/GUIDE27/GUIDE30/GUIDE31/TMPIMAGE3/TMPRM2/
  TMPRM3/TRIAGE1 audits + harnesses) entered the HEAD tree via the
  mid-lane PUSH73 landing `75489cf...`; `remote-eq-HEAD` additionally
  failed because HEAD had just moved to `75489cf...` while remote was
  still `2e0f16ea...`. Not `remote==HEAD`-only, so not TRANSIENT and
  not rerun (a rerun would still fail `excluded-absent-tree`). Not env.

## Deliberately excluded (not run)

- `scripts/test-safety1.py`, `scripts/test-stockready.py` — SHAFIX32 in
  flight; not run in this lane, no result claimed.
- HEALTH8-era guide harnesses (`scripts/test-guide26.py`,
  `scripts/test-guide27.py`, `scripts/test-guide29.py`,
  `scripts/test-guide30.py`, `scripts/test-guide31.py`) — recent
  (just run PASS in HEALTH8); not run in this lane, no result claimed.
  (`test-guide28.py` was listed for HEALTH9 and was run.)
- `scripts/test-push57.py`, `scripts/test-push58.py` — obsolete;
  not run in this lane, no result claimed.
- In-flight lane harnesses `scripts/test-guide32.py`,
  `scripts/test-feeddecide.py`, `scripts/test-hangsynth8.py`,
  `scripts/test-feedrestore5.py` — in flight; not run in this lane,
  no result claimed.

## Summary counts

- PASS: 10
- FAIL-STATE: 2
- TRANSIENT: 0
- ENV: 0
- ABSENT: 1
- TOTAL: 13

TOTAL 13 = 12 executed runs (11 listed present + substitute
`scripts/test-triage1.py`) + 1 ABSENT-SKIP (`scripts/test-shafix31.py`,
ABSENT-SKIP token above). PASS 10 + FAIL-STATE 2 + TRANSIENT 0 + ENV 0
+ ABSENT 1 = 13.

FAIL harnesses (2): scripts/test-push72.py, scripts/test-push73.py.

## Delta vs HEALTH7 / HEALTH8 (overlapping)

HEALTH7 was 10 PASS / 2 FAIL-STATE of 12 (FAILs: `test-safety1.py`
stale census tokens, `test-tmpimage.py` stale live-state total -1).
HEALTH8 was 12 PASS / 0 FAIL-STATE of 12. HEALTH9 is 10 PASS /
2 FAIL-STATE / 1 ABSENT of 13 table rows (12 executed).

HEALTH7 run list: test-feedweb4.py, test-tmprm1.py, test-flashdry.py,
test-safety1.py, test-status1.py, test-release2.py, test-feedtoml.py,
test-feedtoml2.py, test-feedweb3.py, test-pitparse5.py,
test-diskguard.py, test-tmpimage.py.

HEALTH8 run list: test-guide26.py, test-guide27.py, test-guide28.py,
test-guide29.py, test-guide30.py, test-guide31.py, test-tmprm2.py,
test-tmprm3.py, test-tmpimage2.py, test-tmpimage3.py, test-triage1.py,
test-release4.py.

HEALTH9 run list (listed): test-feedrestore4.py, test-feedhash.py,
test-tmprm1.py, test-shafix31.py (ABSENT-SKIP), test-health6.py,
test-health7.py, test-push72.py, test-push73.py, test-guide28.py,
test-runbook5.py, test-pitparse4.py, test-pitparse5.py; executed
substitute: test-triage1.py.

Overlapping vs HEALTH7 (identical names): 2 — `test-tmprm1.py` (yes:
PASS rc0 in HEALTH7-set → PASS rc0 in HEALTH9, `RESULT PASS 7/7`, no
delta) and `test-pitparse5.py` (PASS rc0 → PASS rc0, `RESULT PASS: 0
failure(s), 26 checks` both sweeps, no delta).

Overlapping vs HEALTH8 (identical names): 2 — `test-guide28.py`
(PASS rc0 → PASS rc0, `RESULT passes=32 fails=0` both sweeps, no
delta) and `test-triage1.py` (PASS rc0 in HEALTH8 → PASS rc0 here as
the shafix31 substitute, `OVERALL PASS (11 pushable, 2 hold, 0
revert-spec, 13 rows)`, no delta).

All other HEALTH9 names are new vs HEALTH7/HEALTH8 identical-name sets
(push72/push73 first appear here as FAIL-STATE stale tree pins, the
expected fate of superseded push harnesses after successor landings;
feedrestore4/feedhash were HEALTH8-excluded in-flight, now PASS).
Overall counts are not directly comparable across sweeps because the
name sets differ: HEALTH7 10 PASS / 2 FAIL-STATE, HEALTH8 12 PASS /
0 FAIL-STATE, HEALTH9 10 PASS / 2 FAIL-STATE / 1 ABSENT (of 13 rows).

## Harness

- `scripts/test-health9.py` (stdlib): asserts the count tokens
  (`PASS: 10`, `FAIL-STATE: 2`, `TRANSIENT: 0`, `ENV: 0`, `ABSENT: 1`,
  `TOTAL: 13`), the HEAD SHAs (`2e0f16ea...`, `75489cf...`), the
  `ABSENT-SKIP` token, every one of the 13 table harness names, and
  each FAIL harness name (test-push72.py, test-push73.py). Optional
  path arg validates that file instead.
  → PASS rc0 (logs/phase-health9-harness.log).
- Seed: copy of this audit in `tmp/phase-health9/` with count token
  flipped → FAIL rc1 (logs/phase-health9-seed.log).
- Post-cleanup rerun: PASS rc0
  (logs/phase-health9-harness-postcleanup.log).

## Cleanup

Scratch `tmp/phase-health9/` removed at lane end, verified absent
(`logs/phase-health9-cleanup.log`). Deliverables only:
`HEALTH9-AUDIT.md`, `scripts/test-health9.py`, `logs/phase-health9-*.log`.
