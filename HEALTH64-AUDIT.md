# HEALTH64-AUDIT — harness health snapshot #64 (health63, health62, push130, push131, photorec3, outcome3, hangsynth39, release35, assets44, tmpimage34, status45, guide46; 11 of 12 listed present at turn, 1 ABSENT-SKIP push131, substitute safety1 run PASS once)

Lane HEALTH64 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential; scratch only
`tmp/phase-health64/`, removed at end). Evidence:
`logs/phase-health64-*.log`, never staged by this lane.

Read first: `TRIAGE2-AUDIT.md` — OBSOLETE-BY-DESIGN set
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` is EXPECTED rc1 by
design (snapshot-census harnesses whose pending-build pins the GUIDE36
fold-in intentionally flipped); health sweeps must classify them
OBSOLETE-BY-DESIGN, not FAIL-STATE-regression. Excluded/not run here.
EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state below.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief): push
remote-eq-HEAD lag = TRANSIENT-RACE class with line quoted verbatim, do
NOT call FAIL-STATE for pure HEAD-move lag. No occurrence this sweep:
push130 PASS rc0 with verbatim
`PASS remote-eq-HEAD remote=db1a2cbdfe1d7bb3082b9ddee93f464afbf501fe HEAD=db1a2cbdfe1d7bb3082b9ddee93f464afbf501fe COMMIT=db1a2cbdfe1d7bb3082b9ddee93f464afbf501fe`.
Classified TRANSIENT-RACE: 0, below.

## HEAD (start/end)

- HEAD start (first probe and prerun this turn,
  `logs/phase-health64-prerun.log`, 2026-12-12T03:18:04+02:00):
  `db1a2cbdfe1d7bb3082b9ddee93f464afbf501fe` (= HEAD post-sweep cleanup
  capture per HEALTH63 cleanup log, PUSH130 commit per brief).
  Every listed harness turn and safety1 substitute turn
  HEAD=db1a2cbdfe1d7bb3082b9ddee93f464afbf501fe; HEAD end (end capture,
  `logs/phase-health64-end.log`, 2026-12-12T03:18:52+02:00):
  `6fddf1ff67c655cfd2b5851734c6d0db7f347e01`. HEAD moved post-turn
  between last turn and end capture; recorded, not re-run.
  HEAD start/end are rev-parse only, no claim about commit contents.
- Concurrent mid-sweep change observed: `scripts/test-status45.py`
  size 16542 B at prerun → 16823 B at end capture (its FAIL turn ran at
  prerun size); `scripts/test-tmpimage35.py` + `TMPIMAGE35-AUDIT.md`
  and `ASSETS45-AUDIT.md` ABSENT at prerun → PRESENT at end capture.
  No retry (>1 cap respected; each harness run once).
- Prior HEAD `ff56483d7290681bc24d6e169fa31a1ce10124b4` (HEALTH63
  start/prerun/turns/end) recorded for delta only.
- ABSENT-SKIP: 1 at run turn — `scripts/test-push131.py` ABSENT at
  prerun/turn/end; substitute `scripts/test-safety1.py` run once PASS rc0
  (present 10359 B at prerun and end), counted once for the absent slot
  (HEALTH63 precedent: one substitute run for absent slots). No retry.
  Absent script still ABSENT at end capture; recorded, not re-run.

## Results (13 table rows: 12 listed + 1 substitute; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health63.py | 0 | (none) | logs/phase-health64-test-health63.py.log |
| scripts/test-health62.py | 0 | (none) | logs/phase-health64-test-health62.py.log |
| scripts/test-push130.py | 0 | (none) | logs/phase-health64-test-push130.py.log |
| scripts/test-push131.py | ABSENT | ABSENT-SKIP scripts/test-push131.py | logs/phase-health64-test-push131.py.log |
| scripts/test-photorec3.py | 0 | (none) | logs/phase-health64-test-photorec3.py.log |
| scripts/test-outcome3.py | 0 | (none) | logs/phase-health64-test-outcome3.py.log |
| scripts/test-hangsynth39.py | 0 | (none) | logs/phase-health64-test-hangsynth39.py.log |
| scripts/test-release35.py | 0 | (none) | logs/phase-health64-test-release35.py.log |
| scripts/test-assets44.py | 0 | (none) | logs/phase-health64-test-assets44.py.log |
| scripts/test-tmpimage34.py | 0 | (none) | logs/phase-health64-test-tmpimage34.py.log |
| scripts/test-status45.py | 1 | FAIL missing audit token: 'STATUS43-AUDIT.md` PRESENT' / RESULT FAIL (1 fails) | logs/phase-health64-test-status45.py.log |
| scripts/test-guide46.py | 0 | (none) | logs/phase-health64-test-guide46.py.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health64-test-safety1.py.log |

Per-log overall lines: health63 `PASS`; health62 `PASS`; push130
`OVERALL PASS (0 fail)`; photorec3
`RESULT passes=63 fails=0 scratch_absent=True` / `OVERALL PASS`;
outcome3 `RESULT passes=24 fails=0 scratch_absent=True` / `OVERALL PASS`;
guide46 `RESULT passes=9 fails=0 scratch_absent=True` / `OVERALL PASS`;
hangsynth39 `RESULT PASS`; release35 `RESULT PASS`;
assets44 `RESULT PASS 187/187`; tmpimage34
`PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`;
status45 `RESULT FAIL (1 fails)`; safety1 (substitute)
`RESULT PASS: 0 failure(s), 43 checks`.

FAIL classification:

- FAIL-STATE: 1 — `scripts/test-status45.py` rc1 verbatim above
  (FAIL missing audit token: 'STATUS43-AUDIT.md` PRESENT'; script size
  changed mid-sweep prerun→end, see HEAD section; not re-run).
- TRANSIENT-RACE: 0 — no occurrence; push130 remote-eq-HEAD PASS
  verbatim above (remote=HEAD=COMMIT=db1a2cbd), per brief not
  FAIL-STATE in any case.
- ENV: 0 (no rc 124/timeout), one run each, no retry.
- `scripts/test-push131.py` — ABSENT-SKIP at run turn: ABSENT at
  prerun/turn/end; `PUSH131-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-health63.py` — PASS rc0 (own predecessor): script
  PRESENT 3474 B at prerun and end; `HEALTH63-AUDIT.md` PRESENT
  14237 B at prerun/end.
- `scripts/test-health62.py` — PASS rc0: script PRESENT 3428 B at
  prerun and end; `HEALTH62-AUDIT.md` PRESENT 14546 B at prerun/end.
- `scripts/test-push130.py` — PASS rc0: script PRESENT 10085 B at
  prerun/turn/end; `PUSH130-AUDIT.md` PRESENT 3963 B at prerun/end.
- `scripts/test-photorec3.py` — PASS rc0: script PRESENT 6080 B at
  prerun/turn/end; `PHOTOREC3-AUDIT.md` PRESENT 11387 B at prerun/end.
- `scripts/test-outcome3.py` — PASS rc0: script PRESENT 4910 B at
  prerun/turn/end; `OUTCOME3-AUDIT.md` PRESENT 6277 B at prerun/end;
  `OUTCOME-AUDIT.md` PRESENT at prerun/end; `OUTCOME2-AUDIT.md`
  PRESENT at prerun/end.
- `scripts/test-guide46.py` — PASS rc0: script PRESENT 3702 B at
  prerun/turn/end; `GUIDE46-AUDIT.md` PRESENT 4518 B at prerun/end.
- `scripts/test-hangsynth39.py` — PASS rc0: script PRESENT 15569 B at
  prerun/turn/end; `acpi/HANGSYNTH39-AUDIT.md` PRESENT 54427 B at
  prerun/end; root `HANGSYNTH39-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-release35.py` — PASS rc0: script PRESENT 26147 B at
  prerun/turn/end; `RELEASE35-AUDIT.md` PRESENT 36701 B at prerun/end.
- `scripts/test-assets44.py` — PASS rc0: script PRESENT 14073 B at
  prerun/turn/end; `ASSETS44-AUDIT.md` PRESENT 18931 B at prerun/end.
- `scripts/test-tmpimage34.py` — PASS rc0: script PRESENT 4656 B at
  prerun/turn/end; `TMPIMAGE34-AUDIT.md` PRESENT 18442 B at prerun/end.
- `scripts/test-status45.py` — FAIL-STATE rc1: script PRESENT 16542 B
  at prerun/turn (16823 B at end capture, mid-sweep concurrent edit);
  `STATUS45-AUDIT.md` PRESENT 39467 B at prerun/end.
- `scripts/test-safety1.py` — PASS rc0 (substitute here, once):
  script PRESENT 10359 B at prerun/end.

## Deliberately excluded / in-flight (not run, state at prerun / end capture)

- EXCLUDED obsolete exact4 (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, `scripts/test-outcome4.py`,
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — all PRESENT at
  prerun and end (5225 B, 3673 B, 10706 B, 4930 B, sizes unchanged vs
  prerun); counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded,
  not executed).
- STATUS45 — in flight per brief, listed here executed FAIL:
  `scripts/test-status45.py` PRESENT at prerun/end (16542 B → 16823 B);
  `STATUS45-AUDIT.md` PRESENT 39467 B at prerun/end. Executed above.
- RELEASE36 — in flight per brief, not listed/run here (release35 listed
  PASS): `scripts/test-release36.py` ABSENT at end capture;
  `RELEASE36-AUDIT.md` ABSENT at prerun/end. Not run.
- HANGSYNTH40 — in flight per brief, not listed/run here (hangsynth39
  listed PASS): `scripts/test-hangsynth40.py` ABSENT at end capture;
  `HANGSYNTH40-AUDIT.md` ABSENT at end capture;
  `acpi/HANGSYNTH40-AUDIT.md` ABSENT at prerun/end. Not run.
- ASSETS45 — in flight per brief, not listed/run here (assets44 listed
  PASS): `scripts/test-assets45.py` ABSENT at end capture;
  `ASSETS45-AUDIT.md` ABSENT at prerun → PRESENT 15492 B at end. Not run.
- TMPIMAGE35 — in flight per brief, not listed/run here (tmpimage34
  listed PASS): `scripts/test-tmpimage35.py` ABSENT at prerun →
  PRESENT 4527 B at end capture;
  `TMPIMAGE35-AUDIT.md` ABSENT at prerun → PRESENT 18013 B at end. Not run.
- PHOTOREC3 — in flight per brief, listed here executed PASS:
  `scripts/test-photorec3.py` PRESENT 6080 B at prerun/turn/end;
  `PHOTOREC3-AUDIT.md` PRESENT 11387 B at prerun/end. Executed above.
- PUSH131 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push131.py` ABSENT at prerun/turn/end;
  `PUSH131-AUDIT.md` ABSENT at prerun/end. Not run (absent).

In-flight set per brief: STATUS45/RELEASE36/HANGSYNTH40/ASSETS45/TMPIMAGE35/PHOTOREC3/PUSH131 (HEAD db1a2cbd PUSH130 per HEALTH63 cleanup) — state above each.

## Summary counts

- PASS: 11
- FAIL-STATE: 1
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 1
- TOTAL: 13

TOTAL 13 = 13 table rows: 12 listed (10 PASS + 1 FAIL-STATE +
0 TRANSIENT-RACE + 0 ENV + 1 ABSENT-SKIP) + 1 substitute (safety1 PASS,
run once for the absent slot).
PASS 11 + FAIL-STATE 1 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 1 = 13.

FAIL harnesses (1): scripts/test-status45.py

## Delta vs HEALTH63 (PASS11/ABSENT2-push130,photorec3)

HEALTH63 was PASS: 11, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 2, TOTAL: 13 at HEAD start/prerun/
turns/end `ff56483d7290681bc24d6e169fa31a1ce10124b4` (push130/photorec3
ABSENT-SKIP at turn, substitute safety1 PASS once; push129 PASS
remote-eq-HEAD verbatim there).
HEALTH64 is PASS: 11, FAIL-STATE: 1, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 1, TOTAL: 13, HEAD start/prerun/
turns `db1a2cbdfe1d7bb3082b9ddee93f464afbf501fe`, end
`6fddf1ff67c655cfd2b5851734c6d0db7f347e01` (push131 ABSENT-SKIP at
turn, substitute safety1 PASS once; push130 PASS remote-eq-HEAD
verbatim above; status45 FAIL-STATE rc1 verbatim above).
Delta = PASS 0, FAIL-STATE +1, TRANSIENT-RACE 0, ABSENT -1, TOTAL 0
(executed listed passes stays 10: push130 ABSENT→PASS and photorec3
ABSENT→PASS offset by newly listed status45 FAIL replacing status44
PASS slot; tmpimage34 newly listed PASS replacing tmpimage33 slot not
in this run list; health63 newly listed PASS replacing health61 slot
not in this run list; ABSENT slot push130+photorec3→push131 successor).

Overlap PASS→PASS rc0 (both sweeps, executed): `test-health62.py`,
`test-outcome3.py`, `test-guide46.py`, `test-hangsynth39.py`,
`test-release35.py`, `test-assets44.py` (plus `test-safety1.py` as
substitute, run once both sweeps).
Newly listed PASS here: `test-health63.py` (own predecessor),
`test-push130.py`, `test-photorec3.py`, `test-tmpimage34.py`.
Newly listed FAIL-STATE here: `test-status45.py`.
New ABSENT-SKIP here: `test-push131.py`.
Not in this run list (in HEALTH63, no claim here): `test-health61.py`,
`test-tmpimage33.py`, `test-status44.py`.

In-flight state changes since HEALTH63 brief captures: STATUS45 listed
executed FAIL-STATE (script+audit PRESENT; script grew mid-sweep);
RELEASE36 still in flight (script+audit ABSENT at end, not run;
release35 listed PASS); HANGSYNTH40 still in flight (script+audits
ABSENT at end, not run; hangsynth39 listed PASS); ASSETS45 script
still ABSENT at end but audit landed mid-sweep (not run; assets44
listed PASS); TMPIMAGE35 landed mid-sweep (script+audit ABSENT at
prerun → PRESENT at end, not run; tmpimage34 listed PASS); PHOTOREC3
landed and executed PASS (was ABSENT-SKIP in HEALTH63); PUSH131 still
in flight (script+audit ABSENT, ABSENT-SKIP here; push130 listed
executed PASS, was ABSENT-SKIP in HEALTH63); HEAD start/prerun/turns
`db1a2cbdfe1d7bb3082b9ddee93f464afbf501fe` (was
`ff56483d7290681bc24d6e169fa31a1ce10124b4` in HEALTH63), end
`6fddf1ff67c655cfd2b5851734c6d0db7f347e01` (rev-parse only); excluded
obsolete TRIAGE2 set unchanged, not run.

## Harness

- `scripts/test-health64.py` (stdlib): asserts count tokens
  (`PASS: 11`, `FAIL-STATE: 1`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 1`, `TOTAL: 13`), HEAD SHAs
  (`db1a2cbdfe1d7bb3082b9ddee93f464afbf501fe` start/prerun/turns,
  `6fddf1ff67c655cfd2b5851734c6d0db7f347e01` end capture,
  `ff56483d7290681bc24d6e169fa31a1ce10124b4` HEALTH63 start/prerun/turns/end),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (1): scripts/test-status45.py`,
  `FAIL missing audit token: 'STATUS43-AUDIT.md` PRESENT'`,
  `RESULT FAIL (1 fails)`,
  `RESULT passes=24 fails=0 scratch_absent=True`,
  `RESULT passes=63 fails=0 scratch_absent=True`,
  `RESULT passes=9 fails=0 scratch_absent=True`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS 187/187`,
  `PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`,
  `PASS remote-eq-HEAD remote=db1a2cbdfe1d7bb3082b9ddee93f464afbf501fe HEAD=db1a2cbdfe1d7bb3082b9ddee93f464afbf501fe COMMIT=db1a2cbdfe1d7bb3082b9ddee93f464afbf501fe`,
  every table harness name incl. `scripts/test-safety1.py`
  (substitute run statement),
  each excluded name, and each in-flight name (`scripts/test-status45.py`,
  `STATUS45-AUDIT.md`, `scripts/test-release36.py`, `RELEASE36-AUDIT.md`,
  `scripts/test-hangsynth40.py`, `HANGSYNTH40-AUDIT.md`,
  `acpi/HANGSYNTH40-AUDIT.md`, `scripts/test-assets45.py`, `ASSETS45-AUDIT.md`,
  `scripts/test-tmpimage35.py`, `TMPIMAGE35-AUDIT.md`,
  `scripts/test-push131.py`, `PUSH131-AUDIT.md`,
  `scripts/test-push130.py`, `PUSH130-AUDIT.md`,
  `scripts/test-photorec3.py`, `PHOTOREC3-AUDIT.md`,
  `scripts/test-outcome3.py`, `OUTCOME3-AUDIT.md`, `OUTCOME-AUDIT.md`,
  `OUTCOME2-AUDIT.md`, `GUIDE46-AUDIT.md`, `HEALTH63-AUDIT.md`,
  `HEALTH62-AUDIT.md`, `HEALTH61-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health64/` with count token
  flipped (`PASS: 11` → `PASS: 10`) must FAIL rc1
  (`logs/phase-health64-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health64-test-health64.py.log`).

## Cleanup

Scratch `tmp/phase-health64/` removed at lane end, verified absent
(`logs/phase-health64-cleanup.log`).
Deliverables only: `HEALTH64-AUDIT.md`, `scripts/test-health64.py`,
`logs/phase-health64-*.log`.
