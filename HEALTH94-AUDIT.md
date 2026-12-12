# HEALTH94-AUDIT — harness health snapshot #94 (health93, health92, push168, push169 ABSENT-SKIP, pitgate10, hangrc2, hangsynth66, hangsynth67 ABSENT-SKIP, release67 ABSENT-SKIP, assets83, tmpimage80 ABSENT-SKIP, status75, substitute stockready2; 8 of 12 listed present at turn, 4 ABSENT-SKIP + substitute stockready2 once; 9 executed runs)

Lane HEALTH94 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `timeout 60`, sequential, one run each, no retry;
wrapped runs use `nice -n 10 timeout 60`; scratch only
`tmp/phase-health94/`, removed at end). Evidence:
`logs/phase-health94-*.log`, never staged by this lane.

Read first: `TRIAGE2-AUDIT.md` — OBSOLETE-BY-DESIGN set
`scripts/test-guide35.py`, forbidden-name (short: outcome4),
`scripts/test-specx2.py`, `scripts/test-guide33.py` is EXPECTED rc1 by
design (snapshot-census harnesses whose pending-build pins the GUIDE36
fold-in intentionally flipped); health sweeps must classify them
OBSOLETE-BY-DESIGN, not FAIL-STATE-regression. Excluded/not run here.
EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state below.
Full forbidden filename not reproduced in this audit/harness per brief;
that file was not created, edited, or run by this lane. The brief
never-run/create instruction for that file was obeyed (short name only here).

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief): push
remote-eq-HEAD lag = TRANSIENT-RACE class with line quoted verbatim, do
NOT call FAIL-STATE for pure HEAD-move lag. No occurrence this sweep:
push168 executed PASS remote-eq-HEAD (remote == HEAD ==
`be06d14c86055b5476bb9d2747a003d036633f9b` at its turn, COMMIT=be06d14c),
push169 ABSENT-SKIP (not run, no lag line). Classified TRANSIENT-RACE: 0.

## HEAD (start/end)

- HEAD start: `be06d14c86055b5476bb9d2747a003d036633f9b`
  (first capture `logs/phase-health94-prerun.log` HEAD-start
  `be06d14c86055b5476bb9d2747a003d036633f9b`; brief expected HEAD
  be06d14c PUSH168 per HEALTH93 end).
- HEAD prerun: `be06d14c86055b5476bb9d2747a003d036633f9b`
  (`logs/phase-health94-prerun.log` HEAD-prerun
  `be06d14c86055b5476bb9d2747a003d036633f9b`).
- HEAD turns/end: `be06d14c86055b5476bb9d2747a003d036633f9b`
  (runner HEAD-at-turn captures
  `be06d14c86055b5476bb9d2747a003d036633f9b` at every turn;
  `logs/phase-health94-end.log` HEAD-end
  `be06d14c86055b5476bb9d2747a003d036633f9b`). HEAD unchanged through
  end capture; after end capture (during audit/harness writing) HEAD
  moved to `093a3aec29c966d0f660da13fcca2df228e27078`
  (`logs/phase-health94-cleanup.log` HEAD-at-cleanup and
  `logs/phase-health94-test-health94.log` HEAD-at-turn
  `093a3aec29c966d0f660da13fcca2df228e27078`). No harness re-run after
  that move; turn results above governed by be06d14c turns/end capture.
- ABSENT-SKIP: 4 at run turn — `scripts/test-push169.py`,
  `scripts/test-hangsynth67.py`, `scripts/test-release67.py`,
  `scripts/test-tmpimage80.py` ABSENT at turn (not run); substitute
  `scripts/test-stockready2.py` PRESENT 8236 B at prerun/turn/end, run
  once PASS rc0. Other 8 listed PRESENT at their turn. No retry (each
  harness run once).

## Results (13 table rows: 12 listed incl. 4 ABSENT-SKIP + 1 substitute = 9 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health93.py | 0 | (none) | logs/phase-health94-test-health93.log |
| scripts/test-health92.py | 0 | (none) | logs/phase-health94-test-health92.log |
| scripts/test-push168.py | 0 | (none) | logs/phase-health94-test-push168.log |
| scripts/test-push169.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-push169.py` absent at turn (not run) | logs/phase-health94-test-push169.log |
| scripts/test-pitgate10.py | 0 | (none) | logs/phase-health94-test-pitgate10.log |
| scripts/test-hangrc2.py | 0 | (none) | logs/phase-health94-test-hangrc2.log |
| scripts/test-hangsynth66.py | 0 | (none) | logs/phase-health94-test-hangsynth66.log |
| scripts/test-hangsynth67.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-hangsynth67.py` absent at turn (not run) | logs/phase-health94-test-hangsynth67.log |
| scripts/test-release67.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-release67.py` absent at turn (not run) | logs/phase-health94-test-release67.log |
| scripts/test-assets83.py | 0 | (none) | logs/phase-health94-test-assets83.log |
| scripts/test-tmpimage80.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-tmpimage80.py` absent at turn (not run) | logs/phase-health94-test-tmpimage80.log |
| scripts/test-status75.py | 0 | (none) | logs/phase-health94-test-status75.log |
| scripts/test-stockready2.py (substitute for absent listed slots) | 0 | (none) | logs/phase-health94-test-stockready2.log |

Per-log overall lines: health93 `PASS`;
health92 `PASS`;
push168 `PASS remote-eq-HEAD remote=be06d14c86055b5476bb9d2747a003d036633f9b HEAD=be06d14c86055b5476bb9d2747a003d036633f9b COMMIT=be06d14c86055b5476bb9d2747a003d036633f9b` + `OVERALL PASS (0 fail)`;
pitgate10 `RESULT PASS: 0 failure(s), 51 checks`;
hangrc2 `RESULT PASS`;
hangsynth66 `RESULT PASS`;
assets83 `RESULT PASS 147/147`;
status75 `RESULT PASS`;
stockready2 (substitute) `PASS`. No Traceback in any executed log.

FAIL classification:

- FAIL-STATE: 0 — none; one run each, no retry.
- TRANSIENT-RACE: 0 — no occurrence; push168 PASS remote-eq-HEAD
  above, push169 ABSENT-SKIP not run, per brief not FAIL-STATE for pure
  HEAD-move lag.
- ENV: 0 (no rc 124/timeout, no Traceback), one run each, no retry.
- ABSENT: 4 — `scripts/test-push169.py`, `scripts/test-hangsynth67.py`,
  `scripts/test-release67.py`, `scripts/test-tmpimage80.py` at turn
  (substitute stockready2 PASS, run once).
- `scripts/test-health93.py` — PASS rc0: script PRESENT 3312 B at prerun/turn/end; `HEALTH93-AUDIT.md` PRESENT 17543 B at prerun/end.
- `scripts/test-health92.py` — PASS rc0: script PRESENT 2959 B at prerun/turn/end; `HEALTH92-AUDIT.md` PRESENT 16901 B at prerun/end.
- `scripts/test-push168.py` — PASS rc0: script PRESENT 10083 B at prerun/turn/end; `PUSH168-AUDIT.md` PRESENT 3938 B at prerun/end.
- `scripts/test-push169.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `PUSH169-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-pitgate10.py` — PASS rc0: script PRESENT 7727 B at prerun/turn/end; `PITGATE10-AUDIT.md` PRESENT 8626 B at prerun/end.
- `scripts/test-hangrc2.py` — PASS rc0: script PRESENT 3268 B at prerun/turn/end; `HANGRC2-AUDIT.md` PRESENT 3722 B at prerun/end.
- `scripts/test-hangsynth66.py` — PASS rc0: script PRESENT 17131 B at prerun/turn/end; `HANGSYNTH66-AUDIT.md` ABSENT and `acpi/HANGSYNTH66-AUDIT.md` PRESENT 43468 B at prerun/end.
- `scripts/test-hangsynth67.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `HANGSYNTH67-AUDIT.md` ABSENT and `acpi/HANGSYNTH67-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-release67.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `RELEASE67-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-assets83.py` — PASS rc0: script PRESENT 11047 B at prerun/turn/end; `ASSETS83-AUDIT.md` PRESENT 17498 B at prerun/end.
- `scripts/test-tmpimage80.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `TMPIMAGE80-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-status75.py` — PASS rc0: script PRESENT 14970 B at prerun/turn/end; `STATUS75-AUDIT.md` PRESENT 49778 B at prerun/end.
- `scripts/test-stockready2.py` — PASS rc0 substitute: script PRESENT 8236 B at prerun/turn/end; `STOCKREADY2-AUDIT.md` PRESENT 5881 B at prerun/end.

## Deliberately excluded / in-flight (not run or run as listed, state at prerun / end capture)

- EXCLUDED obsolete exact4 (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/end (5225 B, 10706 B, 4930 B, sizes unchanged);
  forbidden-name file present at check (3673 B), not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS75 — in flight per brief, listed here and executed PASS:
  `scripts/test-status75.py` PRESENT 14970 B at prerun/turn/end (not run in HEALTH93, ABSENT there); `STATUS75-AUDIT.md` PRESENT 49778 B at prerun/end.
- RELEASE67 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-release67.py` ABSENT at prerun/turn/end (not run); `RELEASE67-AUDIT.md` ABSENT at prerun/end.
- HANGSYNTH67 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth67.py` ABSENT at prerun/turn/end (not run); `HANGSYNTH67-AUDIT.md` ABSENT and `acpi/HANGSYNTH67-AUDIT.md` ABSENT at prerun/end.
- ASSETS83 — in flight per brief, listed here and executed PASS:
  `scripts/test-assets83.py` PRESENT 11047 B at prerun/turn/end; `ASSETS83-AUDIT.md` PRESENT 17498 B at prerun/end.
- TMPIMAGE80 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-tmpimage80.py` ABSENT at prerun/turn/end (not run); `TMPIMAGE80-AUDIT.md` ABSENT at prerun/end.
- PITGATE10 — in flight per brief, listed here and executed PASS:
  `scripts/test-pitgate10.py` PRESENT 7727 B at prerun/turn/end; `PITGATE10-AUDIT.md` PRESENT 8626 B at prerun/end.
- PUSH169 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push169.py` ABSENT at prerun/turn/end (not run); `PUSH169-AUDIT.md` ABSENT at prerun/end.

In-flight set per brief: STATUS75/RELEASE67/HANGSYNTH67/ASSETS83/TMPIMAGE80/PITGATE10/PUSH169 — state above each (HEAD be06d14c PUSH168 per HEALTH93 end at brief/start/prerun; HEAD `be06d14c86055b5476bb9d2747a003d036633f9b` turns/end, unchanged).

## Summary counts

- PASS: 9
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 4
- TOTAL: 13

TOTAL 13 = 12 listed (8 present at turn + 4 ABSENT-SKIP:
`scripts/test-push169.py`, `scripts/test-hangsynth67.py`,
`scripts/test-release67.py`, `scripts/test-tmpimage80.py`) + 1 substitute row
`scripts/test-stockready2.py` (run once for the absent slots);
9 executed runs with 0 FAIL among them.
PASS 9 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 4 = 13.

FAIL harnesses (0): (none)

## Delta vs HEALTH93 (PASS11/ABSENT2-shafix61,status75)

HEALTH93 was PASS: 11, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 2, TOTAL: 13 at HEAD start
`833de04f4028ba68b1c5e0a9177dd7489f63cb5b` → turns/end
`be06d14c86055b5476bb9d2747a003d036633f9b` (833de04f PUSH167 per brief at start/prerun, moved by first turn; 2 ABSENT-SKIP shafix61 + status75 at turn + substitute stockready2 PASS; hangsynth64 PASS rc0).
HEALTH94 is PASS: 9, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 4, TOTAL: 13, HEAD start
`be06d14c86055b5476bb9d2747a003d036633f9b` → turns/end
`be06d14c86055b5476bb9d2747a003d036633f9b` (be06d14c PUSH168 per brief at start/prerun, unchanged; 4 ABSENT-SKIP push169 + hangsynth67 + release67 + tmpimage80 at turn + substitute stockready2 PASS; status75 PASS rc0).
Delta = PASS -2, FAIL-STATE 0, TRANSIENT-RACE 0, ABSENT +2, TOTAL 0
(substitute PASS unchanged at 1 run; listed present 10→8, listed PASS 10→8).
Counts differ from HEALTH93 by two more ABSENT slots, zero FAIL either sweep,
two fewer PASS; composition rotated (see below).

Overlap PASS→PASS rc0 (both sweeps, executed listed): `test-health92.py`,
`test-push168.py`, `test-hangrc2.py`, `test-hangsynth66.py`;
PASS→PASS substitute both sweeps: `test-stockready2.py`.
ABSENT-SKIP→PASS here: `test-status75.py` (HEALTH93 ABSENT-SKIP).
Newly listed PASS here: `test-health93.py` (own predecessor),
`test-pitgate10.py`, `test-assets83.py` (HEALTH93 `test-assets82.py` PASS successor).
Newly listed ABSENT-SKIP here: `test-push169.py`, `test-hangsynth67.py`,
`test-release67.py`, `test-tmpimage80.py` (all ABSENT at prerun/turn/end, not run).
Not in this run list (in HEALTH93, no claim here): `test-health91.py`,
`test-push167.py`, `test-shafix61.py`, `test-hangsynth64.py`,
`test-release66.py`, `test-assets82.py`, `test-tmpimage78.py`.

In-flight state changes since HEALTH93 brief captures: STATUS75 script+audit PRESENT, executed PASS (was ABSENT-SKIP in HEALTH93);
PITGATE10 script+audit PRESENT, executed PASS (newly listed);
ASSETS83 script+audit PRESENT, executed PASS (successor to ASSETS82 PASS);
PUSH169 script+audit still ABSENT (not run);
HANGSYNTH67 script+audit (root+acpi) still ABSENT (not run);
RELEASE67 script+audit still ABSENT (not run);
TMPIMAGE80 script+audit still ABSENT (not run);
HEAD `be06d14c86055b5476bb9d2747a003d036633f9b` HEALTH93 turns/end → `be06d14c86055b5476bb9d2747a003d036633f9b` HEALTH94 start/prerun/turns/end;
excluded obsolete TRIAGE2 set unchanged, not run.

## Harness

- `scripts/test-health94.py` (stdlib): asserts count tokens
  (`PASS: 9`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 4`, `TOTAL: 13`), HEAD SHAs
  (`be06d14c86055b5476bb9d2747a003d036633f9b`,
  `093a3aec29c966d0f660da13fcca2df228e27078`,
  `833de04f4028ba68b1c5e0a9177dd7489f63cb5b`),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `PASS remote-eq-HEAD remote=be06d14c86055b5476bb9d2747a003d036633f9b HEAD=be06d14c86055b5476bb9d2747a003d036633f9b COMMIT=be06d14c86055b5476bb9d2747a003d036633f9b`,
  `OVERALL PASS (0 fail)`,
  `RESULT PASS 147/147`,
  `RESULT PASS: 0 failure(s), 51 checks`,
  `RESULT PASS`,
  `PASS`,
  every table harness name incl. `scripts/test-stockready2.py`
  (substitute statement),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status75.py`,
  `STATUS75-AUDIT.md`, `scripts/test-release67.py`, `RELEASE67-AUDIT.md`,
  `scripts/test-hangsynth67.py`, `HANGSYNTH67-AUDIT.md`,
  `acpi/HANGSYNTH67-AUDIT.md`, `scripts/test-assets83.py`, `ASSETS83-AUDIT.md`,
  `scripts/test-tmpimage80.py`, `TMPIMAGE80-AUDIT.md`,
  `scripts/test-pitgate10.py`, `PITGATE10-AUDIT.md`,
  `scripts/test-push169.py`, `PUSH169-AUDIT.md`,
  `scripts/test-push168.py`, `PUSH168-AUDIT.md`,
  `scripts/test-hangrc2.py`, `HANGRC2-AUDIT.md`,
  `scripts/test-hangsynth66.py`, `HANGSYNTH66-AUDIT.md`,
  `acpi/HANGSYNTH66-AUDIT.md`,
  `scripts/test-health93.py`, `HEALTH93-AUDIT.md`,
  `scripts/test-health92.py`, `HEALTH92-AUDIT.md`,
  `scripts/test-stockready2.py`, `STOCKREADY2-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health94/` with count token
  flipped (`PASS: 9` → `PASS: 8`) must FAIL rc1
  (`logs/phase-health94-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health94-test-health94.log`).

## Cleanup

Scratch `tmp/phase-health94/` removed at lane end, verified absent
(`logs/phase-health94-cleanup.log`).
Deliverables only: `HEALTH94-AUDIT.md`, `scripts/test-health94.py`,
`logs/phase-health94-*.log`.
