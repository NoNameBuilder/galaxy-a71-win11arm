# HEALTH72-AUDIT — harness health snapshot #72 (health71, health70, push139, push140, push141 ABSENT-SKIP, pitgate4, hangsynth45, release42, assets54, tmpimage46, status52, safety1; 11 of 12 listed present at prerun/turn/sweep-end, 1 ABSENT-SKIP + substitute stockready2; 12 executed runs)

Lane HEALTH72 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential; scratch only
`tmp/phase-health72/`, removed at end). Evidence:
`logs/phase-health72-*.log`, never staged by this lane.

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
push139 and push140 both PASS with remote-eq-HEAD verbatim below;
push141 ABSENT-SKIP (no remote line, not run). Classified TRANSIENT-RACE: 0.

## HEAD (start/end)

- HEAD start: `e3180cbcbdeb660c7423fb1886c77937876f5751`
  (= HEAD e3180cbc PUSH140 per HEALTH71 end, stated in brief; first probe,
  prerun `logs/phase-health72-prerun.log`, and every listed harness turn header).
- HEAD end: `e3180cbcbdeb660c7423fb1886c77937876f5751`
  (`logs/phase-health72-end.log` recaptured at lane end; every executed
  turn log `HEAD-at-end=e3180cbcbdeb660c7423fb1886c77937876f5751`, no move
  during executed runs or seed phase).
- ABSENT-SKIP: 1 at run turn — `scripts/test-push141.py` ABSENT at
  prerun/turn/sweep-end; substitute `scripts/test-stockready2.py`
  PRESENT 8236 B at prerun/end, run once PASS rc0. All other 11 listed
  PRESENT at prerun/turn/sweep-end. No retry (each harness run once).

## Results (13 table rows: 12 listed incl. 1 ABSENT-SKIP + 1 substitute = 12 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health71.py | 0 | (none) | logs/phase-health72-test-health71.py.log |
| scripts/test-health70.py | 0 | (none) | logs/phase-health72-test-health70.py.log |
| scripts/test-push139.py | 0 | (none) | logs/phase-health72-test-push139.py.log |
| scripts/test-push140.py | 0 | (none) | logs/phase-health72-test-push140.py.log |
| scripts/test-push141.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-push141.py` absent at prerun/turn/sweep-end (not run); substitute `scripts/test-stockready2.py` run once below | logs/phase-health72-test-push141.py.log |
| scripts/test-pitgate4.py | 0 | (none) | logs/phase-health72-test-pitgate4.py.log |
| scripts/test-hangsynth45.py | 0 | (none) | logs/phase-health72-test-hangsynth45.py.log |
| scripts/test-release42.py | 0 | (none) | logs/phase-health72-test-release42.py.log |
| scripts/test-assets54.py | 0 | (none) | logs/phase-health72-test-assets54.py.log |
| scripts/test-tmpimage46.py | 0 | (none) | logs/phase-health72-test-tmpimage46.py.log |
| scripts/test-status52.py | 0 | (none) | logs/phase-health72-test-status52.py.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health72-test-safety1.py.log |
| scripts/test-stockready2.py (substitute for absent listed slots) | 0 | (none) | logs/phase-health72-test-stockready2.py.log |

Per-log overall lines: health71 `PASS` (+ `RESULT PASS 159/159` token,
`OVERALL PASS`); health70 `PASS` (+ `RESULT PASS 172/172` token is health69
inside health70 log history, `OVERALL PASS`);
push139 `PASS remote-eq-HEAD remote=e3180cbcbdeb660c7423fb1886c77937876f5751 HEAD=e3180cbcbdeb660c7423fb1886c77937876f5751 COMMIT=81c8971ca81dbc9c36ba66bb6abccfe7f995abc1` + `OVERALL PASS (0 fail)`;
push140 `PASS remote-eq-HEAD remote=e3180cbcbdeb660c7423fb1886c77937876f5751 HEAD=e3180cbcbdeb660c7423fb1886c77937876f5751 COMMIT=e3180cbcbdeb660c7423fb1886c77937876f5751` + `OVERALL PASS (0 fail)`;
pitgate4 `RESULT PASS: 0 failure(s), 48 checks`;
hangsynth45 `RESULT PASS`; release42 `RESULT PASS`;
assets54 `RESULT PASS 164/164`;
tmpimage46 `PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`;
status52 `RESULT PASS`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
stockready2 (substitute) `PASS`. No `FAIL ` assert lines, no Traceback
in any executed log.

FAIL classification:

- FAIL-STATE: 0 — none.
- TRANSIENT-RACE: 0 — no occurrence; push139/push140 remote-eq-HEAD PASS
  verbatim above, push141 ABSENT-SKIP (no remote line), per brief not
  FAIL-STATE for pure HEAD-move lag.
- ENV: 0 (no rc 124/timeout, no Traceback), one run each, no retry.
- ABSENT: 1 — `scripts/test-push141.py` (substitute stockready2 PASS, run once).
- `scripts/test-health71.py` — PASS rc0 (own predecessor): script
  PRESENT 3301 B at prerun/end; `HEALTH71-AUDIT.md` PRESENT 16252 B at prerun/end.
- `scripts/test-health70.py` — PASS rc0: script PRESENT 3164 B at
  prerun/end; `HEALTH70-AUDIT.md` PRESENT 13778 B at prerun/end.
- `scripts/test-push139.py` — PASS rc0: script PRESENT 10111 B at
  prerun/turn/sweep-end; `PUSH139-AUDIT.md` PRESENT 3861 B at prerun/end.
- `scripts/test-push140.py` — PASS rc0: script PRESENT 9690 B at
  prerun/turn/sweep-end; `PUSH140-AUDIT.md` PRESENT 3617 B at prerun/end.
- `scripts/test-push141.py` — ABSENT-SKIP: script ABSENT at
  prerun/turn/sweep-end; `PUSH141-AUDIT.md` ABSENT at prerun/sweep-end/end.
- `scripts/test-pitgate4.py` — PASS rc0: script PRESENT 7560 B at
  prerun/turn/sweep-end; `PITGATE4-AUDIT.md` PRESENT 7936 B at prerun/end.
- `scripts/test-hangsynth45.py` — PASS rc0: script PRESENT 20402 B at
  prerun/turn/sweep-end; `HANGSYNTH45-AUDIT.md` ABSENT, `acpi/HANGSYNTH45-AUDIT.md` PRESENT 72409 B at prerun/end.
- `scripts/test-release42.py` — PASS rc0: script PRESENT 18162 B at
  prerun/turn/sweep-end; `RELEASE42-AUDIT.md` PRESENT 35180 B at prerun/end.
- `scripts/test-assets54.py` — PASS rc0: script PRESENT 12517 B at
  prerun/turn/sweep-end; `ASSETS54-AUDIT.md` PRESENT 19927 B at prerun/end.
- `scripts/test-tmpimage46.py` — PASS rc0: script PRESENT 4286 B at
  prerun/turn/sweep-end; `TMPIMAGE46-AUDIT.md` PRESENT 17883 B at prerun/end.
- `scripts/test-status52.py` — PASS rc0: script PRESENT 16946 B at
  prerun/turn/sweep-end; `STATUS52-AUDIT.md` PRESENT 45033 B at prerun/end.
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
- STATUS52 — in flight per brief, listed here executed PASS:
  `scripts/test-status52.py` PRESENT 16946 B at prerun/turn/sweep-end;
  `STATUS52-AUDIT.md` PRESENT 45033 B at prerun/end. Executed above.
- RELEASE43 — in flight per brief, NOT listed here (release42 listed):
  `scripts/test-release43.py` PRESENT 18997 B at prerun/end;
  `RELEASE43-AUDIT.md` PRESENT 35762 B at prerun/end. Not run.
- HANGSYNTH45 — in flight per brief, listed here executed PASS:
  `scripts/test-hangsynth45.py` PRESENT 20402 B at prerun/turn/sweep-end;
  `HANGSYNTH45-AUDIT.md` ABSENT, `acpi/HANGSYNTH45-AUDIT.md` PRESENT 72409 B at prerun/end. Executed above.
- ASSETS55 — in flight per brief, NOT listed here (assets54 listed):
  `scripts/test-assets55.py` ABSENT at prerun/end;
  `ASSETS55-AUDIT.md` ABSENT at prerun/end. Not run.
- TMPIMAGE47 — in flight per brief, NOT listed here (tmpimage46 listed):
  `scripts/test-tmpimage47.py` ABSENT at prerun, PRESENT 4383 B at end capture (landed after sweep; not run);
  `TMPIMAGE47-AUDIT.md` ABSENT at prerun, PRESENT 17966 B at end capture. Not run.
- DEVSESS6 — in flight per brief, NOT listed here:
  `scripts/test-devsess6.py` ABSENT at prerun/end;
  `DEVSESS6-AUDIT.md` ABSENT at prerun/end. Not run.
- PUSH141 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push141.py` ABSENT at prerun/turn/sweep-end;
  `PUSH141-AUDIT.md` ABSENT at prerun/end. Not run; substitute above.

In-flight set per brief: STATUS52/RELEASE43/HANGSYNTH45/ASSETS55/TMPIMAGE47/DEVSESS6/PUSH141 (HEAD e3180cbc PUSH140 per HEALTH71 end) — state above each. HEAD start/end `e3180cbcbdeb660c7423fb1886c77937876f5751`.

## Summary counts

- PASS: 12
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 1
- TOTAL: 13

TOTAL 13 = 12 executed runs (11 listed present + substitute
`scripts/test-stockready2.py`, run once for the absent slot) + 1
ABSENT-SKIP (`scripts/test-push141.py`).
PASS 12 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 1 = 13.

FAIL harnesses (0): (none)

## Delta vs HEALTH71 (PASS10/ABSENT3)

HEALTH71 was PASS ten, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 3, TOTAL: 13 at HEAD start
`64d04a4d8df5554e151c28472936edb837608dfd`, end
`e3180cbcbdeb660c7423fb1886c77937876f5751` (3 ABSENT-SKIP push139,
hangsynth44, assets52 + substitute stockready2 PASS; push138 PASS
remote-eq-HEAD).
HEALTH72 is PASS: 12, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 1, TOTAL: 13, HEAD start/end
`e3180cbcbdeb660c7423fb1886c77937876f5751` (1 ABSENT-SKIP push141 +
substitute stockready2 PASS; push139/push140 PASS remote-eq-HEAD verbatim).
Delta = PASS +2, FAIL-STATE 0, TRANSIENT-RACE 0, ABSENT -2, TOTAL 0
(substitute PASS unchanged at 1 run; 11 listed present vs 9 there).

Overlap PASS→PASS rc0 (both sweeps, executed): `test-health70.py`,
`test-safety1.py`; substitute both sweeps: `test-stockready2.py`.
Newly listed PASS here: `test-health71.py` (own predecessor),
`test-push140.py`, `test-pitgate4.py`, `test-hangsynth45.py`,
`test-release42.py`, `test-assets54.py`, `test-tmpimage46.py`,
`test-status52.py`.
Newly listed FAIL-STATE here: (none).
Carried ABSENT-SKIP → PASS here: `test-push139.py`.
New ABSENT-SKIP here: `test-push141.py`;
carried ABSENT-SKIP here: (none).
Not in this run list (in HEALTH71, no claim here): `test-health69.py`,
`test-push138.py`, `test-phoneready5.py`, `test-stockready3.py`,
`test-hangsynth44.py`, `test-release41.py`, `test-assets52.py`,
`test-tmpimage44.py`, `test-status50.py`.

In-flight state changes since HEALTH71 brief captures: PUSH141 in flight
(script+audit ABSENT, ABSENT-SKIP here; push140 listed PASS remote-eq-HEAD
and push139 carried ABSENT-SKIP there now PASS); STATUS52 landed and
executed PASS (status50 ran PASS in HEALTH71); RELEASE43 in flight
(script+audit PRESENT, not listed/not run; release42 listed PASS here,
release41 ran PASS there); HANGSYNTH45 landed and executed PASS with
`acpi/HANGSYNTH45-AUDIT.md` PRESENT (hangsynth44 was ABSENT-SKIP in
HEALTH71); ASSETS55 in flight (script+audit ABSENT, not run; assets54
listed PASS here, assets52 was ABSENT-SKIP there); TMPIMAGE47 in flight
script+audit ABSENT at prerun, landed by end capture, not run
(tmpimage46 listed PASS here, tmpimage44 ran PASS there); DEVSESS6 in
flight (script+audit ABSENT, not run); HEAD start/end
`e3180cbcbdeb660c7423fb1886c77937876f5751` (no move during executed runs);
excluded obsolete TRIAGE2 set unchanged, not run.

## Harness

- `scripts/test-health72.py` (stdlib): asserts count tokens
  (`PASS: 12`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 1`, `TOTAL: 13`), HEAD SHA
  (`e3180cbcbdeb660c7423fb1886c77937876f5751`),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `PASS remote-eq-HEAD remote=e3180cbcbdeb660c7423fb1886c77937876f5751 HEAD=e3180cbcbdeb660c7423fb1886c77937876f5751 COMMIT=81c8971ca81dbc9c36ba66bb6abccfe7f995abc1`,
  `PASS remote-eq-HEAD remote=e3180cbcbdeb660c7423fb1886c77937876f5751 HEAD=e3180cbcbdeb660c7423fb1886c77937876f5751 COMMIT=e3180cbcbdeb660c7423fb1886c77937876f5751`,
  `RESULT PASS 164/164`,
  `RESULT PASS: 0 failure(s), 48 checks`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS 159/159`,
  `PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`,
  `OVERALL PASS`,
  every table harness name incl. `scripts/test-stockready2.py`
  (substitute statement),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit name (`scripts/test-status52.py`,
  `STATUS52-AUDIT.md`, `scripts/test-release43.py`, `RELEASE43-AUDIT.md`,
  `scripts/test-hangsynth45.py`, `HANGSYNTH45-AUDIT.md`,
  `acpi/HANGSYNTH45-AUDIT.md`,
  `scripts/test-assets55.py`, `ASSETS55-AUDIT.md`,
  `scripts/test-tmpimage47.py`, `TMPIMAGE47-AUDIT.md`,
  `scripts/test-devsess6.py`, `DEVSESS6-AUDIT.md`,
  `scripts/test-push141.py`, `PUSH141-AUDIT.md`,
  `scripts/test-push139.py`, `PUSH139-AUDIT.md`,
  `scripts/test-push140.py`, `PUSH140-AUDIT.md`,
  `scripts/test-pitgate4.py`, `PITGATE4-AUDIT.md`,
  `scripts/test-release42.py`, `RELEASE42-AUDIT.md`,
  `scripts/test-assets54.py`, `ASSETS54-AUDIT.md`,
  `scripts/test-tmpimage46.py`, `TMPIMAGE46-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-stockready2.py`, `STOCKREADY2-AUDIT.md`,
  `HEALTH71-AUDIT.md`, `HEALTH70-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health72/` with count token
  flipped (`PASS: 12` → `PASS: 11`) must FAIL rc1
  (`logs/phase-health72-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health72-test-health72.py.log`).

## Cleanup

Scratch `tmp/phase-health72/` removed at lane end, verified absent
(`logs/phase-health72-cleanup.log`).
Deliverables only: `HEALTH72-AUDIT.md`, `scripts/test-health72.py`,
`logs/phase-health72-*.log`.
