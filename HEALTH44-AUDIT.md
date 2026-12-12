# HEALTH44-AUDIT — harness health snapshot #44 (health43, health42, push107, push108, devsess1, status28, assets21, hangsynth25, release22, guide41, webstock1, safety1; 12 of 12 listed present at run turns, 0 ABSENT-SKIP, no substitute run)

Lane HEALTH44 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential; scratch only
`tmp/phase-health44/`, removed at end). Evidence:
`logs/phase-health44-*.log`, never staged by this lane.

Read first: `TRIAGE2-AUDIT.md` — OBSOLETE-BY-DESIGN set
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` is EXPECTED rc1 by
design (snapshot-census harnesses whose pending-build pins the GUIDE36
fold-in intentionally flipped); health sweeps must classify them
OBSOLETE-BY-DESIGN, not FAIL-STATE-regression. Excluded/not run here.
EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state below.

## HEAD (start/end)

- HEAD start: `049529e9523938a8b7847abbaa2f2c5e4d8ab500`
  (`logs/phase-health44-prerun.log`, 2026-12-12T02:28:10+02:00).
- HEAD end: `a44c0df1e006649f9793c61c4b75dedd2299fe07`
  (`logs/phase-health44-excluded-end.log`, 2026-12-12T02:28:58+02:00).
  HEAD moved start → end mid-sweep: PUSH108 landed
  (`a44c0df1e006649f9793c61c4b75dedd2299fe07` is PUSH108 commit and HEAD at
  every captured run's end: `HEAD-at-end=a44c0df1e006649f9793c61c4b75dedd2299fe07`
  in all 12 run logs). PUSH108 may land: noted — it did, mid-sweep.
  PUSH108 landing verified (not assumed): `scripts/test-push108.py`
  ABSENT at prerun, PRESENT 9069 B at end (mtime 2026-12-12T02:28:29+02:00);
  `PUSH108-AUDIT.md` ABSENT at prerun, PRESENT 6028 B at end;
  PUSH108 commit is HEAD end (`a44c0df1e006649f9793c61c4b75dedd2299fe07`,
  per `scripts/test-push108.py` PASS: COMMIT=`a44c0df1e006649f9793c61c4b75dedd2299fe07`).
- ABSENT-SKIP: 0 — all 12 listed scripts PRESENT at run turn and at end
  (`logs/phase-health44-prerun.log`,
  `logs/phase-health44-excluded-end.log`); push108 was ABSENT at prerun
  only, present at its run turn (after landing, checked after safety1 in
  wrapper order, executed rc0), so no ABSENT-SKIP and no substitute
  `scripts/test-stockready.py` run needed or run (present, not executed).

## Results (12 table rows: 12 listed, 12 executed runs; fail asserts verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health43.py | 0 | (none) | logs/phase-health44-test-health43.py.log |
| scripts/test-health42.py | 0 | (none) | logs/phase-health44-test-health42.py.log |
| scripts/test-push107.py | 0 | (none) | logs/phase-health44-test-push107.py.log |
| scripts/test-push108.py | 0 | (none) | logs/phase-health44-test-push108.py.log |
| scripts/test-devsess1.py | 0 | (none) | logs/phase-health44-test-devsess1.py.log |
| scripts/test-status28.py | 0 | (none) | logs/phase-health44-test-status28.py.log |
| scripts/test-assets21.py | 0 | (none) | logs/phase-health44-test-assets21.py.log |
| scripts/test-hangsynth25.py | 0 | (none) | logs/phase-health44-test-hangsynth25.py.log |
| scripts/test-release22.py | 0 | (none) | logs/phase-health44-test-release22.py.log |
| scripts/test-guide41.py | 0 | (none) | logs/phase-health44-test-guide41.py.log |
| scripts/test-webstock1.py | 0 | (none) | logs/phase-health44-test-webstock1.py.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health44-test-safety1.py.log |

Per-log overall lines: health43 `PASS`; health42 `PASS`; push107
`OVERALL PASS (0 fail)`; push108 `OVERALL PASS (0 fail)`; devsess1
`RESULT PASS: 0 failure(s), 31 checks`; status28 `RESULT PASS`;
assets21 `RESULT PASS 97/97`; hangsynth25 `RESULT PASS`; release22
`RESULT PASS`; guide41 `RESULT PASS: 0 failure(s), 19 checks`;
webstock1 `PASS`; safety1 `RESULT PASS: 0 failure(s), 43 checks`.

FAIL classification:

- None. Zero FAIL-STATE, zero TRANSIENT-RACE (push107 and push108
  `remote-eq-HEAD` PASS rc0 at HEAD-at-end=`a44c0df1e006649f9793c61c4b75dedd2299fe07`),
  zero ENV (no rc 124/timeout). One captured run each; health43 first
  wrapper attempt lost its log to a path bug (output discarded before
  capture) and was rerun once — exactly 1 retry, within the no-retry->1 cap.
- `scripts/test-push107.py` — PASS rc0 at run turn:
  `remote-eq-HEAD remote=a44c0df1e006649f9793c61c4b75dedd2299fe07 HEAD=a44c0df1e006649f9793c61c4b75dedd2299fe07 COMMIT=049529e9523938a8b7847abbaa2f2c5e4d8ab500`.
  Script PRESENT 9180 B at prerun and end; `PUSH107-AUDIT.md` PRESENT 6085 B.
- `scripts/test-push108.py` — PASS rc0 at run turn (in-flight token in brief; landing verified above):
  `remote-eq-HEAD remote=a44c0df1e006649f9793c61c4b75dedd2299fe07 HEAD=a44c0df1e006649f9793c61c4b75dedd2299fe07 COMMIT=a44c0df1e006649f9793c61c4b75dedd2299fe07`.
  Script ABSENT at prerun, PRESENT 9069 B at run turn and end;
  `PUSH108-AUDIT.md` ABSENT at prerun, PRESENT 6028 B at end.
- `scripts/test-devsess1.py` — PASS rc0 at run turn:
  script PRESENT 3929 B at prerun and end; `DEVSESS1-AUDIT.md` PRESENT 14658 B.
- `scripts/test-status28.py` — PASS rc0 at run turn:
  script PRESENT 14459 B at prerun and end; `STATUS28-AUDIT.md` PRESENT 35132 B.
- `scripts/test-assets21.py` — PASS rc0 at run turn (in-flight in HEALTH43, now listed):
  script PRESENT 12353 B at prerun and end; `ASSETS21-AUDIT.md` PRESENT 13766 B.
- `scripts/test-hangsynth25.py` — PASS rc0 at run turn (in-flight in HEALTH43, now listed):
  script PRESENT 17687 B at prerun and end; `HANGSYNTH25-AUDIT.md` ABSENT,
  `acpi/HANGSYNTH25-AUDIT.md` PRESENT 31635 B at prerun and end.
- `scripts/test-release22.py` — PASS rc0 at run turn:
  script PRESENT 21956 B at prerun and end; `RELEASE22-AUDIT.md` PRESENT 30882 B.
- `scripts/test-guide41.py` — PASS rc0 at run turn:
  script PRESENT 4761 B at prerun and end; `GUIDE41-AUDIT.md` PRESENT 3525 B.
- `scripts/test-webstock1.py` — PASS rc0 at run turn:
  script PRESENT 3345 B at prerun and end; `WEBSTOCK1-AUDIT.md` PRESENT 10786 B.
- `scripts/test-safety1.py` — PASS rc0 at run turn (substitute token only in HEALTH43, now listed and run):
  script PRESENT 10359 B at prerun and end; `SAFETY1-AUDIT.md` PRESENT 51598 B.
- `scripts/test-stockready.py` — substitute token only, NOT run here:
  script PRESENT 4102 B at prerun and end.

## Deliberately excluded / in-flight (not run, state at prerun / end capture)

- EXCLUDED obsolete exact4 (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, `scripts/test-outcome4.py`,
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — all PRESENT at
  prerun and end (5225 B, 3673 B, 10706 B, 4930 B, unchanged);
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS29 — in flight (listed harness here is status28, run PASS above):
  `scripts/test-status29.py` PRESENT at prerun and end (14909 B);
  `STATUS29-AUDIT.md` PRESENT at prerun and end (42577 B). Not run.
- RELEASE23 — in flight (listed harness here is release22, run PASS above):
  `scripts/test-release23.py` PRESENT at prerun and end (20261 B);
  `RELEASE23-AUDIT.md` PRESENT at prerun (29999 B) and end (30332 B,
  changed mid-sweep). Not run.
- HANGSYNTH26 — in flight (listed harness here is hangsynth25, run PASS above):
  `scripts/test-hangsynth26.py` PRESENT at prerun and end (20021 B);
  `HANGSYNTH26-AUDIT.md` ABSENT at prerun and end;
  `acpi/HANGSYNTH26-AUDIT.md` PRESENT at prerun (33764 B) and end (35537 B,
  changed mid-sweep). Not run.
- STOCKZIP1 — in flight: `scripts/test-stockzip1.py` PRESENT at prerun and end (6322 B);
  `STOCKZIP1-AUDIT.md` PRESENT at prerun and end (12219 B). Not run.
- ASSETS22 — in flight (listed harness here is assets21, run PASS above):
  `scripts/test-assets22.py` ABSENT at prerun, PRESENT at end (9197 B,
  appeared mid-sweep, end mtime 2026-12-12T02:28:36+02:00);
  `ASSETS22-AUDIT.md` ABSENT at prerun, PRESENT at end (14428 B). Not run.
- PUSH108 — in flight token in brief, landed mid-sweep (listed harness here is push108, run PASS above):
  `scripts/test-push108.py` ABSENT at prerun, PRESENT at end (9069 B);
  `PUSH108-AUDIT.md` ABSENT at prerun, PRESENT at end (6028 B);
  push108 commit is HEAD end (`a44c0df1e006649f9793c61c4b75dedd2299fe07`).

In-flight set per brief: STATUS29/RELEASE23/HANGSYNTH26/STOCKZIP1/ASSETS22/PUSH108 — state above each.

## Summary counts

- PASS: 12
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 0
- TOTAL: 12

TOTAL 12 = 12 executed runs (12 PASS), 0 ABSENT-SKIP, no
substitute run. PASS 12 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 +
TRANSIENT-RACE 0 + ENV 0 + ABSENT 0 = 12.

FAIL harnesses (0): (none)

## Delta vs HEALTH43 (clean 12/12 at 049529e9)

HEALTH43 was PASS: 12, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 0, TOTAL: 12 at
`049529e9523938a8b7847abbaa2f2c5e4d8ab500` → sweep end
`049529e9523938a8b7847abbaa2f2c5e4d8ab500` (clean 12/12).
HEALTH44 is PASS: 12, FAIL-STATE: 0, TRANSIENT-RACE: 0, ABSENT: 0,
TOTAL: 12, HEAD start `049529e9523938a8b7847abbaa2f2c5e4d8ab500` → end
`a44c0df1e006649f9793c61c4b75dedd2299fe07` (HEAD moved mid-sweep by
PUSH108 landing; every captured sweep run's HEAD-at-end is the new SHA).
Delta = PASS ±0, FAIL-STATE ±0, TOTAL ±0.

Overlaps PASS→PASS rc0 (both sweeps): `test-health42.py`,
`test-push107.py`, `test-devsess1.py`, `test-guide41.py`,
`test-webstock1.py`, `test-status28.py`, `test-release22.py`.
Newly listed here (in-flight in HEALTH43 or new): `test-health43.py` PASS
(new sweep's own predecessor); `test-push108.py` PASS (landing verified above,
audit ABSENT→PRESENT mid-sweep); `test-assets21.py` PASS (was in-flight in HEALTH43);
`test-hangsynth25.py` PASS (was in-flight in HEALTH43);
`test-safety1.py` PASS (substitute token in HEALTH43, present not run; now listed and run). Not in this run
list (in HEALTH43, no claim here): `test-health41.py`, `test-push106.py`,
`test-assets20.py`, `test-hangsynth24.py`,
`test-stockready.py` (substitute token here, present not run).

In-flight state changes since HEALTH43 captures: STATUS29/RELEASE23/
HANGSYNTH26/STOCKZIP1/ASSETS22/PUSH108 now the in-flight set (above);
STATUS28-era/ASSETS21/HANGSYNTH25 no longer in flight as such (scripts run
here PASS); PUSH108 script+audit moved ABSENT → PRESENT mid-this-sweep
(commit is current HEAD end); STATUS29 script+audit ABSENT in HEALTH43 →
PRESENT here; RELEASE23 script ABSENT in HEALTH43 → PRESENT here;
HANGSYNTH26 script PRESENT with `acpi/HANGSYNTH26-AUDIT.md` PRESENT
(audit changed mid-this-sweep); STOCKZIP1 script+audit ABSENT in HEALTH43 →
PRESENT here; ASSETS22 script+audit appeared mid-this-sweep
(prerun ABSENT → end PRESENT, above); excluded obsolete TRIAGE2
set unchanged, not run; `remote-eq-HEAD` holds for push107 and push108
at HEAD end.

## Harness

- `scripts/test-health44.py` (stdlib): asserts count tokens
  (`PASS: 12`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 0`, `TOTAL: 12`), HEAD SHAs
  (`049529e9523938a8b7847abbaa2f2c5e4d8ab500` start, `a44c0df1e006649f9793c61c4b75dedd2299fe07` end),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`, `FAIL harnesses (0): (none)`,
  `remote-eq-HEAD`, every table harness name incl. `scripts/test-stockready.py`,
  each excluded name, and each in-flight name (`scripts/test-status29.py`,
  `STATUS29-AUDIT.md`, `scripts/test-release23.py`, `RELEASE23-AUDIT.md`,
  `scripts/test-hangsynth26.py`, `HANGSYNTH26-AUDIT.md`,
  `acpi/HANGSYNTH26-AUDIT.md`, `scripts/test-stockzip1.py`, `STOCKZIP1-AUDIT.md`,
  `scripts/test-assets22.py`, `ASSETS22-AUDIT.md`, `scripts/test-push108.py`,
  `PUSH108-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health44/` with count token
  flipped (`PASS: 12` → `PASS: 11`) must FAIL rc1.
- Post-cleanup rerun expected PASS rc0.

## Cleanup

Scratch `tmp/phase-health44/` removed at lane end, verified absent.
Deliverables only: `HEALTH44-AUDIT.md`, `scripts/test-health44.py`,
`logs/phase-health44-*.log`.
