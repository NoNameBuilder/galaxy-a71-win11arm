# HEALTH75-AUDIT — harness health snapshot #75 (health74, health73, push141, push142 ABSENT-SKIP, stockready5, hangsynth47, release45, assets56, tmpimage49, status54, safety1, phoneready6; 11 of 12 listed present at turn, 1 ABSENT-SKIP + substitute stockready2 once; 12 executed runs)

Lane HEALTH75 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential; scratch only
`tmp/phase-health75/`, removed at end). Evidence:
`logs/phase-health75-*.log`, never staged by this lane.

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
  (brief stated HEAD 8544b4bd PUSH141 per HEALTH74; confirmed at first
  probe, prerun `logs/phase-health75-prerun.log`, and every listed
  harness turn header).
- HEAD end: `a1ac6c99b64872cabd0f8de4dc9bfa31a1553161`
  (`logs/phase-health75-end.log` recaptured at sweep end; every executed
  turn log `HEAD-at-end=8544b4bd45734b124bad122a0ddce7279c72b3f9`, so
  the move was detected only at end capture, after the last executed
  run; no executed turn saw the new HEAD).
- ABSENT-SKIP: 1 at run turn — `scripts/test-push142.py` ABSENT at
  prerun/turn/sweep-end; substitute `scripts/test-stockready2.py`
  PRESENT 8236 B at prerun/end, run once PASS rc0. All other 11 listed
  PRESENT at their turn (status54: ABSENT at prerun, PRESENT 18566 B
  at turn/sweep-end — landed mid-sweep in flight, executed once FAIL).
  No retry (each harness run once).

## Results (13 table rows: 12 listed incl. 1 ABSENT-SKIP + 1 substitute = 12 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health74.py | 0 | (none) | logs/phase-health75-test-health74.py.log |
| scripts/test-health73.py | 0 | (none) | logs/phase-health75-test-health73.py.log |
| scripts/test-push141.py | 0 | (none) | logs/phase-health75-test-push141.py.log |
| scripts/test-push142.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-push142.py` absent at prerun/turn/sweep-end (not run); substitute `scripts/test-stockready2.py` run once below | logs/phase-health75-test-push142.py.log |
| scripts/test-stockready5.py | 0 | (none) | logs/phase-health75-test-stockready5.py.log |
| scripts/test-hangsynth47.py | 0 | (none) | logs/phase-health75-test-hangsynth47.py.log |
| scripts/test-release45.py | 0 | (none) | logs/phase-health75-test-release45.py.log |
| scripts/test-assets56.py | 0 | (none) | logs/phase-health75-test-assets56.py.log |
| scripts/test-tmpimage49.py | 0 | (none) | logs/phase-health75-test-tmpimage49.py.log |
| scripts/test-status54.py | 1 | FAIL missing audit token: 'RELEASE40-AUDIT.md` PRESENT' (+ RESULT FAIL (1 fails)) | logs/phase-health75-test-status54.py.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health75-test-safety1.py.log |
| scripts/test-phoneready6.py | 0 | (none) | logs/phase-health75-test-phoneready6.py.log |
| scripts/test-stockready2.py (substitute for absent listed slot) | 0 | (none) | logs/phase-health75-test-stockready2.py.log |

Per-log overall lines: health74 `PASS`; health73 `PASS`;
push141 `PASS remote-eq-HEAD remote=8544b4bd45734b124bad122a0ddce7279c72b3f9 HEAD=8544b4bd45734b124bad122a0ddce7279c72b3f9 COMMIT=8544b4bd45734b124bad122a0ddce7279c72b3f9` + `OVERALL PASS (0 fail)`;
stockready5 `PASS`; hangsynth47 `RESULT PASS`; release45 `RESULT PASS`;
assets56 `RESULT PASS 135/135`;
tmpimage49 `PASS PHASE_DIRS_EXCL_OWN 27 NONZERO_PHASE_DIRS_LIVE 4 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`;
status54 `FAIL missing audit token: 'RELEASE40-AUDIT.md` PRESENT'` +
`RESULT FAIL (1 fails)` rc1 (single FAIL assert);
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
phoneready6 `RESULT passes=84 fails=0 scratch_absent=True` + `OVERALL PASS`;
stockready2 (substitute) `PASS`. No Traceback in any executed log.

FAIL classification:

- FAIL-STATE: 1 — `scripts/test-status54.py` rc1,
  `FAIL missing audit token: 'RELEASE40-AUDIT.md` PRESENT'`.
- TRANSIENT-RACE: 0 — no occurrence; push141 remote-eq-HEAD PASS
  verbatim above, push142 ABSENT-SKIP (no remote line), per brief not
  FAIL-STATE for pure HEAD-move lag.
- ENV: 0 (no rc 124/timeout, no Traceback), one run each, no retry.
- ABSENT: 1 — `scripts/test-push142.py` (substitute stockready2 PASS,
  run once).
- `scripts/test-health74.py` — PASS rc0 (own predecessor): script
  PRESENT 3285 B at prerun/turn/end; `HEALTH74-AUDIT.md` PRESENT 14866 B at prerun/end.
- `scripts/test-health73.py` — PASS rc0: script PRESENT 3329 B at
  prerun/turn/end; `HEALTH73-AUDIT.md` PRESENT 14370 B at prerun/end.
- `scripts/test-push141.py` — PASS rc0: script PRESENT 9714 B at
  prerun/turn/end; `PUSH141-AUDIT.md` PRESENT 3766 B at prerun/end.
- `scripts/test-push142.py` — ABSENT-SKIP: script ABSENT at
  prerun/turn/end; `PUSH142-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-stockready5.py` — PASS rc0: script PRESENT 8552 B at
  prerun/turn/end; `STOCKREADY5-AUDIT.md` PRESENT 7041 B at prerun/end.
- `scripts/test-hangsynth47.py` — PASS rc0: script PRESENT 15347 B at
  prerun/turn/end; `HANGSYNTH47-AUDIT.md` ABSENT,
  `acpi/HANGSYNTH47-AUDIT.md` PRESENT 74169 B at prerun, 77728 B at end.
- `scripts/test-release45.py` — PASS rc0: script PRESENT 18933 B at
  prerun/turn/end; `RELEASE45-AUDIT.md` PRESENT 35068 B at prerun/end.
- `scripts/test-assets56.py` — PASS rc0: script PRESENT 11019 B at
  prerun/turn/end; `ASSETS56-AUDIT.md` PRESENT 16926 B at prerun/end.
- `scripts/test-tmpimage49.py` — PASS rc0: script PRESENT 4557 B at
  prerun/turn/end; `TMPIMAGE49-AUDIT.md` PRESENT 18350 B at prerun/end.
- `scripts/test-status54.py` — FAIL-STATE rc1: script ABSENT at
  prerun, PRESENT 18566 B at turn/end (landed mid-sweep);
  `STATUS54-AUDIT.md` PRESENT 50716 B at prerun, 50870 B at end.
  Fail verbatim above.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT
  10359 B at prerun/turn/end; `SAFETY1-AUDIT.md` PRESENT 51598 B at
  prerun/end.
- `scripts/test-phoneready6.py` — PASS rc0: script PRESENT 8998 B at
  prerun/turn/end; `PHONEREADY6-AUDIT.md` PRESENT 7707 B at prerun/end.
- `scripts/test-stockready2.py` — PASS rc0 substitute: script PRESENT
  8236 B at prerun/turn/end; `STOCKREADY2-AUDIT.md` PRESENT 5881 B at prerun/end.

## Deliberately excluded / in-flight (not run, state at prerun / end capture)

- EXCLUDED obsolete exact4 (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/end (5225 B, 10706 B, 4930 B, sizes unchanged);
  forbidden-name file present at prerun/end check (3673 B), not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS54 — in flight per brief, listed here executed FAIL:
  `scripts/test-status54.py` ABSENT at prerun, PRESENT 18566 B at
  turn/end; `STATUS54-AUDIT.md` PRESENT 50716 B at prerun, 50870 B at end. Executed above.
- RELEASE46 — in flight per brief, NOT listed here (release45 listed):
  `scripts/test-release46.py` ABSENT at prerun/end;
  `RELEASE46-AUDIT.md` ABSENT at prerun/end. Not run.
- HANGSYNTH47 — in flight per brief, listed here executed PASS:
  `scripts/test-hangsynth47.py` PRESENT 15347 B at prerun/turn/end;
  `HANGSYNTH47-AUDIT.md` ABSENT, `acpi/HANGSYNTH47-AUDIT.md` PRESENT 74169 B at prerun, 77728 B at end. Executed above.
- ASSETS57 — in flight per brief, NOT listed here (assets56 listed):
  `scripts/test-assets57.py` ABSENT at prerun, PRESENT 11753 B at end;
  `ASSETS57-AUDIT.md` ABSENT at prerun, PRESENT 18164 B at end. Not run.
- TMPIMAGE49 — in flight per brief, listed here executed PASS:
  `scripts/test-tmpimage49.py` PRESENT 4557 B at prerun/turn/end;
  `TMPIMAGE49-AUDIT.md` PRESENT 18350 B at prerun/end. Executed above.
- STOCKREADY5 — in flight per brief, listed here executed PASS:
  `scripts/test-stockready5.py` PRESENT 8552 B at prerun/turn/end;
  `STOCKREADY5-AUDIT.md` PRESENT 7041 B at prerun/end. Executed above.
- PUSH142 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push142.py` ABSENT at prerun/turn/end;
  `PUSH142-AUDIT.md` ABSENT at prerun/end. Not run; substitute above.

In-flight set per brief: STATUS54/RELEASE46/HANGSYNTH47/ASSETS57/TMPIMAGE49/STOCKREADY5/PUSH142 (HEAD 8544b4bd per HEALTH74) — state above each. HEAD start `8544b4bd45734b124bad122a0ddce7279c72b3f9`, HEAD end `a1ac6c99b64872cabd0f8de4dc9bfa31a1553161`.

## Summary counts

- PASS: 11
- FAIL-STATE: 1
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 1
- TOTAL: 13

TOTAL 13 = 12 executed runs (11 listed present + substitute
`scripts/test-stockready2.py`, run once for the absent slot) + 1
ABSENT-SKIP (`scripts/test-push142.py`).
PASS 11 + FAIL-STATE 1 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 1 = 13.

FAIL harnesses (1): scripts/test-status54.py

## Delta vs HEALTH74 (PASS11/ABSENT2-push142,status54)

HEALTH74 was PASS eleven, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 2, TOTAL: 13 at HEAD start/end
`8544b4bd45734b124bad122a0ddce7279c72b3f9` (2 ABSENT-SKIP push142 +
status54 + substitute stockready2 PASS; push141 PASS remote-eq-HEAD).
HEALTH75 is PASS: 11, FAIL-STATE: 1, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 1, TOTAL: 13, HEAD start
`8544b4bd45734b124bad122a0ddce7279c72b3f9` end
`a1ac6c99b64872cabd0f8de4dc9bfa31a1553161` (1 ABSENT-SKIP push142 +
substitute stockready2 PASS; push141 PASS remote-eq-HEAD verbatim;
status54 landed mid-sweep executed FAIL).
Delta = PASS 0, FAIL-STATE +1, TRANSIENT-RACE 0, ABSENT -1, TOTAL 0
(substitute PASS unchanged at 1 run; listed present 10→11, PASS listed 10→10).

Overlap PASS→PASS rc0 (both sweeps, executed listed): `test-health73.py`,
`test-push141.py`, `test-assets56.py`, `test-safety1.py`,
`test-phoneready6.py`; substitute both sweeps: `test-stockready2.py`.
Carried ABSENT-SKIP → PASS here: (none).
Newly listed PASS here: `test-health74.py` (own predecessor),
`test-stockready5.py`, `test-hangsynth47.py`, `test-release45.py`,
`test-tmpimage49.py`.
Newly listed FAIL-STATE here: `test-status54.py`
(`FAIL missing audit token: 'RELEASE40-AUDIT.md` PRESENT'`, was ABSENT-SKIP there).
Carried ABSENT-SKIP → ABSENT-SKIP here: `test-push142.py`;
ABSENT-SKIP → FAIL-STATE here: `test-status54.py`.
Not in this run list (in HEALTH74, no claim here): `test-health72.py`,
`test-devsess6.py`, `test-hangsynth46.py`, `test-release44.py`,
`test-tmpimage48.py`.

In-flight state changes since HEALTH74 brief captures: PUSH142 still in
flight (script+audit ABSENT, ABSENT-SKIP here; push141 listed PASS
remote-eq-HEAD at same start HEAD 8544b4bd);
STATUS54 landed mid-sweep and executed FAIL (script ABSENT→PRESENT
18566 B, audit PRESENT growing 50716→50870 B; was ABSENT-SKIP there);
RELEASE46 in flight (script+audit ABSENT, not listed/not run; release45
listed PASS here, was in-flight PRESENT there);
HANGSYNTH47 landed and executed PASS (script PRESENT 15347 B, root
audit ABSENT, acpi audit PRESENT 74169→77728 B; hangsynth46 listed PASS there);
ASSETS57 landed after runs (script ABSENT→PRESENT 11753 B at end, audit
ABSENT→PRESENT 18164 B at end, not listed/not run; assets56 listed PASS here);
TMPIMAGE49 landed and executed PASS (script+audit PRESENT; tmpimage48
listed PASS there);
STOCKREADY5 landed and executed PASS (script+audit PRESENT);
HEAD start `8544b4bd45734b124bad122a0ddce7279c72b3f9`, end
`a1ac6c99b64872cabd0f8de4dc9bfa31a1553161` (move detected only at end
capture, after last executed run);
excluded obsolete TRIAGE2 set unchanged, not run.

## Harness

- `scripts/test-health75.py` (stdlib): asserts count tokens
  (`PASS: 11`, `FAIL-STATE: 1`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 1`, `TOTAL: 13`), HEAD SHAs
  (`8544b4bd45734b124bad122a0ddce7279c72b3f9`,
  `a1ac6c99b64872cabd0f8de4dc9bfa31a1553161`),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (1): scripts/test-status54.py`,
  `FAIL missing audit token: 'RELEASE40-AUDIT.md` PRESENT'`,
  `RESULT FAIL (1 fails)`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `PASS remote-eq-HEAD remote=8544b4bd45734b124bad122a0ddce7279c72b3f9 HEAD=8544b4bd45734b124bad122a0ddce7279c72b3f9 COMMIT=8544b4bd45734b124bad122a0ddce7279c72b3f9`,
  `RESULT PASS 135/135`,
  `RESULT passes=84 fails=0 scratch_absent=True`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `PASS PHASE_DIRS_EXCL_OWN 27 NONZERO_PHASE_DIRS_LIVE 4 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`,
  `OVERALL PASS`,
  every table harness name incl. `scripts/test-stockready2.py`
  (substitute statement),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status54.py`,
  `STATUS54-AUDIT.md`, `scripts/test-release46.py`, `RELEASE46-AUDIT.md`,
  `scripts/test-release45.py`, `RELEASE45-AUDIT.md`,
  `scripts/test-hangsynth47.py`, `HANGSYNTH47-AUDIT.md`,
  `acpi/HANGSYNTH47-AUDIT.md`,
  `scripts/test-assets57.py`, `ASSETS57-AUDIT.md`,
  `scripts/test-assets56.py`, `ASSETS56-AUDIT.md`,
  `scripts/test-tmpimage49.py`, `TMPIMAGE49-AUDIT.md`,
  `scripts/test-stockready5.py`, `STOCKREADY5-AUDIT.md`,
  `scripts/test-phoneready6.py`, `PHONEREADY6-AUDIT.md`,
  `scripts/test-push142.py`, `PUSH142-AUDIT.md`,
  `scripts/test-push141.py`, `PUSH141-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-stockready2.py`, `STOCKREADY2-AUDIT.md`,
  `HEALTH74-AUDIT.md`, `HEALTH73-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health75/` with count token
  flipped (`PASS: 11` → `PASS: 10`) must FAIL rc1
  (`logs/phase-health75-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health75-test-health75.py.log`).

## Cleanup

Scratch `tmp/phase-health75/` removed at lane end, verified absent
(`logs/phase-health75-cleanup.log`).
Deliverables only: `HEALTH75-AUDIT.md`, `scripts/test-health75.py`,
`logs/phase-health75-*.log`.
