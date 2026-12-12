# HEALTH74-AUDIT — harness health snapshot #74 (health73, health72, push141, push142 ABSENT-SKIP, phoneready6, devsess6, hangsynth46, release44, assets56, tmpimage48, status54 ABSENT-SKIP, safety1; 10 of 12 listed present at prerun/turn/sweep-end, 2 ABSENT-SKIP + substitute stockready2 once; 11 executed runs)

Lane HEALTH74 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential; scratch only
`tmp/phase-health74/`, removed at end). Evidence:
`logs/phase-health74-*.log`, never staged by this lane.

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
push141 PASS with remote-eq-HEAD verbatim below; push142 ABSENT-SKIP
(no remote line, not run). Classified TRANSIENT-RACE: 0.

## HEAD (start/end)

- HEAD start: `8544b4bd45734b124bad122a0ddce7279c72b3f9`
  (brief stated HEAD 8544b4bd per HEALTH73; confirmed at first probe,
  prerun `logs/phase-health74-prerun.log`, and every listed
  harness turn header).
- HEAD end: `8544b4bd45734b124bad122a0ddce7279c72b3f9`
  (`logs/phase-health74-end.log` recaptured at sweep end; every executed
  turn log `HEAD-at-end=8544b4bd45734b124bad122a0ddce7279c72b3f9`, no move
  during executed runs or seed phase).
- ABSENT-SKIP: 2 at run turn — `scripts/test-push142.py` and
  `scripts/test-status54.py` ABSENT at prerun/turn/sweep-end;
  substitute `scripts/test-stockready2.py` PRESENT 8236 B at
  prerun/end, run once PASS rc0. All other 10 listed PRESENT at
  prerun/turn/sweep-end (assets56: ABSENT at the first probe seconds
  before prerun, PRESENT 11019 B at prerun/turn/sweep-end).
  No retry (each harness run once).

## Results (13 table rows: 12 listed incl. 2 ABSENT-SKIP + 1 substitute = 11 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health73.py | 0 | (none) | logs/phase-health74-test-health73.py.log |
| scripts/test-health72.py | 0 | (none) | logs/phase-health74-test-health72.py.log |
| scripts/test-push141.py | 0 | (none) | logs/phase-health74-test-push141.py.log |
| scripts/test-push142.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-push142.py` absent at prerun/turn/sweep-end (not run); substitute `scripts/test-stockready2.py` run once below | logs/phase-health74-test-push142.py.log |
| scripts/test-phoneready6.py | 0 | (none) | logs/phase-health74-test-phoneready6.py.log |
| scripts/test-devsess6.py | 0 | (none) | logs/phase-health74-test-devsess6.py.log |
| scripts/test-hangsynth46.py | 0 | (none) | logs/phase-health74-test-hangsynth46.py.log |
| scripts/test-release44.py | 0 | (none) | logs/phase-health74-test-release44.py.log |
| scripts/test-assets56.py | 0 | (none) | logs/phase-health74-test-assets56.py.log |
| scripts/test-tmpimage48.py | 0 | (none) | logs/phase-health74-test-tmpimage48.py.log |
| scripts/test-status54.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-status54.py` absent at prerun/turn/sweep-end (not run); substitute `scripts/test-stockready2.py` run once above | logs/phase-health74-test-status54.py.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health74-test-safety1.py.log |
| scripts/test-stockready2.py (substitute for absent listed slots) | 0 | (none) | logs/phase-health74-test-stockready2.py.log |

Per-log overall lines: health73 `PASS` (+ `RESULT PASS 159/159` token,
`OVERALL PASS`); health72 `PASS` (+ `RESULT PASS 164/164` token inside
health72 log history, `OVERALL PASS`);
push141 `PASS remote-eq-HEAD remote=8544b4bd45734b124bad122a0ddce7279c72b3f9 HEAD=8544b4bd45734b124bad122a0ddce7279c72b3f9 COMMIT=8544b4bd45734b124bad122a0ddce7279c72b3f9` + `OVERALL PASS (0 fail)`;
phoneready6 `RESULT passes=84 fails=0 scratch_absent=True` + `OVERALL PASS`;
devsess6 `RESULT PASS: 0 failure(s), 49 checks`;
hangsynth46 `RESULT PASS`; release44 `RESULT PASS`;
assets56 `RESULT PASS 135/135`;
tmpimage48 `PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
stockready2 (substitute) `PASS`. No `FAIL ` assert lines, no Traceback
in any executed log.

FAIL classification:

- FAIL-STATE: 0 — none.
- TRANSIENT-RACE: 0 — no occurrence; push141 remote-eq-HEAD PASS
  verbatim above, push142 ABSENT-SKIP (no remote line), per brief not
  FAIL-STATE for pure HEAD-move lag.
- ENV: 0 (no rc 124/timeout, no Traceback), one run each, no retry.
- ABSENT: 2 — `scripts/test-push142.py`, `scripts/test-status54.py`
  (substitute stockready2 PASS, run once).
- `scripts/test-health73.py` — PASS rc0 (own predecessor): script
  PRESENT 3329 B at prerun/end; `HEALTH73-AUDIT.md` PRESENT 14370 B at prerun/end.
- `scripts/test-health72.py` — PASS rc0: script PRESENT 3373 B at
  prerun/end; `HEALTH72-AUDIT.md` PRESENT 14667 B at prerun/end.
- `scripts/test-push141.py` — PASS rc0: script PRESENT 9714 B at
  prerun/turn/sweep-end; `PUSH141-AUDIT.md` PRESENT 3766 B at prerun/end.
- `scripts/test-push142.py` — ABSENT-SKIP: script ABSENT at
  prerun/turn/sweep-end; `PUSH142-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-phoneready6.py` — PASS rc0: script PRESENT 8998 B at
  prerun/turn/sweep-end; `PHONEREADY6-AUDIT.md` PRESENT 7707 B at prerun/end.
- `scripts/test-devsess6.py` — PASS rc0: script PRESENT 4435 B at
  prerun/turn/sweep-end; `DEVSESS6-AUDIT.md` PRESENT 18344 B at prerun/end.
- `scripts/test-hangsynth46.py` — PASS rc0: script PRESENT 15347 B at
  prerun/turn/sweep-end; `HANGSYNTH46-AUDIT.md` ABSENT, `acpi/HANGSYNTH46-AUDIT.md` PRESENT 74169 B at prerun/end.
- `scripts/test-release44.py` — PASS rc0: script PRESENT 18769 B at
  prerun/turn/sweep-end; `RELEASE44-AUDIT.md` PRESENT 34135 B at prerun/end.
- `scripts/test-assets56.py` — PASS rc0: script PRESENT 11019 B at
  prerun/turn/sweep-end (ABSENT at first probe seconds before prerun);
  `ASSETS56-AUDIT.md` PRESENT 16926 B at prerun/end.
- `scripts/test-tmpimage48.py` — PASS rc0: script PRESENT 4403 B at
  prerun/turn/sweep-end; `TMPIMAGE48-AUDIT.md` PRESENT 18202 B at prerun/end.
- `scripts/test-status54.py` — ABSENT-SKIP: script ABSENT at
  prerun/turn/sweep-end; `STATUS54-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT
  10359 B at prerun/turn/sweep-end; `SAFETY1-AUDIT.md` PRESENT 51598 B at
  prerun/end.
- `scripts/test-stockready2.py` — PASS rc0 substitute: script PRESENT
  8236 B at prerun/turn/sweep-end; `STOCKREADY2-AUDIT.md` PRESENT 5881 B at prerun/end.

## Deliberately excluded / in-flight (not run, state at prerun / end capture)

- EXCLUDED obsolete exact4 (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun (5225 B, 10706 B, 4930 B, sizes unchanged);
  forbidden-name file present at prerun check (3673 B), not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS54 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status54.py` ABSENT at prerun/turn/sweep-end;
  `STATUS54-AUDIT.md` ABSENT at prerun/end. Not run; substitute above.
- RELEASE45 — in flight per brief, NOT listed here (release44 listed):
  `scripts/test-release45.py` PRESENT 18915 B at prerun, 18935 B at end
  capture (changed in flight during sweep);
  `RELEASE45-AUDIT.md` PRESENT 35068 B at prerun/end. Not run.
- HANGSYNTH46 — in flight per brief, listed here executed PASS:
  `scripts/test-hangsynth46.py` PRESENT 15347 B at prerun/turn/sweep-end;
  `HANGSYNTH46-AUDIT.md` ABSENT, `acpi/HANGSYNTH46-AUDIT.md` PRESENT 74169 B at prerun/end. Executed above.
- ASSETS56 — in flight per brief, listed here executed PASS:
  `scripts/test-assets56.py` PRESENT 11019 B at prerun/turn/sweep-end
  (ABSENT at first probe seconds before prerun);
  `ASSETS56-AUDIT.md` PRESENT 16926 B at prerun/end. Executed above.
- TMPIMAGE48 — in flight per brief, listed here executed PASS:
  `scripts/test-tmpimage48.py` PRESENT 4403 B at prerun/turn/sweep-end;
  `TMPIMAGE48-AUDIT.md` PRESENT 18202 B at prerun/end. Executed above.
- PHONEREADY6 — in flight per brief, listed here executed PASS:
  `scripts/test-phoneready6.py` PRESENT 8998 B at prerun/turn/sweep-end;
  `PHONEREADY6-AUDIT.md` PRESENT 7707 B at prerun/end. Executed above.
- PUSH142 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push142.py` ABSENT at prerun/turn/sweep-end;
  `PUSH142-AUDIT.md` ABSENT at prerun/end. Not run; substitute above.

In-flight set per brief: STATUS54/RELEASE45/HANGSYNTH46/ASSETS56/TMPIMAGE48/PHONEREADY6/PUSH142 (HEAD 8544b4bd per HEALTH73) — state above each. HEAD start/end `8544b4bd45734b124bad122a0ddce7279c72b3f9`.

## Summary counts

- PASS: 11
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 2
- TOTAL: 13

TOTAL 13 = 11 executed runs (10 listed present + substitute
`scripts/test-stockready2.py`, run once for the absent slots) + 2
ABSENT-SKIP (`scripts/test-push142.py`, `scripts/test-status54.py`).
PASS 11 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 2 = 13.

FAIL harnesses (0): (none)

## Delta vs HEALTH73 (PASS12/ABSENT1-push141)

HEALTH73 was PASS twelve, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 1, TOTAL: 13 at HEAD start/end
`8544b4bd45734b124bad122a0ddce7279c72b3f9` (1 ABSENT-SKIP push141 +
substitute stockready2 PASS; push140 PASS remote-eq-HEAD).
HEALTH74 is PASS: 11, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 2, TOTAL: 13, HEAD start/end
`8544b4bd45734b124bad122a0ddce7279c72b3f9` (2 ABSENT-SKIP push142 +
status54 + substitute stockready2 PASS; push141 PASS remote-eq-HEAD verbatim).
Delta = PASS -1, FAIL-STATE 0, TRANSIENT-RACE 0, ABSENT +1, TOTAL 0
(substitute PASS unchanged at 1 run; listed present 11→10).

Overlap PASS→PASS rc0 (both sweeps, executed): `test-health72.py`,
`test-devsess6.py`, `test-safety1.py`; substitute both sweeps:
`test-stockready2.py`.
Carried ABSENT-SKIP → PASS here: `test-push141.py` (landed, PASS
remote-eq-HEAD at same HEAD).
Newly listed PASS here: `test-health73.py` (own predecessor),
`test-phoneready6.py`, `test-hangsynth46.py`, `test-release44.py`,
`test-assets56.py`, `test-tmpimage48.py`.
Newly listed FAIL-STATE here: (none).
Carried ABSENT-SKIP → ABSENT-SKIP here: (none; push141 resolved);
new ABSENT-SKIP here: `test-push142.py`, `test-status54.py`.
Not in this run list (in HEALTH73, no claim here): `test-health71.py`,
`test-push140.py`, `test-pitgate4.py`, `test-hangsynth45.py`,
`test-release43.py`, `test-assets55.py`, `test-tmpimage47.py`,
`test-status53.py`.

In-flight state changes since HEALTH73 brief captures: PUSH142 in flight
(script+audit ABSENT, ABSENT-SKIP here; push141 landed and listed PASS
remote-eq-HEAD at same HEAD 8544b4bd, was ABSENT-SKIP there);
STATUS54 in flight (script+audit ABSENT, ABSENT-SKIP here; status53
listed PASS there, not listed here);
RELEASE45 in flight (script PRESENT and changed 18915→18935 B during
sweep, audit PRESENT, not listed/not run; release44 listed PASS here,
was in-flight PRESENT there);
HANGSYNTH46 landed and executed PASS (script PRESENT, root audit ABSENT,
acpi audit PRESENT; hangsynth45 listed PASS there);
ASSETS56 landed and executed PASS (script PRESENT 11019 B at prerun
after absent at first probe, audit PRESENT; assets55 listed PASS there);
TMPIMAGE48 landed and executed PASS (script+audit PRESENT; tmpimage47
listed PASS there);
PHONEREADY6 landed and executed PASS (script+audit PRESENT);
HEAD start/end `8544b4bd45734b124bad122a0ddce7279c72b3f9` (unchanged
from HEALTH73 end, no move during executed runs);
excluded obsolete TRIAGE2 set unchanged, not run.

## Harness

- `scripts/test-health74.py` (stdlib): asserts count tokens
  (`PASS: 11`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 2`, `TOTAL: 13`), HEAD SHA
  (`8544b4bd45734b124bad122a0ddce7279c72b3f9`),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `PASS remote-eq-HEAD remote=8544b4bd45734b124bad122a0ddce7279c72b3f9 HEAD=8544b4bd45734b124bad122a0ddce7279c72b3f9 COMMIT=8544b4bd45734b124bad122a0ddce7279c72b3f9`,
  `RESULT PASS 135/135`,
  `RESULT passes=84 fails=0 scratch_absent=True`,
  `RESULT PASS: 0 failure(s), 49 checks`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS 164/164`,
  `RESULT PASS 159/159`,
  `PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`,
  `OVERALL PASS`,
  every table harness name incl. `scripts/test-stockready2.py`
  (substitute statement),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit name (`scripts/test-status54.py`,
  `STATUS54-AUDIT.md`, `scripts/test-release45.py`, `RELEASE45-AUDIT.md`,
  `scripts/test-release44.py`, `RELEASE44-AUDIT.md`,
  `scripts/test-hangsynth46.py`, `HANGSYNTH46-AUDIT.md`,
  `acpi/HANGSYNTH46-AUDIT.md`,
  `scripts/test-assets56.py`, `ASSETS56-AUDIT.md`,
  `scripts/test-tmpimage48.py`, `TMPIMAGE48-AUDIT.md`,
  `scripts/test-phoneready6.py`, `PHONEREADY6-AUDIT.md`,
  `scripts/test-push142.py`, `PUSH142-AUDIT.md`,
  `scripts/test-push141.py`, `PUSH141-AUDIT.md`,
  `scripts/test-devsess6.py`, `DEVSESS6-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-stockready2.py`, `STOCKREADY2-AUDIT.md`,
  `HEALTH73-AUDIT.md`, `HEALTH72-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health74/` with count token
  flipped (`PASS: 11` → `PASS: 10`) must FAIL rc1
  (`logs/phase-health74-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health74-test-health74.py.log`).

## Cleanup

Scratch `tmp/phase-health74/` removed at lane end, verified absent
(`logs/phase-health74-cleanup.log`).
Deliverables only: `HEALTH74-AUDIT.md`, `scripts/test-health74.py`,
`logs/phase-health74-*.log`.
