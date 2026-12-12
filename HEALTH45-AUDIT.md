# HEALTH45-AUDIT — harness health snapshot #45 (health44, health43, push108, push109 ABSENT-SKIP, stockzip1, status29, assets22, hangsynth25 FAIL, devsess1, guide41, safety1, stockready + guide42 substitute; 11 of 12 listed present at run turns, 1 ABSENT-SKIP, substitute run once)

Lane HEALTH45 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential; scratch only
`tmp/phase-health45/`, removed at end). Evidence:
`logs/phase-health45-*.log`, never staged by this lane.

Read first: `TRIAGE2-AUDIT.md` — OBSOLETE-BY-DESIGN set
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` is EXPECTED rc1 by
design (snapshot-census harnesses whose pending-build pins the GUIDE36
fold-in intentionally flipped); health sweeps must classify them
OBSOLETE-BY-DESIGN, not FAIL-STATE-regression. Excluded/not run here.
EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state below.

GUIDE42 note (brief): GUIDE42 in flight may edit STOCK-READY —
recorded state: `STOCK-READY.md` PRESENT 4344 B, mtime
2026-12-12T02:29:08+02:00 at prerun, identical size/mtime at end
(unchanged during this sweep; GUIDE42 L40 edit pre-dates the sweep,
`GUIDE42-AUDIT.md` before/after). The brief-flagged race victims
`scripts/test-stockready.py` and `scripts/test-safety1.py` both PASS
rc0 here (no race observed in those two). The one race consequence
observed is `scripts/test-hangsynth25.py` FAIL-STATE: its live assert
expects GUIDE41 L40 verbatim, superseded by GUIDE42 L40 (see below).

## HEAD (start/end)

- HEAD start: `a44c0df1e006649f9793c61c4b75dedd2299fe07`
  (`logs/phase-health45-prerun.log`, 2026-12-12T02:30:03+02:00; PUSH108
  `a44c0df1e006649f9793c61c4b75dedd2299fe07` start, as expected).
- HEAD end: `cf0de37932b7994cd2f2f56567ccb8eaa2ecd8cd`
  (`logs/phase-health45-excluded-end.log`, 2026-12-12T02:31:35+02:00).
  HEAD moved start → end between prerun and the first captured run:
  PUSH109 landed (`cf0de37932b7994cd2f2f56567ccb8eaa2ecd8cd` is the
  PUSH109 commit, parent `a44c0df1e006649f9793c61c4b75dedd2299fe07`,
  author/date 2026-12-12T02:30:04+02:00 per `PUSH109-AUDIT.md`, and
  HEAD at every captured run's end:
  `HEAD-at-end=cf0de37932b7994cd2f2f56567ccb8eaa2ecd8cd` in all 12 run
  rows incl. substitute). PUSH109 may land: noted — it did, between
  prerun and first run. PUSH109 landing verified (not assumed):
  commit `cf0de37932b7994cd2f2f56567ccb8eaa2ecd8cd` is HEAD end
  (its harness pins COMMIT=`cf0de37932b7994cd2f2f56567ccb8eaa2ecd8cd`);
  `scripts/test-push109.py` ABSENT at prerun and at its run turn,
  PRESENT 9222 B at end (mtime 2026-12-12T02:30:24+02:00);
  `PUSH109-AUDIT.md` ABSENT at prerun, PRESENT at end. Not run here:
  absent at its run turn (checked once, no retry), counted
  ABSENT-SKIP below, substitute `scripts/test-guide42.py` run once.
- ABSENT-SKIP: 1 — `scripts/test-push109.py` absent at prerun and at
  its run turn; substitute `scripts/test-guide42.py` run once PASS
  (row below). All other 11 listed scripts PRESENT at run turn.

## Results (13 table rows: 12 listed incl. 1 ABSENT-SKIP + 1 substitute = 12 executed runs; fail asserts verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health44.py | 0 | (none) | logs/phase-health45-test-health44.py.log |
| scripts/test-health43.py | 0 | (none) | logs/phase-health45-test-health43.py.log |
| scripts/test-push108.py | 0 | (none) | logs/phase-health45-test-push108.py.log |
| scripts/test-push109.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-push109.py` absent at prerun and at run turn; substituted `scripts/test-guide42.py` run once below | logs/phase-health45-test-push109.py.log |
| scripts/test-stockzip1.py | 0 | (none) | logs/phase-health45-test-stockzip1.py.log |
| scripts/test-status29.py | 0 | (none) | logs/phase-health45-test-status29.py.log |
| scripts/test-assets22.py | 0 | (none) | logs/phase-health45-test-assets22.py.log |
| scripts/test-hangsynth25.py | 1 | FAIL  live: STOCK-READY.md:40 GUIDE41 L40 verbatim live | logs/phase-health45-test-hangsynth25.py.log |
| scripts/test-devsess1.py | 0 | (none) | logs/phase-health45-test-devsess1.py.log |
| scripts/test-guide41.py | 0 | (none) | logs/phase-health45-test-guide41.py.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health45-test-safety1.py.log |
| scripts/test-stockready.py | 0 | (none) | logs/phase-health45-test-stockready.py.log |
| scripts/test-guide42.py (substitute for test-push109.py) | 0 | (none) | logs/phase-health45-test-guide42.py.log |

Per-log overall lines: health44 `PASS`; health43 `PASS`; push108
`OVERALL PASS (0 fail)`; push109 ABSENT-SKIP (no run); stockzip1
`PASS`; status29 `RESULT PASS`; assets22 `RESULT PASS 107/107`;
hangsynth25 `RESULT FAIL: 1 checks failed`; devsess1
`RESULT PASS: 0 failure(s), 31 checks`; guide41
`RESULT PASS: 0 failure(s), 19 checks`; safety1
`RESULT PASS: 0 failure(s), 43 checks`; stockready `PASS`;
guide42 substitute `RESULT PASS: 0 failure(s), 26 checks`.

FAIL classification:

- `scripts/test-hangsynth25.py` — FAIL-STATE rc1, 1 check:
  `FAIL  live: STOCK-READY.md:40 GUIDE41 L40 verbatim live`
  (`RESULT FAIL: 1 checks failed`). Root cause at captured state:
  GUIDE42 in-flight L40 edit (STOCKZIP1 CP/CSC tokens + slot readiness
  2/4 appended, `GUIDE42-AUDIT.md` before/after) superseded GUIDE41
  L40 verbatim; `STOCK-READY.md` unchanged during this sweep
  (4344 B, mtime 2026-12-12T02:29:08+02:00 at prerun and end), so this
  is deterministic FAIL-STATE at captured state, not a mid-run race
  and not TRANSIENT-RACE (no remote-eq-HEAD lag: push108
  `remote-eq-HEAD` PASS rc0 at HEAD-at-end=`cf0de37932b7994cd2f2f56567ccb8eaa2ecd8cd`).
  One run, no retry (>1 cap respected). Zero ENV (no rc 124/timeout).
- `scripts/test-push108.py` — PASS rc0 at run turn:
  `remote-eq-HEAD remote=cf0de37932b7994cd2f2f56567ccb8eaa2ecd8cd HEAD=cf0de37932b7994cd2f2f56567ccb8eaa2ecd8cd COMMIT=a44c0df1e006649f9793c61c4b75dedd2299fe07`.
  Script PRESENT 9069 B at prerun and end; `PUSH108-AUDIT.md` PRESENT.
- `scripts/test-push109.py` — ABSENT-SKIP at run turn (in-flight token
  in brief; landing verified above): script ABSENT at prerun and run
  turn, PRESENT 9222 B at end; `PUSH109-AUDIT.md` ABSENT at prerun,
  PRESENT at end; its commit `cf0de37932b7994cd2f2f56567ccb8eaa2ecd8cd`
  is HEAD end. Substitute `scripts/test-guide42.py` PASS rc0:
  script PRESENT 4946 B at prerun and end; `GUIDE42-AUDIT.md` PRESENT 4313 B.
- `scripts/test-stockzip1.py` — PASS rc0 at run turn (in-flight in
  HEALTH44, now listed): script PRESENT 6322 B at prerun and end;
  `STOCKZIP1-AUDIT.md` PRESENT.
- `scripts/test-status29.py` — PASS rc0 at run turn (in-flight in
  HEALTH44, now listed): script PRESENT 14909 B at prerun and end;
  `STATUS29-AUDIT.md` PRESENT.
- `scripts/test-assets22.py` — PASS rc0 at run turn (in-flight in
  HEALTH44, now listed): script PRESENT 9197 B at prerun and end;
  `ASSETS22-AUDIT.md` PRESENT.
- `scripts/test-devsess1.py` — PASS rc0 at run turn:
  script PRESENT 3929 B at prerun and end; `DEVSESS1-AUDIT.md` PRESENT.
- `scripts/test-guide41.py` — PASS rc0 at run turn:
  script PRESENT 4761 B at prerun and end; `GUIDE41-AUDIT.md` PRESENT.
- `scripts/test-safety1.py` — PASS rc0 at run turn despite GUIDE42
  STOCK-READY race flag (see GUIDE42 note above; no fail to quote):
  script PRESENT 10359 B at prerun and end; `SAFETY1-AUDIT.md` PRESENT.
- `scripts/test-stockready.py` — PASS rc0 at run turn despite GUIDE42
  STOCK-READY race flag (substitute token only in HEALTH44, now listed
  and run; no fail to quote): script PRESENT 4102 B at prerun and end.

## Deliberately excluded / in-flight (not run, state at prerun / end capture)

- EXCLUDED obsolete exact4 (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, `scripts/test-outcome4.py`,
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — all PRESENT at
  prerun and end (5225 B, 3673 B, 10706 B, 4930 B, unchanged);
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS30 — in flight (listed harness here is status29, run PASS above):
  `scripts/test-status30.py` ABSENT at prerun, PRESENT at end (13582 B,
  appeared mid-sweep, end mtime 2026-12-12T02:30:18+02:00);
  `STATUS30-AUDIT.md` ABSENT at prerun, PRESENT at end (31524 B). Not run.
- RELEASE23 — in flight:
  `scripts/test-release23.py` PRESENT at prerun (20261 B) and end (20415 B,
  changed mid-sweep);
  `RELEASE23-AUDIT.md` PRESENT at prerun (30732 B) and end (31093 B,
  changed mid-sweep). Not run.
- HANGSYNTH26 — in flight (listed harness here is hangsynth25, FAIL-STATE above):
  `scripts/test-hangsynth26.py` PRESENT at prerun and end (21015 B);
  `HANGSYNTH26-AUDIT.md` ABSENT at prerun and end;
  `acpi/HANGSYNTH26-AUDIT.md` PRESENT at prerun and end (35889 B). Not run.
- ASSETS23 — in flight (listed harness here is assets22, run PASS above):
  `scripts/test-assets23.py` PRESENT at prerun and end (9648 B);
  `ASSETS23-AUDIT.md` PRESENT at prerun and end (15010 B). Not run.
- GUIDE42 — in flight (run here only as substitute for push109 ABSENT-SKIP, PASS above):
  `scripts/test-guide42.py` PRESENT at prerun and end (4946 B);
  `GUIDE42-AUDIT.md` PRESENT at prerun and end (4313 B);
  `STOCK-READY.md` PRESENT 4344 B mtime 2026-12-12T02:29:08+02:00 at
  prerun and end (unchanged during sweep; L40 GUIDE42 edit pre-dates sweep).
- PUSH109 — in flight token in brief, landed between prerun and first run, counted ABSENT-SKIP above:
  `scripts/test-push109.py` ABSENT at prerun and run turn, PRESENT at end (9222 B);
  `PUSH109-AUDIT.md` ABSENT at prerun, PRESENT at end;
  push109 commit `cf0de37932b7994cd2f2f56567ccb8eaa2ecd8cd` is HEAD end.

In-flight set per brief: STATUS30/RELEASE23/HANGSYNTH26/ASSETS23/GUIDE42/PUSH109 — state above each.

## Summary counts

- PASS: 11
- FAIL-STATE: 1
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 1
- TOTAL: 13

TOTAL 13 = 13 table rows: 12 executed runs (11 listed present: 10 PASS +
hangsynth25 FAIL-STATE rc1; plus substitute guide42 PASS = 11 PASS total)
+ 1 ABSENT-SKIP (`scripts/test-push109.py`).
PASS 11 + FAIL-STATE 1 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 1 = 13.

FAIL harnesses (1): scripts/test-hangsynth25.py

## Delta vs HEALTH44 (clean 12/12 at 049529e9 → a44c0df1)

HEALTH44 was PASS: 12, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 0, TOTAL: 12 at
`049529e9523938a8b7847abbaa2f2c5e4d8ab500` → sweep end
`a44c0df1e006649f9793c61c4b75dedd2299fe07` (clean 12/12).
HEALTH45 is PASS: 11, FAIL-STATE: 1, TRANSIENT-RACE: 0, ABSENT: 1,
TOTAL: 13, HEAD start `a44c0df1e006649f9793c61c4b75dedd2299fe07` → end
`cf0de37932b7994cd2f2f56567ccb8eaa2ecd8cd` (HEAD moved between prerun and
first run by PUSH109 landing; every captured sweep run's HEAD-at-end
is the new SHA).
Delta = PASS −1, FAIL-STATE +1, ABSENT +1, TOTAL +1 (TOTAL +1 is the
substitute row; executed runs 12 in both sweeps). PASS drop explained:
hangsynth25 PASS→FAIL-STATE (GUIDE42 L40 superseding GUIDE41 verbatim,
above) and push109 newly listed ABSENT-SKIP offset by substitute guide42 PASS.

Overlaps PASS→PASS rc0 (both sweeps): `test-health43.py`,
`test-push108.py`, `test-devsess1.py`, `test-guide41.py`,
`test-safety1.py`.
Overlap changed: `test-hangsynth25.py` PASS rc0 in HEALTH44 →
FAIL-STATE rc1 here (`FAIL  live: STOCK-READY.md:40 GUIDE41 L40 verbatim live`).
Newly listed here (in-flight in HEALTH44 or new): `test-health44.py` PASS
(new sweep's own predecessor); `test-push109.py` ABSENT-SKIP (landing verified above);
`test-stockzip1.py` PASS (was in-flight in HEALTH44);
`test-status29.py` PASS (was in-flight in HEALTH44);
`test-assets22.py` PASS (was in-flight in HEALTH44);
`test-stockready.py` PASS (substitute token in HEALTH44, present not run; now listed and run);
substitute `test-guide42.py` PASS (for push109 ABSENT-SKIP). Not in this run
list (in HEALTH44, no claim here): `test-health42.py`, `test-push107.py`,
`test-assets21.py`, `test-release22.py`, `test-webstock1.py`,
`test-status28.py`.

In-flight state changes since HEALTH44 captures: STATUS30/RELEASE23/
HANGSYNTH26/ASSETS23/GUIDE42/PUSH109 now the in-flight set (above);
STATUS29/STOCKZIP1/ASSETS22 no longer in flight as such (scripts run
here PASS); PUSH109 script+audit ABSENT at prerun/run turn → PRESENT at
end, commit is current HEAD end; STATUS30 script+audit appeared
mid-this-sweep (prerun ABSENT → end PRESENT, above); ASSETS23
script+audit PRESENT here (ABSENT in HEALTH44 captures); GUIDE42
script+audit PRESENT here with STOCK-READY L40 edited pre-sweep
(cause of hangsynth25 FAIL-STATE above); RELEASE23 audit changed
mid-this-sweep; excluded obsolete TRIAGE2 set unchanged, not run;
`remote-eq-HEAD` holds for push108 at HEAD end.

## Harness

- `scripts/test-health45.py` (stdlib): asserts count tokens
  (`PASS: 11`, `FAIL-STATE: 1`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 1`, `TOTAL: 13`), HEAD SHAs
  (`a44c0df1e006649f9793c61c4b75dedd2299fe07` start, `cf0de37932b7994cd2f2f56567ccb8eaa2ecd8cd` end),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (1): scripts/test-hangsynth25.py`,
  `remote-eq-HEAD`, `STOCK-READY.md:40 GUIDE41 L40 verbatim live`,
  every table harness name incl. `scripts/test-guide42.py`,
  each excluded name, and each in-flight name (`scripts/test-status30.py`,
  `STATUS30-AUDIT.md`, `scripts/test-release23.py`, `RELEASE23-AUDIT.md`,
  `scripts/test-hangsynth26.py`, `HANGSYNTH26-AUDIT.md`,
  `acpi/HANGSYNTH26-AUDIT.md`, `scripts/test-assets23.py`, `ASSETS23-AUDIT.md`,
  `scripts/test-guide42.py`, `GUIDE42-AUDIT.md`, `scripts/test-push109.py`,
  `PUSH109-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health45/` with count token
  flipped (`PASS: 11` → `PASS: 10`) must FAIL rc1
  (`logs/phase-health45-seed.log`).
- Post-cleanup rerun expected PASS rc0.

## Cleanup

Scratch `tmp/phase-health45/` removed at lane end, verified absent.
Deliverables only: `HEALTH45-AUDIT.md`, `scripts/test-health45.py`,
`logs/phase-health45-*.log`.
