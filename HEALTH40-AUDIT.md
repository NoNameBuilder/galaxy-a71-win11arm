# HEALTH40-AUDIT — harness health snapshot #40 (health39, health38, push104, push105, release21, hangsynth23, status26, assets17, tmpimage10, safety1, guide40, webpit3; 12 of 12 listed present at run turns, 0 ABSENT-SKIP, no substitute run)

Lane HEALTH40 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential; scratch only
`tmp/phase-health40/`, removed at end). Evidence:
`logs/phase-health40-*.log`, never staged by this lane.

Read first: `TRIAGE2-AUDIT.md` — OBSOLETE-BY-DESIGN set
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` is EXPECTED rc1 by
design (snapshot-census harnesses whose pending-build pins the GUIDE36
fold-in intentionally flipped); health sweeps must classify them
OBSOLETE-BY-DESIGN, not FAIL-STATE-regression. Excluded/not run here.

## HEAD (start/end, PUSH105 may land: noted)

- HEAD start: `cfaed56c3095fb202d6ed5aeda1cf3788b495ca4`
  (`logs/phase-health40-prerun.log`, 2026-12-12T02:22:05+02:00).
- HEAD end: `cfaed56c3095fb202d6ed5aeda1cf3788b495ca4`
  (`logs/phase-health40-excluded-end.log`, 2026-12-12T02:22:42+02:00).
  HEAD unchanged start → end; no run in this sweep straddles a HEAD move
  (every executed run appends `HEAD-at-end=cfaed56c3095fb202d6ed5aeda1cf3788b495ca4`).
  PUSH105 may land: noted — `cfaed56c3095fb202d6ed5aeda1cf3788b495ca4` is
  already the PUSH105 commit at start (per `scripts/test-push105.py` PASS:
  COMMIT=`cfaed56c3095fb202d6ed5aeda1cf3788b495ca4`, parent
  `47a4417dc54f1f81f8ce7a7c4adb774008c4ad1e`); `scripts/test-push105.py`
  landed just before this sweep (9005 B, mtime 2026-12-12T02:22:03+02:00,
  git `??` at prerun), run PASS rc0 below; `PUSH105-AUDIT.md` ABSENT at
  prerun and end. No HEAD move during sweep.
- ABSENT-SKIP: 0 — all 12 listed scripts PRESENT at prerun, at run turn,
  and at end (`logs/phase-health40-prerun.log`,
  `logs/phase-health40-excluded-end.log`); no substitute
  `scripts/test-stockready.py` run needed or run.

## Results (12 table rows: 12 listed, 12 executed runs; fail asserts verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health39.py | 0 | (none) | logs/phase-health40-test-health39.py.log |
| scripts/test-health38.py | 0 | (none) | logs/phase-health40-test-health38.py.log |
| scripts/test-push104.py | 0 | (none) | logs/phase-health40-test-push104.py.log |
| scripts/test-push105.py | 0 | (none) | logs/phase-health40-test-push105.py.log |
| scripts/test-release21.py | 0 | (none) | logs/phase-health40-test-release21.py.log |
| scripts/test-hangsynth23.py | 0 | (none) | logs/phase-health40-test-hangsynth23.py.log |
| scripts/test-status26.py | 0 | (none) | logs/phase-health40-test-status26.py.log |
| scripts/test-assets17.py | 0 | (none) | logs/phase-health40-test-assets17.py.log |
| scripts/test-tmpimage10.py | 0 | (none) | logs/phase-health40-test-tmpimage10.py.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health40-test-safety1.py.log |
| scripts/test-guide40.py | 0 | (none) | logs/phase-health40-test-guide40.py.log |
| scripts/test-webpit3.py | 0 | (none) | logs/phase-health40-test-webpit3.py.log |

Per-log overall lines: health39 `PASS`; health38 `PASS`; push104
`OVERALL PASS (0 fail)`; push105 `OVERALL PASS (0 fail)`; release21
`RESULT PASS`; hangsynth23 `RESULT PASS`; status26 `RESULT PASS`;
assets17 `RESULT PASS 79/79`; tmpimage10
`PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`; guide40
`RESULT PASS: 0 failure(s), 22 checks`; webpit3
`RESULT PASS: 0 failure(s), 27 checks`.

FAIL classification:

- None. Zero FAIL-STATE, zero TRANSIENT-RACE (push104/push105
  `remote-eq-HEAD` PASS rc0 at HEAD=`cfaed56c3095fb202d6ed5aeda1cf3788b495ca4`),
  zero ENV (no rc 124/timeout), one run each, no rerun (no retry >1 cap respected).
- `scripts/test-push104.py` — PASS rc0 at run turn: `remote-eq-HEAD remote=cfaed56c3095fb202d6ed5aeda1cf3788b495ca4 HEAD=cfaed56c3095fb202d6ed5aeda1cf3788b495ca4 COMMIT=47a4417dc54f1f81f8ce7a7c4adb774008c4ad1e`
  (its COMMIT is the HEALTH39 HEAD; current HEAD is PUSH105).
  Script PRESENT 9527 B at prerun and end.
- `scripts/test-push105.py` — PASS rc0 at run turn (in-flight in
  HEALTH39, now listed): `remote-eq-HEAD remote=cfaed56c3095fb202d6ed5aeda1cf3788b495ca4 HEAD=cfaed56c3095fb202d6ed5aeda1cf3788b495ca4 COMMIT=cfaed56c3095fb202d6ed5aeda1cf3788b495ca4`.
  Script PRESENT 9005 B at prerun and end (git `??` at prerun);
  `PUSH105-AUDIT.md` ABSENT at prerun and end.
- `scripts/test-status26.py` — PASS rc0 at run turn (overlap, was listed in HEALTH39):
  script PRESENT 12691 B at prerun and end.
- `scripts/test-assets17.py` — PASS rc0 at run turn (in-flight in HEALTH39, now listed; script landed mid-HEALTH39-sweep):
  script PRESENT 10389 B at prerun and end.
- `scripts/test-release21.py` — PASS rc0 at run turn (in-flight in HEALTH39, now listed):
  script PRESENT 21642 B at prerun and end.
- `scripts/test-hangsynth23.py` — PASS rc0 at run turn (in-flight in HEALTH39, now listed):
  script PRESENT 16255 B at prerun and end; `HANGSYNTH23-AUDIT.md` ABSENT,
  `acpi/HANGSYNTH23-AUDIT.md` PRESENT 30566 B at prerun and end.

## Deliberately excluded / in-flight (not run, state at prerun / end capture)

- EXCLUDED obsolete (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, `scripts/test-outcome4.py`,
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — all PRESENT at
  prerun and end (5225 B, 3673 B, 10706 B, 4930 B, unchanged);
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS27 — in flight (listed harness here is status26, run PASS above):
  `scripts/test-status27.py` PRESENT at prerun and end (13733 B, git `??`);
  `STATUS27-AUDIT.md` PRESENT at prerun and end (34483 B). Not run.
- RELEASE22 — in flight (listed harness here is release21, run PASS above):
  `scripts/test-release22.py` ABSENT at prerun and end;
  `RELEASE22-AUDIT.md` ABSENT at prerun and end. Not run.
- HANGSYNTH24 — in flight (listed harness here is hangsynth23, run PASS above):
  `scripts/test-hangsynth24.py` ABSENT at prerun, PRESENT at end (16281 B,
  mtime 2026-12-12T02:22:14+02:00, landed mid-sweep);
  `HANGSYNTH24-AUDIT.md` ABSENT at prerun and end;
  `acpi/HANGSYNTH24-AUDIT.md` PRESENT at prerun and end (32219 B). Not run.
- WEBSTOCK1 — in flight (no webstock harness listed here):
  `scripts/test-webstock1.py` PRESENT at prerun and end (3345 B, git `??`);
  `WEBSTOCK1-AUDIT.md` PRESENT at prerun and end (10786 B). Not run.
- ASSETS18 — in flight (listed harness here is assets17, run PASS above):
  `scripts/test-assets18.py` PRESENT at prerun and end (10910 B, git `??`);
  `ASSETS18-AUDIT.md` PRESENT at prerun and end (11869 B). Not run.
- PUSH105 — in flight / listed (run PASS above): `scripts/test-push105.py`
  PRESENT at prerun and end (9005 B, git `??`);
  `PUSH105-AUDIT.md` ABSENT at prerun and end. HEAD already at PUSH105
  commit `cfaed56c3095fb202d6ed5aeda1cf3788b495ca4` start through end (PUSH105 may land: note above).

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

## Delta vs HEALTH39 (clean 12/12 at 47a4417d)

HEALTH39 was PASS: 12, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 0, TOTAL: 12 at
`47a4417dc54f1f81f8ce7a7c4adb774008c4ad1e` → end
`47a4417dc54f1f81f8ce7a7c4adb774008c4ad1e` (clean 12/12).
HEALTH40 is PASS: 12, FAIL-STATE: 0, TRANSIENT-RACE: 0, ABSENT: 0,
TOTAL: 12, HEAD start `cfaed56c3095fb202d6ed5aeda1cf3788b495ca4` → end
`cfaed56c3095fb202d6ed5aeda1cf3788b495ca4` (HEAD unchanged during sweep;
every run's HEAD-at-end is that SHA; HEAD moved once since HEALTH39:
`47a4417dc54f1f81f8ce7a7c4adb774008c4ad1e` → `cfaed56c3095fb202d6ed5aeda1cf3788b495ca4`, the PUSH105 commit).
Delta = PASS ±0, FAIL-STATE ±0, TOTAL ±0.

Overlaps PASS→PASS rc0 (both sweeps): `test-health38.py`,
`test-push104.py`, `test-status26.py`, `test-tmpimage10.py`,
`test-safety1.py`, `test-guide40.py`.
Newly listed here (in-flight in HEALTH39 or new): `test-health39.py` PASS
(new sweep's own predecessor); `test-push105.py` PASS (was in-flight/next in
HEALTH39, script now present, HEAD is its commit); `test-release21.py` PASS
(was in-flight in HEALTH39); `test-hangsynth23.py` PASS (was in-flight in
HEALTH39); `test-assets17.py` PASS (was in-flight in HEALTH39, script landed
mid-HEALTH39-sweep); `test-webpit3.py` PASS (new listing). Not in this run
list (in HEALTH39, no claim here): `test-health37.py`, `test-push103.py`,
`test-guide39.py`, `test-status22.py`, `test-hangsynth20.py`, `test-assets16.py`.

In-flight state changes since HEALTH39 captures: STATUS27/RELEASE22/
HANGSYNTH24/WEBSTOCK1/ASSETS18/PUSH105 now the in-flight set (above);
RELEASE21/HANGSYNTH23/ASSETS17/PUSH105 no longer in flight as such (scripts
run here PASS; PUSH105-AUDIT.md still ABSENT); STATUS27/ASSETS18/WEBSTOCK1
scripts moved ABSENT → PRESENT since HEALTH39 prerun; HANGSYNTH24 script
landed mid-this-sweep (prerun ABSENT → end PRESENT); RELEASE22 script+audit
still ABSENT; excluded obsolete TRIAGE2 set unchanged, not run;
`remote-eq-HEAD` holds for push104/push105 at current HEAD.

## Harness

- `scripts/test-health40.py` (stdlib): asserts count tokens
  (`PASS: 12`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 0`, `TOTAL: 12`), HEAD SHA
  (`cfaed56c3095fb202d6ed5aeda1cf3788b495ca4`, start=end) and prior
  `47a4417dc54f1f81f8ce7a7c4adb774008c4ad1e`,
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`, `FAIL harnesses (0): (none)`,
  `remote-eq-HEAD`, every table harness name incl. `scripts/test-stockready.py`,
  each excluded name, and each in-flight name (`scripts/test-status27.py`,
  `STATUS27-AUDIT.md`, `scripts/test-release22.py`, `RELEASE22-AUDIT.md`,
  `scripts/test-hangsynth24.py`, `HANGSYNTH24-AUDIT.md`,
  `acpi/HANGSYNTH24-AUDIT.md`, `scripts/test-webstock1.py`,
  `WEBSTOCK1-AUDIT.md`, `scripts/test-assets18.py`, `ASSETS18-AUDIT.md`,
  `scripts/test-push105.py`, `PUSH105-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health40/` with count token
  flipped (`PASS: 12` → `PASS: 11`) must FAIL rc1.
- Post-cleanup rerun expected PASS rc0.

## Cleanup

Scratch `tmp/phase-health40/` removed at lane end, verified absent.
Deliverables only: `HEALTH40-AUDIT.md`, `scripts/test-health40.py`,
`logs/phase-health40-*.log`.
