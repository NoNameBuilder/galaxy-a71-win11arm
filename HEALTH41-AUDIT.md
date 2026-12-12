# HEALTH41-AUDIT — harness health snapshot #41 (health40, health39, push105, guide41, webstock1, status27, assets18, tmpimage10, release21, hangsynth23, safety1, stockready; 12 of 12 listed present at run turns, 0 ABSENT-SKIP, no substitute run)

Lane HEALTH41 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential; scratch only
`tmp/phase-health41/`, removed at end). Evidence:
`logs/phase-health41-*.log`, never staged by this lane.

Read first: `TRIAGE2-AUDIT.md` — OBSOLETE-BY-DESIGN set
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` is EXPECTED rc1 by
design (snapshot-census harnesses whose pending-build pins the GUIDE36
fold-in intentionally flipped); health sweeps must classify them
OBSOLETE-BY-DESIGN, not FAIL-STATE-regression. Excluded/not run here.

## HEAD (start/end, PUSH106 may land: noted)

- HEAD start: `cfaed56c3095fb202d6ed5aeda1cf3788b495ca4`
  (`logs/phase-health41-prerun.log`, 2026-12-12T02:23:51+02:00).
- HEAD end: `cfaed56c3095fb202d6ed5aeda1cf3788b495ca4`
  (`logs/phase-health41-excluded-end.log`, 2026-12-12T02:23:53+02:00).
  HEAD unchanged start → end; no run in this sweep straddles a HEAD move
  (every executed run appends `HEAD-at-end=cfaed56c3095fb202d6ed5aeda1cf3788b495ca4`).
  PUSH106 may land: noted — `scripts/test-push106.py` and
  `PUSH106-AUDIT.md` ABSENT at prerun and end; no PUSH106 commit landed
  during sweep. HEAD moved after sweep-end capture, before harness
  self-check/delivery: `9fec3005707ef52f2b2e74ff91ef5d7262f15b67`
  (`logs/phase-health41-test-health41.py.log` HEAD-at-end; commit
  `9fec300 work: webstock1 slot-order proven, status26/27, health38 clean, assets15/16, push105 record` — not PUSH106; push106 script+audit still ABSENT at that capture).
  At sweep end HEAD was still the PUSH105 commit
  `cfaed56c3095fb202d6ed5aeda1cf3788b495ca4` (per `scripts/test-push105.py`
  PASS: COMMIT=`cfaed56c3095fb202d6ed5aeda1cf3788b495ca4`, parent
  `47a4417dc54f1f81f8ce7a7c4adb774008c4ad1e`).
- ABSENT-SKIP: 0 — all 12 listed scripts PRESENT at prerun, at run turn,
  and at end (`logs/phase-health41-prerun.log`,
  `logs/phase-health41-excluded-end.log`); no substitute
  `scripts/test-guide40.py` run needed or run.

## Results (12 table rows: 12 listed, 12 executed runs; fail asserts verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health40.py | 0 | (none) | logs/phase-health41-test-health40.py.log |
| scripts/test-health39.py | 0 | (none) | logs/phase-health41-test-health39.py.log |
| scripts/test-push105.py | 0 | (none) | logs/phase-health41-test-push105.py.log |
| scripts/test-guide41.py | 0 | (none) | logs/phase-health41-test-guide41.py.log |
| scripts/test-webstock1.py | 0 | (none) | logs/phase-health41-test-webstock1.py.log |
| scripts/test-status27.py | 0 | (none) | logs/phase-health41-test-status27.py.log |
| scripts/test-assets18.py | 0 | (none) | logs/phase-health41-test-assets18.py.log |
| scripts/test-tmpimage10.py | 0 | (none) | logs/phase-health41-test-tmpimage10.py.log |
| scripts/test-release21.py | 0 | (none) | logs/phase-health41-test-release21.py.log |
| scripts/test-hangsynth23.py | 0 | (none) | logs/phase-health41-test-hangsynth23.py.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health41-test-safety1.py.log |
| scripts/test-stockready.py | 0 | (none) | logs/phase-health41-test-stockready.py.log |

Per-log overall lines: health40 `PASS`; health39 `PASS`; push105
`OVERALL PASS (0 fail)`; guide41 `RESULT PASS: 0 failure(s), 19 checks`;
webstock1 `PASS`; status27 `RESULT PASS`;
assets18 `RESULT PASS 83/83`; tmpimage10
`PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`;
release21 `RESULT PASS`; hangsynth23 `RESULT PASS`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`; stockready `PASS`.

FAIL classification:

- None. Zero FAIL-STATE, zero TRANSIENT-RACE (push105
  `remote-eq-HEAD` PASS rc0 at HEAD=`cfaed56c3095fb202d6ed5aeda1cf3788b495ca4`),
  zero ENV (no rc 124/timeout), one run each, no rerun (no retry >1 cap respected).
- `scripts/test-push105.py` — PASS rc0 at run turn:
  `remote-eq-HEAD remote=cfaed56c3095fb202d6ed5aeda1cf3788b495ca4 HEAD=cfaed56c3095fb202d6ed5aeda1cf3788b495ca4 COMMIT=cfaed56c3095fb202d6ed5aeda1cf3788b495ca4`.
  Script PRESENT 9005 B at prerun and end; `PUSH105-AUDIT.md` PRESENT
  5906 B at prerun and end.
- `scripts/test-guide41.py` — PASS rc0 at run turn (was in-flight/next in HEALTH40):
  script PRESENT 4761 B at prerun and end; `GUIDE41-AUDIT.md` PRESENT 3525 B.
- `scripts/test-webstock1.py` — PASS rc0 at run turn (in-flight in HEALTH40, now listed):
  script PRESENT 3345 B at prerun and end; `WEBSTOCK1-AUDIT.md` PRESENT 10786 B.
- `scripts/test-status27.py` — PASS rc0 at run turn (in-flight in HEALTH40, now listed):
  script PRESENT 13733 B at prerun and end; `STATUS27-AUDIT.md` PRESENT 34483 B.
- `scripts/test-assets18.py` — PASS rc0 at run turn (in-flight in HEALTH40, now listed):
  script PRESENT 10910 B at prerun and end; `ASSETS18-AUDIT.md` PRESENT 11869 B.
- `scripts/test-release21.py` — PASS rc0 at run turn (listed in HEALTH40):
  script PRESENT 21642 B at prerun and end; `RELEASE21-AUDIT.md` PRESENT 28892 B.
- `scripts/test-hangsynth23.py` — PASS rc0 at run turn (listed in HEALTH40):
  script PRESENT 16255 B at prerun and end; `HANGSYNTH23-AUDIT.md` ABSENT,
  `acpi/HANGSYNTH23-AUDIT.md` PRESENT 30566 B at prerun and end.
- `scripts/test-stockready.py` — PASS rc0 at run turn (new listing here, substitute token in HEALTH40):
  script PRESENT 4102 B at prerun and end.

## Deliberately excluded / in-flight (not run, state at prerun / end capture)

- EXCLUDED obsolete (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, `scripts/test-outcome4.py`,
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — all PRESENT at
  prerun and end (5225 B, 3673 B, 10706 B, 4930 B, unchanged);
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS28 — in flight (listed harness here is status27, run PASS above):
  `scripts/test-status28.py` ABSENT at prerun and end;
  `STATUS28-AUDIT.md` ABSENT at prerun and end. Not run.
- RELEASE22 — in flight (listed harness here is release21, run PASS above):
  `scripts/test-release22.py` PRESENT at prerun and end (21956 B);
  `RELEASE22-AUDIT.md` PRESENT at prerun and end (30882 B). Not run.
- HANGSYNTH24 — in flight (listed harness here is hangsynth23, run PASS above):
  `scripts/test-hangsynth24.py` PRESENT at prerun and end (16652 B);
  `HANGSYNTH24-AUDIT.md` ABSENT at prerun and end;
  `acpi/HANGSYNTH24-AUDIT.md` PRESENT at prerun and end (34020 B). Not run.
- ASSETS19 — in flight (listed harness here is assets18, run PASS above):
  `scripts/test-assets19.py` PRESENT at prerun (11006 B) and end (10812 B,
  changed mid-sweep, end mtime 2026-12-12T02:23:52+02:00);
  `ASSETS19-AUDIT.md` PRESENT at prerun and end (11731 B). Not run.
- PUSH106 — in flight (listed harness here is push105, run PASS above):
  `scripts/test-push106.py` ABSENT at prerun and end;
  `PUSH106-AUDIT.md` ABSENT at prerun and end. Not run. PUSH106 may land: noted — HEAD unchanged start→end (above).
- TMPIMAGE11 — in flight (listed harness here is tmpimage10, run PASS above):
  `scripts/test-tmpimage11.py` ABSENT at prerun and end;
  `TMPIMAGE11-AUDIT.md` ABSENT at prerun and end. Not run.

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

## Delta vs HEALTH40 (clean 12/12 at cfaed56c)

HEALTH40 was PASS: 12, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 0, TOTAL: 12 at
`cfaed56c3095fb202d6ed5aeda1cf3788b495ca4` → end
`cfaed56c3095fb202d6ed5aeda1cf3788b495ca4` (clean 12/12).
HEALTH41 is PASS: 12, FAIL-STATE: 0, TRANSIENT-RACE: 0, ABSENT: 0,
TOTAL: 12, HEAD start `cfaed56c3095fb202d6ed5aeda1cf3788b495ca4` → sweep end
`cfaed56c3095fb202d6ed5aeda1cf3788b495ca4` (HEAD unchanged during sweep;
every sweep run's HEAD-at-end is that SHA; HEAD moved to
`9fec3005707ef52f2b2e74ff91ef5d7262f15b67` after sweep-end, before delivery).
Delta = PASS ±0, FAIL-STATE ±0, TOTAL ±0.

Overlaps PASS→PASS rc0 (both sweeps): `test-health39.py`,
`test-push105.py`, `test-release21.py`, `test-hangsynth23.py`,
`test-tmpimage10.py`, `test-safety1.py`.
Newly listed here (in-flight in HEALTH40 or new): `test-health40.py` PASS
(new sweep's own predecessor); `test-guide41.py` PASS (new);
`test-webstock1.py` PASS (was in-flight in HEALTH40);
`test-status27.py` PASS (was in-flight in HEALTH40);
`test-assets18.py` PASS (was in-flight in HEALTH40);
`test-stockready.py` PASS (new listing). Not in this run
list (in HEALTH40, no claim here): `test-health38.py`, `test-push104.py`,
`test-status26.py`, `test-assets17.py`, `test-guide40.py`, `test-webpit3.py`.

In-flight state changes since HEALTH40 captures: STATUS28/RELEASE22/
HANGSYNTH24/ASSETS19/PUSH106/TMPIMAGE11 now the in-flight set (above);
STATUS27/ASSETS18/WEBSTOCK1 no longer in flight as such (scripts
run here PASS); RELEASE22 script+audit moved ABSENT → PRESENT since
HEALTH40 prerun/end; HANGSYNTH24 script moved ABSENT(at HEALTH40 prerun) →
PRESENT; ASSETS19 script+audit new PRESENT (script changed mid-this-sweep);
STATUS28/PUSH106/TMPIMAGE11 script+audit still ABSENT;
excluded obsolete TRIAGE2 set unchanged, not run;
`remote-eq-HEAD` holds for push105 at current HEAD.

## Harness

- `scripts/test-health41.py` (stdlib): asserts count tokens
  (`PASS: 12`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 0`, `TOTAL: 12`), HEAD SHA
  (`cfaed56c3095fb202d6ed5aeda1cf3788b495ca4`, start=end),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`, `FAIL harnesses (0): (none)`,
  `remote-eq-HEAD`, every table harness name incl. `scripts/test-guide40.py`,
  each excluded name, and each in-flight name (`scripts/test-status28.py`,
  `STATUS28-AUDIT.md`, `scripts/test-release22.py`, `RELEASE22-AUDIT.md`,
  `scripts/test-hangsynth24.py`, `HANGSYNTH24-AUDIT.md`,
  `acpi/HANGSYNTH24-AUDIT.md`, `scripts/test-assets19.py`,
  `ASSETS19-AUDIT.md`, `scripts/test-push106.py`, `PUSH106-AUDIT.md`,
  `scripts/test-tmpimage11.py`, `TMPIMAGE11-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health41/` with count token
  flipped (`PASS: 12` → `PASS: 11`) must FAIL rc1.
- Post-cleanup rerun expected PASS rc0.

## Cleanup

Scratch `tmp/phase-health41/` removed at lane end, verified absent.
Deliverables only: `HEALTH41-AUDIT.md`, `scripts/test-health41.py`,
`logs/phase-health41-*.log`.
