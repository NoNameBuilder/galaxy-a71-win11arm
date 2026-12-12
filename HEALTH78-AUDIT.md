# HEALTH78-AUDIT — harness health snapshot #78 (health77, health76, push144, push145, push146 ABSENT-SKIP, phoneready7, stockready6 ABSENT-SKIP, hangsynth50 ABSENT-SKIP, release49 FAIL, assets62 ABSENT-SKIP, tmpimage54, status58 ABSENT-SKIP, substitute stockready2; 7 of 12 listed present at turn, 5 ABSENT-SKIP + substitute stockready2 once; 8 executed runs)

Lane HEALTH78 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `timeout 60`, sequential, one run each, no retry;
wrapped runs use `nice -n 10 timeout 60`; scratch only
`tmp/phase-health78/`, removed at end). Evidence:
`logs/phase-health78-*.log`, never staged by this lane.

Read first: `TRIAGE2-AUDIT.md` — OBSOLETE-BY-DESIGN set
`scripts/test-guide35.py`, forbidden-name (short: outcome4),
`scripts/test-specx2.py`, `scripts/test-guide33.py` is EXPECTED rc1 by
design (snapshot-census harnesses whose pending-build pins the GUIDE36
fold-in intentionally flipped); health sweeps must classify them
OBSOLETE-BY-DESIGN, not FAIL-STATE-regression. Excluded/not run here.
EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state below.
Full forbidden filename not reproduced in this audit/harness per brief;
that file was not created, edited, or run by this lane.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief): push
remote-eq-HEAD lag = TRANSIENT-RACE class with line quoted verbatim, do
NOT call FAIL-STATE for pure HEAD-move lag. No occurrence this sweep:
push144 and push145 both PASS with remote-eq-HEAD verbatim below.
Classified TRANSIENT-RACE: 0.

NOTE mid-sweep landings this sweep: release49 script ABSENT at prerun,
PRESENT at its turn (executed FAIL rc1); push146 script ABSENT at
prerun/turn, PRESENT at sweep-end (not run); assets62 audit ABSENT at
prerun, PRESENT at sweep-end (script still ABSENT at end, not run);
release49 audit grew 35223 B at prerun to 35232 B at end.

## HEAD (start/end)

- HEAD start: `8ae011a4b8514125334b00d241b5fa0be702be27`
  (confirmed at prerun `logs/phase-health78-prerun.log` and every
  executed turn header; brief expected HEAD `1012d9218b5cd65384d8b5bf00e735eff4133cba`
  per HEALTH77 end, HEAD had moved by prerun).
- HEAD end: `8ae011a4b8514125334b00d241b5fa0be702be27`
  (`logs/phase-health78-end.log` recaptured at sweep end; every executed
  turn `HEAD-at-end=8ae011a4b8514125334b00d241b5fa0be702be27`, HEAD stable
  start to end).
- ABSENT-SKIP: 5 at run turn — `scripts/test-push146.py`,
  `scripts/test-stockready6.py`, `scripts/test-hangsynth50.py`,
  `scripts/test-assets62.py`, `scripts/test-status58.py` ABSENT at turn
  (not run); substitute `scripts/test-stockready2.py` PRESENT 8236 B at
  prerun/turn/end, run once PASS rc0. All other 7 listed PRESENT at
  their turn (release49 landed between prerun and its turn, see below).
  No retry (each harness run once).

## Results (13 table rows: 12 listed incl. 5 ABSENT-SKIP + 1 substitute = 8 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health77.py | 0 | (none) | logs/phase-health78-test-health77.py.log |
| scripts/test-health76.py | 0 | (none) | logs/phase-health78-test-health76.py.log |
| scripts/test-push144.py | 0 | (none) | logs/phase-health78-test-push144.py.log |
| scripts/test-push145.py | 0 | (none) | logs/phase-health78-test-push145.py.log |
| scripts/test-push146.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-push146.py` absent at prerun/turn (not run; present at sweep-end, see below); substitute `scripts/test-stockready2.py` run once below | logs/phase-health78-test-push146.py.log |
| scripts/test-phoneready7.py | 0 | (none) | logs/phase-health78-test-phoneready7.py.log |
| scripts/test-stockready6.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-stockready6.py` absent at prerun/turn/end (not run); substitute `scripts/test-stockready2.py` run once below | logs/phase-health78-test-stockready6.py.log |
| scripts/test-hangsynth50.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-hangsynth50.py` absent at prerun/turn/end (not run); substitute `scripts/test-stockready2.py` run once below | logs/phase-health78-test-hangsynth50.py.log |
| scripts/test-release49.py | 1 | `FAIL  token '`APPLICABLE-4096` line 528' present` + `RESULT FAIL: 1 checks failed` | logs/phase-health78-test-release49.py.log |
| scripts/test-assets62.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-assets62.py` absent at prerun/turn/end (not run); substitute `scripts/test-stockready2.py` run once below | logs/phase-health78-test-assets62.py.log |
| scripts/test-tmpimage54.py | 0 | (none) | logs/phase-health78-test-tmpimage54.py.log |
| scripts/test-status58.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-status58.py` absent at prerun/turn/end (not run); substitute `scripts/test-stockready2.py` run once below | logs/phase-health78-test-status58.py.log |
| scripts/test-stockready2.py (substitute for absent listed slots) | 0 | (none) | logs/phase-health78-test-stockready2.py.log |

Per-log overall lines: health77 `PASS`; health76 `PASS`;
push144 `PASS remote-eq-HEAD remote=8ae011a4b8514125334b00d241b5fa0be702be27 HEAD=8ae011a4b8514125334b00d241b5fa0be702be27 COMMIT=7d50c6777875c35514fdb660418dac860ac672c1` + `OVERALL PASS (0 fail)`;
push145 `PASS remote-eq-HEAD remote=8ae011a4b8514125334b00d241b5fa0be702be27 HEAD=8ae011a4b8514125334b00d241b5fa0be702be27 COMMIT=1012d9218b5cd65384d8b5bf00e735eff4133cba` + `OVERALL PASS (0 fail)`;
phoneready7 `RESULT passes=87 fails=0 scratch_absent=True` + `OVERALL PASS`;
release49 `RESULT FAIL: 1 checks failed`;
tmpimage54 `PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`;
stockready2 (substitute) `PASS`. No Traceback in any executed log.

FAIL classification:

- FAIL-STATE: 1 — `scripts/test-release49.py` rc1, verbatim above.
- TRANSIENT-RACE: 0 — no occurrence; push144/push145 remote-eq-HEAD
  PASS verbatim above, per brief not FAIL-STATE for pure HEAD-move lag.
- ENV: 0 (no rc 124/timeout, no Traceback), one run each, no retry.
- ABSENT: 5 — `scripts/test-push146.py`, `scripts/test-stockready6.py`,
  `scripts/test-hangsynth50.py`, `scripts/test-assets62.py`,
  `scripts/test-status58.py` (substitute stockready2 PASS, run once).
- `scripts/test-health77.py` — PASS rc0 (own predecessor): script
  PRESENT 3619 B at prerun/turn/end; `HEALTH77-AUDIT.md` PRESENT 15879 B at prerun/end.
- `scripts/test-health76.py` — PASS rc0: script PRESENT 3788 B at prerun/turn/end; `HEALTH76-AUDIT.md` PRESENT 15578 B at prerun/end.
- `scripts/test-push144.py` — PASS rc0: script PRESENT 9932 B at prerun/turn/end; `PUSH144-AUDIT.md` PRESENT 3899 B at prerun/end.
- `scripts/test-push145.py` — PASS rc0: script PRESENT 9828 B at prerun/turn/end; `PUSH145-AUDIT.md` PRESENT 3941 B at prerun/end.
- `scripts/test-push146.py` — ABSENT-SKIP: script ABSENT at
  prerun/turn, PRESENT 9632 B at end (landed after its turn, not run);
  `PUSH146-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-phoneready7.py` — PASS rc0: script PRESENT 9153 B at prerun/turn/end; `PHONEREADY7-AUDIT.md` PRESENT 7825 B at prerun/end.
- `scripts/test-stockready6.py` — ABSENT-SKIP: script ABSENT at
  prerun/turn/end; `STOCKREADY6-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-hangsynth50.py` — ABSENT-SKIP: script ABSENT at
  prerun/turn/end; `HANGSYNTH50-AUDIT.md` ABSENT, `acpi/HANGSYNTH50-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-release49.py` — FAIL rc1: script ABSENT at prerun,
  PRESENT 17750 B at turn/end; `RELEASE49-AUDIT.md` PRESENT 35223 B at
  prerun, 35232 B at end. Fail verbatim above.
- `scripts/test-assets62.py` — ABSENT-SKIP: script ABSENT at
  prerun/turn/end; `ASSETS62-AUDIT.md` ABSENT at prerun, PRESENT 14788 B at end.
- `scripts/test-tmpimage54.py` — PASS rc0: script PRESENT 4210 B at prerun/turn/end; `TMPIMAGE54-AUDIT.md` PRESENT 17747 B at prerun/end.
- `scripts/test-status58.py` — ABSENT-SKIP: script ABSENT at
  prerun/turn/end; `STATUS58-AUDIT.md` PRESENT 50418 B at prerun/end.
- `scripts/test-stockready2.py` — PASS rc0 substitute: script PRESENT
  8236 B at prerun/turn/end; `STOCKREADY2-AUDIT.md` PRESENT 5881 B at prerun/end.

## Deliberately excluded / in-flight (not run, state at prerun / end capture)

- EXCLUDED obsolete exact4 (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/end (5225 B, 10706 B, 4930 B, sizes unchanged);
  forbidden-name file present at end check (3673 B), not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS58 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status58.py` ABSENT at prerun/turn/end; `STATUS58-AUDIT.md` PRESENT 50418 B at prerun/end. Not run.
- RELEASE49 — in flight per brief, listed here executed FAIL:
  `scripts/test-release49.py` ABSENT at prerun, PRESENT 17750 B at turn/end; `RELEASE49-AUDIT.md` PRESENT 35223 B at prerun, 35232 B at end. Executed above (landed mid-sweep, FAIL rc1).
- HANGSYNTH50 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth50.py` ABSENT at prerun/turn/end; `HANGSYNTH50-AUDIT.md` ABSENT, `acpi/HANGSYNTH50-AUDIT.md` ABSENT at prerun/end. Not run.
- ASSETS62 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets62.py` ABSENT at prerun/turn/end; `ASSETS62-AUDIT.md` ABSENT at prerun, PRESENT 14788 B at end. Not run.
- TMPIMAGE55 — in flight per brief, NOT listed here (tmpimage54 listed):
  `scripts/test-tmpimage55.py` ABSENT at prerun/end;
  `TMPIMAGE55-AUDIT.md` ABSENT at prerun/end. Not run.
- STOCKREADY6 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-stockready6.py` ABSENT at prerun/turn/end; `STOCKREADY6-AUDIT.md` ABSENT at prerun/end. Not run.
- PUSH146 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push146.py` ABSENT at prerun/turn, PRESENT 9632 B at end; `PUSH146-AUDIT.md` ABSENT at prerun/end. Not run.

In-flight set per brief: STATUS58/RELEASE49/HANGSYNTH50/ASSETS62/TMPIMAGE55/STOCKREADY6/PUSH146 — state above each (HEAD 1012d921 PUSH145 per brief/HEALTH77 end). Actual HEAD start `8ae011a4b8514125334b00d241b5fa0be702be27`, HEAD end `8ae011a4b8514125334b00d241b5fa0be702be27`.

## Summary counts

- PASS: 7
- FAIL-STATE: 1
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 5
- TOTAL: 13

TOTAL 13 = 12 listed (7 present at turn + 5 ABSENT-SKIP:
`scripts/test-push146.py`, `scripts/test-stockready6.py`,
`scripts/test-hangsynth50.py`, `scripts/test-assets62.py`,
`scripts/test-status58.py`) + 1 substitute row
`scripts/test-stockready2.py` (run once for the absent slots);
8 executed runs with 1 FAIL among them.
PASS 7 + FAIL-STATE 1 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 5 = 13.

FAIL harnesses (1): `scripts/test-release49.py`

## Delta vs HEALTH77 (PASS12/ABSENT1-push145)

HEALTH77 was PASS twelve, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 1, TOTAL: 13 at HEAD start
`7d50c6777875c35514fdb660418dac860ac672c1` end
`1012d9218b5cd65384d8b5bf00e735eff4133cba` (1 ABSENT-SKIP push145 +
substitute stockready2 PASS; push143/push144 PASS remote-eq-HEAD;
photorec5/release48/status57 landed mid-sweep PASS).
HEALTH78 is PASS: 7, FAIL-STATE: 1, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 5, TOTAL: 13, HEAD start
`8ae011a4b8514125334b00d241b5fa0be702be27` end
`8ae011a4b8514125334b00d241b5fa0be702be27` (5 ABSENT-SKIP push146 +
stockready6 + hangsynth50 + assets62 + status58 +
substitute stockready2 PASS; push144/push145 PASS remote-eq-HEAD
verbatim; release49 landed mid-sweep FAIL rc1).
Delta = PASS -5, FAIL-STATE +1, TRANSIENT-RACE 0, ABSENT +4, TOTAL 0
(substitute PASS unchanged at 1 run; listed present 11→7, PASS listed 11→6).

Overlap PASS→PASS rc0 (both sweeps, executed listed): `test-health76.py`, `test-push144.py`;
substitute both sweeps: `test-stockready2.py`.
Newly listed PASS here: `test-health77.py` (own predecessor),
`test-push145.py`, `test-phoneready7.py`, `test-tmpimage54.py`.
Newly listed FAIL here: `test-release49.py` (landed mid-sweep, rc1).
Newly listed ABSENT-SKIP here: `test-push146.py`, `test-stockready6.py`,
`test-hangsynth50.py`, `test-assets62.py`, `test-status58.py`
(not listed there; push145 listed ABSENT-SKIP there, PASS here).
Not in this run list (in HEALTH77, no claim here): `test-health75.py`,
`test-push143.py`, `test-photorec5.py`, `test-outcomerc2.py`,
`test-hangsynth49.py`, `test-release48.py`, `test-assets60.py`,
`test-tmpimage53.py`, `test-status57.py`.

In-flight state changes since HEALTH77 brief captures: PUSH145 landed
and executed PASS (script+audit PRESENT; push144 also listed PASS
remote-eq-HEAD at start HEAD 8ae011a);
RELEASE49 landed mid-sweep and executed FAIL (script ABSENT→17750 B,
audit 35223→35232 B);
HANGSYNTH50 still absent (script+audit ABSENT);
STATUS58 audit PRESENT, script still ABSENT;
ASSETS62 audit landed after turn (script still ABSENT);
TMPIMAGE54 in flight listed and executed PASS (script+audit PRESENT;
tmpimage55 still ABSENT);
STOCKREADY6 still absent (script+audit ABSENT);
PUSH146 landed after its turn (script ABSENT at turn, PRESENT 9632 B
at end, audit still ABSENT, not run);
HEAD start `8ae011a4b8514125334b00d241b5fa0be702be27`, end
`8ae011a4b8514125334b00d241b5fa0be702be27` (stable; moved from
`1012d9218b5cd65384d8b5bf00e735eff4133cba` HEALTH77 end before prerun);
excluded obsolete TRIAGE2 set unchanged, not run.

## Harness

- `scripts/test-health78.py` (stdlib): asserts count tokens
  (`PASS: 7`, `FAIL-STATE: 1`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 5`, `TOTAL: 13`), HEAD SHAs
  (`8ae011a4b8514125334b00d241b5fa0be702be27`,
  `1012d9218b5cd65384d8b5bf00e735eff4133cba`),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (1): `scripts/test-release49.py``,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `PASS remote-eq-HEAD remote=8ae011a4b8514125334b00d241b5fa0be702be27 HEAD=8ae011a4b8514125334b00d241b5fa0be702be27 COMMIT=7d50c6777875c35514fdb660418dac860ac672c1`,
  `PASS remote-eq-HEAD remote=8ae011a4b8514125334b00d241b5fa0be702be27 HEAD=8ae011a4b8514125334b00d241b5fa0be702be27 COMMIT=1012d9218b5cd65384d8b5bf00e735eff4133cba`,
  `RESULT passes=87 fails=0 scratch_absent=True`,
  `RESULT FAIL: 1 checks failed`,
  ``FAIL  token '`APPLICABLE-4096` line 528' present``,
  `PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`,
  `OVERALL PASS (0 fail)`,
  `OVERALL PASS`,
  every table harness name incl. `scripts/test-stockready2.py`
  (substitute statement),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status58.py`,
  `STATUS58-AUDIT.md`, `scripts/test-release49.py`, `RELEASE49-AUDIT.md`,
  `scripts/test-hangsynth50.py`, `HANGSYNTH50-AUDIT.md`,
  `acpi/HANGSYNTH50-AUDIT.md`,
  `scripts/test-assets62.py`, `ASSETS62-AUDIT.md`,
  `scripts/test-tmpimage54.py`, `TMPIMAGE54-AUDIT.md`,
  `scripts/test-tmpimage55.py`, `TMPIMAGE55-AUDIT.md`,
  `scripts/test-stockready6.py`, `STOCKREADY6-AUDIT.md`,
  `scripts/test-phoneready7.py`, `PHONEREADY7-AUDIT.md`,
  `scripts/test-push146.py`, `PUSH146-AUDIT.md`,
  `scripts/test-push145.py`, `PUSH145-AUDIT.md`,
  `scripts/test-push144.py`, `PUSH144-AUDIT.md`,
  `scripts/test-stockready2.py`, `STOCKREADY2-AUDIT.md`,
  `HEALTH77-AUDIT.md`, `HEALTH76-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health78/` with count token
  flipped (`PASS: 7` → `PASS: 6`) must FAIL rc1
  (`logs/phase-health78-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health78-test-health78.py.log`).

## Cleanup

Scratch `tmp/phase-health78/` removed at lane end, verified absent
(`logs/phase-health78-cleanup.log`).
Deliverables only: `HEALTH78-AUDIT.md`, `scripts/test-health78.py`,
`logs/phase-health78-*.log`.
