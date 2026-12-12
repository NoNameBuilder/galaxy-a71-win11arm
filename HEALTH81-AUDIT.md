# HEALTH81-AUDIT — harness health snapshot #81 (health80, health79, push150, push151, push152 ABSENT-SKIP, phoneready8 ABSENT-SKIP, photorec6, hangsynth52, release53 ABSENT-SKIP, assets66, tmpimage59, status62 ABSENT-SKIP, substitute stockready2; 8 of 12 listed present at turn, 4 ABSENT-SKIP + substitute stockready2 once; 9 executed runs)

Lane HEALTH81 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `timeout 60`, sequential, one run each, no retry;
wrapped runs use `nice -n 10 timeout 60`; scratch only
`tmp/phase-health81/`, removed at end). Evidence:
`logs/phase-health81-*.log`, never staged by this lane.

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
push150 and push151 both PASS with remote-eq-HEAD verbatim below.
Classified TRANSIENT-RACE: 0.

NOTE mid-sweep landings/moves this sweep: HEAD first observed in lane at
`ccc4109dce5d96328411ab428ec9b1c6d59e8169` (brief-expected, per HEALTH80
cleanup log), then moved to `e03038d972bb46fe2891ed22a5241445754d254d`
(PUSH151 record commit) before prerun capture and stable at
`e03038d972bb46fe2891ed22a5241445754d254d` at prerun, every executed
turn, and end capture; TMPIMAGE59 script ABSENT at the first lane
listing, PRESENT 4518 B at prerun/turn/end (executed PASS, not skipped).
PUSH152, PHONEREADY8, RELEASE53, STATUS62 scripts ABSENT at
prerun/turn/end (ABSENT-SKIP, not run). No retry, no re-run of
landed-after-turn harnesses.

## HEAD (start/end)

- HEAD start: `ccc4109dce5d96328411ab428ec9b1c6d59e8169` first observed
  in lane (brief expected HEAD `ccc4109d` PUSH151 per HEALTH80 cleanup,
  matched at first lane observation); HEAD then moved to
  `e03038d972bb46fe2891ed22a5241445754d254d` before prerun capture
  (`logs/phase-health81-prerun.log`, HEAD at prerun
  `e03038d972bb46fe2891ed22a5241445754d254d`).
- HEAD end: `e03038d972bb46fe2891ed22a5241445754d254d`
  (`logs/phase-health81-end.log`; every executed turn
  `HEAD-at-turn=e03038d972bb46fe2891ed22a5241445754d254d`, stable
  prerun→turn→end).
- ABSENT-SKIP: 4 at run turn — `scripts/test-push152.py`,
  `scripts/test-phoneready8.py`, `scripts/test-release53.py`,
  `scripts/test-status62.py` ABSENT at prerun/turn/end (not run);
  substitute `scripts/test-stockready2.py` PRESENT 8236 B at
  prerun/turn/end, run once PASS rc0. Other 8 listed PRESENT at their
  turn. No retry (each harness run once).

## Results (13 table rows: 12 listed incl. 4 ABSENT-SKIP + 1 substitute = 9 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health80.py | 0 | (none) | logs/phase-health81-test-health80.log |
| scripts/test-health79.py | 0 | (none) | logs/phase-health81-test-health79.log |
| scripts/test-push150.py | 0 | (none) | logs/phase-health81-test-push150.log |
| scripts/test-push151.py | 0 | (none) | logs/phase-health81-test-push151.log |
| scripts/test-push152.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-push152.py` absent at prerun/turn/end (not run); substitute `scripts/test-stockready2.py` run once below | logs/phase-health81-test-push152.log |
| scripts/test-phoneready8.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-phoneready8.py` absent at prerun/turn/end (not run); substitute `scripts/test-stockready2.py` run once below | logs/phase-health81-test-phoneready8.log |
| scripts/test-photorec6.py | 0 | (none) | logs/phase-health81-test-photorec6.log |
| scripts/test-hangsynth52.py | 0 | (none) | logs/phase-health81-test-hangsynth52.log |
| scripts/test-release53.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-release53.py` absent at prerun/turn/end (not run); substitute `scripts/test-stockready2.py` run once below | logs/phase-health81-test-release53.log |
| scripts/test-assets66.py | 0 | (none) | logs/phase-health81-test-assets66.log |
| scripts/test-tmpimage59.py | 0 | (none) | logs/phase-health81-test-tmpimage59.log |
| scripts/test-status62.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-status62.py` absent at prerun/turn/end (not run); substitute `scripts/test-stockready2.py` run once below | logs/phase-health81-test-status62.log |
| scripts/test-stockready2.py (substitute for absent listed slots) | 0 | (none) | logs/phase-health81-test-stockready2.log |

Per-log overall lines: health80 `PASS`; health79 `PASS`;
push150 `PASS remote-eq-HEAD remote=e03038d972bb46fe2891ed22a5241445754d254d HEAD=e03038d972bb46fe2891ed22a5241445754d254d COMMIT=3188f0d043262e27b0ffe9d49d43cc076e34fbf2` + `OVERALL PASS (0 fail)`;
push151 `PASS remote-eq-HEAD remote=e03038d972bb46fe2891ed22a5241445754d254d HEAD=e03038d972bb46fe2891ed22a5241445754d254d COMMIT=ccc4109dce5d96328411ab428ec9b1c6d59e8169` + `OVERALL PASS (0 fail)`;
photorec6 `RESULT passes=76 fails=0 scratch_absent=True` + `OVERALL PASS`;
hangsynth52 `RESULT PASS`;
assets66 `RESULT PASS 111/111`;
tmpimage59 `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`;
stockready2 (substitute) `PASS`. No Traceback in any executed log.

FAIL classification:

- FAIL-STATE: 0 — no executed harness failed; tmpimage59 landed before
  prerun (after first lane listing) and PASS at its turn (see NOTE above).
- TRANSIENT-RACE: 0 — no occurrence; push150/push151 remote-eq-HEAD
  PASS verbatim above, per brief not FAIL-STATE for pure HEAD-move lag.
- ENV: 0 (no rc 124/timeout, no Traceback), one run each, no retry.
- ABSENT: 4 — `scripts/test-push152.py`, `scripts/test-phoneready8.py`,
  `scripts/test-release53.py`, `scripts/test-status62.py` at
  prerun/turn/end (substitute stockready2 PASS, run once).
- `scripts/test-health80.py` — PASS rc0 (own predecessor): script
  PRESENT 3570 B at prerun/turn/end; `HEALTH80-AUDIT.md` PRESENT 16944 B at prerun/end.
- `scripts/test-health79.py` — PASS rc0: script PRESENT 3818 B at prerun/turn/end; `HEALTH79-AUDIT.md` PRESENT 15739 B at prerun/end.
- `scripts/test-push150.py` — PASS rc0: script PRESENT 10092 B at prerun/turn/end; `PUSH150-AUDIT.md` PRESENT 4005 B at prerun/end.
- `scripts/test-push151.py` — PASS rc0: script PRESENT 10161 B at prerun/turn/end; `PUSH151-AUDIT.md` PRESENT 3594 B at prerun/end.
- `scripts/test-push152.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end; `PUSH152-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-phoneready8.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end; `PHONEREADY8-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-photorec6.py` — PASS rc0: script PRESENT 6849 B at prerun/turn/end; `PHOTOREC6-AUDIT.md` PRESENT 11392 B at prerun/end.
- `scripts/test-hangsynth52.py` — PASS rc0: script PRESENT 26659 B at prerun/turn/end; `HANGSYNTH52-AUDIT.md` ABSENT at prerun/end, `acpi/HANGSYNTH52-AUDIT.md` PRESENT 133725 B at prerun/end.
- `scripts/test-release53.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end; `RELEASE53-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-assets66.py` — PASS rc0: script PRESENT 9451 B at prerun/turn/end; `ASSETS66-AUDIT.md` PRESENT 14548 B at prerun/end.
- `scripts/test-tmpimage59.py` — PASS rc0: script ABSENT at first lane listing, PRESENT 4518 B at prerun/turn/end; `TMPIMAGE59-AUDIT.md` PRESENT 19113 B at prerun/end.
- `scripts/test-status62.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end; `STATUS62-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-stockready2.py` — PASS rc0 substitute: script PRESENT 8236 B at prerun/turn/end; `STOCKREADY2-AUDIT.md` PRESENT 5881 B at prerun/end.

## Deliberately excluded / in-flight (not run, state at prerun / end capture)

- EXCLUDED obsolete exact4 (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/end (5225 B, 10706 B, 4930 B, sizes unchanged);
  forbidden-name file present at prerun/end check (3673 B), not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS62 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status62.py` ABSENT at prerun/turn/end; `STATUS62-AUDIT.md` ABSENT at prerun/end. Not run.
- RELEASE53 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-release53.py` ABSENT at prerun/turn/end; `RELEASE53-AUDIT.md` ABSENT at prerun/end. Not run.
- HANGSYNTH52 — in flight per brief, listed here and executed PASS:
  `scripts/test-hangsynth52.py` PRESENT 26659 B at prerun/turn/end; `HANGSYNTH52-AUDIT.md` ABSENT at prerun/end, `acpi/HANGSYNTH52-AUDIT.md` PRESENT 133725 B at prerun/end.
- ASSETS67 — in flight per brief, not in run list here (assets66 listed):
  `scripts/test-assets67.py` ABSENT at prerun/end; `ASSETS67-AUDIT.md` ABSENT at prerun/end. Not run.
- TMPIMAGE59 — in flight per brief, listed here and executed PASS:
  `scripts/test-tmpimage59.py` ABSENT at first lane listing, PRESENT 4518 B at prerun/turn/end; `TMPIMAGE59-AUDIT.md` PRESENT 19113 B at prerun/end.
- PHONEREADY8 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-phoneready8.py` ABSENT at prerun/turn/end; `PHONEREADY8-AUDIT.md` ABSENT at prerun/end. Not run.
- PUSH152 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push152.py` ABSENT at prerun/turn/end; `PUSH152-AUDIT.md` ABSENT at prerun/end. Not run.

In-flight set per brief: STATUS62/RELEASE53/HANGSYNTH52/ASSETS67/TMPIMAGE59/PHONEREADY8/PUSH152 — state above each (HEAD ccc4109d PUSH151 per HEALTH80 cleanup). Actual HEAD first observed `ccc4109dce5d96328411ab428ec9b1c6d59e8169`, HEAD prerun/turn/end `e03038d972bb46fe2891ed22a5241445754d254d`.

## Summary counts

- PASS: 9
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 4
- TOTAL: 13

TOTAL 13 = 12 listed (8 present at turn + 4 ABSENT-SKIP:
`scripts/test-push152.py`, `scripts/test-phoneready8.py`,
`scripts/test-release53.py`, `scripts/test-status62.py`) + 1 substitute row
`scripts/test-stockready2.py` (run once for the absent slots);
9 executed runs with 0 FAIL among them.
PASS 9 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 4 = 13.

FAIL harnesses (0): (none)

## Delta vs HEALTH80 (PASS10/ABSENT3-push150,outcomerc3,release52)

HEALTH80 was PASS: 10, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 3, TOTAL: 13 at HEAD start
`5697ab052c771dddb8291590d781476292344283` end
`3188f0d043262e27b0ffe9d49d43cc076e34fbf2` (3 ABSENT-SKIP push150 +
outcomerc3 + release52 + substitute stockready2 PASS; push148/push149 PASS
remote-eq-HEAD; tmpimage58 landed mid-sweep PASS rc0; cleanup HEAD
`ccc4109dce5d96328411ab428ec9b1c6d59e8169`).
HEALTH81 is PASS: 9, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 4, TOTAL: 13, HEAD first observed
`ccc4109dce5d96328411ab428ec9b1c6d59e8169` prerun/turn/end
`e03038d972bb46fe2891ed22a5241445754d254d` (4 ABSENT-SKIP push152 +
phoneready8 + release53 + status62, all ABSENT at end not run +
substitute stockready2 PASS; push150/push151 PASS remote-eq-HEAD verbatim;
tmpimage59 landed before prerun and PASS rc0).
Delta = PASS -1, FAIL-STATE 0, TRANSIENT-RACE 0, ABSENT +1, TOTAL 0
(substitute PASS unchanged at 1 run; listed present 9→8, PASS listed 9→8).
Counts differ from HEALTH80 by the one extra ABSENT slot; composition rotated (see below).

Overlap PASS→PASS rc0 (both sweeps, executed listed): `test-health79.py`,
`test-hangsynth52.py`; substitute both sweeps: `test-stockready2.py`.
Newly listed PASS here: `test-health80.py` (own predecessor),
`test-push150.py` (ABSENT-SKIP in HEALTH80, now PASS remote-eq-HEAD),
`test-push151.py`, `test-photorec6.py`, `test-assets66.py`,
`test-tmpimage59.py`.
Newly listed FAIL here: (none).
Newly listed ABSENT-SKIP here: `test-push152.py`, `test-phoneready8.py`,
`test-release53.py`, `test-status62.py`
(not listed in HEALTH80; push150/outcomerc3/release52 listed ABSENT-SKIP there,
of which push150 now PASS here and outcomerc3/release52 not listed here).
Not in this run list (in HEALTH80, no claim here): `test-health78.py`,
`test-push148.py`, `test-push149.py`, `test-outcomerc3.py`,
`test-devsess8.py`, `test-release52.py`, `test-assets65.py`,
`test-tmpimage58.py`, `test-status60.py`.

In-flight state changes since HEALTH80 brief captures: PUSH150 landed
(script+audit PRESENT) and executed PASS remote-eq-HEAD;
PUSH151 landed and executed PASS remote-eq-HEAD (script+audit PRESENT);
HANGSYNTH52 listed again and executed PASS (script PRESENT, root audit ABSENT,
acpi audit PRESENT);
PHOTOREC6 listed and executed PASS (script+audit PRESENT);
ASSETS66 listed and executed PASS (script+audit PRESENT; ASSETS67 in-flight ABSENT);
TMPIMAGE59 script landed before prerun, listed and executed PASS (audit PRESENT);
PUSH152 script+audit still ABSENT at end (not run);
PHONEREADY8 script+audit still ABSENT at end (not run);
RELEASE53 script+audit still ABSENT at end (not run);
STATUS62 script+audit still ABSENT at end (not run);
HEAD first observed `ccc4109dce5d96328411ab428ec9b1c6d59e8169` (HEALTH80 cleanup/brief-expected PUSH151),
then `e03038d972bb46fe2891ed22a5241445754d254d` prerun→every turn→end
(moved before prerun, after first lane observation; moved from HEALTH80 cleanup
`ccc4109dce5d96328411ab428ec9b1c6d59e8169` before prerun);
excluded obsolete TRIAGE2 set unchanged, not run.

## Harness

- `scripts/test-health81.py` (stdlib): asserts count tokens
  (`PASS: 9`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 4`, `TOTAL: 13`), HEAD SHAs
  (`ccc4109dce5d96328411ab428ec9b1c6d59e8169`,
  `e03038d972bb46fe2891ed22a5241445754d254d`,
  `3188f0d043262e27b0ffe9d49d43cc076e34fbf2`,
  `5697ab052c771dddb8291590d781476292344283`),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `PASS remote-eq-HEAD remote=e03038d972bb46fe2891ed22a5241445754d254d HEAD=e03038d972bb46fe2891ed22a5241445754d254d COMMIT=3188f0d043262e27b0ffe9d49d43cc076e34fbf2`,
  `PASS remote-eq-HEAD remote=e03038d972bb46fe2891ed22a5241445754d254d HEAD=e03038d972bb46fe2891ed22a5241445754d254d COMMIT=ccc4109dce5d96328411ab428ec9b1c6d59e8169`,
  `RESULT PASS 111/111`,
  `RESULT passes=76 fails=0 scratch_absent=True`,
  `RESULT PASS`,
  `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`,
  `OVERALL PASS (0 fail)`,
  `OVERALL PASS`,
  every table harness name incl. `scripts/test-stockready2.py`
  (substitute statement),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status62.py`,
  `STATUS62-AUDIT.md`, `scripts/test-release53.py`, `RELEASE53-AUDIT.md`,
  `scripts/test-hangsynth52.py`, `HANGSYNTH52-AUDIT.md`,
  `acpi/HANGSYNTH52-AUDIT.md`,
  `scripts/test-assets66.py`, `ASSETS66-AUDIT.md`,
  `scripts/test-assets67.py`, `ASSETS67-AUDIT.md`,
  `scripts/test-tmpimage59.py`, `TMPIMAGE59-AUDIT.md`,
  `scripts/test-phoneready8.py`, `PHONEREADY8-AUDIT.md`,
  `scripts/test-photorec6.py`, `PHOTOREC6-AUDIT.md`,
  `scripts/test-push152.py`, `PUSH152-AUDIT.md`,
  `scripts/test-push151.py`, `PUSH151-AUDIT.md`,
  `scripts/test-push150.py`, `PUSH150-AUDIT.md`,
  `scripts/test-stockready2.py`, `STOCKREADY2-AUDIT.md`,
  `HEALTH80-AUDIT.md`, `HEALTH79-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health81/` with count token
  flipped (`PASS: 9` → `PASS: 8`) must FAIL rc1
  (`logs/phase-health81-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health81-test-health81.py.log`).

## Cleanup

Scratch `tmp/phase-health81/` removed at lane end, verified absent
(`logs/phase-health81-cleanup.log`).
Deliverables only: `HEALTH81-AUDIT.md`, `scripts/test-health81.py`,
`logs/phase-health81-*.log`.
