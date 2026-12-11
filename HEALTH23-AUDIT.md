# HEALTH23-AUDIT — harness health snapshot #23 (safety1, status12, guide36, guide34, photoform4, triage2 ABSENT-SKIP, health22, push89, assets8, release12, outcome3, guide37, stockready substitute; 11 of 12 listed present at pre-run, 1 ABSENT-SKIP + substitute)

Lane HEALTH23 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential, one run each;
scratch only `tmp/phase-health23/`, removed at end). Evidence:
`logs/phase-health23-*.log`, never staged by this lane.

Read first: `TRIAGE2-AUDIT.md` — OBSOLETE-BY-DESIGN set
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` is EXPECTED rc1 by
design (snapshot-census harnesses whose pending-build pins the GUIDE36
fold-in intentionally flipped); health sweeps must classify them
OBSOLETE-BY-DESIGN, not FAIL-STATE-regression. They are excluded/not run
here (see Excluded) and contribute 0 to the executed counts below.

## HEAD (start/end, landing noted)

- HEAD start: `84870d99ac404bcda847639cff7d57cdd74061c6`
  (`logs/phase-health23-head-start.log`, 2026-12-12T01:48:39+02:00;
  same SHA at pre-run, `logs/phase-health23-prerun.log`)
- HEAD end: `84870d99ac404bcda847639cff7d57cdd74061c6`
  (`logs/phase-health23-head-end.log`, 2026-12-12T01:48:48+02:00)
- No HEAD landing during the runs: every executed run (11 listed present +
  1 substitute = 12 runs, 01:48:42–01:48:44) appends
  `HEAD-at-end=84870d99ac404bcda847639cff7d57cdd74061c6`, stable through
  the end capture (01:48:48). PUSH90 files were present at pre-run and end
  capture (see Excluded); its landing was first observed at the
  01:49:23 cleanup capture (`0953a546e20ed4baebbedf989f2e6b5441884bfb`,
  `logs/phase-health23-cleanup.log`), after the runs and after the end
  capture — consistent with PUSH90 landing in that window (identity
  beyond rev-parse not claimed here). No re-run after that landing (one
  run each, no retry >1); no harness
  failed on `remote==HEAD` (push89 PASSed its internal `remote-eq-HEAD` at
  `84870d99ac404bcda847639cff7d57cdd74061c6`), so TRANSIENT-RACE: 0.
  No timeout (rc 124) and no env error in any run: zero ENV.
- ABSENT-SKIP: `scripts/test-triage2.py` absent at pre-run, at its run
  turn, and at end captures (`logs/phase-health23-prerun.log`,
  `logs/phase-health23-test-triage2.py.log`,
  `logs/phase-health23-excluded-end.log`); `scripts/test-stockready.py`
  run once as the authorised substitute for that one absent slot.

## Results (13 table rows: 12 listed incl. 1 ABSENT-SKIP + 1 substitute = 12 executed runs; fail asserts verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-safety1.py | 0 | (none) | logs/phase-health23-test-safety1.py.log |
| scripts/test-status12.py | 1 | `FAIL missing source token 'RELEASE12-ABSENT-G3-CARRIED' in acpi/HANGSYNTH14-AUDIT.md`; `RESULT FAIL (1 fails)` | logs/phase-health23-test-status12.py.log |
| scripts/test-guide36.py | 0 | (none) | logs/phase-health23-test-guide36.py.log |
| scripts/test-guide34.py | 0 | (none) | logs/phase-health23-test-guide34.py.log |
| scripts/test-photoform4.py | 0 | (none) | logs/phase-health23-test-photoform4.py.log |
| scripts/test-triage2.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-triage2.py` absent at pre-run `ls`/`ls` at run turn (no such file); substituted `scripts/test-stockready.py` run once below | (none — absent, not run; turn log logs/phase-health23-test-triage2.py.log) |
| scripts/test-health22.py | 0 | (none) | logs/phase-health23-test-health22.py.log |
| scripts/test-push89.py | 0 | (none) | logs/phase-health23-test-push89.py.log |
| scripts/test-assets8.py | 0 | (none) | logs/phase-health23-test-assets8.py.log |
| scripts/test-release12.py | 0 | (none) | logs/phase-health23-test-release12.py.log |
| scripts/test-outcome3.py | 0 | (none) | logs/phase-health23-test-outcome3.py.log |
| scripts/test-guide37.py | 0 | (none) | logs/phase-health23-test-guide37.py.log |
| scripts/test-stockready.py (substitute for test-triage2.py) | 0 | (none) | logs/phase-health23-test-stockready.py.log |

Per-log overall lines: safety1 `RESULT PASS: 0 failure(s), 43 checks`;
status12 `RESULT FAIL (1 fails)`; guide36 `RESULT passes=28 fails=0`;
guide34 `RESULT passes=21 fails=0`; photoform4 `RESULT PASS`;
health22 `PASS`; push89 `OVERALL PASS (0 fail)` (including
`remote-eq-HEAD` PASS at `84870d99ac404bcda847639cff7d57cdd74061c6`);
assets8 `RESULT PASS 58/58`; release12 `RESULT PASS`; outcome3
`RESULT PASS`; guide37 `RESULT passes=24 fails=0`; stockready
(substitute) `PASS`. Each executed log ends with its `rc=` line and the
HEAD SHA observed at log-append time
(`84870d99ac404bcda847639cff7d57cdd74061c6` for all 12 executed runs).

FAIL classification:

- `scripts/test-status12.py` — FAIL-STATE (rc 1, deterministic): sole
  fail `FAIL missing source token 'RELEASE12-ABSENT-G3-CARRIED' in
  acpi/HANGSYNTH14-AUDIT.md` (`RESULT FAIL (1 fails)`), verbatim
  identical to HEALTH22. All other status12 checks passed in-log (live
  SIZE/listdir lines printed, no timeout/env error, HEAD stable at
  `84870d99ac404bcda847639cff7d57cdd74061c6` all runs) — a live-doc
  token mismatch, not a race. SHAFIX44 in flight (absent at pre-run/end,
  see Excluded): expectation was TBD, actual is still FAIL here.

## Deliberately excluded (not run, state at pre-run / end capture)

- STATUS14 — in flight: `scripts/test-status14.py`/`STATUS14-AUDIT.md`
  ABSENT at pre-run and at end captures. Excluded, not run.
- PITGATE1 — in flight: `scripts/test-pitgate1.py` (3779 B, mtime 01:46)
  and `PITGATE1-AUDIT.md` (14267 B, mtime 01:47) PRESENT at pre-run and
  end captures. Excluded, not run.
- HANGSYNTH15 — in flight: `scripts/test-hangsynth15.py` (13971 B, mtime
  01:48) and `acpi/HANGSYNTH15-AUDIT.md` (28368 B, mtime 01:48) PRESENT
  at pre-run and end captures. Excluded, not run.
- TMPIMAGE6 — in flight: `scripts/test-tmpimage6.py` (2346 B, mtime
  01:48) and `TMPIMAGE6-AUDIT.md` (10120 B, mtime 01:48) PRESENT at
  pre-run and end captures. Excluded, not run.
- PUSH90 — in flight: `scripts/test-push90.py` (8125 B, mtime 01:48) and
  `PUSH90-AUDIT.md` (5105 B, mtime 01:48) PRESENT at pre-run and end
  captures; HEAD unchanged
  `84870d99ac404bcda847639cff7d57cdd74061c6` start→end capture, then
  `0953a546e20ed4baebbedf989f2e6b5441884bfb` at the 01:49:23 cleanup
  capture (landing after the runs, see HEAD). Excluded, not run.
- SHAFIX44 — in flight: `scripts/test-shafix44.py`/`SHAFIX44-AUDIT.md`
  ABSENT at pre-run and at end captures. Excluded, not run; status12
  (its expected target) still FAILs above.
- OBSOLETE-BY-DESIGN set (per TRIAGE2-AUDIT, EXPECTED rc1 by design —
  classify OBSOLETE-BY-DESIGN, not FAIL-STATE-regression):
  `scripts/test-guide35.py`, `scripts/test-outcome4.py`,
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — all PRESENT at
  pre-run and end capture; not run in this lane, no result claimed,
  counted OBSOLETE-BY-DESIGN: 0 in the executed table (excluded rows
  are not executed rows).

## Summary counts

- PASS: 11
- FAIL-STATE: 1
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 1
- TOTAL: 13

TOTAL 13 = 12 executed runs (11 listed present + substitute
`scripts/test-stockready.py`, run once for the one absent slot) + 1
ABSENT-SKIP (`scripts/test-triage2.py`). PASS 11 + FAIL-STATE 1 +
OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 + ENV 0 + ABSENT 1 = 13.

FAIL harnesses (1): scripts/test-status12.py

## Delta vs HEALTH21/22 (safety1, status12 named expectations)

HEALTH21 was 11 PASS / 1 FAIL-STATE / 0 TRANSIENT-RACE / 0 ENV /
0 ABSENT of 12 rows (12 executed; FAIL: `test-safety1.py`). HEALTH22
was 10 PASS / 2 FAIL-STATE / 0 OBSOLETE-BY-DESIGN / 0 TRANSIENT-RACE /
0 ENV / 1 ABSENT of 13 rows (12 executed; FAILs: `test-status12.py`,
`test-safety1.py` as substitute). HEALTH23 is 11 PASS / 1 FAIL-STATE /
0 OBSOLETE-BY-DESIGN / 0 TRANSIENT-RACE / 0 ENV / 1 ABSENT of 13 rows
(12 executed). Counts not directly comparable across sweeps because
name sets differ; overlaps / named expectations:

- `test-safety1.py` — FAIL→SHAFIX43 expect PASS: CONFIRMED. FAIL-STATE
  rc1 in HEALTH21 direct row and HEALTH22 substitute row (8 census
  fails, pinned 198 vs live 200) → PASS rc0 here
  (`RESULT PASS: 0 failure(s), 43 checks`; harness now pins SHAFIX43
  census total 200, per-file 82/17/84/7/10, `PASS SHAFIX43-AUDIT.md
  present (superseding census)`). Sole HEALTH21 FAIL flipped to PASS.
- `test-status12.py` — FAIL→SHAFIX44 in flight expect TBD: actual
  still FAIL-STATE rc1 here, sole fail verbatim identical to HEALTH22
  (`FAIL missing source token 'RELEASE12-ABSENT-G3-CARRIED' in
  acpi/HANGSYNTH14-AUDIT.md`, `RESULT FAIL (1 fails)`); SHAFIX44
  harness/audit ABSENT at pre-run/end, so no fix landed in this window.
  Not a new regression — unchanged.
- `test-guide36.py` / `test-guide34.py` / `test-photoform4.py` /
  `test-outcome3.py` / `test-guide37.py` / `test-release12.py` — PASS
  rc0 in HEALTH22 → PASS rc0 here (holds: `passes=28 fails=0` /
  `passes=21 fails=0` / `RESULT PASS` / `RESULT PASS` /
  `passes=24 fails=0` / `RESULT PASS`).
- `test-health22.py` — new in this sweep: PASS rc0 (`PASS`), validates
  HEALTH22-AUDIT.md (10 PASS / 2 FAIL-STATE / 1 ABSENT at HEADs
  `f50df086f2993c50c8ab26fca62e0d833c62973a` →
  `3e27fd582091cb146f951722faacf58194908477`).
- `test-push89.py` — new vs HEALTH22 executed set (excluded/in-flight
  there, landed before its end capture): PASS rc0 here
  (`OVERALL PASS (0 fail)`, `remote-eq-HEAD` at new HEAD
  `84870d99ac404bcda847639cff7d57cdd74061c6`).
- New vs HEALTH22 executed set: `test-assets8.py` PASS rc0 here
  (`RESULT PASS 58/58`; excluded/in-flight in HEALTH22).
- `test-triage2.py` — ABSENT-SKIP again here (1 absent slot, same as
  HEALTH22; its harness never landed in this window) → substitute
  `scripts/test-stockready.py` PASS rc0 here (HEALTH22 substitute was
  safety1, FAIL there).
- `test-guide35.py`/`test-outcome4.py`/`test-specx2.py`/`test-guide33.py`
  — OBSOLETE-BY-DESIGN per TRIAGE2, excluded here as in HEALTH22: no
  executed result this sweep, so no flip-back/regression claim.

## Harness

- `scripts/test-health23.py` (stdlib): asserts the count tokens
  (`PASS: 11`, `FAIL-STATE: 1`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 1`, `TOTAL: 13`), the HEAD
  SHA (`84870d99ac404bcda847639cff7d57cdd74061c6` at start/every run/end),
  the `ABSENT-SKIP` and `OBSOLETE-BY-DESIGN` tokens, the
  `FAIL harnesses (1): scripts/test-status12.py` line, every one of the
  13 table harness names, each FAIL harness name (test-status12.py),
  and each obsolete-set name (test-guide35.py, test-outcome4.py,
  test-specx2.py, test-guide33.py). Optional path arg validates that
  file instead. → PASS rc0 (logs/phase-health23-harness.log).
- Seed: copy of this audit in `tmp/phase-health23/` with count token
  flipped (`PASS: 11` → `PASS: 10`) → FAIL rc1
  (logs/phase-health23-seed.log).
- Post-cleanup rerun: PASS rc0
  (logs/phase-health23-harness-postcleanup.log).

## Cleanup

Scratch `tmp/phase-health23/` removed at lane end, verified absent
(`logs/phase-health23-cleanup.log`). Deliverables only:
`HEALTH23-AUDIT.md`, `scripts/test-health23.py`,
`logs/phase-health23-*.log`.
