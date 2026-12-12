# HEALTH28-AUDIT — harness health snapshot #28 (health27, push95, release14, status17, hangsynth17, health26, assets10, guide38, safety1, status15, status16, pitgate1; 12 of 12 listed present at run turns, 0 ABSENT-SKIP)

Lane HEALTH28 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential, one run each;
scratch only `tmp/phase-health28/`, removed at end). Evidence:
`logs/phase-health28-*.log`, never staged by this lane.

Read first: `TRIAGE2-AUDIT.md` — OBSOLETE-BY-DESIGN set
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` is EXPECTED rc1 by
design (snapshot-census harnesses whose pending-build pins the GUIDE36
fold-in intentionally flipped); health sweeps must classify them
OBSOLETE-BY-DESIGN, not FAIL-STATE-regression. They are excluded/not run
here (see Excluded) and contribute 0 to the executed counts below.

## HEAD (start/end, landing noted)

- HEAD start: `05e684c9c88101872cb9221e7a3dfe5c769779d7`
  (`logs/phase-health28-head-start.log`, 2026-12-12T01:56:17+02:00;
  same SHA at pre-run, `logs/phase-health28-prerun.log`).
- HEAD end: `05e684c9c88101872cb9221e7a3dfe5c769779d7`
  (`logs/phase-health28-excluded-end.log` 01:56:25 and
  `logs/phase-health28-head-end.log` 01:56:25).
- HEAD stable start→runs→end: every executed run (12 listed present =
  12 runs) appends `HEAD-at-end=05e684c9c88101872cb9221e7a3dfe5c769779d7`.
  PUSH96 may land after this snapshot per lane prompt — noted; no landing
  observed during this sweep (start SHA == end SHA, one run each, no
  retry >1). No harness failed on `remote==HEAD` (push95 PASSed its
  internal `remote-eq-HEAD` at
  `remote=05e684c9c88101872cb9221e7a3dfe5c769779d7
  HEAD=05e684c9c88101872cb9221e7a3dfe5c769779d7
  COMMIT=05e684c9c88101872cb9221e7a3dfe5c769779d7`), so
  TRANSIENT-RACE: 0. No timeout (rc 124) and no env error in any run:
  zero ENV.
- ABSENT-SKIP: 0. No listed harness absent at pre-run, at its run turn,
  or at end capture (`logs/phase-health28-prerun.log`,
  `logs/phase-health28-excluded-end.log`); therefore no substitute run
  was needed (`scripts/test-stockready.py` PRESENT but not run here).

## Results (12 table rows: 12 listed, 12 executed runs; fail asserts verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health27.py | 0 | (none) | logs/phase-health28-test-health27.py.log |
| scripts/test-push95.py | 0 | (none) | logs/phase-health28-test-push95.py.log |
| scripts/test-release14.py | 0 | (none) | logs/phase-health28-test-release14.py.log |
| scripts/test-status17.py | 0 | (none) | logs/phase-health28-test-status17.py.log |
| scripts/test-hangsynth17.py | 0 | (none) | logs/phase-health28-test-hangsynth17.py.log |
| scripts/test-health26.py | 0 | (none) | logs/phase-health28-test-health26.py.log |
| scripts/test-assets10.py | 0 | (none) | logs/phase-health28-test-assets10.py.log |
| scripts/test-guide38.py | 0 | (none) | logs/phase-health28-test-guide38.py.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health28-test-safety1.py.log |
| scripts/test-status15.py | 0 | (none) | logs/phase-health28-test-status15.py.log |
| scripts/test-status16.py | 0 | (none) | logs/phase-health28-test-status16.py.log |
| scripts/test-pitgate1.py | 0 | (none) | logs/phase-health28-test-pitgate1.py.log |

Per-log overall lines: health27 `PASS`; push95 `OVERALL PASS (0 fail)`
(including `remote-eq-HEAD` PASS at `remote=05e684c9c88101872cb9221e7a3dfe5c769779d7`,
COMMIT `05e684c9c88101872cb9221e7a3dfe5c769779d7`); release14
`RESULT PASS`; status17 `RESULT PASS`; hangsynth17 `RESULT PASS`;
health26 `PASS`; assets10 `RESULT PASS 58/58`; guide38
`RESULT PASS: 0 failure(s), 18 checks`; safety1
`RESULT PASS: 0 failure(s), 43 checks`; status15 `RESULT PASS`;
status16 `RESULT PASS`; pitgate1 `RESULT PASS: 0 failure(s), 22 checks`.
Each executed log ends with its `rc=` line and the HEAD SHA observed at
log-append time (`05e684c9c88101872cb9221e7a3dfe5c769779d7` for all 12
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
- STATUS18 — in flight (not in run list; listed harnesses here are
  status17/status16/status15, run PASS): `scripts/test-status18.py`
  (11283 B) and `STATUS18-AUDIT.md` (25870 B) PRESENT at pre-run and
  end captures. Not run.
- RELEASE15 — in flight (not in run list; listed harness here is
  release14, run PASS): `scripts/test-release15.py` ABSENT at pre-run
  and end captures; `RELEASE15-AUDIT.md` ABSENT at pre-run capture,
  PRESENT at end capture (23039 B, appeared during this sweep). Not run.
- HANGSYNTH18 — in flight (not in run list; listed harness here is
  hangsynth17, run PASS): `scripts/test-hangsynth18.py` ABSENT at
  pre-run and end captures; root `HANGSYNTH18-AUDIT.md` ABSENT at both
  captures; `acpi/HANGSYNTH18-AUDIT.md` ABSENT at both captures. Not run.
- WEBPIT1 — in flight (not in run list): `scripts/test-webpit1.py`
  ABSENT at pre-run and end captures; `WEBPIT1-AUDIT.md` ABSENT at
  pre-run and end captures. Not run.
- DISKGROWTH1 — in flight (not in run list):
  `scripts/test-diskgrowth1.py` (5679 B) and
  `DISKGROWTH1-AUDIT.md` (13400 B) PRESENT at pre-run and end captures.
  Not run.
- PUSH96 — in flight (not in run list; listed harness here is push95,
  run PASS): `scripts/test-push96.py` ABSENT at pre-run and end
  captures; `PUSH96-AUDIT.md` ABSENT at pre-run and end captures.
  PUSH96 may land after this snapshot (noted per lane prompt); HEAD did
  not move during this sweep
  (`05e684c9c88101872cb9221e7a3dfe5c769779d7` start and end). Not run,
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

## Delta vs HEALTH27 (clean 12/12 baseline at 05e684c9c88101872cb9221e7a3dfe5c769779d7)

HEALTH27 was 12 PASS / 0 FAIL-STATE / 0 OBSOLETE-BY-DESIGN /
0 TRANSIENT-RACE / 0 ENV / 0 ABSENT of 12 rows (12 executed; HEAD start
`05e684c9c88101872cb9221e7a3dfe5c769779d7`, end same
`05e684c9c88101872cb9221e7a3dfe5c769779d7` — the clean 12/12 baseline;
earlier HEALTH26 baseline `240ce0004e26efe61e7883767b38ca3c11e7f55e` start,
`5e6dd2632961290f9612cbd513736c1de51dea1e` end, carried for token continuity).
HEALTH28 is 12 PASS / 0 FAIL-STATE / 0 OBSOLETE-BY-DESIGN /
0 TRANSIENT-RACE / 0 ENV / 0 ABSENT of 12 rows (12 executed; HEAD start
`05e684c9c88101872cb9221e7a3dfe5c769779d7`, end same
`05e684c9c88101872cb9221e7a3dfe5c769779d7`). PASS count holds at 12;
ABSENT holds at 0; HEAD unchanged — counts not directly comparable
across sweeps because name sets differ; overlaps:

- Holds PASS→PASS rc0: `test-status17.py` (`RESULT PASS`),
  `test-assets10.py` (`58/58`), `test-safety1.py` (`43 checks`),
  `test-guide38.py` (`18 checks`), `test-pitgate1.py` (`22 checks`),
  `test-status16.py` (`RESULT PASS`), `test-health26.py` (`PASS`).
- In-flight-in-HEALTH27 → PASS here (landed before this sweep):
  `test-push95.py` PASS rc0 (`OVERALL PASS (0 fail)`, `remote-eq-HEAD`/
  `COMMIT` at `05e684c9c88101872cb9221e7a3dfe5c769779d7` — the PUSH95
  landing HEALTH27 only noted may-land; listed harness in HEALTH27 was
  push94);
  `test-release14.py` PASS rc0 (`RESULT PASS`; in-flight in HEALTH27,
  listed harness was release13);
  `test-hangsynth17.py` PASS rc0 (`RESULT PASS`; in-flight in HEALTH27,
  listed harness was hangsynth16).
- New in this sweep: `test-health27.py` PASS rc0 (`PASS`, validates
  HEALTH27-AUDIT.md 12 PASS / 0 FAIL-STATE / 0 ABSENT at
  `05e684c9c88101872cb9221e7a3dfe5c769779d7`); `test-status15.py`
  PASS rc0 (`RESULT PASS`; not in HEALTH27 run list).
- No ABSENT-SKIP here (held at 0 from HEALTH27). Substitute
  `scripts/test-stockready.py` PRESENT; not needed/run here.
- `test-guide35.py`/`test-outcome4.py`/`test-specx2.py`/`test-guide33.py`
  — OBSOLETE-BY-DESIGN per TRIAGE2, excluded here as in HEALTH27: no
  executed result this sweep, so no flip-back/regression claim.
- Not in this run list (in HEALTH27, no claim here): `test-push94.py`,
  `test-hangsynth16.py`, `test-status12.py`, `test-tmpimage7.py`,
  `test-release13.py`.

## Harness

- `scripts/test-health28.py` (stdlib): asserts the count tokens
  (`PASS: 12`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 0`, `TOTAL: 12`), the HEAD SHA
  (`05e684c9c88101872cb9221e7a3dfe5c769779d7` at start, at every run, and
  at end capture), the `ABSENT-SKIP` and `OBSOLETE-BY-DESIGN` tokens, the
  `FAIL harnesses (0): (none)` line, every one of the 12 table harness
  names, `scripts/test-stockready.py` (present, not run as substitute),
  each obsolete-set name (test-guide35.py, test-outcome4.py,
  test-specx2.py, test-guide33.py), and each in-flight harness name
  (scripts/test-status18.py, scripts/test-release15.py,
  scripts/test-hangsynth18.py, scripts/test-webpit1.py,
  scripts/test-diskgrowth1.py, scripts/test-push96.py). Optional path
  arg validates that file instead. → PASS rc0
  (logs/phase-health28-harness.log).
- Seed: copy of this audit in `tmp/phase-health28/` with count token
  flipped (`PASS: 12` → `PASS: 11`) → FAIL rc1
  (logs/phase-health28-seed.log).
- Post-cleanup rerun: PASS rc0
  (logs/phase-health28-harness-postcleanup.log).

## Cleanup

Scratch `tmp/phase-health28/` removed at lane end, verified absent
(`logs/phase-health28-cleanup.log`). Deliverables only:
`HEALTH28-AUDIT.md`, `scripts/test-health28.py`,
`logs/phase-health28-*.log`.
