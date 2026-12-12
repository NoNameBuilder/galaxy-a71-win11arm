# HEALTH60-AUDIT — harness health snapshot #60 (health59, health58, push122, push123, devsess3, hangsynth36, release32, assets37, tmpimage26, status41, phoneready3, guide45; 9 of 12 listed present at turn, 3 ABSENT-SKIP push123/release32/guide45, substitute safety1 run PASS once)

Lane HEALTH60 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential; scratch only
`tmp/phase-health60/`, removed at end). Evidence:
`logs/phase-health60-*.log`, never staged by this lane.

Read first: `TRIAGE2-AUDIT.md` — OBSOLETE-BY-DESIGN set
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` is EXPECTED rc1 by
design (snapshot-census harnesses whose pending-build pins the GUIDE36
fold-in intentionally flipped); health sweeps must classify them
OBSOLETE-BY-DESIGN, not FAIL-STATE-regression. Excluded/not run here.
EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state below.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief): push
remote-eq-HEAD lag = TRANSIENT-RACE class with line quoted verbatim, do
NOT call FAIL-STATE for pure HEAD-move lag. It recurred here: push122
rc1 solely on that check, verbatim
`FAIL remote-eq-HEAD remote=57fc992a9e0eb7e0fd4a42033f3d180cce5ca3e9 HEAD=b8e4ece84c0993c56f4427569741788a10cbe5e0 COMMIT=57fc992a9e0eb7e0fd4a42033f3d180cce5ca3e9`.
Classified TRANSIENT-RACE: 1, below.

## HEAD (start/end)

- HEAD start/prerun: `57fc992a9e0eb7e0fd4a42033f3d180cce5ca3e9`
  (expected start 57fc992a PUSH122 per HEALTH59 end; first check
  `57fc992a`, `logs/phase-health60-prerun.log`,
  2026-12-12T02:59:57+02:00). HEAD then moved
  `57fc992a9e0eb7e0fd4a42033f3d180cce5ca3e9` →
  `b8e4ece84c0993c56f4427569741788a10cbe5e0` before first turn; every
  listed harness turn log and safety1 substitute log shows
  `HEAD_at_turn=b8e4ece84c0993c56f4427569741788a10cbe5e0`;
  `logs/phase-health60-end.log`, 2026-12-12T03:00:13+02:00.
  HEAD end (sweep): `b8e4ece84c0993c56f4427569741788a10cbe5e0`.
  No claim about commit contents (rev-parse only).
- PUSH122 landing verification: `scripts/test-push122.py` PRESENT at
  prerun/turn/end (9828 B); `PUSH122-AUDIT.md` PRESENT at prerun/end
  (3504 B). Was ABSENT-SKIP in HEALTH59, now executed (TRANSIENT-RACE
  rc1, above). No retry.
- ABSENT-SKIP: 3 at run turn — `scripts/test-push123.py`,
  `scripts/test-release32.py`, `scripts/test-guide45.py` ABSENT at
  prerun and at their run turns; substitute `scripts/test-safety1.py`
  run once PASS rc0 (present 10359 B at prerun and end), counted once
  for the absent slots (HEALTH59 precedent: one substitute run for
  absent slots). No retry (>1 cap respected; each harness run once).
  Between sweep end and end capture push123 and release32 scripts
  landed (parallel lanes); recorded in end log, not re-run.
- Prior HEAD `7e0be3d9ba2eb95cd1dd5998d82441c3dded0982` (HEALTH59
  start/prerun/turns/sweep-end) and HEALTH59 final
  `57fc992a9e0eb7e0fd4a42033f3d180cce5ca3e9` recorded for delta only.

## Results (13 table rows: 12 listed + 1 substitute; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health59.py | 0 | (none) | logs/phase-health60-test-health59.py.log |
| scripts/test-health58.py | 0 | (none) | logs/phase-health60-test-health58.py.log |
| scripts/test-push122.py | 1 | FAIL remote-eq-HEAD remote=57fc992a9e0eb7e0fd4a42033f3d180cce5ca3e9 HEAD=b8e4ece84c0993c56f4427569741788a10cbe5e0 COMMIT=57fc992a9e0eb7e0fd4a42033f3d180cce5ca3e9 | logs/phase-health60-test-push122.py.log |
| scripts/test-push123.py | ABSENT | ABSENT-SKIP scripts/test-push123.py | logs/phase-health60-test-push123.py.log |
| scripts/test-devsess3.py | 0 | (none) | logs/phase-health60-test-devsess3.py.log |
| scripts/test-hangsynth36.py | 0 | (none) | logs/phase-health60-test-hangsynth36.py.log |
| scripts/test-release32.py | ABSENT | ABSENT-SKIP scripts/test-release32.py | logs/phase-health60-test-release32.py.log |
| scripts/test-assets37.py | 0 | (none) | logs/phase-health60-test-assets37.py.log |
| scripts/test-tmpimage26.py | 0 | (none) | logs/phase-health60-test-tmpimage26.py.log |
| scripts/test-status41.py | 1 | FAIL missing audit token: '7091c6ea5db781bb2a385e9c4d68c5bc40630cd1ccbb737617eb36e1cd67da23' | logs/phase-health60-test-status41.py.log |
| scripts/test-phoneready3.py | 0 | (none) | logs/phase-health60-test-phoneready3.py.log |
| scripts/test-guide45.py | ABSENT | ABSENT-SKIP scripts/test-guide45.py | logs/phase-health60-test-guide45.py.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health60-test-safety1.py.log |

Per-log overall lines: health59 `PASS`; health58 `PASS`; push122
`OVERALL FAIL (1 fail)` (remote-eq-HEAD only, TRANSIENT-RACE above);
devsess3 `RESULT PASS: 0 failure(s), 42 checks`; hangsynth36
`RESULT PASS`; assets37 `RESULT PASS 160/160`; tmpimage26
`PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`;
status41 `RESULT FAIL (1 fails)`; phoneready3 `RESULT passes=77 fails=0
scratch_absent=True` / `OVERALL PASS`; safety1 (substitute)
`RESULT PASS: 0 failure(s), 43 checks`.

FAIL classification:

- FAIL-STATE: 1 — `scripts/test-status41.py` rc1, verbatim
  `FAIL missing audit token: '7091c6ea5db781bb2a385e9c4d68c5bc40630cd1ccbb737617eb36e1cd67da23'`
  and `RESULT FAIL (1 fails)`; no other fail assert in its log.
- TRANSIENT-RACE: 1 — `scripts/test-push122.py` rc1 solely
  remote-eq-HEAD lag verbatim above (remote=COMMIT=57fc992a, HEAD moved
  to b8e4ece8); per brief not FAIL-STATE.
- ENV: 0 (no rc 124/timeout), one run each, no retry.
- `scripts/test-push123.py` — ABSENT-SKIP at run turn: ABSENT at
  prerun/turn; `PUSH123-AUDIT.md` ABSENT at prerun/end. Script PRESENT
  at end capture (9766 B, parallel landing after its turn, not run).
- `scripts/test-release32.py` — ABSENT-SKIP at run turn: ABSENT at
  prerun/turn; `RELEASE32-AUDIT.md` ABSENT at prerun, PRESENT at end
  (32162 B). Script PRESENT at end capture (22313 B, not run).
- `scripts/test-guide45.py` — ABSENT-SKIP at run turn: ABSENT at
  prerun/turn/end; `GUIDE45-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-health59.py` — PASS rc0 (new sweep's own predecessor):
  script PRESENT 3024 B at prerun and end, sha256
  `add3edb23bbac2afd8ef650be0676024b21ee0e1b58914ae7b2469ff1ea57c91`
  at prerun; `HEALTH59-AUDIT.md` PRESENT 14974 B at prerun and end.
- `scripts/test-health58.py` — PASS rc0: script PRESENT 2747 B at
  prerun and end; `HEALTH58-AUDIT.md` not re-captured here.
- `scripts/test-devsess3.py` — PASS rc0: script PRESENT 4196 B at
  prerun and end; `DEVSESS3-AUDIT.md` PRESENT 17802 B at prerun/end.
- `scripts/test-hangsynth36.py` — PASS rc0 (successor to hangsynth35
  PASS in HEALTH59; now listed executed): script PRESENT 29071 B at
  prerun (29073 B at end, parallel update); `acpi/HANGSYNTH36-AUDIT.md`
  PRESENT at prerun/end (50301 B, 50734 B end; root
  `HANGSYNTH36-AUDIT.md` ABSENT at prerun/end).
- `scripts/test-assets37.py` — PASS rc0 (was ABSENT/in-flight in
  HEALTH59; now executed): script PRESENT 12268 B at prerun/end;
  `ASSETS37-AUDIT.md` PRESENT 16495 B at prerun/end.
- `scripts/test-tmpimage26.py` — PASS rc0 (was in-flight not listed in
  HEALTH59; now executed): script PRESENT 3762 B at prerun/end;
  `TMPIMAGE26-AUDIT.md` PRESENT 16813 B at prerun/end.
- `scripts/test-phoneready3.py` — PASS rc0: script PRESENT 8608 B at
  prerun/end, sha256
  `82a3cf4871d8f6847c0aeb98726b22dd994a9e04298047d71327007aebc245dd`;
  `RESULT passes=77 fails=0 scratch_absent=True`;
  `PHONEREADY3-AUDIT.md` PRESENT 6491 B at prerun/end;
  `GUIDE44-AUDIT.md` PRESENT 6788 B; `PHONE-READY.md` PRESENT 4724 B.
- `scripts/test-safety1.py` — PASS rc0 (substitute here, once):
  script PRESENT 10359 B at prerun/end.

## Deliberately excluded / in-flight (not run, state at prerun / end capture)

- EXCLUDED obsolete exact4 (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, `scripts/test-outcome4.py`,
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — all PRESENT at
  prerun and end (5225 B, 3673 B, 10706 B, 4930 B, sha256 unchanged vs
  HEALTH59 prerun); counted OBSOLETE-BY-DESIGN: 0 in executed table
  (excluded, not executed).
- STATUS41 — in flight per brief, now listed here and executed FAIL
  above: `scripts/test-status41.py` PRESENT at prerun/turn/end
  (18573 B; ABSENT at HEALTH60 first probe, landed before prerun);
  `STATUS41-AUDIT.md` PRESENT at prerun/end (52508 B → 52561 B).
- HANGSYNTH36 — in flight per brief, now listed here executed PASS
  above: `scripts/test-hangsynth36.py` PRESENT at prerun/turn/end;
  `acpi/HANGSYNTH36-AUDIT.md` PRESENT at prerun/end.
- RELEASE32 — in flight per brief, listed here ABSENT-SKIP at turn
  above (script+audit landed before end capture, not run):
  `scripts/test-release32.py` ABSENT prerun/turn, PRESENT end;
  `RELEASE32-AUDIT.md` ABSENT prerun, PRESENT end.
- ASSETS38 — in flight, not listed/run here (assets37 listed PASS):
  `scripts/test-assets38.py` ABSENT at prerun/end;
  `ASSETS38-AUDIT.md` ABSENT at prerun/end. Not run.
- TMPIMAGE27 — in flight, not listed/run here (tmpimage26 listed PASS):
  `scripts/test-tmpimage27.py` PRESENT at prerun/end (4052 B);
  `TMPIMAGE27-AUDIT.md` PRESENT at prerun/end (17547 B). Not run.
- GUIDE45 — in flight per brief, listed here ABSENT-SKIP above:
  `scripts/test-guide45.py` ABSENT at prerun/turn/end;
  `GUIDE45-AUDIT.md` ABSENT at prerun/end. Not run.
- PUSH123 — in flight per brief, listed here ABSENT-SKIP at turn above
  (script landed before end capture, not run):
  `scripts/test-push123.py` ABSENT prerun/turn, PRESENT end (9766 B);
  `PUSH123-AUDIT.md` ABSENT at prerun/end.
- PUSH122 — landed, listed here executed TRANSIENT-RACE above:
  `scripts/test-push122.py` PRESENT at prerun/turn/end (9828 B);
  `PUSH122-AUDIT.md` PRESENT at prerun/end (3504 B).

In-flight set per brief: STATUS41/HANGSYNTH36/RELEASE32/ASSETS38/TMPIMAGE27/GUIDE45/PUSH123 (HEAD 57fc992a PUSH122 per HEALTH59 end) — state above each.

## Summary counts

- PASS: 8
- FAIL-STATE: 1
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 1
- ENV: 0
- ABSENT: 3
- TOTAL: 13

TOTAL 13 = 13 table rows: 12 listed (7 PASS + 1 FAIL-STATE +
1 TRANSIENT-RACE + 0 ENV + 3 ABSENT-SKIP) + 1 substitute (safety1 PASS,
run once for 3 absent slots).
PASS 8 + FAIL-STATE 1 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 1 +
ENV 0 + ABSENT 3 = 13.

FAIL harnesses (1): scripts/test-status41.py

## Delta vs HEALTH59 (PASS12/ABSENT1-push122)

HEALTH59 was PASS: 12, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 1, TOTAL: 13 at HEAD start/prerun/
turns/sweep-end `7e0be3d9ba2eb95cd1dd5998d82441c3dded0982` → final end
`57fc992a9e0eb7e0fd4a42033f3d180cce5ca3e9` (push122 ABSENT-SKIP,
substitute safety1 PASS once; push121 PASS rc0 remote-eq-HEAD verbatim
there).
HEALTH60 is PASS: 8, FAIL-STATE: 1, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 1, ENV: 0, ABSENT: 3, TOTAL: 13, HEAD start/prerun
`57fc992a9e0eb7e0fd4a42033f3d180cce5ca3e9` → turns/end
`b8e4ece84c0993c56f4427569741788a10cbe5e0`
(push123/release32/guide45 ABSENT-SKIP at turn, substitute safety1 PASS
once; push122 TRANSIENT-RACE remote-eq-HEAD verbatim above; status41
FAIL-STATE verbatim above).
Delta = PASS -4, FAIL-STATE +1, TRANSIENT-RACE +1, ABSENT +2, TOTAL 0
(executed listed passes 11→7: push122 ABSENT→TRANSIENT-RACE, status41
newly listed FAIL, release31→release32 successor ABSENT, guide44→guide45
successor ABSENT, push123 new successor ABSENT; offset: hangsynth36/
assets37/tmpimage26 successors newly executed PASS, push121→push122
landed).

Overlap PASS→PASS rc0 (both sweeps, executed): `test-health58.py`,
`test-devsess3.py`, `test-phoneready3.py` (safety1 PASS→PASS as
substitute, run once both sweeps).
Overlap ABSENT-SKIP→executed: `test-push122.py` ABSENT→TRANSIENT-RACE rc1.
Newly listed PASS here: `test-health59.py` (own predecessor),
`test-hangsynth36.py`, `test-assets37.py`, `test-tmpimage26.py`.
Newly listed FAIL here: `test-status41.py`. New ABSENT-SKIP here:
`test-push123.py`, `test-release32.py`, `test-guide45.py`.
Not in this run list (in HEALTH59, no claim here): `test-health57.py`,
`test-push121.py`, `test-release31.py`, `test-hangsynth35.py`,
`test-status40.py`, `test-tmpimage25.py`, `test-guide44.py`.

In-flight state changes since HEALTH59 captures: STATUS41 landed
(script+audit PRESENT, now listed FAIL); HANGSYNTH36 landed (now listed
PASS, successor to hangsynth35); RELEASE32 in flight (ABSENT at turn,
landed before end capture, not run); ASSETS38 new successor in flight
(script+audit ABSENT, not run); TMPIMAGE27 successor in flight
(script+audit PRESENT, not run); GUIDE45 listed but ABSENT
(script+audit ABSENT, not run); PUSH123 listed but ABSENT at turn
(script landed before end capture, audit ABSENT, not run); PUSH122
landed and executed TRANSIENT-RACE; HEAD start/prerun
`57fc992a9e0eb7e0fd4a42033f3d180cce5ca3e9` → turns/end
`b8e4ece84c0993c56f4427569741788a10cbe5e0` (rev-parse only); excluded
obsolete TRIAGE2 set unchanged, not run.

## Harness

- `scripts/test-health60.py` (stdlib): asserts count tokens
  (`PASS: 8`, `FAIL-STATE: 1`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 1`, `ENV: 0`, `ABSENT: 3`, `TOTAL: 13`), HEAD SHAs
  (`57fc992a9e0eb7e0fd4a42033f3d180cce5ca3e9` start/prerun,
  `b8e4ece84c0993c56f4427569741788a10cbe5e0` turns/end,
  `7e0be3d9ba2eb95cd1dd5998d82441c3dded0982` HEALTH59 start/prerun/turns),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (1): scripts/test-status41.py`,
  `RESULT passes=77 fails=0 scratch_absent=True`,
  `RESULT PASS: 0 failure(s), 42 checks`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS 160/160`,
  `PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`,
  `FAIL remote-eq-HEAD remote=57fc992a9e0eb7e0fd4a42033f3d180cce5ca3e9 HEAD=b8e4ece84c0993c56f4427569741788a10cbe5e0 COMMIT=57fc992a9e0eb7e0fd4a42033f3d180cce5ca3e9`,
  `FAIL missing audit token: '7091c6ea5db781bb2a385e9c4d68c5bc40630cd1ccbb737617eb36e1cd67da23'`,
  every table harness name incl. `scripts/test-safety1.py`
  (substitute run statement),
  each excluded name, and each in-flight name (`scripts/test-status41.py`,
  `STATUS41-AUDIT.md`, `scripts/test-hangsynth36.py`, `HANGSYNTH36-AUDIT.md`,
  `acpi/HANGSYNTH36-AUDIT.md`, `scripts/test-release32.py`, `RELEASE32-AUDIT.md`,
  `scripts/test-assets38.py`, `ASSETS38-AUDIT.md`,
  `scripts/test-tmpimage27.py`, `TMPIMAGE27-AUDIT.md`,
  `scripts/test-guide45.py`, `GUIDE45-AUDIT.md`,
  `scripts/test-push123.py`, `PUSH123-AUDIT.md`,
  `scripts/test-push122.py`, `PUSH122-AUDIT.md`,
  `scripts/test-assets37.py`, `ASSETS37-AUDIT.md`,
  `scripts/test-tmpimage26.py`, `TMPIMAGE26-AUDIT.md`,
  `scripts/test-devsess3.py`, `DEVSESS3-AUDIT.md`,
  `scripts/test-phoneready3.py`, `PHONEREADY3-AUDIT.md`,
  `scripts/test-guide44.py`, `GUIDE44-AUDIT.md`, `PHONE-READY.md`,
  `HEALTH59-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health60/` with count token
  flipped (`PASS: 8` → `PASS: 7`) must FAIL rc1
  (`logs/phase-health60-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health60-test-health60.py.log`).

## Cleanup

Scratch `tmp/phase-health60/` removed at lane end, verified absent
(`logs/phase-health60-cleanup.log`).
Deliverables only: `HEALTH60-AUDIT.md`, `scripts/test-health60.py`,
`logs/phase-health60-*.log`.
