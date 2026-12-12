# HEALTH89-AUDIT — harness health snapshot #89 (health88, health87, push161 ABSENT-SKIP, push162 ABSENT-SKIP, outcomerc5, devsess10, hangsynth60 FAIL, release60, assets76 ABSENT-SKIP, tmpimage70, status69 ABSENT-SKIP, safety1, substitute stockready2; 8 of 12 listed present at turn, 4 ABSENT-SKIP + substitute stockready2 once; 9 executed runs)

Lane HEALTH89 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `timeout 60`, sequential, one run each, no retry;
wrapped runs use `nice -n 10 timeout 60`; scratch only
`tmp/phase-health89/`, removed at end). Evidence:
`logs/phase-health89-*.log`, never staged by this lane.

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
push161/push162 ABSENT-SKIP (not run), no push remote-eq-HEAD line executed.
Classified TRANSIENT-RACE: 0.

NOTE mid-sweep landings this sweep: HEAD very-early check
`cfdbd53255a7923924e467483b7e52ccb9d1950f` (cfdbd532 PUSH160, per
HEALTH88 stable), by prerun HEAD
`d8f87e528cec20dd158bd5cbac672e2c0bd57567`, unchanged prerun/turns/end.
Hangsynth60 script ABSENT at prerun, PRESENT at its turn (landed
between prerun and turn) and run FAIL (verdict at turn stands, no retry).

## HEAD (start/end)

- HEAD start: `d8f87e528cec20dd158bd5cbac672e2c0bd57567`
  (`logs/phase-health89-prerun.log`, HEAD-start
  `d8f87e528cec20dd158bd5cbac672e2c0bd57567`; brief expected HEAD
  cfdbd532 PUSH160 per HEALTH88 stable, matched at very-early check
  `cfdbd53255a7923924e467483b7e52ccb9d1950f` before prerun).
- HEAD end: `d8f87e528cec20dd158bd5cbac672e2c0bd57567`
  (`logs/phase-health89-end.log`; runner HEAD-at-turn captures
  `d8f87e528cec20dd158bd5cbac672e2c0bd57567` at every turn, unchanged
  to HEAD-end capture).
- ABSENT-SKIP: 4 at run turn — `scripts/test-push161.py`,
  `scripts/test-push162.py`, `scripts/test-assets76.py`,
  `scripts/test-status69.py` ABSENT at turn (not run);
  substitute `scripts/test-stockready2.py` PRESENT 8236 B at
  prerun/turn/end, run once PASS rc0. Other 8 listed PRESENT at their
  turn. No retry (each harness run once).

## Results (13 table rows: 12 listed incl. 4 ABSENT-SKIP + 1 substitute = 9 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health88.py | 0 | (none) | logs/phase-health89-test-health88.log |
| scripts/test-health87.py | 0 | (none) | logs/phase-health89-test-health87.log |
| scripts/test-push161.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-push161.py` absent at turn (not run) | logs/phase-health89-test-push161.log |
| scripts/test-push162.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-push162.py` absent at turn (not run) | logs/phase-health89-test-push162.log |
| scripts/test-outcomerc5.py | 0 | (none) | logs/phase-health89-test-outcomerc5.log |
| scripts/test-devsess10.py | 0 | (none) | logs/phase-health89-test-devsess10.log |
| scripts/test-hangsynth60.py | 1 | `FAIL  audit: token 'OUTCOME-CURRENT'` + `RESULT FAIL: 1` | logs/phase-health89-test-hangsynth60.log |
| scripts/test-release60.py | 0 | (none) | logs/phase-health89-test-release60.log |
| scripts/test-assets76.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-assets76.py` absent at turn (not run) | logs/phase-health89-test-assets76.log |
| scripts/test-tmpimage70.py | 0 | (none) | logs/phase-health89-test-tmpimage70.log |
| scripts/test-status69.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-status69.py` absent at turn (not run) | logs/phase-health89-test-status69.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health89-test-safety1.log |
| scripts/test-stockready2.py (substitute for absent listed slots) | 0 | (none) | logs/phase-health89-test-stockready2.log |

Per-log overall lines: health88 `PASS`;
health87 `PASS`;
outcomerc5 `RESULT passes=31 fails=0 scratch_absent=True` + `OVERALL PASS`;
devsess10 `RESULT PASS: 0 failure(s), 56 checks`;
hangsynth60 `FAIL  audit: token 'OUTCOME-CURRENT'` + `RESULT FAIL: 1`;
release60 `RESULT PASS`;
tmpimage70 `PASS PHASE_DIRS_EXCL_OWN 26 NONZERO_PHASE_DIRS_LIVE 4 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
stockready2 (substitute) `PASS`. No Traceback in any executed log.

FAIL classification:

- FAIL-STATE: 1 — `scripts/test-hangsynth60.py` rc1, fail assert verbatim above.
- TRANSIENT-RACE: 0 — no occurrence; push161/push162 ABSENT-SKIP (not run), per brief not FAIL-STATE for pure HEAD-move lag.
- ENV: 0 (no rc 124/timeout, no Traceback), one run each, no retry.
- ABSENT: 4 — `scripts/test-push161.py`, `scripts/test-push162.py`,
  `scripts/test-assets76.py`, `scripts/test-status69.py` at turn
  (substitute stockready2 PASS, run once).
- `scripts/test-health88.py` — PASS rc0: script PRESENT 3462 B at prerun/turn/end; `HEALTH88-AUDIT.md` PRESENT 14975 B at prerun/end.
- `scripts/test-health87.py` — PASS rc0: script PRESENT 3509 B at prerun/turn/end; `HEALTH87-AUDIT.md` PRESENT 16777 B at prerun/end.
- `scripts/test-push161.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `PUSH161-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-push162.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `PUSH162-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-outcomerc5.py` — PASS rc0: script PRESENT 5197 B at prerun/turn/end; `OUTCOMERC5-AUDIT.md` PRESENT 6205 B at prerun/end.
- `scripts/test-devsess10.py` — PASS rc0: script PRESENT 4675 B at prerun/turn/end; `DEVSESS10-AUDIT.md` PRESENT 18366 B at prerun/end.
- `scripts/test-hangsynth60.py` — FAIL rc1: script ABSENT at prerun, PRESENT 14981 B at turn/end (landed between prerun and turn); `HANGSYNTH60-AUDIT.md` ABSENT and `acpi/HANGSYNTH60-AUDIT.md` PRESENT 34482 B at prerun/end.
- `scripts/test-release60.py` — PASS rc0: script PRESENT 15927 B at prerun/turn/end; `RELEASE60-AUDIT.md` PRESENT 28800 B at prerun/end.
- `scripts/test-assets76.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `ASSETS76-AUDIT.md` PRESENT 19102 B at prerun/end.
- `scripts/test-tmpimage70.py` — PASS rc0: script PRESENT 4879 B at prerun/turn/end; `TMPIMAGE70-AUDIT.md` PRESENT 19149 B at prerun/end.
- `scripts/test-status69.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `STATUS69-AUDIT.md` PRESENT 50576 B at prerun/end.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B at prerun/turn/end; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/end.
- `scripts/test-stockready2.py` — PASS rc0 substitute: script PRESENT 8236 B at prerun/turn/end; `STOCKREADY2-AUDIT.md` PRESENT 5881 B at prerun/end.

## Deliberately excluded / in-flight (not run, state at prerun / end capture)

- EXCLUDED obsolete exact4 (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/end (5225 B, 10706 B, 4930 B, sizes unchanged);
  forbidden-name file present at prerun/end check (3673 B), not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS69 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status69.py` ABSENT at prerun/turn/end (not run); `STATUS69-AUDIT.md` PRESENT 50576 B at prerun/end.
- RELEASE60 — in flight per brief, listed here and executed PASS:
  `scripts/test-release60.py` PRESENT 15927 B at prerun/turn/end; `RELEASE60-AUDIT.md` PRESENT 28800 B at prerun/end.
- HANGSYNTH60 — in flight per brief, listed here and executed FAIL:
  `scripts/test-hangsynth60.py` ABSENT at prerun, PRESENT 14981 B at turn/end; `HANGSYNTH60-AUDIT.md` ABSENT and `acpi/HANGSYNTH60-AUDIT.md` PRESENT 34482 B at prerun/end.
- ASSETS76 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets76.py` ABSENT at prerun/turn/end (not run); `ASSETS76-AUDIT.md` PRESENT 19102 B at prerun/end.
- TMPIMAGE70 — in flight per brief, listed here and executed PASS:
  `scripts/test-tmpimage70.py` PRESENT 4879 B at prerun/turn/end; `TMPIMAGE70-AUDIT.md` PRESENT 19149 B at prerun/end.
- OUTCOMERC5 — in flight per brief, listed here and executed PASS:
  `scripts/test-outcomerc5.py` PRESENT 5197 B at prerun/turn/end; `OUTCOMERC5-AUDIT.md` PRESENT 6205 B at prerun/end.
- PUSH161 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push161.py` ABSENT at prerun/turn/end (not run); `PUSH161-AUDIT.md` ABSENT at prerun/end.

In-flight set per brief: STATUS69/RELEASE60/HANGSYNTH60/ASSETS76/TMPIMAGE70/OUTCOMERC5/PUSH161 — state above each (HEAD cfdbd532 PUSH160 per HEALTH88 stable at very-early check; HEAD d8f87e528cec20dd158bd5cbac672e2c0bd57567 prerun/turns/end).

## Summary counts

- PASS: 8
- FAIL-STATE: 1
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 4
- TOTAL: 13

TOTAL 13 = 12 listed (8 present at turn + 4 ABSENT-SKIP:
`scripts/test-push161.py`, `scripts/test-push162.py`,
`scripts/test-assets76.py`, `scripts/test-status69.py`) + 1 substitute row
`scripts/test-stockready2.py` (run once for the absent slots);
9 executed runs with 1 FAIL among them.
PASS 8 + FAIL-STATE 1 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 4 = 13.

FAIL harnesses (1): scripts/test-hangsynth60.py

## Delta vs HEALTH88 (PASS11/ABSENT2-push161,hangsynth60)

HEALTH88 was PASS: 11, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 2, TOTAL: 13 at HEAD start
`cfdbd53255a7923924e467483b7e52ccb9d1950f` → end
`cfdbd53255a7923924e467483b7e52ccb9d1950f` (2 ABSENT-SKIP push161 +
hangsynth60 at turn + substitute stockready2 PASS;
push160 PASS remote-eq-HEAD).
HEALTH89 is PASS: 8, FAIL-STATE: 1, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 4, TOTAL: 13, HEAD start
`d8f87e528cec20dd158bd5cbac672e2c0bd57567` → end
`d8f87e528cec20dd158bd5cbac672e2c0bd57567` (very-early HEAD cfdbd532 PUSH160 unchanged per HEALTH88, moved by prerun; 4 ABSENT-SKIP push161 + push162 + assets76 + status69 at turn + substitute stockready2 PASS; hangsynth60 landed mid-sweep and FAIL rc1).
Delta = PASS -3, FAIL-STATE +1, TRANSIENT-RACE 0, ABSENT +2, TOTAL 0
(substitute PASS unchanged at 1 run; listed present 10→8, listed PASS 10→7).
Counts differ from HEALTH88 by two more ABSENT slots, one FAIL, three fewer PASS;
composition rotated (see below).

Overlap PASS→PASS rc0 (both sweeps, executed listed): `test-health87.py`,
`test-devsess10.py`, `test-release60.py`, `test-safety1.py`;
substitute both sweeps: `test-stockready2.py`.
Newly listed PASS here: `test-health88.py` (own predecessor),
`test-outcomerc5.py`, `test-tmpimage70.py`.
Newly listed FAIL here: `test-hangsynth60.py` (ABSENT-SKIP in HEALTH88 at prerun/turn/end, not run; here landed between prerun and turn, FAIL rc1 `FAIL  audit: token 'OUTCOME-CURRENT'`).
Newly listed ABSENT-SKIP here: `test-push162.py` (ABSENT at prerun/turn/end, not run),
`test-assets76.py` (ABSENT at prerun/turn/end, not run),
`test-status69.py` (ABSENT at prerun/turn/end, not run);
`test-push161.py` ABSENT-SKIP both sweeps.
Not in this run list (in HEALTH88, no claim here): `test-health86.py`,
`test-push160.py`, `test-pitgate8.py`, `test-assets75.py`,
`test-tmpimage69.py`, `test-status68.py`.

In-flight state changes since HEALTH88 brief captures: OUTCOMERC5/TMPIMAGE70
landed (script+audit PRESENT) and executed PASS;
HANGSYNTH60 landed mid-sweep (script PRESENT at turn/end, `acpi/HANGSYNTH60-AUDIT.md` PRESENT) and executed FAIL rc1;
PUSH161/PUSH162/ASSETS76/STATUS69 scripts still ABSENT at prerun/turn/end (not run; ASSETS76/STATUS69 audits PRESENT);
HEAD `cfdbd53255a7923924e467483b7e52ccb9d1950f` very-early → `d8f87e528cec20dd158bd5cbac672e2c0bd57567` prerun/turns/end;
excluded obsolete TRIAGE2 set unchanged, not run.

## Harness

- `scripts/test-health89.py` (stdlib): asserts count tokens
  (`PASS: 8`, `FAIL-STATE: 1`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 4`, `TOTAL: 13`), HEAD SHAs
  (`cfdbd53255a7923924e467483b7e52ccb9d1950f`,
  `d8f87e528cec20dd158bd5cbac672e2c0bd57567`),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (1): scripts/test-hangsynth60.py`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `FAIL  audit: token 'OUTCOME-CURRENT'`,
  `RESULT FAIL: 1`,
  `RESULT passes=31 fails=0 scratch_absent=True`,
  `RESULT PASS: 0 failure(s), 56 checks`,
  `PASS PHASE_DIRS_EXCL_OWN 26 NONZERO_PHASE_DIRS_LIVE 4 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS`,
  `OVERALL PASS`,
  every table harness name incl. `scripts/test-stockready2.py`
  (substitute statement),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status69.py`,
  `STATUS69-AUDIT.md`, `scripts/test-release60.py`, `RELEASE60-AUDIT.md`,
  `scripts/test-hangsynth60.py`, `HANGSYNTH60-AUDIT.md`,
  `acpi/HANGSYNTH60-AUDIT.md`, `scripts/test-assets76.py`, `ASSETS76-AUDIT.md`,
  `scripts/test-tmpimage70.py`, `TMPIMAGE70-AUDIT.md`,
  `scripts/test-outcomerc5.py`, `OUTCOMERC5-AUDIT.md`,
  `scripts/test-push161.py`, `PUSH161-AUDIT.md`,
  `scripts/test-push162.py`, `PUSH162-AUDIT.md`,
  `scripts/test-devsess10.py`, `DEVSESS10-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-health88.py`, `HEALTH88-AUDIT.md`,
  `scripts/test-health87.py`, `HEALTH87-AUDIT.md`,
  `scripts/test-stockready2.py`, `STOCKREADY2-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health89/` with count token
  flipped (`PASS: 8` → `PASS: 7`) must FAIL rc1
  (`logs/phase-health89-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health89-test-health89.log`).

## Cleanup

Scratch `tmp/phase-health89/` removed at lane end, verified absent
(`logs/phase-health89-cleanup.log`).
Deliverables only: `HEALTH89-AUDIT.md`, `scripts/test-health89.py`,
`logs/phase-health89-*.log`.
