# HEALTH31-AUDIT — harness health snapshot #31 (health30, health29, push96, status19, release16, webpit1, diskgrowth1, hangsynth18, tmpreclaim1, tmpimage7, assets10, safety1; 12 of 12 listed present at run turns, 0 ABSENT-SKIP)

Lane HEALTH31 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential, one run each, no
retry; scratch only `tmp/phase-health31/`, removed at end). Evidence:
`logs/phase-health31-*.log`, never staged by this lane.

Read first: `TRIAGE2-AUDIT.md` — OBSOLETE-BY-DESIGN set
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` is EXPECTED rc1 by
design (snapshot-census harnesses whose pending-build pins the GUIDE36
fold-in intentionally flipped); health sweeps must classify them
OBSOLETE-BY-DESIGN, not FAIL-STATE-regression. They are excluded/not run
here (see Excluded) and contribute 0 to the executed counts below.

## HEAD (start/end, landing noted)

- HEAD start: `c674b55fb20da3011b0b362d5526584d2ff22cdb`
  (`logs/phase-health31-head-start.log`, 2026-12-12T02:00:04+02:00;
  same SHA at pre-run, `logs/phase-health31-prerun.log`).
- HEAD end: `c674b55fb20da3011b0b362d5526584d2ff22cdb` at excluded/end
  capture (`logs/phase-health31-excluded-end.log`,
  2026-12-12T02:01:01+02:00); final HEAD-end capture after cleanup:
  `166e9b1681b4465e3e829619feb18c0c58c8a820`
  (`logs/phase-health31-head-end.log`, 2026-12-12T02:01:56+02:00;
  same SHA in `logs/phase-health31-cleanup.log`).
- HEAD stable start→runs→excluded-end: every executed run (12 listed
  present = 12 runs) appends
  `HEAD-at-end=c674b55fb20da3011b0b362d5526584d2ff22cdb`.
  PUSH97 may land after this snapshot per lane prompt — noted; HEAD
  moved `c674b55fb20da3011b0b362d5526584d2ff22cdb` →
  `166e9b1681b4465e3e829619feb18c0c58c8a820` between excluded-end and
  final head-end captures (after all 12 executed runs;
  `scripts/test-push97.py` PRESENT 9205 B at final head-end capture,
  ABSENT at pre-run and excluded-end captures; `PUSH97-AUDIT.md`
  ABSENT at all three captures). No harness failed on `remote==HEAD`
  (push96 PASSed its
  internal `remote-eq-HEAD` at
  `remote=c674b55fb20da3011b0b362d5526584d2ff22cdb
  HEAD=c674b55fb20da3011b0b362d5526584d2ff22cdb
  COMMIT=c674b55fb20da3011b0b362d5526584d2ff22cdb`), so
  TRANSIENT-RACE: 0. No timeout (rc 124) and no env error in any run:
  zero ENV.
- ABSENT-SKIP: 0. No listed harness absent at pre-run, at its run turn,
  or at end capture (`logs/phase-health31-prerun.log`,
  `logs/phase-health31-excluded-end.log`); therefore no substitute run
  was needed (`scripts/test-stockready.py` PRESENT but not run here).

## Results (12 table rows: 12 listed, 12 executed runs; fail asserts verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health30.py | 0 | (none) | logs/phase-health31-test-health30.py.log |
| scripts/test-health29.py | 0 | (none) | logs/phase-health31-test-health29.py.log |
| scripts/test-push96.py | 0 | (none) | logs/phase-health31-test-push96.py.log |
| scripts/test-status19.py | 0 | (none) | logs/phase-health31-test-status19.py.log |
| scripts/test-release16.py | 0 | (none) | logs/phase-health31-test-release16.py.log |
| scripts/test-webpit1.py | 0 | (none) | logs/phase-health31-test-webpit1.py.log |
| scripts/test-diskgrowth1.py | 0 | (none) | logs/phase-health31-test-diskgrowth1.py.log |
| scripts/test-hangsynth18.py | 0 | (none) | logs/phase-health31-test-hangsynth18.py.log |
| scripts/test-tmpreclaim1.py | 0 | (none) | logs/phase-health31-test-tmpreclaim1.py.log |
| scripts/test-tmpimage7.py | 0 | (none) | logs/phase-health31-test-tmpimage7.py.log |
| scripts/test-assets10.py | 0 | (none) | logs/phase-health31-test-assets10.py.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health31-test-safety1.py.log |

Per-log overall lines: health30 `PASS`; health29 `PASS`; push96
`OVERALL PASS (0 fail)` (including `remote-eq-HEAD` PASS at
`remote=c674b55fb20da3011b0b362d5526584d2ff22cdb`,
COMMIT `c674b55fb20da3011b0b362d5526584d2ff22cdb`); status19
`RESULT PASS`; release16 `RESULT PASS`; webpit1
`RESULT PASS: 0 failure(s), 20 checks`; diskgrowth1 `RESULT PASS 41/41`;
hangsynth18 `RESULT PASS`; tmpreclaim1 `RESULT PASS 32/32`;
tmpimage7 `PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0`;
assets10 `RESULT PASS 58/58`; safety1 `RESULT PASS: 0 failure(s), 43 checks`.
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
  capture, PRESENT at end capture (12110 B); `STATUS20-AUDIT.md`
  PRESENT at both captures (27826 B at pre-run, 27916 B at end). Not run.
- RELEASE17 — in flight (not in run list; listed harness here is
  release16, run PASS): `scripts/test-release17.py` ABSENT at pre-run
  and end captures; `RELEASE17-AUDIT.md` ABSENT at pre-run, PRESENT at
  end capture (25105 B). Not run.
- HANGSYNTH19 — in flight (not in run list; listed harness here is
  hangsynth18, run PASS): `scripts/test-hangsynth19.py` ABSENT at
  pre-run and end captures; `HANGSYNTH19-AUDIT.md` ABSENT at both
  captures; `acpi/HANGSYNTH19-AUDIT.md` ABSENT at both captures. Not run.
- WEBPIT2 — in flight (not in run list; listed harness here is
  webpit1, run PASS): `scripts/test-webpit2.py` ABSENT at pre-run and
  end captures; `WEBPIT2-AUDIT.md` ABSENT at pre-run, PRESENT at end
  capture (11771 B). Not run.
- TMPIMAGE8 — in flight (not in run list; listed harness here is
  tmpimage7, run PASS): `scripts/test-tmpimage8.py` ABSENT at pre-run
  capture, PRESENT at end capture (2898 B); `TMPIMAGE8-AUDIT.md`
  PRESENT at both captures (13213 B). Not run.
- PUSH97 — in flight (not in run list; listed harness here is push96,
  run PASS): `scripts/test-push97.py` ABSENT at pre-run and excluded-end
  captures, PRESENT at final head-end capture (9205 B);
  `PUSH97-AUDIT.md` ABSENT at all three captures. PUSH97 may land
  after this snapshot (noted per lane prompt); HEAD moved
  `c674b55fb20da3011b0b362d5526584d2ff22cdb` →
  `166e9b1681b4465e3e829619feb18c0c58c8a820` between excluded-end and
  final head-end captures, after all 12 executed runs. Not run, no
  result claimed.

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

## Delta vs HEALTH30 (clean 12/12 baseline at c674b55fb20da3011b0b362d5526584d2ff22cdb)

HEALTH30 was 12 PASS / 0 FAIL-STATE / 0 OBSOLETE-BY-DESIGN /
0 TRANSIENT-RACE / 0 ENV / 0 ABSENT of 12 rows (12 executed; HEAD start
`c674b55fb20da3011b0b362d5526584d2ff22cdb`, end same
`c674b55fb20da3011b0b362d5526584d2ff22cdb` — the clean 12/12 baseline).
HEALTH31 is 12 PASS / 0 FAIL-STATE / 0 OBSOLETE-BY-DESIGN /
0 TRANSIENT-RACE / 0 ENV / 0 ABSENT of 12 rows (12 executed; HEAD start
`c674b55fb20da3011b0b362d5526584d2ff22cdb`, excluded-end same
`c674b55fb20da3011b0b362d5526584d2ff22cdb`, final head-end/cleanup
`166e9b1681b4465e3e829619feb18c0c58c8a820`; HEAD unchanged between
sweeps at start and stable through all executed runs, then moved after
excluded-end capture — PUSH97 may have landed, noted above). PASS
count holds at 12; ABSENT holds at 0; counts not directly comparable
across sweeps because name
sets differ; overlaps:

- Holds PASS→PASS rc0: `test-health29.py` (`PASS`),
  `test-status19.py` (`RESULT PASS`),
  `test-webpit1.py` (`RESULT PASS: 0 failure(s), 20 checks`),
  `test-diskgrowth1.py` (`RESULT PASS 41/41`),
  `test-assets10.py` (`58/58`), `test-safety1.py` (`43 checks`).
- In-flight-in-HEALTH30 → PASS here (landed before this sweep):
  `test-push96.py` PASS rc0 (`OVERALL PASS (0 fail)`, `remote-eq-HEAD`
  at `c674b55fb20da3011b0b362d5526584d2ff22cdb`,
  COMMIT `c674b55fb20da3011b0b362d5526584d2ff22cdb`; PRESENT at end
  capture, not run, in HEALTH30); `test-release16.py` PASS rc0
  (`RESULT PASS`; PRESENT in-flight, not run, in HEALTH30);
  `test-hangsynth18.py` PASS rc0 (`RESULT PASS`; PRESENT in-flight,
  not run, in HEALTH30); `test-tmpreclaim1.py` PASS rc0
  (`RESULT PASS 32/32`; PRESENT in-flight, not run, in HEALTH30).
- New in this sweep: `test-health30.py` PASS rc0 (`PASS`, validates
  HEALTH30-AUDIT.md 12 PASS / 0 FAIL-STATE / 0 ABSENT at
  `c674b55fb20da3011b0b362d5526584d2ff22cdb`); `test-tmpimage7.py`
  PASS rc0 (`PASS PHASE_DIRS_EXCL_OWN 28 ... STALE_CANDIDATE_COUNT 0`;
  not in HEALTH30 run list).
- No ABSENT-SKIP here (held at 0 from HEALTH30). Substitute
  `scripts/test-stockready.py` PRESENT; not needed/run here.
- `test-guide35.py`/`test-outcome4.py`/`test-specx2.py`/`test-guide33.py`
  — OBSOLETE-BY-DESIGN per TRIAGE2, excluded here as in HEALTH30: no
  executed result this sweep, so no flip-back/regression claim.
- Not in this run list (in HEALTH30, no claim here): `test-health28.py`,
  `test-release15.py`, `test-push95.py`, `test-hangsynth17.py`,
  `test-status18.py`, `test-guide38.py`.

## Harness

- `scripts/test-health31.py` (stdlib): asserts the count tokens
  (`PASS: 12`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 0`, `TOTAL: 12`), the HEAD SHA
  (`c674b55fb20da3011b0b362d5526584d2ff22cdb` at start, at every run, and
  at excluded-end capture; `166e9b1681b4465e3e829619feb18c0c58c8a820`
  at final head-end/cleanup capture),
  the `ABSENT-SKIP` and `OBSOLETE-BY-DESIGN` tokens, the
  `FAIL harnesses (0): (none)` line, every one of the 12 table harness
  names, `scripts/test-stockready.py` (present, not run as substitute),
  each obsolete-set name (test-guide35.py, test-outcome4.py,
  test-specx2.py, test-guide33.py), and each in-flight harness name
  (scripts/test-status20.py, scripts/test-release17.py,
  scripts/test-hangsynth19.py, scripts/test-webpit2.py,
  scripts/test-tmpimage8.py, scripts/test-push97.py). Optional path
  arg validates that file instead. → PASS rc0
  (logs/phase-health31-harness.log).
- Seed: copy of this audit in `tmp/phase-health31/` with count token
  flipped (`PASS: 12` → `PASS: 11`) → FAIL rc1
  (logs/phase-health31-seed.log).
- Post-cleanup rerun: PASS rc0
  (logs/phase-health31-harness-postcleanup.log).

## Cleanup

Scratch `tmp/phase-health31/` removed at lane end, verified absent
(`logs/phase-health31-cleanup.log`). Deliverables only:
`HEALTH31-AUDIT.md`, `scripts/test-health31.py`,
`logs/phase-health31-*.log`.
