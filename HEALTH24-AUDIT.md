# HEALTH24-AUDIT — harness health snapshot #24 (status12, safety1, health23, push90, push91, pitgate1, tmpimage6, status13, triage2 ABSENT-SKIP, guide36, hangsynth15, release12, stockready substitute; 11 of 12 listed present at pre-run, 1 ABSENT-SKIP + substitute)

Lane HEALTH24 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential, one run each;
scratch only `tmp/phase-health24/`, removed at end). Evidence:
`logs/phase-health24-*.log`, never staged by this lane.

Read first: `TRIAGE2-AUDIT.md` — OBSOLETE-BY-DESIGN set
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` is EXPECTED rc1 by
design (snapshot-census harnesses whose pending-build pins the GUIDE36
fold-in intentionally flipped); health sweeps must classify them
OBSOLETE-BY-DESIGN, not FAIL-STATE-regression. They are excluded/not run
here (see Excluded) and contribute 0 to the executed counts below.

## HEAD (start/end, landing noted)

- HEAD start: `0953a546e20ed4baebbedf989f2e6b5441884bfb`
  (`logs/phase-health24-head-start.log`, 2026-12-12T01:49:45+02:00;
  same SHA at pre-run, `logs/phase-health24-prerun.log`)
- HEAD end: `0953a546e20ed4baebbedf989f2e6b5441884bfb`
  (`logs/phase-health24-head-end.log`, 2026-12-12T01:49:57+02:00)
- No HEAD landing during the runs: every executed run (11 listed present +
  1 substitute = 12 runs, 01:49:51–01:49:56) appends
  `HEAD-at-end=0953a546e20ed4baebbedf989f2e6b5441884bfb`, stable start→end.
  PUSH92 may land after this snapshot (noted per lane prompt; no PUSH92
  commit observed in start/end captures, identity beyond rev-parse not
  claimed). No re-run after any later landing (one run each, no retry
  >1); no harness failed on `remote==HEAD` (push90 and push91 both PASSed
  their internal `remote-eq-HEAD` at
  `0953a546e20ed4baebbedf989f2e6b5441884bfb`), so TRANSIENT-RACE: 0.
  No timeout (rc 124) and no env error in any run: zero ENV.
- ABSENT-SKIP: `scripts/test-triage2.py` absent at pre-run, at its run
  turn, and at end capture (`logs/phase-health24-prerun.log`,
  `logs/phase-health24-test-triage2.py.log`,
  `logs/phase-health24-excluded-end.log`); `scripts/test-stockready.py`
  run once as the authorised substitute for that one absent slot.

## Results (13 table rows: 12 listed incl. 1 ABSENT-SKIP + 1 substitute = 12 executed runs; fail asserts verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-status12.py | 0 | (none) | logs/phase-health24-test-status12.py.log |
| scripts/test-safety1.py | 1 | `FAIL census total 200 :: total=202`; `FAIL census per-file 82/17/84/7/10 :: per_file={'TEST-GUIDE.md': 84, 'PHONE-READY.md': 17, 'BISECT-PROTOCOL.md': 84, 'STOCK-READY.md': 7, 'PHOTO-INTAKE.md': 10}`; `FAIL SHAFIX43 census token 'Census total: 202 lines'`; `FAIL SHAFIX43 census token 'SAFE-CONSISTENT: 202'`; `FAIL SHAFIX43 census token '**NONE.** Coverage: all 202 censused lines'`; `FAIL SHAFIX43 census token 'TEST-GUIDE.md: 84 token lines'`; `FAIL expected verdict split 200/0/0 :: safe=202 amb=0`; `RESULT FAIL: 7 failure(s), 43 checks` | logs/phase-health24-test-safety1.py.log |
| scripts/test-health23.py | 0 | (none) | logs/phase-health24-test-health23.py.log |
| scripts/test-push90.py | 0 | (none) | logs/phase-health24-test-push90.py.log |
| scripts/test-push91.py | 0 | (none) | logs/phase-health24-test-push91.py.log |
| scripts/test-pitgate1.py | 0 | (none) | logs/phase-health24-test-pitgate1.py.log |
| scripts/test-tmpimage6.py | 0 | (none) | logs/phase-health24-test-tmpimage6.py.log |
| scripts/test-status13.py | 0 | (none) | logs/phase-health24-test-status13.py.log |
| scripts/test-triage2.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-triage2.py` absent at pre-run `ls`/`ls` at run turn (no such file); substituted `scripts/test-stockready.py` run once below | (none — absent, not run; turn log logs/phase-health24-test-triage2.py.log) |
| scripts/test-guide36.py | 0 | (none) | logs/phase-health24-test-guide36.py.log |
| scripts/test-hangsynth15.py | 0 | (none) | logs/phase-health24-test-hangsynth15.py.log |
| scripts/test-release12.py | 0 | (none) | logs/phase-health24-test-release12.py.log |
| scripts/test-stockready.py (substitute for test-triage2.py) | 0 | (none) | logs/phase-health24-test-stockready.py.log |

Per-log overall lines: status12 `RESULT PASS`; safety1
`RESULT FAIL: 7 failure(s), 43 checks`; health23 `PASS`; push90
`OVERALL PASS (0 fail)` (including `remote-eq-HEAD` PASS at
`0953a546e20ed4baebbedf989f2e6b5441884bfb`, COMMIT
`84870d99ac404bcda847639cff7d57cdd74061c6`); push91 `OVERALL PASS (0 fail)`
(including `remote-eq-HEAD` PASS at
`0953a546e20ed4baebbedf989f2e6b5441884bfb`, COMMIT
`0953a546e20ed4baebbedf989f2e6b5441884bfb`); pitgate1
`RESULT PASS: 0 failure(s), 22 checks`; tmpimage6
`PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0`;
status13 `RESULT PASS`; guide36 `RESULT passes=28 fails=0`;
hangsynth15 `RESULT PASS`; release12 `RESULT PASS`; stockready
(substitute) `PASS`. Each executed log ends with its `rc=` line and the
HEAD SHA observed at log-append time
(`0953a546e20ed4baebbedf989f2e6b5441884bfb` for all 12 executed runs).

FAIL classification:

- `scripts/test-safety1.py` — FAIL-STATE (rc 1, deterministic): 7 census
  fails verbatim in table above (`RESULT FAIL: 7 failure(s), 43 checks`).
  Live census is now 202 (TEST-GUIDE.md 84 token lines, was 82) vs pinned
  200/82-17-84-7-10; SHAFIX43 census tokens for 202 also missing from the
  pinned audit text the harness checks. All other safety1 checks passed
  in-log (no timeout/env error, HEAD stable) — a live-doc census drift,
  not a race. New FAIL vs HEALTH23 (was PASS there).

## Deliberately excluded (not run, state at pre-run / end capture)

- STATUS14 — in flight: `scripts/test-status14.py` (10356 B, mtime 01:49)
  and `STATUS14-AUDIT.md` (22824 B, mtime 01:49) PRESENT at pre-run and
  end captures. Excluded, not run.
- HANGSYNTH16 — in flight: `scripts/test-hangsynth16.py` ABSENT at
  pre-run and end captures; `acpi/HANGSYNTH16-AUDIT.md` (28408 B, mtime
  01:49) PRESENT. Excluded, not run.
- ASSETS9 — in flight: `scripts/test-assets9.py` ABSENT at pre-run and
  end captures; `ASSETS9-AUDIT.md` (7656 B, mtime 01:49) PRESENT.
  Excluded, not run.
- GUIDE38 — in flight: `scripts/test-guide38.py` (4619 B, mtime 01:49)
  PRESENT at end capture; `GUIDE38-AUDIT.md` ABSENT at end capture.
  Excluded, not run.
- SHAFIX44 — in flight: `scripts/test-shafix44.py` ABSENT at pre-run and
  end captures; `SHAFIX44-AUDIT.md` (3790 B, mtime 01:49) PRESENT.
  Excluded, not run; status12 (its expected target) PASSES above.
- PUSH91-landed — landed: `scripts/test-push91.py` (8044 B, mtime 01:49)
  and `PUSH91-AUDIT.md` (4965 B, mtime 01:49) PRESENT at pre-run and end
  captures; HEAD `0953a546e20ed4baebbedf989f2e6b5441884bfb` at push91 run
  (its COMMIT pin `0953a546e20ed4baebbedf989f2e6b5441884bfb`). Run here
  as listed (above), PASS.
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

FAIL harnesses (1): scripts/test-safety1.py

## Delta vs HEALTH23 (status12 named expectation; safety1, guide36, release12 overlaps)

HEALTH23 was 11 PASS / 1 FAIL-STATE / 0 OBSOLETE-BY-DESIGN /
0 TRANSIENT-RACE / 0 ENV / 1 ABSENT of 13 rows (12 executed; FAIL:
`test-status12.py`). HEALTH24 is 11 PASS / 1 FAIL-STATE /
0 OBSOLETE-BY-DESIGN / 0 TRANSIENT-RACE / 0 ENV / 1 ABSENT of 13 rows
(12 executed). Counts not directly comparable across sweeps because
name sets differ; overlaps / named expectations:

- `test-status12.py` — FAIL→SHAFIX44 expect TBD: actual PASS rc0 here
  (`RESULT PASS`). HEALTH23/22 sole fail
  `FAIL missing source token 'RELEASE12-ABSENT-G3-CARRIED' in
  acpi/HANGSYNTH14-AUDIT.md` is gone at run time (HANGSYNTH14 size live
  24858 in-log). SHAFIX44-AUDIT.md PRESENT (3790 B) and
  `scripts/test-shafix44.py` ABSENT at pre-run/end, so the flip is
  observed actual, not via a landed shafix44 harness run here. Sole
  HEALTH23 FAIL flipped to PASS.
- `test-safety1.py` — PASS→FAIL: PASS rc0 in HEALTH23
  (`RESULT PASS: 0 failure(s), 43 checks`, census 200) → FAIL-STATE rc1
  here, 7 census fails (live 202, TEST-GUIDE 84 vs pinned 82; verbatim
  in table). Sole HEALTH24 FAIL; new regression vs HEALTH23, census
  drift not race/env.
- `test-guide36.py` / `test-release12.py` — PASS rc0 in HEALTH23 →
  PASS rc0 here (holds: `passes=28 fails=0` / `RESULT PASS`).
- `test-health23.py` — new in this sweep: PASS rc0 (`PASS`), validates
  HEALTH23-AUDIT.md (11 PASS / 1 FAIL-STATE / 1 ABSENT at HEAD
  `84870d99ac404bcda847639cff7d57cdd74061c6` start/end).
- New vs HEALTH23 executed set (all excluded/in-flight there, now
  executed PASS): `test-push90.py` PASS rc0 (`OVERALL PASS (0 fail)`,
  `remote-eq-HEAD` at `0953a546e20ed4baebbedf989f2e6b5441884bfb`),
  `test-push91.py` PASS rc0 (same line, COMMIT
  `0953a546e20ed4baebbedf989f2e6b5441884bfb`), `test-pitgate1.py` PASS
  rc0 (`22 checks`), `test-tmpimage6.py` PASS rc0, `test-status13.py`
  PASS rc0 (`RESULT PASS`), `test-hangsynth15.py` PASS rc0
  (`RESULT PASS`).
- `test-triage2.py` — ABSENT-SKIP again here (1 absent slot, same as
  HEALTH22/23; its harness never landed in this window) → substitute
  `scripts/test-stockready.py` PASS rc0 here (HEALTH23 substitute was
  also stockready, PASS there).
- `test-guide35.py`/`test-outcome4.py`/`test-specx2.py`/`test-guide33.py`
  — OBSOLETE-BY-DESIGN per TRIAGE2, excluded here as in HEALTH23: no
  executed result this sweep, so no flip-back/regression claim.

## Harness

- `scripts/test-health24.py` (stdlib): asserts the count tokens
  (`PASS: 11`, `FAIL-STATE: 1`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 1`, `TOTAL: 13`), the HEAD
  SHA (`0953a546e20ed4baebbedf989f2e6b5441884bfb` at start/every run/end),
  the `ABSENT-SKIP` and `OBSOLETE-BY-DESIGN` tokens, the
  `FAIL harnesses (1): scripts/test-safety1.py` line, every one of the
  13 table harness names, each FAIL harness name (test-safety1.py),
  and each obsolete-set name (test-guide35.py, test-outcome4.py,
  test-specx2.py, test-guide33.py). Optional path arg validates that
  file instead. → PASS rc0 (logs/phase-health24-harness.log).
- Seed: copy of this audit in `tmp/phase-health24/` with count token
  flipped (`PASS: 11` → `PASS: 10`) → FAIL rc1
  (logs/phase-health24-seed.log).
- Post-cleanup rerun: PASS rc0
  (logs/phase-health24-harness-postcleanup.log).

## Cleanup

Scratch `tmp/phase-health24/` removed at lane end, verified absent
(`logs/phase-health24-cleanup.log`). Deliverables only:
`HEALTH24-AUDIT.md`, `scripts/test-health24.py`,
`logs/phase-health24-*.log`.
