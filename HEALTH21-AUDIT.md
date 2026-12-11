# HEALTH21-AUDIT — harness health snapshot #21 (outcome3, guide37, release10, guide36, push87, health20, hangsynth13, status11, guide22, guide23, fd12build, safety1; all 12 present, no ABSENT-SKIP)

Lane HEALTH21 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential, one run each;
scratch only `tmp/phase-health21/`, removed at end). Evidence:
`logs/phase-health21-*.log`, never staged by this lane.

## HEAD (start/end, landing noted)

- HEAD start: `f50df086f2993c50c8ab26fca62e0d833c62973a`
  (`logs/phase-health21-head-start.log`, 2026-12-12T01:45:53+02:00)
- HEAD end: `f50df086f2993c50c8ab26fca62e0d833c62973a`
  (`logs/phase-health21-head-end.log`, 2026-12-12T01:46:07+02:00)
- No HEAD landing during the 12 runs: every per-harness log appends
  `HEAD-at-end=f50df086f2993c50c8ab26fca62e0d833c62973a` with timestamps
  2026-12-12T01:45:53+02:00 to 01:45:55+02:00. PUSH88 audit appeared on
  disk after the runs (01:45:58, see Excluded) and HEAD was unchanged
  at the 01:46:07 end capture; the PUSH88 landing itself
  (`3e27fd582091cb146f951722faacf58194908477`, "work: shafix42 outcome3
  fix, health19, release12 chain-present, push88 record") landed after
  that capture and was first observed at the 01:46:36 cleanup capture
  (`logs/phase-health21-cleanup.log`,
  `logs/phase-health21-head-final.log`); no re-run after that landing
  (one run each, no retry >1). No timeout (rc 124) and no env error in any run: zero
  ENV. All 12 listed harnesses PRESENT at pre-run check
  (`logs/phase-health21-prerun.log`): zero ABSENT-SKIP, no
  `scripts/test-stockready.py` substitute needed or run.

## TRIAGE2 state at run time (race note)

- TRIAGE2 in flight at pre-run and at every run (per-log `stat`/`ls`
  appends): `TRIAGE2-AUDIT.md` and `scripts/test-triage2.py` ABSENT at
  pre-run (01:45:50) and in every per-log append; the guide36-era
  harnesses it edits were modified and stable throughout:
  `scripts/test-guide36.py` 5626 B mtime 01:45:25 (` M` in git status),
  `scripts/test-outcome3.py` 3234 B mtime 01:45:02 (` M`); pre/post
  `stat` identical in all 12 per-harness logs.
- The guide36 edit (git diff, `logs/phase-health21-prerun.log` stat):
  `outcome-o1-decision26` (`DECISION-ROWS: 26`) →
  `outcome-o1-decision27` (`DECISION-ROWS: 27`, comment: GUIDE37 R27
  bumped live count 26->27). The outcome3 edit likewise bumps
  `DECISION-ROWS: 26` → `27`. Both edits landed before the runs
  (01:45:02/01:45:25 < first run 01:45:53) and did not change during
  them, so guide36 PASS is deterministic on the run-time state, not a
  race: no guide36 FAIL to classify, TRANSIENT-RACE: 0.
- After the runs: `TRIAGE2-AUDIT.md` appeared (8618 B, mtime 01:46:00,
  `logs/phase-health21-triage2-end.log`); `scripts/test-triage2.py`
  still ABSENT at that capture. TRIAGE2 excluded, not run in this lane.

## Results (12 table rows: 12 executed runs, no ABSENT-SKIP; fail asserts verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-outcome3.py | 0 | (none) | logs/phase-health21-test-outcome3.py.log |
| scripts/test-guide37.py | 0 | (none) | logs/phase-health21-test-guide37.py.log |
| scripts/test-release10.py | 0 | (none) | logs/phase-health21-test-release10.py.log |
| scripts/test-guide36.py | 0 | (none) | logs/phase-health21-test-guide36.py.log |
| scripts/test-push87.py | 0 | (none) | logs/phase-health21-test-push87.py.log |
| scripts/test-health20.py | 0 | (none) | logs/phase-health21-test-health20.py.log |
| scripts/test-hangsynth13.py | 0 | (none) | logs/phase-health21-test-hangsynth13.py.log |
| scripts/test-status11.py | 0 | (none) | logs/phase-health21-test-status11.py.log |
| scripts/test-guide22.py | 0 | (none) | logs/phase-health21-test-guide22.py.log |
| scripts/test-guide23.py | 0 | (none) | logs/phase-health21-test-guide23.py.log |
| scripts/test-fd12build.py | 0 | (none) | logs/phase-health21-test-fd12build.py.log |
| scripts/test-safety1.py | 1 | `FAIL census total 198 :: total=200`; `FAIL census per-file 81/17/83/7/10 :: per_file={'TEST-GUIDE.md': 82, 'PHONE-READY.md': 17, 'BISECT-PROTOCOL.md': 84, 'STOCK-READY.md': 7, 'PHOTO-INTAKE.md': 10}`; `FAIL SHAFIX34 census token 'Census total: 200 lines'`; `FAIL SHAFIX34 census token 'SAFE-CONSISTENT: 200'`; `FAIL SHAFIX34 census token '**NONE.** Coverage: all 200 censused lines'`; `FAIL SHAFIX34 census token 'TEST-GUIDE.md: 82 token lines'`; `FAIL SHAFIX34 census token 'BISECT-PROTOCOL.md: 84 token lines'`; `FAIL expected verdict split 198/0/0 :: safe=200 amb=0`; `RESULT FAIL: 8 failure(s), 43 checks` | logs/phase-health21-test-safety1.py.log |

Per-log overall lines: outcome3 `RESULT PASS`; guide37
`RESULT passes=24 fails=0`; release10 `RESULT PASS`; guide36
`RESULT passes=28 fails=0`; push87 `OVERALL PASS (0 fail)` (including
`remote-eq-HEAD` PASS at
`f50df086f2993c50c8ab26fca62e0d833c62973a`); health20 `PASS`;
hangsynth13 `RESULT PASS`; status11 `RESULT PASS`; guide22
`RESULT passes=38 fails=0`; guide23 `RESULT passes=47 fails=0`;
fd12build `RESULT PASS`; safety1 `RESULT FAIL: 8 failure(s), 43 checks`.
Each log ends with its `rc=` line, the HEAD SHA observed at
log-append time (`f50df086f2993c50c8ab26fca62e0d833c62973a` for all
12 runs), and the TRIAGE2/guide36-era `stat`/`ls` appends.

FAIL classification:

- `scripts/test-safety1.py` — FAIL-STATE (rc 1, live census pins): the
  eight fails above. The harness pins the SHAFIX34 census (total 198,
  per-file 81/17/83/7/10); the live census at run time is total 200
  (TEST-GUIDE.md 82, BISECT-PROTOCOL.md 84, others unchanged), so the
  pinned total/per-file/verdict-split tokens fail deterministically.
  No timeout, no env error, and the guide36/outcome3 TRIAGE2-era
  harnesses were stable (see TRIAGE2 section); this is live-doc census
  drift vs the pinned 198-line census, not a race observed in-log.

## Deliberately excluded (not run, state at pre-run / end capture)

- TRIAGE2 — in flight: `TRIAGE2-AUDIT.md`/`scripts/test-triage2.py`
  ABSENT at pre-run and at every run; `TRIAGE2-AUDIT.md` appeared after
  the runs (mtime 01:46:00, 8618 B), `scripts/test-triage2.py` still
  ABSENT at end capture (`logs/phase-health21-triage2-end.log`).
  Excluded, not run, no result claimed.
- STATUS12 — `STATUS12-AUDIT.md` PRESENT (19387 B, mtime 01:45:20) and
  `scripts/test-status12.py` PRESENT (10044 B, mtime 01:45:34) at end
  capture; in-flight per lane instruction, excluded, not run.
- HANGSYNTH14 — `acpi/HANGSYNTH14-AUDIT.md` PRESENT (24858 B, mtime
  01:45:55) and `scripts/test-hangsynth14.py` PRESENT (12093 B, mtime
  01:46:00, after the runs) at end capture; in-flight, excluded, not run.
- RELEASE12 — `RELEASE12-AUDIT.md` PRESENT (22431 B, mtime 01:44:48)
  and `scripts/test-release12.py` PRESENT (15189 B, mtime 01:45:10) at
  end capture; in-flight, excluded, not run.
- ASSETS8 — `ASSETS8-AUDIT.md` and `scripts/test-assets8.py` ABSENT at
  pre-run and at end capture; in-flight per lane instruction, excluded,
  not run.
- PUSH88 — `scripts/test-push88.py` PRESENT (8133 B, mtime 01:45:40) at
  pre-run; `PUSH88-AUDIT.md` ABSENT at pre-run, appeared after the runs
  (5139 B, mtime 01:45:58); HEAD unchanged at
  `f50df086f2993c50c8ab26fca62e0d833c62973a` at end capture
  (`logs/phase-health21-excluded-end.log`); its commit landed after that
  capture (see HEAD section). Excluded, not run.
- `scripts/test-push57.py`, `scripts/test-push58.py` — PRESENT but
  obsolete (prior sweeps); not run in this lane, no result claimed.

## Summary counts

- PASS: 11
- FAIL-STATE: 1
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 0
- TOTAL: 12

TOTAL 12 = 12 executed runs (all 12 listed present at pre-run; zero
ABSENT-SKIP; no `scripts/test-stockready.py` substitute run). PASS 11 +
FAIL-STATE 1 + TRANSIENT-RACE 0 + ENV 0 + ABSENT 0 = 12.

FAIL harnesses (1): scripts/test-safety1.py

## Delta vs HEALTH20

HEALTH20 was 6 PASS / 5 FAIL-STATE / 1 TRANSIENT-RACE / 0 ENV /
0 ABSENT of 12 rows (12 executed; FAILs: `test-guide36.py`,
`test-release10.py`, `test-guide35.py`, `test-outcome4.py`,
`test-photoform4.py`, `test-specx2.py`). HEALTH21 is 11 PASS /
1 FAIL-STATE / 0 TRANSIENT-RACE / 0 ENV / 0 ABSENT of 12 rows
(12 executed; FAIL: `test-safety1.py`). Counts not directly comparable
across sweeps because name sets differ; overlaps:

- `test-guide36.py` — TRANSIENT-RACE rc1 in HEALTH20 (sole fail
  `outcome-o1-decision26`, `RESULT passes=27 fails=1`; GUIDE37
  R27/`DECISION-ROWS: 27` edit superseded the pin mid-flight) →
  PASS rc0 here (`RESULT passes=28 fails=0`, `outcome-o1-decision27`):
  the TRIAGE2-era guide36 edit at 01:45:25 landed before the runs and
  was stable in every per-log append. Race resolved.
- `test-release10.py` — FAIL-STATE rc1 in HEALTH20 (2 fails: L5
  no-fd12-named + FD12BUILD-AUDIT ABSENT snapshot) → PASS rc0 here
  (`RESULT PASS`). Confirms the SHAFIX41-fixed expectation.
- `test-guide22.py` / `test-guide23.py` — PASS rc0 in both sweeps
  (holds: `passes=38 fails=0` / `passes=47 fails=0`).
- `test-fd12build.py` — PASS rc0 `RESULT PASS` in both sweeps (hold).
- `test-guide37.py` — in flight/absent in HEALTH20 (excluded, audit
  never landed in that window; harness appeared after its runs) →
  present PASS rc0 here (`passes=24 fails=0`, first own execution in
  this sweep series).
- `test-safety1.py` — not a numbered HEALTH20 row (named only as the
  ABSENT-SKIP substitute, not needed/run there) → direct FAIL-STATE
  rc1 here (run-time 200-line census vs pinned 198; see classification).
  Sole FAIL of this sweep.
- New this sweep (no HEALTH20 row): `test-outcome3.py` PASS,
  `test-push87.py` PASS (`OVERALL PASS (0 fail)` at HEAD
  `f50df086f2993c50c8ab26fca62e0d833c62973a`), `test-health20.py` PASS
  (validates HEALTH20-AUDIT.md), `test-hangsynth13.py` PASS,
  `test-status11.py` PASS.

## Harness

- `scripts/test-health21.py` (stdlib): asserts the count tokens
  (`PASS: 11`, `FAIL-STATE: 1`, `TRANSIENT-RACE: 0`, `ENV: 0`,
  `ABSENT: 0`, `TOTAL: 12`), the HEAD SHA
  (`f50df086f2993c50c8ab26fca62e0d833c62973a` at start/every run; PUSH88
  landing `3e27fd582091cb146f951722faacf58194908477` after the runs),
  the `ABSENT-SKIP` token, the `FAIL harnesses (1): ...` line, every
  one of the 12 table harness names, and each FAIL harness name
  (test-safety1.py). Optional path arg validates that file instead.
  → PASS rc0 (logs/phase-health21-harness.log).
- Seed: copy of this audit in `tmp/phase-health21/` with count token
  flipped (`PASS: 11` → `PASS: 10`) → FAIL rc1
  (logs/phase-health21-seed.log).
- Post-cleanup rerun: PASS rc0
  (logs/phase-health21-harness-postcleanup.log).

## Cleanup

Scratch `tmp/phase-health21/` removed at lane end, verified absent
(`logs/phase-health21-cleanup.log`). Deliverables only:
`HEALTH21-AUDIT.md`, `scripts/test-health21.py`, `logs/phase-health21-*.log`.
