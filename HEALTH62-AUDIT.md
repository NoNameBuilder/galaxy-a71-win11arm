# HEALTH62-AUDIT — harness health snapshot #62 (health61, health60, push128, push129, outcome2, guide46, devsess4, hangsynth38, release34, assets43, tmpimage32, status44; 11 of 12 listed present at turn, 1 ABSENT-SKIP push129, substitute safety1 run PASS once)

Lane HEALTH62 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential; scratch only
`tmp/phase-health62/`, removed at end). Evidence:
`logs/phase-health62-*.log`, never staged by this lane.

Read first: `TRIAGE2-AUDIT.md` — OBSOLETE-BY-DESIGN set
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` is EXPECTED rc1 by
design (snapshot-census harnesses whose pending-build pins the GUIDE36
fold-in intentionally flipped); health sweeps must classify them
OBSOLETE-BY-DESIGN, not FAIL-STATE-regression. Excluded/not run here.
EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state below.

NOTE guide46 in flight may edit OUTCOME-AUDIT (outcome2 race per brief):
recorded verbatim below — outcome2 PASS rc0 and guide46 PASS rc0 actual
this sweep, not assumed; `OUTCOME-AUDIT.md` PRESENT 29778 B at prerun
and end capture (no size change in prerun/end logs).
NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief): push
remote-eq-HEAD lag = TRANSIENT-RACE class with line quoted verbatim, do
NOT call FAIL-STATE for pure HEAD-move lag. No occurrence this sweep:
push128 PASS rc0 with verbatim
`PASS remote-eq-HEAD remote=18c2c157e88fc3a32bead2d06fbc8dc8801627df HEAD=18c2c157e88fc3a32bead2d06fbc8dc8801627df COMMIT=18c2c157e88fc3a32bead2d06fbc8dc8801627df`.
Classified TRANSIENT-RACE: 0, below.

## HEAD (start/end)

- HEAD start (first probe and prerun this turn,
  `logs/phase-health62-prerun.log`, 2026-12-12T03:12:05+02:00):
  `18c2c157e88fc3a32bead2d06fbc8dc8801627df` (= HEAD per HEALTH61 end,
  per brief). Every listed harness turn and safety1 substitute turn
  HEAD=18c2c157e88fc3a32bead2d06fbc8dc8801627df; HEAD end (sweep,
  `logs/phase-health62-end.log`, 2026-12-12T03:12:37+02:00):
  `18c2c157e88fc3a32bead2d06fbc8dc8801627df`.
  HEAD then moved post-sweep to
  `ff56483d7290681bc24d6e169fa31a1ce10124b4` at cleanup capture
  (`logs/phase-health62-cleanup.log`); recorded, not re-run.
  HEAD start/end are rev-parse only, no claim about commit contents.
- PUSH128 landing verification: `scripts/test-push128.py` PRESENT
  (10043 B) at prerun/turn/end; `PUSH128-AUDIT.md` PRESENT (3628 B) at
  prerun/end. Executed PASS rc0 (remote-eq-HEAD verbatim above). No retry.
- ABSENT-SKIP: 1 at run turn — `scripts/test-push129.py` ABSENT at
  prerun and at its run turn; substitute `scripts/test-safety1.py`
  run once PASS rc0 (present 10359 B at prerun and end), counted once
  for the absent slot (HEALTH61 precedent: one substitute run for
  absent slots). No retry (>1 cap respected; each harness run once).
  `scripts/test-push129.py` still ABSENT at end capture; recorded in
  end log, not re-run.
- Prior HEAD `18c2c157e88fc3a32bead2d06fbc8dc8801627df` (HEALTH61
  prerun/turns/end) recorded for delta only.

## Results (13 table rows: 12 listed + 1 substitute; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health61.py | 0 | (none) | logs/phase-health62-test-health61.py.log |
| scripts/test-health60.py | 0 | (none) | logs/phase-health62-test-health60.py.log |
| scripts/test-push128.py | 0 | (none) | logs/phase-health62-test-push128.py.log |
| scripts/test-push129.py | ABSENT | ABSENT-SKIP scripts/test-push129.py | logs/phase-health62-test-push129.py.log |
| scripts/test-outcome2.py | 0 | (none) | logs/phase-health62-test-outcome2.py.log |
| scripts/test-guide46.py | 0 | (none) | logs/phase-health62-test-guide46.py.log |
| scripts/test-devsess4.py | 0 | (none) | logs/phase-health62-test-devsess4.py.log |
| scripts/test-hangsynth38.py | 0 | (none) | logs/phase-health62-test-hangsynth38.py.log |
| scripts/test-release34.py | 0 | (none) | logs/phase-health62-test-release34.py.log |
| scripts/test-assets43.py | 0 | (none) | logs/phase-health62-test-assets43.py.log |
| scripts/test-tmpimage32.py | 0 | (none) | logs/phase-health62-test-tmpimage32.py.log |
| scripts/test-status44.py | 0 | (none) | logs/phase-health62-test-status44.py.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health62-test-safety1.py.log |

Per-log overall lines: health61 `PASS`; health60 `PASS`; push128
`OVERALL PASS (0 fail)`; outcome2
`RESULT passes=29 fails=0 scratch_absent=True` / `OVERALL PASS`;
guide46 `RESULT passes=9 fails=0 scratch_absent=True` / `OVERALL PASS`;
devsess4 `RESULT PASS: 0 failure(s), 46 checks`; hangsynth38
`RESULT PASS`; release34 `RESULT PASS`; assets43 `RESULT PASS 174/174`;
tmpimage32
`PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 8 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`;
status44 `RESULT PASS`; safety1 (substitute)
`RESULT PASS: 0 failure(s), 43 checks`.

FAIL classification:

- FAIL-STATE: 0 — no rc1 executed harness this sweep.
- TRANSIENT-RACE: 0 — no occurrence; push128 remote-eq-HEAD PASS
  verbatim above (remote=HEAD=18c2c157, COMMIT=18c2c157), per brief
  not FAIL-STATE in any case.
- ENV: 0 (no rc 124/timeout), one run each, no retry.
- `scripts/test-push129.py` — ABSENT-SKIP at run turn: ABSENT at
  prerun/turn/end; `PUSH129-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-health61.py` — PASS rc0 (own predecessor): script
  PRESENT 3413 B at prerun and end; `HEALTH61-AUDIT.md` PRESENT
  15023 B at prerun and end.
- `scripts/test-health60.py` — PASS rc0: script PRESENT 3261 B at
  prerun and end; `HEALTH60-AUDIT.md` PRESENT 15571 B.
- `scripts/test-push128.py` — PASS rc0: script PRESENT 10043 B at
  prerun/turn/end; `PUSH128-AUDIT.md` PRESENT 3628 B at prerun/end.
- `scripts/test-outcome2.py` — PASS rc0 (guide46/OUTCOME-AUDIT race
  note above, PASS actual): script PRESENT 4826 B at prerun/turn/end;
  `OUTCOME2-AUDIT.md` PRESENT 13588 B at prerun/end;
  `OUTCOME-AUDIT.md` PRESENT 29778 B at prerun/end.
- `scripts/test-guide46.py` — PASS rc0: script PRESENT 3702 B at
  prerun/turn/end; `GUIDE46-AUDIT.md` ABSENT at prerun, PRESENT end
  (4518 B, landed during sweep, not re-run).
- `scripts/test-devsess4.py` — PASS rc0: script PRESENT 4326 B at
  prerun/turn/end; `DEVSESS4-AUDIT.md` PRESENT 18891 B at prerun/end.
- `scripts/test-hangsynth38.py` — PASS rc0: script PRESENT 25841 B at
  prerun/turn/end; `acpi/HANGSYNTH38-AUDIT.md` PRESENT 55271 B at
  prerun/end; root `HANGSYNTH38-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-release34.py` — PASS rc0: script PRESENT 24745 B at
  prerun/turn/end; `RELEASE34-AUDIT.md` PRESENT 32838 B at prerun/end.
- `scripts/test-assets43.py` — PASS rc0: script PRESENT 13551 B at
  prerun/turn/end; `ASSETS43-AUDIT.md` PRESENT 18167 B at prerun/end.
- `scripts/test-tmpimage32.py` — PASS rc0: script PRESENT 4377 B at
  prerun/turn/end; `TMPIMAGE32-AUDIT.md` PRESENT 18312 B at prerun/end.
- `scripts/test-status44.py` — PASS rc0: script PRESENT at
  prerun/turn/end (15818 B at prerun, 15741 B at end, parallel update
  during sweep, not re-run); `STATUS44-AUDIT.md` PRESENT 35904 B at
  prerun/end.
- `scripts/test-safety1.py` — PASS rc0 (substitute here, once):
  script PRESENT 10359 B at prerun/end.

## Deliberately excluded / in-flight (not run, state at prerun / end capture)

- EXCLUDED obsolete exact4 (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, `scripts/test-outcome4.py`,
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — all PRESENT at
  prerun and end (5225 B, 3673 B, 10706 B, 4930 B, sizes unchanged vs
  prerun); counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded,
  not executed).
- STATUS44 — in flight per brief, listed here executed PASS:
  `scripts/test-status44.py` PRESENT prerun/end (15818 B → 15741 B);
  `STATUS44-AUDIT.md` PRESENT at prerun/end (35904 B). Executed above.
- RELEASE35 — in flight, not listed/run here (release34 listed PASS):
  `scripts/test-release35.py` ABSENT at prerun/end;
  `RELEASE35-AUDIT.md` ABSENT at prerun/end. Not run.
- HANGSYNTH39 — in flight, not listed/run here (hangsynth38 listed
  PASS): `scripts/test-hangsynth39.py` ABSENT at prerun/end;
  `acpi/HANGSYNTH39-AUDIT.md` ABSENT at prerun/end; root
  `HANGSYNTH39-AUDIT.md` ABSENT at prerun/end. Not run.
- ASSETS43 — in flight per brief, listed here executed PASS:
  `scripts/test-assets43.py` PRESENT 13551 B at prerun/end;
  `ASSETS43-AUDIT.md` PRESENT 18167 B at prerun/end. Executed above.
- TMPIMAGE32 — in flight per brief, listed here executed PASS:
  `scripts/test-tmpimage32.py` PRESENT 4377 B at prerun/end;
  `TMPIMAGE32-AUDIT.md` PRESENT 18312 B at prerun/end. Executed above.
- GUIDE46 — in flight per brief, listed here executed PASS:
  `scripts/test-guide46.py` PRESENT 3702 B at prerun/end;
  `GUIDE46-AUDIT.md` ABSENT at prerun, PRESENT end (4518 B).
  Executed above, outcome2 race note above.
- PUSH128-landing — in flight per brief, listed here executed PASS:
  `scripts/test-push128.py` PRESENT 10043 B at prerun/turn/end;
  `PUSH128-AUDIT.md` PRESENT 3628 B at prerun/end. Executed above.

In-flight set per brief: STATUS44/RELEASE35/HANGSYNTH39/ASSETS43/TMPIMAGE32/GUIDE46/PUSH128-landing (HEAD 18c2c157 per HEALTH61 end) — state above each.

## Summary counts

- PASS: 12
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 1
- TOTAL: 13

TOTAL 13 = 13 table rows: 12 listed (11 PASS + 0 FAIL-STATE +
0 TRANSIENT-RACE + 0 ENV + 1 ABSENT-SKIP) + 1 substitute (safety1 PASS,
run once for the absent slot).
PASS 12 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 1 = 13.

FAIL harnesses (0): (none)

## Delta vs HEALTH61 (PASS12/ABSENT1-push128)

HEALTH61 was PASS: 12, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 1, TOTAL: 13 at HEAD start (first
probe) `66d94f14dcb3d9d8533bd7d8d1f95c1981aa91fd` → prerun/turns/end
`18c2c157e88fc3a32bead2d06fbc8dc8801627df` (push128 ABSENT-SKIP at
turn, substitute safety1 PASS once; push127 PASS remote-eq-HEAD
verbatim there; status41 PASS rc0 actual).
HEALTH62 is PASS: 12, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 1, TOTAL: 13, HEAD start/prerun/
turns/end `18c2c157e88fc3a32bead2d06fbc8dc8801627df` (push129
ABSENT-SKIP at turn, substitute safety1 PASS once; push128 PASS
remote-eq-HEAD verbatim above; outcome2/guide46 PASS rc0 actual
despite OUTCOME-AUDIT race note).
Delta = PASS 0, FAIL-STATE 0, TRANSIENT-RACE 0, ABSENT 0, TOTAL 0
(executed listed passes 11→11: push128 ABSENT→PASS replacing
push127 slot executed PASS in HEALTH61; health61/outcome2/guide46/
hangsynth38/release34/assets43/tmpimage32/status44 newly listed
PASS, health59/push127/status41/bisect3/hangsynth37/release33/
assets42/tmpimage31/status43 not in this run list; ABSENT slot
moves push128→push129 successor).

Overlap PASS→PASS rc0 (both sweeps, executed): `test-health60.py`,
`test-devsess4.py` (plus `test-safety1.py` as substitute, run once
both sweeps).
Newly listed PASS here: `test-health61.py` (own predecessor),
`test-push128.py`, `test-outcome2.py`, `test-guide46.py`,
`test-hangsynth38.py`, `test-release34.py`, `test-assets43.py`,
`test-tmpimage32.py`, `test-status44.py`. New ABSENT-SKIP here:
`test-push129.py`.
Not in this run list (in HEALTH61, no claim here): `test-health59.py`,
`test-push127.py`, `test-status41.py`, `test-bisect3.py`,
`test-hangsynth37.py`, `test-release33.py`, `test-assets42.py`,
`test-tmpimage31.py`, `test-status43.py`.

In-flight state changes since HEALTH62 brief captures: STATUS44
listed and executed PASS (script 15818 B → 15741 B parallel update,
audit PRESENT); RELEASE35 still in flight (script+audit ABSENT, not
run); HANGSYNTH39 still in flight (script+audit ABSENT both
locations, not run); ASSETS43 listed executed PASS; TMPIMAGE32 listed
executed PASS; GUIDE46 listed executed PASS (audit ABSENT→PRESENT
4518 B during sweep); PUSH128-landing landed and executed PASS;
HEAD start/prerun/turns/end
`18c2c157e88fc3a32bead2d06fbc8dc8801627df` (rev-parse only); excluded
obsolete TRIAGE2 set unchanged, not run.

## Harness

- `scripts/test-health62.py` (stdlib): asserts count tokens
  (`PASS: 12`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 1`, `TOTAL: 13`), HEAD SHAs
  (`18c2c157e88fc3a32bead2d06fbc8dc8801627df` start/prerun/turns/end,
  `ff56483d7290681bc24d6e169fa31a1ce10124b4` post-sweep cleanup capture,
  `66d94f14dcb3d9d8533bd7d8d1f95c1981aa91fd` HEALTH61 start/first probe PUSH127),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `RESULT passes=29 fails=0 scratch_absent=True`,
  `RESULT passes=9 fails=0 scratch_absent=True`,
  `RESULT PASS: 0 failure(s), 46 checks`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS 174/174`,
  `PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 8 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`,
  `PASS remote-eq-HEAD remote=18c2c157e88fc3a32bead2d06fbc8dc8801627df HEAD=18c2c157e88fc3a32bead2d06fbc8dc8801627df COMMIT=18c2c157e88fc3a32bead2d06fbc8dc8801627df`,
  every table harness name incl. `scripts/test-safety1.py`
  (substitute run statement),
  each excluded name, and each in-flight name (`scripts/test-status44.py`,
  `STATUS44-AUDIT.md`, `scripts/test-release35.py`, `RELEASE35-AUDIT.md`,
  `scripts/test-hangsynth39.py`, `HANGSYNTH39-AUDIT.md`,
  `acpi/HANGSYNTH39-AUDIT.md`, `scripts/test-assets43.py`, `ASSETS43-AUDIT.md`,
  `scripts/test-tmpimage32.py`, `TMPIMAGE32-AUDIT.md`,
  `scripts/test-guide46.py`, `GUIDE46-AUDIT.md`,
  `scripts/test-push128.py`, `PUSH128-AUDIT.md`,
  `scripts/test-push129.py`, `PUSH129-AUDIT.md`,
  `scripts/test-outcome2.py`, `OUTCOME2-AUDIT.md`, `OUTCOME-AUDIT.md`,
  `DEVSESS4-AUDIT.md`, `RELEASE34-AUDIT.md`,
  `TMPIMAGE32-AUDIT.md`, `STATUS44-AUDIT.md`,
  `acpi/HANGSYNTH38-AUDIT.md`, `HEALTH61-AUDIT.md`, `HEALTH60-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health62/` with count token
  flipped (`PASS: 12` → `PASS: 11`) must FAIL rc1
  (`logs/phase-health62-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health62-test-health62.py.log`).

## Cleanup

Scratch `tmp/phase-health62/` removed at lane end, verified absent
(`logs/phase-health62-cleanup.log`).
Deliverables only: `HEALTH62-AUDIT.md`, `scripts/test-health62.py`,
`logs/phase-health62-*.log`.
