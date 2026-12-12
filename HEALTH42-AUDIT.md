# HEALTH42-AUDIT — harness health snapshot #42 (health41, health40, push105, push106, guide41, webstock1, status27, assets19, release21, release22, hangsynth24, safety1; 12 of 12 listed present at run turns, 0 ABSENT-SKIP, no substitute run)

Lane HEALTH42 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential; scratch only
`tmp/phase-health42/`, removed at end). Evidence:
`logs/phase-health42-*.log`, never staged by this lane.

Read first: `TRIAGE2-AUDIT.md` — OBSOLETE-BY-DESIGN set
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` is EXPECTED rc1 by
design (snapshot-census harnesses whose pending-build pins the GUIDE36
fold-in intentionally flipped); health sweeps must classify them
OBSOLETE-BY-DESIGN, not FAIL-STATE-regression. Excluded/not run here.

## HEAD (start/end)

- HEAD start: `9fec3005707ef52f2b2e74ff91ef5d7262f15b67`
  (`logs/phase-health42-prerun.log`, 2026-12-12T02:25:07+02:00).
- HEAD end: `9fec3005707ef52f2b2e74ff91ef5d7262f15b67`
  (`logs/phase-health42-excluded-end.log`, 2026-12-12T02:25:42+02:00).
  HEAD unchanged start → end; no run in this sweep straddles a HEAD move
  (every executed run appends `HEAD-at-end=9fec3005707ef52f2b2e74ff91ef5d7262f15b67`).
  HEAD moved `cfaed56c3095fb202d6ed5aeda1cf3788b495ca4` → `9fec3005707ef52f2b2e74ff91ef5d7262f15b67`
  between HEALTH41 sweep-end and this sweep start (HEALTH41 delivery-end
  noted the move; verified actual here, not assumed: start capture above).
  PUSH106 landing verified present (not assumed): `scripts/test-push106.py`
  PRESENT 9331 B and `PUSH106-AUDIT.md` PRESENT 6421 B at prerun and end;
  push106 commit is HEAD itself (`9fec3005707ef52f2b2e74ff91ef5d7262f15b67`,
  per `scripts/test-push106.py` PASS: COMMIT=`9fec3005707ef52f2b2e74ff91ef5d7262f15b67`).
  HEAD moved after sweep-end capture, before cleanup/post-cleanup harness
  rerun: `049529e9523938a8b7847abbaa2f2c5e4d8ab500`
  (`logs/phase-health42-test-health42.py.log` HEAD-at-end; not PUSH106-landing
  itself, sweep runs above all at `9fec3005707ef52f2b2e74ff91ef5d7262f15b67`).
- ABSENT-SKIP: 0 — all 12 listed scripts PRESENT at prerun, at run turn,
  and at end (`logs/phase-health42-prerun.log`,
  `logs/phase-health42-excluded-end.log`); no substitute
  `scripts/test-stockready.py` run needed or run (present, not executed).

## Results (12 table rows: 12 listed, 12 executed runs; fail asserts verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health41.py | 0 | (none) | logs/phase-health42-test-health41.py.log |
| scripts/test-health40.py | 0 | (none) | logs/phase-health42-test-health40.py.log |
| scripts/test-push105.py | 0 | (none) | logs/phase-health42-test-push105.py.log |
| scripts/test-push106.py | 0 | (none) | logs/phase-health42-test-push106.py.log |
| scripts/test-guide41.py | 0 | (none) | logs/phase-health42-test-guide41.py.log |
| scripts/test-webstock1.py | 0 | (none) | logs/phase-health42-test-webstock1.py.log |
| scripts/test-status27.py | 0 | (none) | logs/phase-health42-test-status27.py.log |
| scripts/test-assets19.py | 0 | (none) | logs/phase-health42-test-assets19.py.log |
| scripts/test-release21.py | 0 | (none) | logs/phase-health42-test-release21.py.log |
| scripts/test-release22.py | 0 | (none) | logs/phase-health42-test-release22.py.log |
| scripts/test-hangsynth24.py | 0 | (none) | logs/phase-health42-test-hangsynth24.py.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health42-test-safety1.py.log |

Per-log overall lines: health41 `PASS`; health40 `PASS`; push105
`OVERALL PASS (0 fail)`; push106 `OVERALL PASS (0 fail)`; guide41
`RESULT PASS: 0 failure(s), 19 checks`; webstock1 `PASS`; status27
`RESULT PASS`; assets19 `RESULT PASS 82/82`; release21 `RESULT PASS`;
release22 `RESULT PASS`; hangsynth24 `RESULT PASS`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`.

FAIL classification:

- None. Zero FAIL-STATE, zero TRANSIENT-RACE (push105 and push106
  `remote-eq-HEAD` PASS rc0 at HEAD=`9fec3005707ef52f2b2e74ff91ef5d7262f15b67`),
  zero ENV (no rc 124/timeout), one run each, no rerun (no retry >1 cap respected).
- `scripts/test-push105.py` — PASS rc0 at run turn:
  `remote-eq-HEAD remote=9fec3005707ef52f2b2e74ff91ef5d7262f15b67 HEAD=9fec3005707ef52f2b2e74ff91ef5d7262f15b67 COMMIT=cfaed56c3095fb202d6ed5aeda1cf3788b495ca4`.
  Script PRESENT 9005 B at prerun and end; `PUSH105-AUDIT.md` PRESENT
  5906 B at prerun and end.
- `scripts/test-push106.py` — PASS rc0 at run turn (was in-flight in HEALTH41, now listed; landing verified):
  `remote-eq-HEAD remote=9fec3005707ef52f2b2e74ff91ef5d7262f15b67 HEAD=9fec3005707ef52f2b2e74ff91ef5d7262f15b67 COMMIT=9fec3005707ef52f2b2e74ff91ef5d7262f15b67`.
  Script PRESENT 9331 B at prerun and end; `PUSH106-AUDIT.md` PRESENT 6421 B at prerun and end.
- `scripts/test-guide41.py` — PASS rc0 at run turn:
  script PRESENT 4761 B at prerun and end; `GUIDE41-AUDIT.md` PRESENT 3525 B.
- `scripts/test-webstock1.py` — PASS rc0 at run turn:
  script PRESENT 3345 B at prerun and end; `WEBSTOCK1-AUDIT.md` PRESENT 10786 B.
- `scripts/test-status27.py` — PASS rc0 at run turn:
  script PRESENT 13733 B at prerun and end; `STATUS27-AUDIT.md` PRESENT 34483 B.
- `scripts/test-assets19.py` — PASS rc0 at run turn (in-flight in HEALTH41, now listed):
  script PRESENT 10812 B at prerun and end; `ASSETS19-AUDIT.md` PRESENT 11731 B.
- `scripts/test-release22.py` — PASS rc0 at run turn (in-flight in HEALTH40/41, now listed):
  script PRESENT 21956 B at prerun and end; `RELEASE22-AUDIT.md` PRESENT 30882 B.
- `scripts/test-hangsynth24.py` — PASS rc0 at run turn (in-flight in HEALTH40/41, now listed):
  script PRESENT 16652 B at prerun and end; `HANGSYNTH24-AUDIT.md` ABSENT,
  `acpi/HANGSYNTH24-AUDIT.md` PRESENT 34020 B at prerun and end.
- `scripts/test-stockready.py` — substitute token only, NOT run here:
  script PRESENT 4102 B at prerun and end.

## Deliberately excluded / in-flight (not run, state at prerun / end capture)

- EXCLUDED obsolete (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, `scripts/test-outcome4.py`,
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — all PRESENT at
  prerun and end (5225 B, 3673 B, 10706 B, 4930 B, unchanged);
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS28 — in flight (listed harness here is status27, run PASS above):
  `scripts/test-status28.py` PRESENT at prerun (14101 B) and end (14150 B,
  changed mid-sweep, end mtime 2026-12-12T02:25:14+02:00);
  `STATUS28-AUDIT.md` PRESENT at prerun and end (35132 B). Not run.
- HANGSYNTH25 — in flight (listed harness here is hangsynth24, run PASS above):
  `scripts/test-hangsynth25.py` ABSENT at prerun and end;
  `HANGSYNTH25-AUDIT.md` ABSENT at prerun and end;
  `acpi/HANGSYNTH25-AUDIT.md` ABSENT at prerun, PRESENT at end (31564 B,
  appeared mid-sweep, end mtime 2026-12-12T02:25:24+02:00). Not run.
- STOCKZIP1 — in flight: `scripts/test-stockzip1.py` ABSENT at prerun and end;
  `STOCKZIP1-AUDIT.md` ABSENT at prerun and end. Not run.
- ASSETS20 — in flight (listed harness here is assets19, run PASS above):
  `scripts/test-assets20.py` PRESENT at prerun and end (11591 B);
  `ASSETS20-AUDIT.md` PRESENT at prerun and end (12600 B). Not run.
- DEVSESS1 — in flight: `scripts/test-devsess1.py` ABSENT at prerun,
  PRESENT at end (3929 B, appeared mid-sweep, end mtime 2026-12-12T02:25:34+02:00);
  `DEVSESS1-AUDIT.md` ABSENT at prerun, PRESENT at end (14658 B,
  appeared mid-sweep). Not run.
- PUSH106-landing — landed (listed harness here is push106, run PASS above;
  was in-flight in HEALTH41): `scripts/test-push106.py` PRESENT at prerun
  and end (9331 B); `PUSH106-AUDIT.md` PRESENT at prerun and end (6421 B).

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

## Delta vs HEALTH41 (clean 12/12 at cfaed56c → 9fec3005)

HEALTH41 was PASS: 12, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 0, TOTAL: 12 at
`cfaed56c3095fb202d6ed5aeda1cf3788b495ca4` → sweep end
`cfaed56c3095fb202d6ed5aeda1cf3788b495ca4` (clean 12/12; HEAD moved to
`9fec3005707ef52f2b2e74ff91ef5d7262f15b67` after HEALTH41 sweep-end).
HEALTH42 is PASS: 12, FAIL-STATE: 0, TRANSIENT-RACE: 0, ABSENT: 0,
TOTAL: 12, HEAD start `9fec3005707ef52f2b2e74ff91ef5d7262f15b67` → end
`9fec3005707ef52f2b2e74ff91ef5d7262f15b67` (HEAD unchanged during sweep;
every sweep run's HEAD-at-end is that SHA).
Delta = PASS ±0, FAIL-STATE ±0, TOTAL ±0.

Overlaps PASS→PASS rc0 (both sweeps): `test-health40.py`,
`test-push105.py`, `test-guide41.py`, `test-webstock1.py`,
`test-status27.py`, `test-release21.py`, `test-safety1.py`.
Newly listed here (in-flight in HEALTH41 or new): `test-health41.py` PASS
(new sweep's own predecessor); `test-push106.py` PASS (was in-flight in
HEALTH41, landing verified above); `test-assets19.py` PASS (was in-flight
in HEALTH41); `test-release22.py` PASS (was in-flight in HEALTH41);
`test-hangsynth24.py` PASS (was in-flight in HEALTH41). Not in this run
list (in HEALTH41, no claim here): `test-health39.py`, `test-assets18.py`,
`test-tmpimage10.py`, `test-hangsynth23.py`, `test-stockready.py`
(substitute token here, present not run).

In-flight state changes since HEALTH41 captures: STATUS28/HANGSYNTH25/
STOCKZIP1/ASSETS20/DEVSESS1/PUSH106-landing now the in-flight set (above);
RELEASE22/ASSETS19/HANGSYNTH24 no longer in flight as such (scripts run
here PASS); PUSH106 script+audit moved ABSENT → PRESENT (landing verified,
commit is current HEAD); STATUS28 script+audit moved ABSENT → PRESENT
(script changed mid-this-sweep); ASSETS20 script+audit PRESENT;
`acpi/HANGSYNTH25-AUDIT.md` and DEVSESS1 script+audit appeared mid-this-sweep
(prerun ABSENT → end PRESENT, above); STOCKZIP1 script+audit still ABSENT;
excluded obsolete TRIAGE2 set unchanged, not run;
`remote-eq-HEAD` holds for push105 and push106 at current HEAD.

## Harness

- `scripts/test-health42.py` (stdlib): asserts count tokens
  (`PASS: 12`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 0`, `TOTAL: 12`), HEAD SHA
  (`9fec3005707ef52f2b2e74ff91ef5d7262f15b67`, start=end; prior
  `cfaed56c3095fb202d6ed5aeda1cf3788b495ca4` delta token),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`, `FAIL harnesses (0): (none)`,
  `remote-eq-HEAD`, every table harness name incl. `scripts/test-stockready.py`,
  each excluded name, and each in-flight name (`scripts/test-status28.py`,
  `STATUS28-AUDIT.md`, `scripts/test-hangsynth25.py`, `HANGSYNTH25-AUDIT.md`,
  `acpi/HANGSYNTH25-AUDIT.md`, `scripts/test-stockzip1.py`, `STOCKZIP1-AUDIT.md`,
  `scripts/test-assets20.py`, `ASSETS20-AUDIT.md`, `scripts/test-devsess1.py`,
  `DEVSESS1-AUDIT.md`, `scripts/test-push106.py`, `PUSH106-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health42/` with count token
  flipped (`PASS: 12` → `PASS: 11`) must FAIL rc1.
- Post-cleanup rerun expected PASS rc0.

## Cleanup

Scratch `tmp/phase-health42/` removed at lane end, verified absent.
Deliverables only: `HEALTH42-AUDIT.md`, `scripts/test-health42.py`,
`logs/phase-health42-*.log`.
