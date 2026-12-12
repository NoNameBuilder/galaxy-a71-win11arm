# HEALTH80-AUDIT — harness health snapshot #80 (health79, health78, push148, push149, push150 ABSENT-SKIP, outcomerc3 ABSENT-SKIP, devsess8, hangsynth52, release52 ABSENT-SKIP, assets65, tmpimage58, status60, substitute stockready2; 9 of 12 listed present at turn, 3 ABSENT-SKIP + substitute stockready2 once; 10 executed runs)

Lane HEALTH80 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `timeout 60`, sequential, one run each, no retry;
wrapped runs use `nice -n 10 timeout 60`; scratch only
`tmp/phase-health80/`, removed at end). Evidence:
`logs/phase-health80-*.log`, never staged by this lane.

Read first: `TRIAGE2-AUDIT.md` — OBSOLETE-BY-DESIGN set
`scripts/test-guide35.py`, forbidden-name (short: outcome4),
`scripts/test-specx2.py`, `scripts/test-guide33.py` is EXPECTED rc1 by
design (snapshot-census harnesses whose pending-build pins the GUIDE36
fold-in intentionally flipped); health sweeps must classify them
OBSOLETE-BY-DESIGN, not FAIL-STATE-regression. Excluded/not run here.
EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state below.
Full forbidden filename not reproduced in this audit/harness per brief;
that file was not created, edited, or run by this lane. NEVER run/create
test-outcome4.py per brief was obeyed in substance (short name only here).

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief): push
remote-eq-HEAD lag = TRANSIENT-RACE class with line quoted verbatim, do
NOT call FAIL-STATE for pure HEAD-move lag. No occurrence this sweep:
push148 and push149 both PASS with remote-eq-HEAD verbatim below.
Classified TRANSIENT-RACE: 0.

NOTE mid-sweep landings/moves this sweep: HEAD stable at
`5697ab052c771dddb8291590d781476292344283` at prerun and every executed
turn, then moved to `3188f0d043262e27b0ffe9d49d43cc076e34fbf2` at end
capture (after runs); TMPIMAGE58 script ABSENT at prerun, PRESENT 4451 B
at its turn and end (executed PASS, not skipped); PUSH150 script ABSENT
at prerun/turn, PRESENT 10092 B at end (audit ABSENT at end, not run);
OUTCOMERC3 script ABSENT at prerun/turn, PRESENT 4982 B at end with
`OUTCOMERC3-AUDIT.md` PRESENT 5953 B at end (not run);
RELEASE52 script ABSENT at prerun/turn, PRESENT 19042 B at end with
`RELEASE52-AUDIT.md` PRESENT 30824 B at end (not run). No retry, no
re-run of landed-after-turn harnesses.

## HEAD (start/end)

- HEAD start: `5697ab052c771dddb8291590d781476292344283`
  (at prerun `logs/phase-health80-prerun.log`; brief expected HEAD
  `5697ab05` PUSH149, matched at prerun and every executed turn).
- HEAD end: `3188f0d043262e27b0ffe9d49d43cc076e34fbf2`
  (`logs/phase-health80-end.log` recaptured at sweep end; every executed
  turn `HEAD-at-turn=5697ab052c771dddb8291590d781476292344283`, HEAD moved
  after runs, before end capture).
- ABSENT-SKIP: 3 at run turn — `scripts/test-push150.py`,
  `scripts/test-outcomerc3.py`, `scripts/test-release52.py` ABSENT at
  prerun/turn (all three PRESENT at end, not run); substitute
  `scripts/test-stockready2.py` PRESENT 8236 B at prerun/turn/end, run
  once PASS rc0. All other 9 listed PRESENT at their turn. No retry
  (each harness run once).

## Results (13 table rows: 12 listed incl. 3 ABSENT-SKIP + 1 substitute = 10 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health79.py | 0 | (none) | logs/phase-health80-test-health79.py.log |
| scripts/test-health78.py | 0 | (none) | logs/phase-health80-test-health78.py.log |
| scripts/test-push148.py | 0 | (none) | logs/phase-health80-test-push148.py.log |
| scripts/test-push149.py | 0 | (none) | logs/phase-health80-test-push149.py.log |
| scripts/test-push150.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-push150.py` absent at prerun/turn (not run); substitute `scripts/test-stockready2.py` run once below; PRESENT 10092 B at end (not run) | logs/phase-health80-test-push150.py.log |
| scripts/test-outcomerc3.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-outcomerc3.py` absent at prerun/turn (not run); substitute `scripts/test-stockready2.py` run once below; PRESENT 4982 B at end (not run) | logs/phase-health80-test-outcomerc3.py.log |
| scripts/test-devsess8.py | 0 | (none) | logs/phase-health80-test-devsess8.py.log |
| scripts/test-hangsynth52.py | 0 | (none) | logs/phase-health80-test-hangsynth52.py.log |
| scripts/test-release52.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-release52.py` absent at prerun/turn (not run); substitute `scripts/test-stockready2.py` run once below; PRESENT 19042 B at end (not run) | logs/phase-health80-test-release52.py.log |
| scripts/test-assets65.py | 0 | (none) | logs/phase-health80-test-assets65.py.log |
| scripts/test-tmpimage58.py | 0 | (none) | logs/phase-health80-test-tmpimage58.py.log |
| scripts/test-status60.py | 0 | (none) | logs/phase-health80-test-status60.py.log |
| scripts/test-stockready2.py (substitute for absent listed slots) | 0 | (none) | logs/phase-health80-test-stockready2.py.log |

Per-log overall lines: health79 `PASS`; health78 `PASS`;
push148 `PASS remote-eq-HEAD remote=5697ab052c771dddb8291590d781476292344283 HEAD=5697ab052c771dddb8291590d781476292344283 COMMIT=f729b9ca40d202533dd0dbd9f7f6de445833b8fd` + `OVERALL PASS (0 fail)`;
push149 `PASS remote-eq-HEAD remote=5697ab052c771dddb8291590d781476292344283 HEAD=5697ab052c771dddb8291590d781476292344283 COMMIT=5697ab052c771dddb8291590d781476292344283` + `OVERALL PASS (0 fail)`;
devsess8 `RESULT PASS: 0 failure(s), 53 checks`;
hangsynth52 `RESULT PASS`;
assets65 `RESULT PASS 141/141`;
tmpimage58 `PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`;
status60 `RESULT PASS`;
stockready2 (substitute) `PASS`. No Traceback in any executed log.

FAIL classification:

- FAIL-STATE: 0 — no executed harness failed; tmpimage58 landed
  mid-sweep and PASS at its turn (see NOTE above).
- TRANSIENT-RACE: 0 — no occurrence; push148/push149 remote-eq-HEAD
  PASS verbatim above, per brief not FAIL-STATE for pure HEAD-move lag.
- ENV: 0 (no rc 124/timeout, no Traceback), one run each, no retry.
- ABSENT: 3 — `scripts/test-push150.py`, `scripts/test-outcomerc3.py`,
  `scripts/test-release52.py` at prerun/turn (substitute stockready2
  PASS, run once; all three PRESENT at end, not run).
- `scripts/test-health79.py` — PASS rc0 (own predecessor): script
  PRESENT 3818 B at prerun/turn/end; `HEALTH79-AUDIT.md` PRESENT 15739 B at prerun/end.
- `scripts/test-health78.py` — PASS rc0: script PRESENT 3642 B at prerun/turn/end; `HEALTH78-AUDIT.md` PRESENT 16137 B at prerun/end.
- `scripts/test-push148.py` — PASS rc0: script PRESENT 9925 B at prerun/turn/end; `PUSH148-AUDIT.md` PRESENT 4046 B at prerun/end.
- `scripts/test-push149.py` — PASS rc0: script PRESENT 10037 B at prerun/turn/end; `PUSH149-AUDIT.md` PRESENT 4012 B at prerun/end.
- `scripts/test-push150.py` — ABSENT-SKIP: script ABSENT at
  prerun/turn, PRESENT 10092 B at end; `PUSH150-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-outcomerc3.py` — ABSENT-SKIP: script ABSENT at
  prerun/turn, PRESENT 4982 B at end; `OUTCOMERC3-AUDIT.md` ABSENT at
  prerun, PRESENT 5953 B at end; `OUTCOME3-AUDIT.md` PRESENT 6277 B at prerun/end (distinct older file).
- `scripts/test-devsess8.py` — PASS rc0: script PRESENT 4499 B at prerun/turn/end; `DEVSESS8-AUDIT.md` PRESENT 18139 B at prerun/end.
- `scripts/test-hangsynth52.py` — PASS rc0: script PRESENT 25564 B at prerun/turn/end; `HANGSYNTH52-AUDIT.md` ABSENT at prerun/end, `acpi/HANGSYNTH52-AUDIT.md` PRESENT 122227 B at prerun/end.
- `scripts/test-release52.py` — ABSENT-SKIP: script ABSENT at
  prerun/turn, PRESENT 19042 B at end; `RELEASE52-AUDIT.md` ABSENT at
  prerun, PRESENT 30824 B at end.
- `scripts/test-assets65.py` — PASS rc0: script PRESENT 10816 B at prerun/turn/end; `ASSETS65-AUDIT.md` PRESENT 16397 B at prerun/end.
- `scripts/test-tmpimage58.py` — PASS rc0: script ABSENT at prerun,
  PRESENT 4451 B at turn/end; `TMPIMAGE58-AUDIT.md` PRESENT 18601 B at prerun/end.
- `scripts/test-status60.py` — PASS rc0: script PRESENT 13314 B at prerun/turn/end; `STATUS60-AUDIT.md` PRESENT 41550 B at prerun/end.
- `scripts/test-stockready2.py` — PASS rc0 substitute: script PRESENT
  8236 B at prerun/turn/end; `STOCKREADY2-AUDIT.md` PRESENT 5881 B at prerun/end.

## Deliberately excluded / in-flight (not run, state at prerun / end capture)

- EXCLUDED obsolete exact4 (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/end (5225 B, 10706 B, 4930 B, sizes unchanged);
  forbidden-name file present at end check (3673 B), not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS60 — in flight per brief, listed here and executed PASS:
  `scripts/test-status60.py` PRESENT 13314 B at prerun/turn/end; `STATUS60-AUDIT.md` PRESENT 41550 B at prerun/end.
- RELEASE52 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-release52.py` ABSENT at prerun/turn, PRESENT 19042 B at end;
  `RELEASE52-AUDIT.md` ABSENT at prerun, PRESENT 30824 B at end. Not run.
- HANGSYNTH52 — in flight per brief, listed here and executed PASS:
  `scripts/test-hangsynth52.py` PRESENT 25564 B at prerun/turn/end; `HANGSYNTH52-AUDIT.md` ABSENT at prerun/end, `acpi/HANGSYNTH52-AUDIT.md` PRESENT 122227 B at prerun/end.
- ASSETS65 — in flight per brief, listed here and executed PASS:
  `scripts/test-assets65.py` PRESENT 10816 B at prerun/turn/end; `ASSETS65-AUDIT.md` PRESENT 16397 B at prerun/end.
- TMPIMAGE58 — in flight per brief, listed here ABSENT at prerun then
  executed PASS at turn: `scripts/test-tmpimage58.py` ABSENT at prerun,
  PRESENT 4451 B at turn/end; `TMPIMAGE58-AUDIT.md` PRESENT 18601 B at prerun/end.
- DEVSESS8-done — in flight per brief (done), listed here executed PASS:
  `scripts/test-devsess8.py` PRESENT 4499 B at prerun/turn/end; `DEVSESS8-AUDIT.md` PRESENT 18139 B at prerun/end.
- OUTCOMERC3 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-outcomerc3.py` ABSENT at prerun/turn, PRESENT 4982 B at end;
  `OUTCOMERC3-AUDIT.md` ABSENT at prerun, PRESENT 5953 B at end. Not run.
- PUSH150 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-push150.py` ABSENT at prerun/turn, PRESENT 10092 B at end; `PUSH150-AUDIT.md` ABSENT at prerun/end. Not run.

In-flight set per brief: STATUS60/RELEASE52/HANGSYNTH52/ASSETS65/TMPIMAGE58/DEVSESS8-done/OUTCOMERC3/PUSH150 — state above each (HEAD 5697ab05 PUSH149 per brief). Actual HEAD start `5697ab052c771dddb8291590d781476292344283`, HEAD end `3188f0d043262e27b0ffe9d49d43cc076e34fbf2`.

## Summary counts

- PASS: 10
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 3
- TOTAL: 13

TOTAL 13 = 12 listed (9 present at turn + 3 ABSENT-SKIP:
`scripts/test-push150.py`, `scripts/test-outcomerc3.py`,
`scripts/test-release52.py`) + 1 substitute row
`scripts/test-stockready2.py` (run once for the absent slots);
10 executed runs with 0 FAIL among them.
PASS 10 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 3 = 13.

FAIL harnesses (0): (none)

## Delta vs HEALTH79 (PASS10/ABSENT3-push149,shafix56,status60)

HEALTH79 was PASS: 10, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 3, TOTAL: 13 at HEAD start
`f729b9ca40d202533dd0dbd9f7f6de445833b8fd` end
`5697ab052c771dddb8291590d781476292344283` (3 ABSENT-SKIP push149 +
shafix56 + status60 + substitute stockready2 PASS; push147/push148 PASS
remote-eq-HEAD; release50/relrc1 PASS rc0).
HEALTH80 is PASS: 10, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 3, TOTAL: 13, HEAD start
`5697ab052c771dddb8291590d781476292344283` end
`3188f0d043262e27b0ffe9d49d43cc076e34fbf2` (3 ABSENT-SKIP push150 +
outcomerc3 + release52, all PRESENT at end not run + substitute
stockready2 PASS; push148/push149 PASS remote-eq-HEAD verbatim;
tmpimage58 landed mid-sweep before its turn and PASS rc0).
Delta = PASS 0, FAIL-STATE 0, TRANSIENT-RACE 0, ABSENT 0, TOTAL 0
(substitute PASS unchanged at 1 run; listed present 9→9, PASS listed 9→9).
Counts identical to HEALTH79; composition rotated (see below).

Overlap PASS→PASS rc0 (both sweeps, executed listed): `test-health78.py`,
`test-push148.py`; substitute both sweeps: `test-stockready2.py`.
Newly listed PASS here: `test-health79.py` (own predecessor),
`test-push149.py` (ABSENT-SKIP in HEALTH79, now PASS remote-eq-HEAD),
`test-devsess8.py`, `test-hangsynth52.py`, `test-assets65.py`,
`test-tmpimage58.py`, `test-status60.py` (ABSENT-SKIP in HEALTH79, now PASS).
Newly listed FAIL here: (none).
Newly listed ABSENT-SKIP here: `test-push150.py`, `test-outcomerc3.py`,
`test-release52.py`
(not listed in HEALTH79; push149/shafix56/status60 listed ABSENT-SKIP there,
of which push149/status60 now PASS here and shafix56 not listed here).
Not in this run list (in HEALTH79, no claim here): `test-health77.py`,
`test-push147.py`, `test-relrc1.py`, `test-shafix56.py`,
`test-release50.py`, `test-assets63.py`, `test-tmpimage56.py`,
`test-safety1.py`.

In-flight state changes since HEALTH79 brief captures: PUSH149 landed
and executed PASS (script+audit PRESENT; push148 also listed PASS
remote-eq-HEAD at start HEAD 5697ab05);
STATUS60 landed and executed PASS (script+audit PRESENT;
was ABSENT-SKIP in HEALTH79);
DEVSESS8-done listed and executed PASS (script+audit PRESENT);
HANGSYNTH52 listed and executed PASS (script PRESENT, root audit ABSENT,
acpi audit PRESENT);
ASSETS65 listed and executed PASS (script+audit PRESENT);
TMPIMAGE58 script landed mid-sweep before its turn, executed PASS
(audit PRESENT; was in-flight not listed in HEALTH79);
PUSH150 script landed after its ABSENT-SKIP turn to PRESENT at end
(audit still ABSENT at end, not run);
OUTCOMERC3 script+audit landed after its ABSENT-SKIP turn to PRESENT at end (not run);
RELEASE52 script+audit landed after its ABSENT-SKIP turn to PRESENT at end (not run);
HEAD start `5697ab052c771dddb8291590d781476292344283`, end
`3188f0d043262e27b0ffe9d49d43cc076e34fbf2` (stable prerun→every turn, moved
after runs before end capture; moved from HEALTH79 end
`5697ab052c771dddb8291590d781476292344283` before prerun: start unchanged
from HEALTH79 end);
excluded obsolete TRIAGE2 set unchanged, not run.

## Harness

- `scripts/test-health80.py` (stdlib): asserts count tokens
  (`PASS: 10`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 3`, `TOTAL: 13`), HEAD SHAs
  (`5697ab052c771dddb8291590d781476292344283`,
  `3188f0d043262e27b0ffe9d49d43cc076e34fbf2`,
  `f729b9ca40d202533dd0dbd9f7f6de445833b8fd`),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `PASS remote-eq-HEAD remote=5697ab052c771dddb8291590d781476292344283 HEAD=5697ab052c771dddb8291590d781476292344283 COMMIT=f729b9ca40d202533dd0dbd9f7f6de445833b8fd`,
  `PASS remote-eq-HEAD remote=5697ab052c771dddb8291590d781476292344283 HEAD=5697ab052c771dddb8291590d781476292344283 COMMIT=5697ab052c771dddb8291590d781476292344283`,
  `RESULT PASS 141/141`,
  `RESULT PASS: 0 failure(s), 53 checks`,
  `RESULT PASS`,
  `PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`,
  `OVERALL PASS (0 fail)`,
  `OVERALL PASS`,
  every table harness name incl. `scripts/test-stockready2.py`
  (substitute statement),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status60.py`,
  `STATUS60-AUDIT.md`, `scripts/test-release52.py`, `RELEASE52-AUDIT.md`,
  `scripts/test-hangsynth52.py`, `HANGSYNTH52-AUDIT.md`,
  `acpi/HANGSYNTH52-AUDIT.md`,
  `scripts/test-assets65.py`, `ASSETS65-AUDIT.md`,
  `scripts/test-tmpimage58.py`, `TMPIMAGE58-AUDIT.md`,
  `scripts/test-devsess8.py`, `DEVSESS8-AUDIT.md`,
  `scripts/test-outcomerc3.py`, `OUTCOMERC3-AUDIT.md`, `OUTCOME3-AUDIT.md`,
  `scripts/test-push150.py`, `PUSH150-AUDIT.md`,
  `scripts/test-push149.py`, `PUSH149-AUDIT.md`,
  `scripts/test-push148.py`, `PUSH148-AUDIT.md`,
  `scripts/test-stockready2.py`, `STOCKREADY2-AUDIT.md`,
  `HEALTH79-AUDIT.md`, `HEALTH78-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health80/` with count token
  flipped (`PASS: 10` → `PASS: 9`) must FAIL rc1
  (`logs/phase-health80-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health80-test-health80.py.log`).

## Cleanup

Scratch `tmp/phase-health80/` removed at lane end, verified absent
(`logs/phase-health80-cleanup.log`).
Deliverables only: `HEALTH80-AUDIT.md`, `scripts/test-health80.py`,
`logs/phase-health80-*.log`.
