# HEALTH27-AUDIT — harness health snapshot #27 (health26, push94, status17, assets10, hangsynth16, safety1, status12, guide38, pitgate1, tmpimage7, release13, status16; 12 of 12 listed present at run turns, 0 ABSENT-SKIP)

Lane HEALTH27 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential, one run each;
scratch only `tmp/phase-health27/`, removed at end). Evidence:
`logs/phase-health27-*.log`, never staged by this lane.

Read first: `TRIAGE2-AUDIT.md` — OBSOLETE-BY-DESIGN set
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` is EXPECTED rc1 by
design (snapshot-census harnesses whose pending-build pins the GUIDE36
fold-in intentionally flipped); health sweeps must classify them
OBSOLETE-BY-DESIGN, not FAIL-STATE-regression. They are excluded/not run
here (see Excluded) and contribute 0 to the executed counts below.

## HEAD (start/end, landing noted)

- HEAD start: `05e684c9c88101872cb9221e7a3dfe5c769779d7`
  (`logs/phase-health27-head-start.log`, 2026-12-12T01:55:16+02:00;
  same SHA at pre-run, `logs/phase-health27-prerun.log`).
- HEAD end: `05e684c9c88101872cb9221e7a3dfe5c769779d7`
  (`logs/phase-health27-excluded-end.log` 01:55:34 and
  `logs/phase-health27-head-end.log` 01:55:34).
- HEAD stable start→runs→end: every executed run (12 listed present =
  12 runs) appends `HEAD-at-end=05e684c9c88101872cb9221e7a3dfe5c769779d7`.
  PUSH95 may land after this snapshot per lane prompt — noted; no landing
  observed during this sweep (start SHA == end SHA, one run each, no
  retry >1). No harness failed on `remote==HEAD` (push94 PASSed its
  internal `remote-eq-HEAD` at
  `remote=05e684c9c88101872cb9221e7a3dfe5c769779d7
  HEAD=05e684c9c88101872cb9221e7a3dfe5c769779d7
  COMMIT=5e6dd2632961290f9612cbd513736c1de51dea1e`), so
  TRANSIENT-RACE: 0. No timeout (rc 124) and no env error in any run:
  zero ENV.
- ABSENT-SKIP: 0. No listed harness absent at pre-run, at its run turn,
  or at end capture (`logs/phase-health27-prerun.log`,
  `logs/phase-health27-excluded-end.log`); therefore no substitute run
  was needed (`scripts/test-stockready.py` PRESENT but not run here).

## Results (12 table rows: 12 listed, 12 executed runs; fail asserts verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health26.py | 0 | (none) | logs/phase-health27-test-health26.py.log |
| scripts/test-push94.py | 0 | (none) | logs/phase-health27-test-push94.py.log |
| scripts/test-status17.py | 0 | (none) | logs/phase-health27-test-status17.py.log |
| scripts/test-assets10.py | 0 | (none) | logs/phase-health27-test-assets10.py.log |
| scripts/test-hangsynth16.py | 0 | (none) | logs/phase-health27-test-hangsynth16.py.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health27-test-safety1.py.log |
| scripts/test-status12.py | 0 | (none) | logs/phase-health27-test-status12.py.log |
| scripts/test-guide38.py | 0 | (none) | logs/phase-health27-test-guide38.py.log |
| scripts/test-pitgate1.py | 0 | (none) | logs/phase-health27-test-pitgate1.py.log |
| scripts/test-tmpimage7.py | 0 | (none) | logs/phase-health27-test-tmpimage7.py.log |
| scripts/test-release13.py | 0 | (none) | logs/phase-health27-test-release13.py.log |
| scripts/test-status16.py | 0 | (none) | logs/phase-health27-test-status16.py.log |

Per-log overall lines: health26 `PASS`; push94 `OVERALL PASS (0 fail)`
(including `remote-eq-HEAD` PASS at `remote=05e684c9c88101872cb9221e7a3dfe5c769779d7`,
COMMIT `5e6dd2632961290f9612cbd513736c1de51dea1e`); status17
`RESULT PASS`; assets10 `RESULT PASS 58/58`; hangsynth16 `RESULT PASS`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`; status12 `RESULT PASS`;
guide38 `RESULT PASS: 0 failure(s), 18 checks`; pitgate1
`RESULT PASS: 0 failure(s), 22 checks`; tmpimage7
`PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0`;
release13 `RESULT PASS`; status16 `RESULT PASS`. Each executed log ends
with its `rc=` line and the HEAD SHA observed at log-append time
(`05e684c9c88101872cb9221e7a3dfe5c769779d7` for all 12 executed runs).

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
- RELEASE14 — in flight (not in run list; listed harness here is
  release13, run PASS): `scripts/test-release14.py` (17553 B) and
  `RELEASE14-AUDIT.md` (21295 B) PRESENT at pre-run and end captures.
  Not run.
- STATUS18 — in flight (not in run list; listed harnesses here are
  status17/status16, run PASS): `scripts/test-status18.py` ABSENT at
  pre-run and end captures; `STATUS18-AUDIT.md` ABSENT at pre-run and
  end captures. Not run.
- HANGSYNTH17 — in flight (not in run list; listed harness here is
  hangsynth16, run PASS): `scripts/test-hangsynth17.py` (16553 B)
  PRESENT at pre-run and end captures; `acpi/HANGSYNTH17-AUDIT.md`
  PRESENT at pre-run (33943 B) and end captures (34153 B, still being
  written); root `HANGSYNTH17-AUDIT.md` ABSENT at both captures. Not run.
- WEBPIT1 — in flight (not in run list): `scripts/test-webpit1.py`
  ABSENT at pre-run and end captures; `WEBPIT1-AUDIT.md` ABSENT at
  pre-run and end captures. Not run.
- DISKGROWTH1 — in flight (not in run list):
  `scripts/test-diskgrowth1.py` ABSENT at pre-run and end captures;
  `DISKGROWTH1-AUDIT.md` ABSENT at pre-run and end captures. Not run.
- PUSH95 — in flight (not in run list; listed harness here is push94,
  run PASS): `scripts/test-push95.py` (8674 B) and `PUSH95-AUDIT.md`
  (4863 B) PRESENT at pre-run and end captures. PUSH95 may land after
  this snapshot (noted per lane prompt); HEAD did not move during this
  sweep (`05e684c9c88101872cb9221e7a3dfe5c769779d7` start and end).
  Not run, no result claimed.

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

## Delta vs HEALTH26 (clean 12/0 baseline at 240ce000→5e6dd263)

HEALTH26 was 12 PASS / 0 FAIL-STATE / 0 OBSOLETE-BY-DESIGN /
0 TRANSIENT-RACE / 0 ENV / 1 ABSENT of 13 rows (12 executed incl.
substitute; HEAD start `240ce0004e26efe61e7883767b38ca3c11e7f55e`, end
`5e6dd2632961290f9612cbd513736c1de51dea1e` — the `240ce000→5e6dd263`
baseline). HEALTH27 is 12 PASS / 0 FAIL-STATE / 0 OBSOLETE-BY-DESIGN /
0 TRANSIENT-RACE / 0 ENV / 0 ABSENT of 12 rows (12 executed; HEAD start
`05e684c9c88101872cb9221e7a3dfe5c769779d7`, end same
`05e684c9c88101872cb9221e7a3dfe5c769779d7`). PASS count holds at 12;
ABSENT drops 1→0 because the run list changed and every listed harness
was present — counts not directly comparable across sweeps because name
sets differ; overlaps:

- Holds PASS→PASS rc0: `test-safety1.py` (`43 checks`), `test-status12.py`
  (`RESULT PASS`), `test-guide38.py` (`18 checks`), `test-tmpimage7.py`
  (`STALE_CANDIDATE_COUNT 0`), `test-release13.py` (`RESULT PASS`).
- In-flight-in-HEALTH26 → PASS here (landed before this sweep):
  `test-push94.py` PASS rc0 (`OVERALL PASS (0 fail)`, `remote-eq-HEAD`/
  `COMMIT` at `5e6dd2632961290f9612cbd513736c1de51dea1e` — the PUSH94
  landing HEALTH26 only noted after its runs; in HEALTH26 push94 was
  ABSENT/in-flight, listed harness was push93);
  `test-status17.py` PASS rc0 (in-flight in HEALTH26, not run there);
  `test-assets10.py` PASS rc0 (`58/58`; in-flight in HEALTH26, listed
  harness was assets9); `test-hangsynth16.py` PASS rc0 (in-flight in
  HEALTH26, listed harness was hangsynth15); `test-status16.py` PASS
  rc0 (in-flight in HEALTH26, not run there).
- New in this sweep: `test-health26.py` PASS rc0 (`PASS`, validates
  HEALTH26-AUDIT.md 12 PASS / 0 FAIL-STATE / 1 ABSENT at
  `240ce0004e26efe61e7883767b38ca3c11e7f55e` start,
  `5e6dd2632961290f9612cbd513736c1de51dea1e` end); `test-pitgate1.py`
  PASS rc0 (`22 checks`; not in HEALTH26 run list).
- No ABSENT-SKIP here (down from 1 in HEALTH26: `test-shafix45.py`,
  whose edited harness safety1 PASSes here as in HEALTH26). Substitute
  `scripts/test-stockready.py` PASSed in HEALTH26; not needed/run here.
- `test-guide35.py`/`test-outcome4.py`/`test-specx2.py`/`test-guide33.py`
  — OBSOLETE-BY-DESIGN per TRIAGE2, excluded here as in HEALTH26: no
  executed result this sweep, so no flip-back/regression claim.
- Not in this run list (in HEALTH26, no claim here): `test-health25.py`,
  `test-push93.py`, `test-status15.py`, `test-assets9.py`,
  `test-hangsynth15.py`, `test-health24.py`, `test-shafix45.py`.

## Harness

- `scripts/test-health27.py` (stdlib): asserts the count tokens
  (`PASS: 12`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 0`, `TOTAL: 12`), the HEAD SHA
  (`05e684c9c88101872cb9221e7a3dfe5c769779d7` at start, at every run, and
  at end capture), the `ABSENT-SKIP` and `OBSOLETE-BY-DESIGN` tokens, the
  `FAIL harnesses (0): (none)` line, every one of the 12 table harness
  names, `scripts/test-stockready.py` (present, not run as substitute),
  each obsolete-set name (test-guide35.py, test-outcome4.py,
  test-specx2.py, test-guide33.py), and each in-flight harness name
  (scripts/test-release14.py, scripts/test-status18.py,
  scripts/test-hangsynth17.py, scripts/test-webpit1.py,
  scripts/test-diskgrowth1.py, scripts/test-push95.py). Optional path
  arg validates that file instead. → PASS rc0
  (logs/phase-health27-harness.log).
- Seed: copy of this audit in `tmp/phase-health27/` with count token
  flipped (`PASS: 12` → `PASS: 11`) → FAIL rc1
  (logs/phase-health27-seed.log).
- Post-cleanup rerun: PASS rc0
  (logs/phase-health27-harness-postcleanup.log).

## Cleanup

Scratch `tmp/phase-health27/` removed at lane end, verified absent
(`logs/phase-health27-cleanup.log`). Deliverables only:
`HEALTH27-AUDIT.md`, `scripts/test-health27.py`,
`logs/phase-health27-*.log`.
