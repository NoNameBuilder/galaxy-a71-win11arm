# HEALTH22-AUDIT — harness health snapshot #22 (guide36, guide34, photoform4, outcome3, health21, push88, status12, release12, hangsynth14, guide37, fd12build, triage2 ABSENT-SKIP, safety1 substitute; 11 of 12 listed present at pre-run, no other ABSENT-SKIP)

Lane HEALTH22 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential, one run each;
scratch only `tmp/phase-health22/`, removed at end). Evidence:
`logs/phase-health22-*.log`, never staged by this lane.

Read first: `TRIAGE2-AUDIT.md` — OBSOLETE-BY-DESIGN set
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` is EXPECTED rc1 by
design (snapshot-census harnesses whose pending-build pins the GUIDE36
fold-in intentionally flipped); health sweeps must classify them
OBSOLETE-BY-DESIGN, not FAIL-STATE-regression. They are excluded/not run
here (see Excluded) and contribute 0 to the executed counts below.

## HEAD (start/end, landing noted)

- HEAD start: `f50df086f2993c50c8ab26fca62e0d833c62973a`
  (`logs/phase-health22-head-start.log`, 2026-12-12T01:46:33+02:00;
  same SHA at pre-run, `logs/phase-health22-prerun.log`)
- HEAD end: `3e27fd582091cb146f951722faacf58194908477`
  (`logs/phase-health22-head-end.log`, 2026-12-12T01:47:12+02:00)
- Landing-vs-runs: HEAD changed between pre-run (01:46:33,
  `f50df086f2993c50c8ab26fca62e0d833c62973a`) and the first run
  (01:46:45): every executed run (11 listed present + 1 substitute = 12
  runs, 01:46:45–01:46:47) appends
  `HEAD-at-end=3e27fd582091cb146f951722faacf58194908477`, stable through
  the end capture. This is consistent with a PUSH89-era landing in that
  window (PUSH89 files absent at pre-run/every run, see Excluded;
  identity beyond rev-parse not claimed here). No re-run after the
  landing (one run each, no retry >1); no harness failed on
  `remote==HEAD` (push88 PASSed its internal `remote-eq-HEAD` at
  `3e27fd582091cb146f951722faacf58194908477`), so TRANSIENT-RACE: 0.
  No timeout (rc 124) and no env error in any run: zero ENV.
- ABSENT-SKIP: `scripts/test-triage2.py` absent at pre-run, at its run
  turn, and at end captures (`logs/phase-health22-prerun.log`,
  `logs/phase-health22-test-triage2.py.log`,
  `logs/phase-health22-excluded-end.log`); `scripts/test-safety1.py`
  run once as the authorised substitute for that one absent slot.
  `scripts/test-health21.py` was ABSENT at this lane's first probe but
  PRESENT with `HEALTH21-AUDIT.md` at pre-run (01:46:33, see Excluded):
  run-list membership governs, run once below.

## Results (13 table rows: 12 listed incl. 1 ABSENT-SKIP + 1 substitute = 12 executed runs; fail asserts verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-guide36.py | 0 | (none) | logs/phase-health22-test-guide36.py.log |
| scripts/test-guide34.py | 0 | (none) | logs/phase-health22-test-guide34.py.log |
| scripts/test-photoform4.py | 0 | (none) | logs/phase-health22-test-photoform4.py.log |
| scripts/test-outcome3.py | 0 | (none) | logs/phase-health22-test-outcome3.py.log |
| scripts/test-health21.py | 0 | (none) | logs/phase-health22-test-health21.py.log |
| scripts/test-push88.py | 0 | (none) | logs/phase-health22-test-push88.py.log |
| scripts/test-status12.py | 1 | `FAIL missing source token 'RELEASE12-ABSENT-G3-CARRIED' in acpi/HANGSYNTH14-AUDIT.md`; `RESULT FAIL (1 fails)` | logs/phase-health22-test-status12.py.log |
| scripts/test-release12.py | 0 | (none) | logs/phase-health22-test-release12.py.log |
| scripts/test-hangsynth14.py | 0 | (none) | logs/phase-health22-test-hangsynth14.py.log |
| scripts/test-guide37.py | 0 | (none) | logs/phase-health22-test-guide37.py.log |
| scripts/test-fd12build.py | 0 | (none) | logs/phase-health22-test-fd12build.py.log |
| scripts/test-triage2.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-triage2.py` absent at pre-run `ls`/`ls` at run turn (no such file); substituted `scripts/test-safety1.py` run once below | (none — absent, not run; turn log logs/phase-health22-test-triage2.py.log) |
| scripts/test-safety1.py (substitute for test-triage2.py) | 1 | `FAIL census total 198 :: total=200`; `FAIL census per-file 81/17/83/7/10 :: per_file={'TEST-GUIDE.md': 82, 'PHONE-READY.md': 17, 'BISECT-PROTOCOL.md': 84, 'STOCK-READY.md': 7, 'PHOTO-INTAKE.md': 10}`; `FAIL SHAFIX34 census token 'Census total: 200 lines'`; `FAIL SHAFIX34 census token 'SAFE-CONSISTENT: 200'`; `FAIL SHAFIX34 census token '**NONE.** Coverage: all 200 censused lines'`; `FAIL SHAFIX34 census token 'TEST-GUIDE.md: 82 token lines'`; `FAIL SHAFIX34 census token 'BISECT-PROTOCOL.md: 84 token lines'`; `FAIL expected verdict split 198/0/0 :: safe=200 amb=0`; `RESULT FAIL: 8 failure(s), 43 checks` | logs/phase-health22-test-safety1.py.log |

Per-log overall lines: guide36 `RESULT passes=28 fails=0`; guide34
`RESULT passes=21 fails=0`; photoform4 `RESULT PASS`; outcome3
`RESULT PASS`; health21 `PASS`; push88 `OVERALL PASS (0 fail)`
(including `remote-eq-HEAD` PASS at
`3e27fd582091cb146f951722faacf58194908477`); status12
`RESULT FAIL (1 fails)`; release12 `RESULT PASS`; hangsynth14
`RESULT PASS`; guide37 `RESULT passes=24 fails=0`; fd12build
`RESULT PASS`; safety1 (substitute)
`RESULT FAIL: 8 failure(s), 43 checks`. Each executed log ends with
its `rc=` line and the HEAD SHA observed at log-append time
(`3e27fd582091cb146f951722faacf58194908477` for all 12 executed runs).

FAIL classification:

- `scripts/test-status12.py` — FAIL-STATE (rc 1, deterministic): sole
  fail `FAIL missing source token 'RELEASE12-ABSENT-G3-CARRIED' in
  acpi/HANGSYNTH14-AUDIT.md` (`RESULT FAIL (1 fails)`). The token is
  required by `scripts/test-status12.py:30,107` and occurs only in the
  harness itself and in `STATUS12-AUDIT.md` historical text; a live
  `grep` at lane end found no occurrence in
  `acpi/HANGSYNTH14-AUDIT.md`. All other status12 checks passed in-log
  (live SIZE/listdir lines printed, no timeout/env error, HEAD stable
  at `3e27fd582091cb146f951722faacf58194908477` all runs) — a live-doc
  token mismatch, not a race and not the HEAD landing.
- `scripts/test-safety1.py` (substitute row) — FAIL-STATE (rc 1, live
  census pins): the eight fails above, verbatim identical to its
  HEALTH21 direct row. The harness pins the SHAFIX34 census (total
  198, per-file 81/17/83/7/10); the live census is total 200
  (TEST-GUIDE.md 82, BISECT-PROTOCOL.md 84, others unchanged), so the
  pinned total/per-file/verdict-split tokens fail deterministically.
  No timeout, no env error.

## Deliberately excluded (not run, state at pre-run / end capture)

- STATUS13 — in flight: `scripts/test-status13.py` ABSENT at pre-run and
  at end captures; `STATUS13-AUDIT.md` ABSENT at pre-run/every run,
  PRESENT (19548 B, mtime 01:47) at the second end capture
  (`logs/phase-health22-excluded-end.log`). Excluded, not run.
- PITGATE1 — in flight: `scripts/test-pitgate1.py`/`PITGATE1-AUDIT.md`
  ABSENT at pre-run; both PRESENT (3779 B / 14146 B, mtime 01:46) at the
  second end capture. Excluded, not run.
- ASSETS8 — `ASSETS8-AUDIT.md` PRESENT (7517 B) and
  `scripts/test-assets8.py` PRESENT (7579 B) at pre-run and end capture;
  in-flight per lane instruction, excluded, not run.
- PUSH89 — in flight: `PUSH89-AUDIT.md` and `scripts/test-push89.py`
  ABSENT at pre-run and at every run; both PRESENT (4856 B / 7910 B,
  mtime 01:46–01:47) at the second end capture; HEAD landing
  `f50df086f2993c50c8ab26fca62e0d833c62973a` →
  `3e27fd582091cb146f951722faacf58194908477` noted above. Excluded, not run.
- HEALTH21 — in flight per lane instruction, but landed before this
  lane's pre-run: `HEALTH21-AUDIT.md` PRESENT (10441 B at pre-run,
  growing to 10894 B by the second end capture as its lane finished)
  and `scripts/test-health21.py` PRESENT (2241 B) at pre-run; in the run
  list, run once above (PASS rc0, validates HEALTH21-AUDIT.md as of its
  run). No result claimed for its post-run edits.
- HANGSYNTH15 — in flight: `scripts/test-hangsynth15.py` and
  `HANGSYNTH15-AUDIT.md` ABSENT at pre-run and end captures. Excluded,
  not run.
- OBSOLETE-BY-DESIGN set (per TRIAGE2-AUDIT, EXPECTED rc1 by design —
  classify OBSOLETE-BY-DESIGN, not FAIL-STATE-regression):
  `scripts/test-guide35.py`, `scripts/test-outcome4.py`,
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — all PRESENT at
  pre-run and end capture; not run in this lane, no result claimed,
  counted OBSOLETE-BY-DESIGN: 0 in the executed table (excluded rows
  are not executed rows).
- `scripts/test-push57.py`, `scripts/test-push58.py` — PRESENT but
  obsolete (prior sweeps); not run in this lane, no result claimed.

## Summary counts

- PASS: 10
- FAIL-STATE: 2
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 1
- TOTAL: 13

TOTAL 13 = 12 executed runs (11 listed present + substitute
`scripts/test-safety1.py`, run once for the one absent slot) + 1
ABSENT-SKIP (`scripts/test-triage2.py`). PASS 10 + FAIL-STATE 2 +
OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 + ENV 0 + ABSENT 1 = 13.

FAIL harnesses (2): scripts/test-status12.py, scripts/test-safety1.py

## Delta vs HEALTH20/21 (guide36 race→TRIAGE2-fixed PASS hypothesis vs actual)

HEALTH20 was 6 PASS / 5 FAIL-STATE / 1 TRANSIENT-RACE / 0 ENV /
0 ABSENT of 12 rows (12 executed; FAILs: `test-guide36.py`
TRANSIENT-RACE sole `FAIL outcome-o1-decision26`,
`test-release10.py`, `test-guide35.py`, `test-outcome4.py`,
`test-photoform4.py`, `test-specx2.py`). HEALTH21 was 11 PASS /
1 FAIL-STATE / 0 TRANSIENT-RACE / 0 ENV / 0 ABSENT of 12 rows
(12 executed; FAIL: `test-safety1.py`). HEALTH22 is 10 PASS /
2 FAIL-STATE / 0 OBSOLETE-BY-DESIGN / 0 TRANSIENT-RACE / 0 ENV /
1 ABSENT of 13 rows (12 executed). Counts not directly comparable
across sweeps because name sets differ; overlaps:

- `test-guide36.py` — hypothesis CONFIRMED: TRANSIENT-RACE rc1 in
  HEALTH20 (sole fail `outcome-o1-decision26`, `passes=27 fails=1`;
  GUIDE37 R27/`DECISION-ROWS: 27` edit superseded the pin mid-flight)
  → TRIAGE2 fix (`outcome-o1-decision27`) → PASS rc0 in HEALTH21
  (`passes=28 fails=0`) → PASS rc0 here again (`passes=28 fails=0`,
  `outcome-o1-decision27` PASS). Race→fixed PASS holds, second sweep.
- `test-guide34.py` / `test-photoform4.py` — TRIAGE2 LIVE-GUARD fixes
  (guide34 `bisect-present-preserved`/`outcome-r26-present-preserved`,
  photoform4 present/sha tokens): photoform4 was FAIL-STATE rc1 in
  HEALTH20 (`RESULT FAIL: 2 checks failed`), guide34 not a HEALTH20/21
  row; both PASS rc0 here (`passes=21 fails=0` / `RESULT PASS`),
  confirming the TRIAGE2 dispositions.
- `test-outcome3.py` — PASS rc0 in HEALTH21 → PASS rc0 here (hold,
  `RESULT PASS`).
- `test-guide37.py` — PASS rc0 in HEALTH21 (`passes=24 fails=0`) →
  PASS rc0 here (hold, same line).
- `test-fd12build.py` — PASS rc0 in HEALTH20 and HEALTH21 → PASS rc0
  here (hold, `RESULT PASS`).
- `test-safety1.py` — FAIL-STATE rc1 direct row in HEALTH21 (8 census
  fails) → FAIL-STATE rc1 here as substitute row, same eight fails
  verbatim (hold; pinned 198 vs live 200). Not a new regression.
- `test-health21.py` — new in this sweep: PASS rc0 (`PASS`), validates
  HEALTH21-AUDIT.md (11 PASS / 1 FAIL-STATE at HEAD
  `f50df086f2993c50c8ab26fca62e0d833c62973a`).
- New vs HEALTH20/21 executed sets: `test-push88.py` PASS rc0
  (`OVERALL PASS (0 fail)`, `remote-eq-HEAD` at new HEAD
  `3e27fd582091cb146f951722faacf58194908477`); `test-release12.py`
  PASS rc0, `test-hangsynth14.py` PASS rc0 (both excluded/in-flight in
  HEALTH21, first own executions here); `test-status12.py` FAIL-STATE
  rc1 here (sole fail above; excluded/in-flight in HEALTH21);
  `test-triage2.py` ABSENT-SKIP here (1 absent slot; TRIAGE2-AUDIT.md
  itself present, its harness never landed in this window — safety1
  substitute FAIL above).
- `test-guide35.py`/`test-outcome4.py`/`test-specx2.py` — FAIL-STATE
  rc1 rows in HEALTH20 → reclassified OBSOLETE-BY-DESIGN per TRIAGE2
  and excluded here (plus `test-guide33.py`, same set): no executed
  result this sweep, so no flip-back/regression claim; expected rc1
  by design if run.

## Harness

- `scripts/test-health22.py` (stdlib): asserts the count tokens
  (`PASS: 10`, `FAIL-STATE: 2`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 1`, `TOTAL: 13`), both HEAD
  SHAs (`f50df086f2993c50c8ab26fca62e0d833c62973a` at start/pre-run,
  `3e27fd582091cb146f951722faacf58194908477` at every run/end), the
  `ABSENT-SKIP` and `OBSOLETE-BY-DESIGN` tokens, the
  `FAIL harnesses (2): ...` line, every one of the 13 table harness
  names, each FAIL harness name (test-status12.py, test-safety1.py),
  and each obsolete-set name (test-guide35.py, test-outcome4.py,
  test-specx2.py, test-guide33.py). Optional path arg validates that
  file instead. → PASS rc0 (logs/phase-health22-harness.log).
- Seed: copy of this audit in `tmp/phase-health22/` with count token
  flipped (`PASS: 10` → `PASS: 9`) → FAIL rc1
  (logs/phase-health22-seed.log).
- Post-cleanup rerun: PASS rc0
  (logs/phase-health22-harness-postcleanup.log).

## Cleanup

Scratch `tmp/phase-health22/` removed at lane end, verified absent
(`logs/phase-health22-cleanup.log`). Deliverables only:
`HEALTH22-AUDIT.md`, `scripts/test-health22.py`,
`logs/phase-health22-*.log`.
