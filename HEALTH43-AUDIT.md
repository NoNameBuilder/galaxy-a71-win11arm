# HEALTH43-AUDIT — harness health snapshot #43 (health42, health41, push106, push107, devsess1, guide41, webstock1, status28, assets20, release22, hangsynth24, stockready; 12 of 12 listed present at run turns, 0 ABSENT-SKIP, no substitute run)

Lane HEALTH43 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential; scratch only
`tmp/phase-health43/`, removed at end). Evidence:
`logs/phase-health43-*.log`, never staged by this lane.

Read first: `TRIAGE2-AUDIT.md` — OBSOLETE-BY-DESIGN set
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` is EXPECTED rc1 by
design (snapshot-census harnesses whose pending-build pins the GUIDE36
fold-in intentionally flipped); health sweeps must classify them
OBSOLETE-BY-DESIGN, not FAIL-STATE-regression. Excluded/not run here.

## HEAD (start/end)

- HEAD start: `049529e9523938a8b7847abbaa2f2c5e4d8ab500`
  (`logs/phase-health43-prerun.log`, 2026-12-12T02:26:33+02:00).
- HEAD end: `049529e9523938a8b7847abbaa2f2c5e4d8ab500`
  (`logs/phase-health43-excluded-end.log`, 2026-12-12T02:26:50+02:00).
  HEAD unchanged start → end; no run in this sweep straddles a HEAD move
  (every executed run appends `HEAD-at-end=049529e9523938a8b7847abbaa2f2c5e4d8ab500`).
  HEAD moved `9fec3005707ef52f2b2e74ff91ef5d7262f15b67` → `049529e9523938a8b7847abbaa2f2c5e4d8ab500`
  between HEALTH42 sweep-end and this sweep start (HEALTH42 noted the move
  to `049529e9523938a8b7847abbaa2f2c5e4d8ab500` after its sweep-end capture;
  verified actual here, not assumed: start capture above).
  PUSH107 landing verified (not assumed): `scripts/test-push107.py`
  PRESENT 9180 B at prerun and end; `PUSH107-AUDIT.md` ABSENT at prerun
  and end; push107 commit is HEAD itself (`049529e9523938a8b7847abbaa2f2c5e4d8ab500`,
  per `scripts/test-push107.py` PASS: COMMIT=`049529e9523938a8b7847abbaa2f2c5e4d8ab500`).
- ABSENT-SKIP: 0 — all 12 listed scripts PRESENT at prerun, at run turn,
  and at end (`logs/phase-health43-prerun.log`,
  `logs/phase-health43-excluded-end.log`); no substitute
  `scripts/test-safety1.py` run needed or run (present, not executed).

## Results (12 table rows: 12 listed, 12 executed runs; fail asserts verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health42.py | 0 | (none) | logs/phase-health43-test-health42.py.log |
| scripts/test-health41.py | 0 | (none) | logs/phase-health43-test-health41.py.log |
| scripts/test-push106.py | 0 | (none) | logs/phase-health43-test-push106.py.log |
| scripts/test-push107.py | 0 | (none) | logs/phase-health43-test-push107.py.log |
| scripts/test-devsess1.py | 0 | (none) | logs/phase-health43-test-devsess1.py.log |
| scripts/test-guide41.py | 0 | (none) | logs/phase-health43-test-guide41.py.log |
| scripts/test-webstock1.py | 0 | (none) | logs/phase-health43-test-webstock1.py.log |
| scripts/test-status28.py | 0 | (none) | logs/phase-health43-test-status28.py.log |
| scripts/test-assets20.py | 0 | (none) | logs/phase-health43-test-assets20.py.log |
| scripts/test-release22.py | 0 | (none) | logs/phase-health43-test-release22.py.log |
| scripts/test-hangsynth24.py | 0 | (none) | logs/phase-health43-test-hangsynth24.py.log |
| scripts/test-stockready.py | 0 | (none) | logs/phase-health43-test-stockready.py.log |

Per-log overall lines: health42 `PASS`; health41 `PASS`; push106
`OVERALL PASS (0 fail)`; push107 `OVERALL PASS (0 fail)`; devsess1
`RESULT PASS: 0 failure(s), 31 checks`; guide41
`RESULT PASS: 0 failure(s), 19 checks`; webstock1 `PASS`; status28
`RESULT PASS`; assets20 `RESULT PASS 90/90`; release22 `RESULT PASS`;
hangsynth24 `RESULT PASS`; stockready `PASS`.

FAIL classification:

- None. Zero FAIL-STATE, zero TRANSIENT-RACE (push106 and push107
  `remote-eq-HEAD` PASS rc0 at HEAD=`049529e9523938a8b7847abbaa2f2c5e4d8ab500`),
  zero ENV (no rc 124/timeout), one run each, no rerun (no retry >1 cap respected).
- `scripts/test-push106.py` — PASS rc0 at run turn:
  `remote-eq-HEAD remote=049529e9523938a8b7847abbaa2f2c5e4d8ab500 HEAD=049529e9523938a8b7847abbaa2f2c5e4d8ab500 COMMIT=9fec3005707ef52f2b2e74ff91ef5d7262f15b67`.
  Script PRESENT 9331 B at prerun and end; `PUSH106-AUDIT.md` PRESENT
  6421 B at prerun and end.
- `scripts/test-push107.py` — PASS rc0 at run turn (was in-flight token in HEALTH42 in-flight notes via assets20 token, now listed; landing verified):
  `remote-eq-HEAD remote=049529e9523938a8b7847abbaa2f2c5e4d8ab500 HEAD=049529e9523938a8b7847abbaa2f2c5e4d8ab500 COMMIT=049529e9523938a8b7847abbaa2f2c5e4d8ab500`.
  Script PRESENT 9180 B at prerun and end; `PUSH107-AUDIT.md` ABSENT
  at prerun and end.
- `scripts/test-devsess1.py` — PASS rc0 at run turn (in-flight in HEALTH42, now listed):
  script PRESENT 3929 B at prerun and end; `DEVSESS1-AUDIT.md` PRESENT 14658 B.
- `scripts/test-guide41.py` — PASS rc0 at run turn:
  script PRESENT 4761 B at prerun and end; `GUIDE41-AUDIT.md` PRESENT 3525 B.
- `scripts/test-webstock1.py` — PASS rc0 at run turn:
  script PRESENT 3345 B at prerun and end; `WEBSTOCK1-AUDIT.md` PRESENT 10786 B.
- `scripts/test-status28.py` — PASS rc0 at run turn (in-flight in HEALTH42, now listed):
  script PRESENT 14459 B at prerun and end; `STATUS28-AUDIT.md` PRESENT 35132 B.
- `scripts/test-assets20.py` — PASS rc0 at run turn (in-flight in HEALTH42, now listed):
  script PRESENT 11591 B at prerun and end; `ASSETS20-AUDIT.md` PRESENT 12600 B.
- `scripts/test-release22.py` — PASS rc0 at run turn:
  script PRESENT 21956 B at prerun and end; `RELEASE22-AUDIT.md` PRESENT 30882 B.
- `scripts/test-hangsynth24.py` — PASS rc0 at run turn:
  script PRESENT 16652 B at prerun and end; `HANGSYNTH24-AUDIT.md` ABSENT,
  `acpi/HANGSYNTH24-AUDIT.md` PRESENT 34020 B at prerun and end.
- `scripts/test-stockready.py` — PASS rc0 at run turn (substitute token only in HEALTH42, now listed and run):
  script PRESENT 4102 B at prerun and end.
- `scripts/test-safety1.py` — substitute token only, NOT run here:
  script PRESENT 10359 B at prerun and end.

## Deliberately excluded / in-flight (not run, state at prerun / end capture)

- EXCLUDED obsolete (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, `scripts/test-outcome4.py`,
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — all PRESENT at
  prerun and end (5225 B, 3673 B, 10706 B, 4930 B, unchanged);
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS29 — in flight (listed harness here is status28, run PASS above):
  `scripts/test-status29.py` ABSENT at prerun and end;
  `STATUS29-AUDIT.md` ABSENT at prerun and end. Not run.
- HANGSYNTH25 — in flight (listed harness here is hangsynth24, run PASS above):
  `scripts/test-hangsynth25.py` PRESENT at prerun and end (17687 B);
  `HANGSYNTH25-AUDIT.md` ABSENT at prerun and end;
  `acpi/HANGSYNTH25-AUDIT.md` PRESENT at prerun and end (31635 B). Not run.
- STOCKZIP1 — in flight: `scripts/test-stockzip1.py` ABSENT at prerun and end;
  `STOCKZIP1-AUDIT.md` ABSENT at prerun and end. Not run.
- ASSETS21 — in flight (listed harness here is assets20, run PASS above):
  `scripts/test-assets21.py` ABSENT at prerun, PRESENT at end (12353 B,
  appeared mid-sweep, end mtime 2026-12-12T02:26:48+02:00);
  `ASSETS21-AUDIT.md` PRESENT at prerun and end (13766 B). Not run.
- RELEASE23 — in flight (listed harness here is release22, run PASS above):
  `scripts/test-release23.py` ABSENT at prerun and end;
  `RELEASE23-AUDIT.md` ABSENT at prerun and end. Not run.
- PUSH107-landing — landed commit, audit absent (listed harness here is push107, run PASS above):
  `scripts/test-push107.py` PRESENT at prerun and end (9180 B);
  `PUSH107-AUDIT.md` ABSENT at prerun and end;
  push107 commit is HEAD itself (`049529e9523938a8b7847abbaa2f2c5e4d8ab500`).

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

## Delta vs HEALTH42 (clean 12/12 at 9fec3005 → 049529e9)

HEALTH42 was PASS: 12, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 0, TOTAL: 12 at
`9fec3005707ef52f2b2e74ff91ef5d7262f15b67` → sweep end
`9fec3005707ef52f2b2e74ff91ef5d7262f15b67` (clean 12/12; HEAD moved to
`049529e9523938a8b7847abbaa2f2c5e4d8ab500` after HEALTH42 sweep-end).
HEALTH43 is PASS: 12, FAIL-STATE: 0, TRANSIENT-RACE: 0, ABSENT: 0,
TOTAL: 12, HEAD start `049529e9523938a8b7847abbaa2f2c5e4d8ab500` → end
`049529e9523938a8b7847abbaa2f2c5e4d8ab500` (HEAD unchanged during sweep;
every sweep run's HEAD-at-end is that SHA).
Delta = PASS ±0, FAIL-STATE ±0, TOTAL ±0.

Overlaps PASS→PASS rc0 (both sweeps): `test-health41.py`,
`test-push106.py`, `test-guide41.py`, `test-webstock1.py`,
`test-release22.py`, `test-hangsynth24.py`.
Newly listed here (in-flight in HEALTH42 or new): `test-health42.py` PASS
(new sweep's own predecessor); `test-push107.py` PASS (landing verified above,
audit ABSENT); `test-devsess1.py` PASS (was in-flight in HEALTH42);
`test-status28.py` PASS (was in-flight in HEALTH42); `test-assets20.py` PASS
(was in-flight in HEALTH42); `test-stockready.py` PASS (substitute token in
HEALTH42, present not run; now listed and run). Not in this run
list (in HEALTH42, no claim here): `test-health40.py`, `test-push105.py`,
`test-status27.py`, `test-assets19.py`, `test-release21.py`,
`test-safety1.py` (substitute token here, present not run).

In-flight state changes since HEALTH42 captures: STATUS29/HANGSYNTH25/
STOCKZIP1/ASSETS21/RELEASE23/PUSH107-landing now the in-flight set (above);
STATUS28/ASSETS20/DEVSESS1 no longer in flight as such (scripts run
here PASS); PUSH107 script PRESENT, audit ABSENT, commit is current HEAD;
HANGSYNTH25 script PRESENT (was ABSENT at HEALTH42 prerun) with
`acpi/HANGSYNTH25-AUDIT.md` PRESENT; ASSETS21 script appeared mid-this-sweep
(prerun ABSENT → end PRESENT, above) with audit PRESENT; STATUS29/
STOCKZIP1/RELEASE23 script+audit still ABSENT; excluded obsolete TRIAGE2
set unchanged, not run; `remote-eq-HEAD` holds for push106 and push107
at current HEAD.

## Harness

- `scripts/test-health43.py` (stdlib): asserts count tokens
  (`PASS: 12`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 0`, `TOTAL: 12`), HEAD SHA
  (`049529e9523938a8b7847abbaa2f2c5e4d8ab500`, start=end; prior
  `9fec3005707ef52f2b2e74ff91ef5d7262f15b67` delta token),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`, `FAIL harnesses (0): (none)`,
  `remote-eq-HEAD`, every table harness name incl. `scripts/test-safety1.py`,
  each excluded name, and each in-flight name (`scripts/test-status29.py`,
  `STATUS29-AUDIT.md`, `scripts/test-hangsynth25.py`, `HANGSYNTH25-AUDIT.md`,
  `acpi/HANGSYNTH25-AUDIT.md`, `scripts/test-stockzip1.py`, `STOCKZIP1-AUDIT.md`,
  `scripts/test-assets21.py`, `ASSETS21-AUDIT.md`, `scripts/test-release23.py`,
  `RELEASE23-AUDIT.md`, `scripts/test-push107.py`, `PUSH107-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health43/` with count token
  flipped (`PASS: 12` → `PASS: 11`) must FAIL rc1.
- Post-cleanup rerun expected PASS rc0.

## Cleanup

Scratch `tmp/phase-health43/` removed at lane end, verified absent.
Deliverables only: `HEALTH43-AUDIT.md`, `scripts/test-health43.py`,
`logs/phase-health43-*.log`.
