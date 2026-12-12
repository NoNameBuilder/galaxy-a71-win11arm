# HEALTH61-AUDIT — harness health snapshot #61 (health60, health59, push127, push128, status41, bisect3, devsess4, hangsynth37, release33, assets42, tmpimage31, status43; 11 of 12 listed present at turn, 1 ABSENT-SKIP push128, substitute safety1 run PASS once)

Lane HEALTH61 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential; scratch only
`tmp/phase-health61/`, removed at end). Evidence:
`logs/phase-health61-*.log`, never staged by this lane.

Read first: `TRIAGE2-AUDIT.md` — OBSOLETE-BY-DESIGN set
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` is EXPECTED rc1 by
design (snapshot-census harnesses whose pending-build pins the GUIDE36
fold-in intentionally flipped); health sweeps must classify them
OBSOLETE-BY-DESIGN, not FAIL-STATE-regression. Excluded/not run here.
EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state below.

NOTE HEALTH60 status41 FAIL-STATE was race (per brief: SHAFIX53 —
truncated audit then expanded, rc0 now); here status41 PASS rc0,
`RESULT PASS`, verified actual below, not assumed.
NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief): push
remote-eq-HEAD lag = TRANSIENT-RACE class with line quoted verbatim, do
NOT call FAIL-STATE for pure HEAD-move lag. No occurrence this sweep:
push127 PASS rc0 with verbatim
`PASS remote-eq-HEAD remote=18c2c157e88fc3a32bead2d06fbc8dc8801627df HEAD=18c2c157e88fc3a32bead2d06fbc8dc8801627df COMMIT=66d94f14dcb3d9d8533bd7d8d1f95c1981aa91fd`.
Classified TRANSIENT-RACE: 0, below.

## HEAD (start/end)

- HEAD start (first probe this turn): `66d94f14dcb3d9d8533bd7d8d1f95c1981aa91fd`
  (HEAD 66d94f14 PUSH127 per ASSETS42, per brief). HEAD then moved to
  `18c2c157e88fc3a32bead2d06fbc8dc8801627df` before prerun capture
  (`logs/phase-health61-prerun.log`, 2026-12-12T03:10:56+02:00);
  every listed harness turn log and safety1 substitute log shows
  `HEAD_at_turn=18c2c157e88fc3a32bead2d06fbc8dc8801627df`;
  `logs/phase-health61-end.log`, 2026-12-12T03:11:10+02:00.
  HEAD end (sweep): `18c2c157e88fc3a32bead2d06fbc8dc8801627df`.
  HEAD start/end are rev-parse only, no claim about commit contents.
- PUSH127 landing verification: `scripts/test-push127.py` PRESENT at
  prerun/turn/end (9983 B); `PUSH127-AUDIT.md` PRESENT at prerun/end
  (3592 B). Executed PASS rc0 (remote-eq-HEAD verbatim above). No retry.
- ABSENT-SKIP: 1 at run turn — `scripts/test-push128.py` ABSENT at
  prerun and at its run turn; substitute `scripts/test-safety1.py`
  run once PASS rc0 (present 10359 B at prerun and end), counted once
  for the absent slot (HEALTH60 precedent: one substitute run for
  absent slots). No retry (>1 cap respected; each harness run once).
  Between sweep end and end capture the push128 script landed
  (parallel lane, 10043 B at end); recorded in end log, not re-run.
- Prior HEAD `57fc992a9e0eb7e0fd4a42033f3d180cce5ca3e9` (HEALTH60
  start/prerun) and HEALTH60 turns/end
  `b8e4ece84c0993c56f4427569741788a10cbe5e0` recorded for delta only.

## Results (13 table rows: 12 listed + 1 substitute; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health60.py | 0 | (none) | logs/phase-health61-test-health60.py.log |
| scripts/test-health59.py | 0 | (none) | logs/phase-health61-test-health59.py.log |
| scripts/test-push127.py | 0 | (none) | logs/phase-health61-test-push127.py.log |
| scripts/test-push128.py | ABSENT | ABSENT-SKIP scripts/test-push128.py | logs/phase-health61-test-push128.py.log |
| scripts/test-status41.py | 0 | (none) | logs/phase-health61-test-status41.py.log |
| scripts/test-bisect3.py | 0 | (none) | logs/phase-health61-test-bisect3.py.log |
| scripts/test-devsess4.py | 0 | (none) | logs/phase-health61-test-devsess4.py.log |
| scripts/test-hangsynth37.py | 0 | (none) | logs/phase-health61-test-hangsynth37.py.log |
| scripts/test-release33.py | 0 | (none) | logs/phase-health61-test-release33.py.log |
| scripts/test-assets42.py | 0 | (none) | logs/phase-health61-test-assets42.py.log |
| scripts/test-tmpimage31.py | 0 | (none) | logs/phase-health61-test-tmpimage31.py.log |
| scripts/test-status43.py | 0 | (none) | logs/phase-health61-test-status43.py.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health61-test-safety1.py.log |

Per-log overall lines: health60 `PASS`; health59 `PASS`; push127
`OVERALL PASS (0 fail)`; status41 `RESULT PASS`; bisect3
`RESULT passes=27 fails=0 scratch_absent=True` / `OVERALL PASS`;
devsess4 `RESULT PASS: 0 failure(s), 46 checks`; hangsynth37
`RESULT PASS`; release33 `RESULT PASS`; assets42 `RESULT PASS 157/157`;
tmpimage31
`PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`;
status43 `RESULT PASS`; safety1 (substitute)
`RESULT PASS: 0 failure(s), 43 checks`.

FAIL classification:

- FAIL-STATE: 0 — no rc1 executed harness this sweep; status41
  HEALTH60 FAIL-STATE race resolved, PASS rc0 `RESULT PASS` actual.
- TRANSIENT-RACE: 0 — no occurrence; push127 remote-eq-HEAD PASS
  verbatim above (remote=HEAD=18c2c157, COMMIT=66d94f14), per brief
  not FAIL-STATE in any case.
- ENV: 0 (no rc 124/timeout), one run each, no retry.
- `scripts/test-push128.py` — ABSENT-SKIP at run turn: ABSENT at
  prerun/turn; `PUSH128-AUDIT.md` ABSENT at prerun/end. Script PRESENT
  at end capture (10043 B, parallel landing after its turn, not run).
- `scripts/test-health60.py` — PASS rc0 (new sweep's own predecessor):
  script PRESENT 3261 B at prerun and end, sha256
  `e95a1260d152be1a269aae37a77ab2c3ba36905d8ae03960e1cd6b12b93f0d65`
  at prerun; `HEALTH60-AUDIT.md` PRESENT 15571 B at prerun and end.
- `scripts/test-health59.py` — PASS rc0: script PRESENT 3024 B at
  prerun and end.
- `scripts/test-push127.py` — PASS rc0: script PRESENT 9983 B at
  prerun/turn/end; `PUSH127-AUDIT.md` PRESENT 3592 B at prerun/end.
- `scripts/test-status41.py` — PASS rc0 (was FAIL-STATE race in
  HEALTH60, SHAFIX53 truncated-then-expanded audit): script PRESENT
  18573 B at prerun/turn/end; `STATUS41-AUDIT.md` PRESENT 52561 B at
  prerun/end.
- `scripts/test-bisect3.py` — PASS rc0: script PRESENT 4290 B at
  prerun/turn/end; `BISECT3-AUDIT.md` PRESENT 8116 B at prerun/end.
- `scripts/test-devsess4.py` — PASS rc0: script PRESENT 4326 B at
  prerun/turn/end; `DEVSESS4-AUDIT.md` PRESENT 18891 B at prerun/end.
- `scripts/test-hangsynth37.py` — PASS rc0: script PRESENT 21005 B at
  prerun/turn/end; `acpi/HANGSYNTH37-AUDIT.md` PRESENT 44858 B at
  prerun/end; root `HANGSYNTH37-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-release33.py` — PASS rc0: script PRESENT 24409 B at
  prerun/turn/end; `RELEASE33-AUDIT.md` PRESENT 33061 B at prerun/end.
- `scripts/test-assets42.py` — PASS rc0: script PRESENT 12218 B at
  prerun/turn/end; `ASSETS42-AUDIT.md` PRESENT 17018 B at prerun/end.
- `scripts/test-tmpimage31.py` — PASS rc0: script PRESENT 4082 B at
  prerun/turn/end; `TMPIMAGE31-AUDIT.md` PRESENT 17574 B at prerun/end.
- `scripts/test-status43.py` — PASS rc0: script PRESENT 15736 B at
  prerun/turn/end; `STATUS43-AUDIT.md` PRESENT 40773 B at prerun/end.
- `scripts/test-safety1.py` — PASS rc0 (substitute here, once):
  script PRESENT 10359 B at prerun/end.

## Deliberately excluded / in-flight (not run, state at prerun / end capture)

- EXCLUDED obsolete exact4 (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, `scripts/test-outcome4.py`,
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — all PRESENT at
  prerun and end (5225 B, 3673 B, 10706 B, 4930 B, sha256 unchanged vs
  prerun and vs HEALTH60 prerun); counted OBSOLETE-BY-DESIGN: 0 in
  executed table (excluded, not executed).
- STATUS44 — in flight, not listed/run here (status41/status43 listed
  PASS): `scripts/test-status44.py` ABSENT at prerun/end;
  `STATUS44-AUDIT.md` ABSENT at prerun/end. Not run.
- RELEASE34 — in flight, not listed/run here (release33 listed PASS):
  `scripts/test-release34.py` PRESENT at prerun/end (25046 B → 24745 B,
  parallel update); `RELEASE34-AUDIT.md` PRESENT at prerun/end
  (32832 B → 32838 B). Not run.
- HANGSYNTH38 — in flight, not listed/run here (hangsynth37 listed
  PASS): `scripts/test-hangsynth38.py` PRESENT at prerun/end (25841 B);
  `acpi/HANGSYNTH38-AUDIT.md` PRESENT at prerun/end (55271 B); root
  `HANGSYNTH38-AUDIT.md` ABSENT at prerun/end. Not run.
- ASSETS43 — in flight, not listed/run here (assets42 listed PASS):
  `scripts/test-assets43.py` ABSENT at prerun/end;
  `ASSETS43-AUDIT.md` ABSENT at prerun/end. Not run.
- TMPIMAGE32 — in flight, not listed/run here (tmpimage31 listed PASS):
  `scripts/test-tmpimage32.py` ABSENT at prerun/end;
  `TMPIMAGE32-AUDIT.md` ABSENT at prerun/end. Not run.
- OUTCOME2 — in flight, not listed/run here:
  `scripts/test-outcome2.py` PRESENT at prerun/end (4826 B);
  `OUTCOME2-AUDIT.md` PRESENT at prerun/end (13588 B). Not run.
- PUSH128 — in flight per brief, listed here ABSENT-SKIP at turn above
  (script landed before end capture, not run):
  `scripts/test-push128.py` ABSENT prerun/turn, PRESENT end (10043 B);
  `PUSH128-AUDIT.md` ABSENT at prerun/end.
- PUSH127 — landed, listed here executed PASS above:
  `scripts/test-push127.py` PRESENT at prerun/turn/end (9983 B);
  `PUSH127-AUDIT.md` PRESENT at prerun/end (3592 B).

In-flight set per brief: STATUS44/RELEASE34/HANGSYNTH38/ASSETS43/TMPIMAGE32/OUTCOME2/PUSH128 (HEAD 66d94f14 PUSH127 per ASSETS42) — state above each.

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

## Delta vs HEALTH60 (PASS8/FAILSTATE1-status41-race/TRACE1-push122/ABSENT3)

HEALTH60 was PASS: 8, FAIL-STATE: 1, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 1, ENV: 0, ABSENT: 3, TOTAL: 13 at HEAD start/prerun
`57fc992a9e0eb7e0fd4a42033f3d180cce5ca3e9` → turns/end
`b8e4ece84c0993c56f4427569741788a10cbe5e0` (push123/release32/guide45
ABSENT-SKIP at turn, substitute safety1 PASS once; push122
TRANSIENT-RACE remote-eq-HEAD verbatim there; status41 FAIL-STATE
missing-token verbatim there, race per SHAFIX53).
HEALTH61 is PASS: 12, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 1, TOTAL: 13, HEAD start (first
probe) `66d94f14dcb3d9d8533bd7d8d1f95c1981aa91fd` (PUSH127) →
prerun/turns/end `18c2c157e88fc3a32bead2d06fbc8dc8801627df`
(push128 ABSENT-SKIP at turn, substitute safety1 PASS once; push127
PASS remote-eq-HEAD verbatim above; status41 PASS rc0 actual).
Delta = PASS +4, FAIL-STATE -1, TRANSIENT-RACE -1, ABSENT -2, TOTAL 0
(executed listed passes 7→11: status41 FAIL-STATE→PASS race resolved,
push128 new successor ABSENT; offset: push127 successor executed PASS
replacing push122 TRACE/TRANSIENT-RACE slot, health60/bisect3/
devsess4/hangsynth37/release33/assets42/tmpimage31/status43 newly
listed PASS, health58/phoneready3 not in this run list).

Overlap PASS→PASS rc0 (both sweeps, executed): `test-health59.py`
(safety1 PASS→PASS as substitute, run once both sweeps).
Overlap FAIL→PASS: `test-status41.py` FAIL-STATE rc1 → PASS rc0.
Newly listed PASS here: `test-health60.py` (own predecessor),
`test-push127.py`, `test-bisect3.py`, `test-devsess4.py`,
`test-hangsynth37.py`, `test-release33.py`, `test-assets42.py`,
`test-tmpimage31.py`, `test-status43.py`. New ABSENT-SKIP here:
`test-push128.py`.
Not in this run list (in HEALTH60, no claim here): `test-health58.py`,
`test-push122.py`, `test-push123.py`, `test-devsess3.py`,
`test-hangsynth36.py`, `test-release32.py`, `test-assets37.py`,
`test-tmpimage26.py`, `test-phoneready3.py`, `test-guide45.py`.

In-flight state changes since HEALTH61 brief captures: STATUS44 still
in flight (script+audit ABSENT, not run); RELEASE34 in flight (script+
audit PRESENT, parallel size update, not run); HANGSYNTH38 in flight
(script+acpi audit PRESENT, not run); ASSETS43 in flight (script+audit
ABSENT, not run); TMPIMAGE32 in flight (script+audit ABSENT, not run);
OUTCOME2 in flight (script+audit PRESENT, not run); PUSH128 listed but
ABSENT at turn (script landed before end capture, audit ABSENT, not
run); PUSH127 landed and executed PASS; HEAD start (first probe)
`66d94f14dcb3d9d8533bd7d8d1f95c1981aa91fd` → prerun/turns/end
`18c2c157e88fc3a32bead2d06fbc8dc8801627df` (rev-parse only); excluded
obsolete TRIAGE2 set unchanged, not run.

## Harness

- `scripts/test-health61.py` (stdlib): asserts count tokens
  (`PASS: 12`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 1`, `TOTAL: 13`), HEAD SHAs
  (`66d94f14dcb3d9d8533bd7d8d1f95c1981aa91fd` start/first probe PUSH127,
  `18c2c157e88fc3a32bead2d06fbc8dc8801627df` prerun/turns/end,
  `57fc992a9e0eb7e0fd4a42033f3d180cce5ca3e9` HEALTH60 start/prerun,
  `b8e4ece84c0993c56f4427569741788a10cbe5e0` HEALTH60 turns/end),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `RESULT passes=27 fails=0 scratch_absent=True`,
  `RESULT PASS: 0 failure(s), 46 checks`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS 157/157`,
  `PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`,
  `PASS remote-eq-HEAD remote=18c2c157e88fc3a32bead2d06fbc8dc8801627df HEAD=18c2c157e88fc3a32bead2d06fbc8dc8801627df COMMIT=66d94f14dcb3d9d8533bd7d8d1f95c1981aa91fd`,
  every table harness name incl. `scripts/test-safety1.py`
  (substitute run statement),
  each excluded name, and each in-flight name (`scripts/test-status44.py`,
  `STATUS44-AUDIT.md`, `scripts/test-release34.py`, `RELEASE34-AUDIT.md`,
  `scripts/test-hangsynth38.py`, `HANGSYNTH38-AUDIT.md`,
  `acpi/HANGSYNTH38-AUDIT.md`, `scripts/test-assets43.py`, `ASSETS43-AUDIT.md`,
  `scripts/test-tmpimage32.py`, `TMPIMAGE32-AUDIT.md`,
  `scripts/test-outcome2.py`, `OUTCOME2-AUDIT.md`,
  `scripts/test-push128.py`, `PUSH128-AUDIT.md`,
  `scripts/test-push127.py`, `PUSH127-AUDIT.md`,
  `STATUS41-AUDIT.md`, `BISECT3-AUDIT.md`, `DEVSESS4-AUDIT.md`,
  `RELEASE33-AUDIT.md`, `ASSETS42-AUDIT.md`, `TMPIMAGE31-AUDIT.md`,
  `STATUS43-AUDIT.md`, `HANGSYNTH37-AUDIT.md`,
  `acpi/HANGSYNTH37-AUDIT.md`, `HEALTH60-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health61/` with count token
  flipped (`PASS: 12` → `PASS: 11`) must FAIL rc1
  (`logs/phase-health61-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health61-test-health61.py.log`).

## Cleanup

Scratch `tmp/phase-health61/` removed at lane end, verified absent
(`logs/phase-health61-cleanup.log`).
Deliverables only: `HEALTH61-AUDIT.md`, `scripts/test-health61.py`,
`logs/phase-health61-*.log`.
