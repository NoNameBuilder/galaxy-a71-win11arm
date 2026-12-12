# HEALTH38-AUDIT — harness health snapshot #38 (health37, health36, safety1, guide39, status22, hangsynth20, push103, guide40, status24, status25, hangsynth21, hangsynth22; 12 of 12 listed present at run turns, 0 ABSENT-SKIP, no substitute run)

Lane HEALTH38 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential; scratch only
`tmp/phase-health38/`, removed at end). Evidence:
`logs/phase-health38-*.log`, never staged by this lane.

Read first: `TRIAGE2-AUDIT.md` — OBSOLETE-BY-DESIGN set
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` is EXPECTED rc1 by
design (snapshot-census harnesses whose pending-build pins the GUIDE36
fold-in intentionally flipped); health sweeps must classify them
OBSOLETE-BY-DESIGN, not FAIL-STATE-regression. Excluded/not run here.

## HEAD (start/end, PUSH104 may land noted)

- HEAD start: `bf52108bbc0f6ed2bcbc68ed7c6aae6b4ed74a82`
  (`logs/phase-health38-prerun.log`, 2026-12-12T02:18:09+02:00).
- HEAD end: `47a4417dc54f1f81f8ce7a7c4adb774008c4ad1e`
  (`logs/phase-health38-excluded-end.log`, 2026-12-12T02:18:55+02:00).
  HEAD moved `bf52108bbc0f6ed2bcbc68ed7c6aae6b4ed74a82` →
  `47a4417dc54f1f81f8ce7a7c4adb774008c4ad1e` after the 12 runs and before
  the end capture; no run in this sweep straddles a HEAD move (every
  executed run appends `HEAD-at-end=bf52108bbc0f6ed2bcbc68ed7c6aae6b4ed74a82`).
  PUSH104 may land (noted per lane): `scripts/test-push104.py` ABSENT at
  prerun and end; `PUSH104-AUDIT.md` ABSENT at both; the HEAD move is
  noted, no PUSH104 result claimed.
- ABSENT-SKIP: 0 — all 12 listed scripts PRESENT at prerun, at run turn,
  and at end (`logs/phase-health38-prerun.log`,
  `logs/phase-health38-excluded-end.log`); no substitute
  `scripts/test-stockready.py` run needed or run.

## Results (12 table rows: 12 listed, 12 executed runs; fail asserts verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health37.py | 0 | (none) | logs/phase-health38-test-health37.py.log |
| scripts/test-health36.py | 0 | (none) | logs/phase-health38-test-health36.py.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health38-test-safety1.py.log |
| scripts/test-guide39.py | 0 | (none) | logs/phase-health38-test-guide39.py.log |
| scripts/test-status22.py | 0 | (none) | logs/phase-health38-test-status22.py.log |
| scripts/test-hangsynth20.py | 0 | (none) | logs/phase-health38-test-hangsynth20.py.log |
| scripts/test-push103.py | 0 | (none) | logs/phase-health38-test-push103.py.log |
| scripts/test-guide40.py | 0 | (none) | logs/phase-health38-test-guide40.py.log |
| scripts/test-status24.py | 0 | (none) | logs/phase-health38-test-status24.py.log |
| scripts/test-status25.py | 0 | (none) | logs/phase-health38-test-status25.py.log |
| scripts/test-hangsynth21.py | 0 | (none) | logs/phase-health38-test-hangsynth21.py.log |
| scripts/test-hangsynth22.py | 0 | (none) | logs/phase-health38-test-hangsynth22.py.log |

Per-log overall lines: health37 `PASS`; health36 `PASS`; safety1
`RESULT PASS: 0 failure(s), 43 checks`; guide39
`RESULT PASS: 0 failure(s), 16 checks`; status22 `RESULT PASS`;
hangsynth20 `RESULT PASS`; push103 `OVERALL PASS (0 fail)`; guide40
`RESULT PASS: 0 failure(s), 22 checks`; status24 `RESULT PASS`;
status25 `RESULT PASS`; hangsynth21 `RESULT PASS`; hangsynth22
`RESULT PASS`.

FAIL classification:

- None. Zero FAIL-STATE, zero TRANSIENT-RACE (push103 `remote-eq-HEAD`
  PASS rc0 at HEAD=`bf52108bbc0f6ed2bcbc68ed7c6aae6b4ed74a82`), zero ENV
  (no rc 124/timeout), one run each, no rerun (no retry >1 cap respected).
- `scripts/test-push103.py` — PASS rc0 at run turn: `remote-eq-HEAD remote=bf52108bbc0f6ed2bcbc68ed7c6aae6b4ed74a82 HEAD=bf52108bbc0f6ed2bcbc68ed7c6aae6b4ed74a82 COMMIT=bf52108bbc0f6ed2bcbc68ed7c6aae6b4ed74a82`
  (its COMMIT is the HEAD-start above; HEAD moved only after the runs).
  Script PRESENT 9549 B at prerun and end; `PUSH103-AUDIT.md` PRESENT at
  end (6146 B, mtime 2026-12-12T02:16:13+02:00).
- `scripts/test-status25.py` — PASS rc0 at run turn (in-flight in
  HEALTH37, now listed): script PRESENT 12316 B at prerun and end;
  `STATUS25-AUDIT.md` PRESENT at end (32147 B).
- `scripts/test-hangsynth22.py` — PASS rc0 at run turn (in-flight in
  HEALTH37, now listed): script PRESENT 16695 B at prerun and end (git
  `??` at prerun and end); `HANGSYNTH22-AUDIT.md` ABSENT at end;
  `acpi/HANGSYNTH22-AUDIT.md` PRESENT at end (30842 B).

## Deliberately excluded / in-flight (not run, state at prerun / end capture)

- EXCLUDED obsolete (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, `scripts/test-outcome4.py`,
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — all PRESENT at
  prerun and end (5225 B, 3673 B, 10706 B, 4930 B, unchanged);
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS26 — in flight (listed harness here is status25, run PASS above;
  status22/status24 also run PASS): `scripts/test-status26.py` PRESENT at
  prerun and end (12691 B); `STATUS26-AUDIT.md` PRESENT at prerun and end
  (32013 B). Not run.
- RELEASE21 — in flight (no release harness listed here):
  `scripts/test-release21.py` ABSENT at prerun and end;
  `RELEASE21-AUDIT.md` ABSENT at prerun and end. Not run.
- HANGSYNTH23 — in flight (listed harnesses here are hangsynth20/
  hangsynth21/hangsynth22, all run PASS above):
  `scripts/test-hangsynth23.py` ABSENT at prerun and end;
  `HANGSYNTH23-AUDIT.md` ABSENT at prerun and end;
  `acpi/HANGSYNTH23-AUDIT.md` PRESENT at prerun (30021 B) and end
  (30566 B, mtime 2026-12-12T02:18:54+02:00). Not run.
- ASSETS16 — in flight (no assets harness listed here):
  `scripts/test-assets16.py` ABSENT at prerun, PRESENT at end (10217 B,
  mtime 2026-12-12T02:18:15+02:00, landed mid-sweep);
  `ASSETS16-AUDIT.md` PRESENT at prerun and end (10977 B). Not run.
- PUSH104 — in flight (listed harness here is push103, run PASS above):
  `scripts/test-push104.py` ABSENT at prerun and end;
  `PUSH104-AUDIT.md` ABSENT at prerun and end. Not run. HEAD moved
  `bf52108bbc0f6ed2bcbc68ed7c6aae6b4ed74a82` →
  `47a4417dc54f1f81f8ce7a7c4adb774008c4ad1e` after the runs (see HEAD
  section); no PUSH104 script was present to claim.
- WEBSTOCK1 — in flight (no webstock harness listed here):
  `scripts/test-webstock1.py` ABSENT at prerun and end;
  `WEBSTOCK1-AUDIT.md` ABSENT at prerun and end. Not run.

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

## Delta vs HEALTH37 (clean 12/12 at bf52108b)

HEALTH37 was PASS: 12, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 0, TOTAL: 12 at
`bf52108bbc0f6ed2bcbc68ed7c6aae6b4ed74a82` → end
`bf52108bbc0f6ed2bcbc68ed7c6aae6b4ed74a82` (clean 12/12 at bf52108b).
HEALTH38 is PASS: 12, FAIL-STATE: 0, TRANSIENT-RACE: 0, ABSENT: 0,
TOTAL: 12, HEAD start `bf52108bbc0f6ed2bcbc68ed7c6aae6b4ed74a82` → end
`47a4417dc54f1f81f8ce7a7c4adb774008c4ad1e` (HEAD moved after the runs,
before the end capture; every run's HEAD-at-end is the start SHA).
Delta = PASS ±0, FAIL-STATE ±0, TOTAL ±0.

Overlaps PASS→PASS rc0 (both sweeps): `test-health36.py`,
`test-safety1.py`, `test-guide39.py`, `test-status22.py`,
`test-hangsynth20.py`, `test-guide40.py`, `test-status24.py`,
`test-hangsynth21.py`.
Newly listed here (in-flight in HEALTH37): `test-health37.py` PASS
(new sweep's own predecessor); `test-push103.py` PASS (script landed
mid-HEALTH37-sweep, audit present at end here); `test-status25.py` PASS
(was in-flight in HEALTH37); `test-hangsynth22.py` PASS (was in-flight
in HEALTH37). Not in this run list (in HEALTH37, no claim here):
`test-push102.py`, `test-assets13.py`, `test-assets14.py`,
`test-release19.py`.

In-flight state changes since HEALTH37 captures: STATUS26/RELEASE21/
HANGSYNTH23/ASSETS16/PUSH104/WEBSTOCK1 now the in-flight set (above);
STATUS25/RELEASE20/HANGSYNTH22/ASSETS15/PUSH103/SHAFIX48 no longer in
flight as such (STATUS25/HANGSYNTH22/PUSH103 scripts run here PASS;
RELEASE20/ASSETS15/SHAFIX48 not in this run list, no claim here);
ASSETS16 script landed mid-sweep (prerun ABSENT → end PRESENT);
excluded obsolete TRIAGE2 set unchanged, not run; `remote-eq-HEAD`
holds for push103 at HEAD-start.

## Harness

- `scripts/test-health38.py` (stdlib): asserts count tokens
  (`PASS: 12`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 0`, `TOTAL: 12`), HEAD SHAs
  (`bf52108bbc0f6ed2bcbc68ed7c6aae6b4ed74a82`,
  `47a4417dc54f1f81f8ce7a7c4adb774008c4ad1e`), `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`, `FAIL harnesses (0): (none)`, `remote-eq-HEAD`,
  every table harness name incl. `scripts/test-stockready.py`, each
  excluded name, and each in-flight name (`scripts/test-status26.py`,
  `STATUS26-AUDIT.md`, `scripts/test-release21.py`, `RELEASE21-AUDIT.md`,
  `scripts/test-hangsynth23.py`, `HANGSYNTH23-AUDIT.md`,
  `acpi/HANGSYNTH23-AUDIT.md`, `scripts/test-assets16.py`,
  `ASSETS16-AUDIT.md`, `scripts/test-push104.py`, `PUSH104-AUDIT.md`,
  `scripts/test-webstock1.py`, `WEBSTOCK1-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health38/` with count token
  flipped (`PASS: 12` → `PASS: 11`) must FAIL rc1.
- Post-cleanup rerun expected PASS rc0.

## Cleanup

Scratch `tmp/phase-health38/` removed at lane end, verified absent.
Deliverables only: `HEALTH38-AUDIT.md`, `scripts/test-health38.py`,
`logs/phase-health38-*.log`.
