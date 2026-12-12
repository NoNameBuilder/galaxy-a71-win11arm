# HEALTH30-AUDIT — harness health snapshot #30 (health29, health28, status19, release15, diskgrowth1, webpit1, push95, hangsynth17, status18, assets10, safety1, guide38; 12 of 12 listed present at run turns, 0 ABSENT-SKIP)

Lane HEALTH30 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential, one run each;
scratch only `tmp/phase-health30/`, removed at end). Evidence:
`logs/phase-health30-*.log`, never staged by this lane.

Read first: `TRIAGE2-AUDIT.md` — OBSOLETE-BY-DESIGN set
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` is EXPECTED rc1 by
design (snapshot-census harnesses whose pending-build pins the GUIDE36
fold-in intentionally flipped); health sweeps must classify them
OBSOLETE-BY-DESIGN, not FAIL-STATE-regression. They are excluded/not run
here (see Excluded) and contribute 0 to the executed counts below.

## HEAD (start/end, landing noted)

- HEAD start: `c674b55fb20da3011b0b362d5526584d2ff22cdb`
  (`logs/phase-health30-head-start.log`, 2026-12-12T01:59:00+02:00;
  same SHA at pre-run, `logs/phase-health30-prerun.log`).
- HEAD end: `c674b55fb20da3011b0b362d5526584d2ff22cdb`
  (`logs/phase-health30-excluded-end.log` 01:59:12 and
  `logs/phase-health30-head-end.log` 01:59:12).
- HEAD stable start→runs→end: every executed run (12 listed present =
  12 runs) appends `HEAD-at-end=c674b55fb20da3011b0b362d5526584d2ff22cdb`.
  PUSH96 may land after this snapshot per lane prompt — noted; during
  this sweep `scripts/test-push96.py` / `PUSH96-AUDIT.md` appeared
  between start and end captures (ABSENT at start, PRESENT at end,
  HEAD unchanged — no commit landed during the runs). No harness
  failed on `remote==HEAD` (push95 PASSed its internal `remote-eq-HEAD`
  at `remote=c674b55fb20da3011b0b362d5526584d2ff22cdb
  HEAD=c674b55fb20da3011b0b362d5526584d2ff22cdb
  COMMIT=05e684c9c88101872cb9221e7a3dfe5c769779d7`), so
  TRANSIENT-RACE: 0. No timeout (rc 124) and no env error in any run:
  zero ENV.
- ABSENT-SKIP: 0. No listed harness absent at pre-run, at its run turn,
  or at end capture (`logs/phase-health30-prerun.log`,
  `logs/phase-health30-excluded-end.log`); therefore no substitute run
  was needed (`scripts/test-stockready.py` PRESENT but not run here).

## Results (12 table rows: 12 listed, 12 executed runs; fail asserts verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health29.py | 0 | (none) | logs/phase-health30-test-health29.py.log |
| scripts/test-health28.py | 0 | (none) | logs/phase-health30-test-health28.py.log |
| scripts/test-status19.py | 0 | (none) | logs/phase-health30-test-status19.py.log |
| scripts/test-release15.py | 0 | (none) | logs/phase-health30-test-release15.py.log |
| scripts/test-diskgrowth1.py | 0 | (none) | logs/phase-health30-test-diskgrowth1.py.log |
| scripts/test-webpit1.py | 0 | (none) | logs/phase-health30-test-webpit1.py.log |
| scripts/test-push95.py | 0 | (none) | logs/phase-health30-test-push95.py.log |
| scripts/test-hangsynth17.py | 0 | (none) | logs/phase-health30-test-hangsynth17.py.log |
| scripts/test-status18.py | 0 | (none) | logs/phase-health30-test-status18.py.log |
| scripts/test-assets10.py | 0 | (none) | logs/phase-health30-test-assets10.py.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health30-test-safety1.py.log |
| scripts/test-guide38.py | 0 | (none) | logs/phase-health30-test-guide38.py.log |

Per-log overall lines: health29 `PASS`; health28 `PASS`; status19
`RESULT PASS`; release15 `RESULT PASS`; diskgrowth1 `RESULT PASS 41/41`;
webpit1 `RESULT PASS: 0 failure(s), 20 checks`; push95
`OVERALL PASS (0 fail)` (including `remote-eq-HEAD` PASS at
`remote=c674b55fb20da3011b0b362d5526584d2ff22cdb`,
COMMIT `05e684c9c88101872cb9221e7a3dfe5c769779d7`); hangsynth17
`RESULT PASS`; status18 `RESULT PASS`; assets10 `RESULT PASS 58/58`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`; guide38
`RESULT PASS: 0 failure(s), 18 checks`.
Each executed log ends with its `rc=` line and the HEAD SHA observed at
log-append time (`c674b55fb20da3011b0b362d5526584d2ff22cdb` for all 12
executed runs).

FAIL classification: none. Zero FAIL-STATE this sweep (no rc 1, no
`FAIL ` assert line in any executed log; only `FAIL` grep hits, if any,
are token-echo lines in the executed harnesses themselves).

## Deliberately excluded / in-flight (not run, state at pre-run / end capture)

- EXCLUDED obsolete (TRIAGE2, EXPECTED rc1 by design — classify
  OBSOLETE-BY-DESIGN, not FAIL-STATE-regression):
  `scripts/test-guide35.py`, `scripts/test-outcome4.py`,
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — all PRESENT at
  pre-run and end capture; not run in this lane, no result claimed,
  counted OBSOLETE-BY-DESIGN: 0 in the executed table (excluded rows
  are not executed rows).
- STATUS20 — in flight (not in run list; listed harness here is
  status19, run PASS): `scripts/test-status20.py` ABSENT at pre-run
  and end captures; `STATUS20-AUDIT.md` ABSENT at both captures. Not run.
- RELEASE16 — in flight (not in run list; listed harness here is
  release15, run PASS): `scripts/test-release16.py` (18898 B) and
  `RELEASE16-AUDIT.md` (25316 B) PRESENT at pre-run and end captures.
  Not run.
- HANGSYNTH18 — in flight (not in run list; listed harness here is
  hangsynth17, run PASS): `scripts/test-hangsynth18.py` (19312 B)
  PRESENT at pre-run and end captures; root `HANGSYNTH18-AUDIT.md`
  ABSENT at both captures; `acpi/HANGSYNTH18-AUDIT.md` (41525 B)
  PRESENT at both captures. Not run.
- TMPRECLAIM1 — in flight (not in run list):
  `scripts/test-tmpreclaim1.py` (5117 B) and `TMPRECLAIM1-AUDIT.md`
  (8311 B) PRESENT at pre-run and end captures. Not run.
- WEBPIT2 — in flight (not in run list; listed harness here is
  webpit1, run PASS): `scripts/test-webpit2.py` ABSENT at pre-run and
  end captures; `WEBPIT2-AUDIT.md` ABSENT at both captures. Not run.
- PUSH96 — in flight (not in run list; listed harness here is push95,
  run PASS): `scripts/test-push96.py` ABSENT at pre-run capture,
  PRESENT at end capture (9222 B); `PUSH96-AUDIT.md` ABSENT at
  pre-run, PRESENT at end (5334 B). PUSH96 may land after this snapshot
  (noted per lane prompt); HEAD did not move during this sweep
  (`c674b55fb20da3011b0b362d5526584d2ff22cdb` start and end). Not run,
  no result claimed.

## Summary counts

- PASS: 12
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 0
- TOTAL: 12

TOTAL 12 = 12 executed runs (12 listed present; no substitute needed).
PASS 12 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 0 = 12.

FAIL harnesses (0): (none)

## Delta vs HEALTH29 (clean 12/12 baseline at 05e684c9c88101872cb9221e7a3dfe5c769779d7)

HEALTH29 was 12 PASS / 0 FAIL-STATE / 0 OBSOLETE-BY-DESIGN /
0 TRANSIENT-RACE / 0 ENV / 0 ABSENT of 12 rows (12 executed; HEAD start
`05e684c9c88101872cb9221e7a3dfe5c769779d7`, end same
`05e684c9c88101872cb9221e7a3dfe5c769779d7` — the clean 12/12 baseline).
HEALTH30 is 12 PASS / 0 FAIL-STATE / 0 OBSOLETE-BY-DESIGN /
0 TRANSIENT-RACE / 0 ENV / 0 ABSENT of 12 rows (12 executed; HEAD start
`c674b55fb20da3011b0b362d5526584d2ff22cdb`, end same
`c674b55fb20da3011b0b362d5526584d2ff22cdb`; HEAD moved
`05e684c9c88101872cb9221e7a3dfe5c769779d7` →
`c674b55fb20da3011b0b362d5526584d2ff22cdb` between sweeps, stable
within this sweep). PASS count holds at 12; ABSENT holds at 0; counts
not directly comparable across sweeps because name sets differ;
overlaps:

- Holds PASS→PASS rc0: `test-health28.py` (`PASS`),
  `test-push95.py` (`OVERALL PASS (0 fail)`, `remote-eq-HEAD` at
  `c674b55fb20da3011b0b362d5526584d2ff22cdb`,
  COMMIT `05e684c9c88101872cb9221e7a3dfe5c769779d7`),
  `test-status18.py` (`RESULT PASS`),
  `test-hangsynth17.py` (`RESULT PASS`),
  `test-diskgrowth1.py` (`RESULT PASS 41/41`),
  `test-assets10.py` (`58/58`), `test-safety1.py` (`43 checks`),
  `test-guide38.py` (`18 checks`).
- In-flight-in-HEALTH29 → PASS here (landed before this sweep):
  `test-status19.py` PASS rc0 (`RESULT PASS`; ABSENT in-flight in
  HEALTH29); `test-release15.py` PASS rc0 (`RESULT PASS`; PRESENT
  in-flight, not run, in HEALTH29); `test-webpit1.py` PASS rc0
  (`RESULT PASS: 0 failure(s), 20 checks`; PRESENT in-flight, not run,
  in HEALTH29).
- New in this sweep: `test-health29.py` PASS rc0 (`PASS`, validates
  HEALTH29-AUDIT.md 12 PASS / 0 FAIL-STATE / 0 ABSENT at
  `05e684c9c88101872cb9221e7a3dfe5c769779d7`).
- No ABSENT-SKIP here (held at 0 from HEALTH29). Substitute
  `scripts/test-stockready.py` PRESENT; not needed/run here.
- `test-guide35.py`/`test-outcome4.py`/`test-specx2.py`/`test-guide33.py`
  — OBSOLETE-BY-DESIGN per TRIAGE2, excluded here as in HEALTH29: no
  executed result this sweep, so no flip-back/regression claim.
- Not in this run list (in HEALTH29, no claim here): `test-health27.py`,
  `test-release14.py`, `test-tmpimage7.py`, `test-pitgate1.py`.

## Harness

- `scripts/test-health30.py` (stdlib): asserts the count tokens
  (`PASS: 12`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 0`, `TOTAL: 12`), the HEAD SHA
  (`c674b55fb20da3011b0b362d5526584d2ff22cdb` at start, at every run, and
  at end capture; prior baseline
  `05e684c9c88101872cb9221e7a3dfe5c769779d7`), the `ABSENT-SKIP` and
  `OBSOLETE-BY-DESIGN` tokens, the `FAIL harnesses (0): (none)` line,
  every one of the 12 table harness names, `scripts/test-stockready.py`
  (present, not run as substitute), each obsolete-set name
  (test-guide35.py, test-outcome4.py, test-specx2.py, test-guide33.py),
  and each in-flight harness name (scripts/test-status20.py,
  scripts/test-release16.py, scripts/test-hangsynth18.py,
  scripts/test-tmpreclaim1.py, scripts/test-webpit2.py,
  scripts/test-push96.py). Optional path arg validates that file
  instead. → PASS rc0 (logs/phase-health30-harness.log).
- Seed: copy of this audit in `tmp/phase-health30/` with count token
  flipped (`PASS: 12` → `PASS: 11`) → FAIL rc1
  (logs/phase-health30-seed.log).
- Post-cleanup rerun: PASS rc0
  (logs/phase-health30-harness-postcleanup.log).

## Cleanup

Scratch `tmp/phase-health30/` removed at lane end, verified absent
(`logs/phase-health30-cleanup.log`). Deliverables only:
`HEALTH30-AUDIT.md`, `scripts/test-health30.py`,
`logs/phase-health30-*.log`.
