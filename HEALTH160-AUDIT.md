# HEALTH160-AUDIT — harness health snapshot #160 (health159, health158, push222, push223, shafix78, pitgate25, hangsynth120, release138, assets159, tmpimage165, status132, safety1; 12 listed, 6 executed PASS listed, 1 executed FAIL listed, 5 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH160 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch
only `tmp/phase-health160/`, removed at end).
Evidence: `logs/phase-health160-*.log`, never staged by this lane.
Counts below are from the single sweep, one run each, no retry.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at end probe (5225 B, 10706 B, 4930 B, sizes unchanged);
forbidden-name file (short: outcome4) PRESENT 3673 B pre-existing, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push222 and push223 ABSENT-SKIP at turn,
no push harness executed, no remote-eq-HEAD lag line this sweep.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH160 in-flight state: brief states in-flight
STATUS132/RELEASE138/HANGSYNTH120/ASSETS159/TMPIMAGE165/PITGATE25/PUSH222
(HEALTH159 HEAD e4a84422 stable).
HEAD first probe, prerun and all listed turns this lane:
`e4a84422b318396791844ca5145c050a64f6d06d`; no move during listed turns or to endprobe.
ABSENT-SKIP scripts (push222, push223, release138, assets159, status132) absent at turn; endprobe HEAD unchanged (see HEAD section).
HANGSYNTH120 script changed in-flight between prerun and turn (14296 B prerun → 14801 B at turn/endprobe); executed once as present at turn, FAIL rc1 below, no retry.

## HEAD (start/end)

- HEAD first probe (start): `e4a84422b318396791844ca5145c050a64f6d06d`
  (`logs/phase-health160-headstart.log`, `logs/phase-health160-prerun.log`).
- HEAD prerun: `e4a84422b318396791844ca5145c050a64f6d06d`.
- HEAD turns: all 12 listed + substitute at
  `e4a84422b318396791844ca5145c050a64f6d06d` (HEAD-at-turn in each log).
- HEAD endprobe: `e4a84422b318396791844ca5145c050a64f6d06d`
  (`logs/phase-health160-endprobe.log`);
  no move first-probe→turns→endprobe this lane.
- HEAD end: `48d610439d81755b8c3f5e5fc09e04e59b72aecb`
  (`logs/phase-health160-end.log`); moved after endprobe (turns/endprobe all
  `e4a84422b318396791844ca5145c050a64f6d06d`; end re-probed after audit/harness write, before seed, shows move).
- HEALTH159 noted HEAD `e4a84422b318396791844ca5145c050a64f6d06d` at its start/turns/endprobe/end; HEALTH160 actual start governs (`e4a84422b318396791844ca5145c050a64f6d06d`, unchanged).
- Prior HEAD: HEALTH159 start/turns/endprobe/end `e4a84422b318396791844ca5145c050a64f6d06d`;
  HEALTH158 turns/endprobe `2a64f82874cc876a5285328833c4f2f6d7e3f73a`, end `ef72667ca6c1926331402b69b3ece30be2c56a0f`;
  HEALTH157 turns/endprobe `debe2b90149ce9f3cb9ed2e55775b64c36700bc6`, end `2a64f82874cc876a5285328833c4f2f6d7e3f73a`;
  HEALTH156 end `debe2b90149ce9f3cb9ed2e55775b64c36700bc6`;
  HEALTH155 end `e276c21e949809d542cccb3b30e7c306f558fbc9`;
  HEALTH154 end `15978e1ad645d28ea456b66d77dfd1746214739e`.
- ABSENT-SKIP: 5 at turn — `scripts/test-push222.py`,
  `scripts/test-push223.py`, `scripts/test-release138.py`, `scripts/test-assets159.py`, `scripts/test-status132.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health160-test-shafix71-substitute.log`).

## Results (13 table rows: 12 listed, 5 ABSENT-SKIP at turn, 1 substitute extra; 8 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health159.py | 0 | (none) | logs/phase-health160-test-health159.py.log |
| scripts/test-health158.py | 0 | (none) | logs/phase-health160-test-health158.py.log |
| scripts/test-push222.py | ABSENT-SKIP | (none) | logs/phase-health160-test-push222.py.log |
| scripts/test-push223.py | ABSENT-SKIP | (none) | logs/phase-health160-test-push223.py.log |
| scripts/test-shafix78.py | 0 | (none) | logs/phase-health160-test-shafix78.py.log |
| scripts/test-pitgate25.py | 0 | (none) | logs/phase-health160-test-pitgate25.py.log |
| scripts/test-hangsynth120.py | 1 | MISSING token: 6457 B; MISSING token: 7574 B; MISSING token: STOCKSESS26-AUDIT.md; MISSING token: test-stocksess26.py; MISSING token: 12145 B; MISSING token: 9574 B; MISSING token: 4025 B; MISSING token: PITGATE22-AUDIT.md; MISSING token: test-pitgate22.py; MISSING token: RELEASE132-AUDIT.md; MISSING token: RELEASE131-AUDIT.md; MISSING token: RELEASE129-AUDIT.md | logs/phase-health160-test-hangsynth120.py.log |
| scripts/test-release138.py | ABSENT-SKIP | (none) | logs/phase-health160-test-release138.py.log |
| scripts/test-assets159.py | ABSENT-SKIP | (none) | logs/phase-health160-test-assets159.py.log |
| scripts/test-tmpimage165.py | 0 | (none) | logs/phase-health160-test-tmpimage165.py.log |
| scripts/test-status132.py | ABSENT-SKIP | (none) | logs/phase-health160-test-status132.py.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health160-test-safety1.py.log |
| scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health160-test-shafix71-substitute.log |

Per-log overall lines: health159 `PASS`;
health158 `PASS`;
push222 `ABSENT-SKIP scripts/test-push222.py absent at turn`;
push223 `ABSENT-SKIP scripts/test-push223.py absent at turn`;
shafix78 `PASS`;
pitgate25 `RESULT PASS: 0 failure(s), 50 checks`;
hangsynth120 `FAIL`;
release138 `ABSENT-SKIP scripts/test-release138.py absent at turn`;
assets159 `ABSENT-SKIP scripts/test-assets159.py absent at turn`;
tmpimage165 `PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`;
status132 `ABSENT-SKIP scripts/test-status132.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push remote-eq-HEAD line this sweep: (none — push222/push223 ABSENT-SKIP, no lag failure); class definition verbatim above.

FAIL classification:

- FAIL-STATE: 1 — `scripts/test-hangsynth120.py` rc1 this sweep, one run each, no retry.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push222/push223 ABSENT-SKIP at unchanged HEAD `e4a84422b318396791844ca5145c050a64f6d06d`).
- ENV: 0 (no rc 124/timeout), one executed run each, no retry.
- ABSENT: 5 — `scripts/test-push222.py`, `scripts/test-push223.py`, `scripts/test-release138.py`, `scripts/test-assets159.py`, `scripts/test-status132.py` absent at turn.
- `scripts/test-health159.py` — PASS rc0: script PRESENT 4523 B; `HEALTH159-AUDIT.md` PRESENT 19211 B; `PASS`; seed line `ok   seed: flipped count PASS: 8->6 rejected`.
- `scripts/test-health158.py` — PASS rc0: script PRESENT 4415 B; `HEALTH158-AUDIT.md` PRESENT 19438 B; `PASS`; seed line `ok   seed: flipped count PASS: 8->6 rejected`.
- `scripts/test-push222.py` — ABSENT-SKIP: script ABSENT at prerun/turn; `PUSH222-AUDIT.md` ABSENT at prerun/end probe.
- `scripts/test-push223.py` — ABSENT-SKIP: script ABSENT at prerun/turn; `PUSH223-AUDIT.md` ABSENT at prerun/end probe.
- `scripts/test-shafix78.py` — PASS rc0: script PRESENT 3498 B; `SHAFIX78-AUDIT.md` PRESENT 7284 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`.
- `scripts/test-pitgate25.py` — PASS rc0: script PRESENT 7511 B; `PITGATE25-AUDIT.md` PRESENT 8526 B; `RESULT PASS: 0 failure(s), 50 checks`.
- `scripts/test-hangsynth120.py` — FAIL-STATE rc1: script PRESENT 14801 B at turn (14296 B at prerun, in-flight edit; 14801 B at endprobe); `HANGSYNTH120-AUDIT.md` ABSENT at prerun/end probe; `FAIL`; fails verbatim: `MISSING token: 6457 B`, `MISSING token: 7574 B`, `MISSING token: STOCKSESS26-AUDIT.md`, `MISSING token: test-stocksess26.py`, `MISSING token: 12145 B`, `MISSING token: 9574 B`, `MISSING token: 4025 B`, `MISSING token: PITGATE22-AUDIT.md`, `MISSING token: test-pitgate22.py`, `MISSING token: RELEASE132-AUDIT.md`, `MISSING token: RELEASE131-AUDIT.md`, `MISSING token: RELEASE129-AUDIT.md`.
- `scripts/test-release138.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end probe; `RELEASE138-AUDIT.md` ABSENT at prerun, PRESENT 27071 B at end probe (appeared after its turn, script still absent).
- `scripts/test-assets159.py` — ABSENT-SKIP: script ABSENT at prerun/turn; `ASSETS159-AUDIT.md` ABSENT at prerun/end probe.
- `scripts/test-tmpimage165.py` — PASS rc0: script PRESENT 4903 B; `TMPIMAGE165-AUDIT.md` PRESENT 20449 B; `PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status132.py` — ABSENT-SKIP: script ABSENT at prerun/turn; `STATUS132-AUDIT.md` ABSENT at prerun/end probe.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

SHAFIX78 disposition (quoted verbatim from `SHAFIX78-AUDIT.md`):
`scripts/test-assets155.py`: TRANSIENT-RACE / in-flight-edit, no edit (SHAFIX77 pattern).
Brief shorthand verbatim: rc0x2 TRANSIENT-RACE in-flight-edit, no edits.
Subject rerun line verbatim: `RESULT PASS 1116/1116`.
HEALTH158 subject fails verbatim quoted there: `FAIL {name} in audit :: missing {tok!r}`; `FAIL tmp/{d} PRESENT in audit`; `TypeError: cannot use 'set' as a set element (unhashable type: 'set')` rc=1 (HEALTH158 FAIL-STATE disposition, superseded by SHAFIX78 TRANSIENT-RACE above).

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at end probe (5225 B, 10706 B, 4930 B); forbidden-name PRESENT 3673 B pre-existing, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS132 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status132.py` ABSENT at turn; `STATUS132-AUDIT.md` ABSENT at prerun/end probe.
- RELEASE138 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-release138.py` ABSENT at turn/end probe; `RELEASE138-AUDIT.md` PRESENT 27071 B at end probe (absent at prerun).
- HANGSYNTH120 — in flight per brief, listed here FAIL-STATE rc1:
  `scripts/test-hangsynth120.py` PRESENT 14801 B at turn/end probe (14296 B at prerun); `HANGSYNTH120-AUDIT.md` ABSENT at prerun/end probe.
- ASSETS159 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets159.py` ABSENT at turn; `ASSETS159-AUDIT.md` ABSENT at prerun/end probe.
- TMPIMAGE165 — in flight per brief, listed here PASS rc0:
  `scripts/test-tmpimage165.py` PRESENT 4903 B; `TMPIMAGE165-AUDIT.md` PRESENT 20449 B.
- PITGATE25 — in flight per brief, listed here PASS rc0:
  `scripts/test-pitgate25.py` PRESENT 7511 B; `PITGATE25-AUDIT.md` PRESENT 8526 B.
- PUSH222 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push222.py` ABSENT at turn; `PUSH222-AUDIT.md` ABSENT at prerun/end probe; push223 successor also ABSENT-SKIP here.

In-flight set per brief: STATUS132/RELEASE138/HANGSYNTH120/ASSETS159/TMPIMAGE165/PITGATE25/PUSH222 — state above each (HEALTH159 HEAD e4a84422 stable; HEALTH160 start `e4a84422b318396791844ca5145c050a64f6d06d` governs, stable prerun→turns→endprobe).

## Summary counts

- PASS: 6
- FAIL-STATE: 1
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 5
- TOTAL: 13

TOTAL 13 = 12 listed (6 present executed PASS, 1 present executed FAIL-STATE, 0 TRANSIENT-RACE, 5 ABSENT-SKIP at turn, 0 other)
+ 1 substitute extra row (`scripts/test-shafix71.py` PASS rc0);
8 executed runs, 1 FAIL-STATE among them.
PASS 6 + FAIL-STATE 1 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 5 = 12 listed; TOTAL 13 incl. substitute extra PASS.

FAIL harnesses (1): scripts/test-hangsynth120.py

FAIL-STATE harnesses (1): scripts/test-hangsynth120.py
TRANSIENT-RACE harnesses (0): (none)
ABSENT harnesses (5): scripts/test-push222.py, scripts/test-push223.py, scripts/test-release138.py, scripts/test-assets159.py, scripts/test-status132.py

## Delta vs HEALTH159 (PASS8/ABSENT4-push222,hangsynth120,assets158,status132)

HEALTH159 counts: PASS: 8, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 4, TOTAL: 13. HEALTH160 counts:
PASS: 6, FAIL-STATE: 1, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 5, TOTAL: 13. PASS count 8 → 6, FAIL-STATE 0 → 1,
ABSENT 4 → 5, TOTAL 13 → 13 (both incl. 1 substitute extra PASS).
Shorthand: PASS8/FAIL0/ABSENT4-push222,hangsynth120,assets158,status132 HEALTH159 → PASS6/FAIL1/ABSENT5-push222,push223,release138,assets159,status132 HEALTH160.
Compact: PASS8/ABSENT4-push222,hangsynth120,assets158,status132
Compact now: PASS6/ABSENT5-push222,push223,release138,assets159,status132

Overlap PASS→PASS both sweeps (listed): `test-health158.py`, `test-shafix78.py`, `test-safety1.py` PASS both sweeps; `test-health159.py` is new here (predecessor harness, PASS here).
Successor-slot PASS→PASS here: `test-tmpimage164.py` PASS HEALTH159 → `test-tmpimage165.py` PASS rc0 here (slot successor).
Successor-slot PASS→ABSENT here: `test-release137.py` PASS HEALTH159 → `test-release138.py` ABSENT-SKIP here (slot successor; its audit PRESENT at endprobe).
Successor-slot ABSENT→FAIL-STATE here: `test-hangsynth120.py` ABSENT-SKIP HEALTH159 → FAIL-STATE rc1 here (script PRESENT in-flight, missing-token fails verbatim above).
Successor-slot ABSENT→ABSENT here: `test-push222.py` ABSENT-SKIP HEALTH159 → ABSENT-SKIP here; `test-assets158.py` ABSENT-SKIP HEALTH159 → `test-assets159.py` ABSENT-SKIP here; `test-status132.py` ABSENT-SKIP HEALTH159 → ABSENT-SKIP here.
Newly listed PASS here: `test-health159.py` (predecessor harness), `test-pitgate25.py`, `test-tmpimage165.py`.
Newly listed FAIL-STATE here: `test-hangsynth120.py`.
Newly listed ABSENT here: `test-push223.py`, `test-release138.py`, `test-assets159.py` (push222/status132 ABSENT carryovers).
Not in this run list (in HEALTH159, no claim here): `test-health157.py`,
`test-push221.py`, `test-stocksess28.py`, `test-release137.py`,
`test-assets158.py`, `test-tmpimage164.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
Substitute in HEALTH159: `scripts/test-shafix71.py` extra PASS rc0.
Substitute designated here: `scripts/test-shafix71.py` substitute extra
row PASS rc0 (triggered by 5 ABSENT at turn).

In-flight state changes since HEALTH159: HEAD `e4a84422b318396791844ca5145c050a64f6d06d` HEALTH159 start/end → `e4a84422b318396791844ca5145c050a64f6d06d` HEALTH160 start (unchanged at start; moved to `48d610439d81755b8c3f5e5fc09e04e59b72aecb` at HEALTH160 end after endprobe);
STATUS132 ABSENT-SKIP HEALTH159, ABSENT-SKIP here;
RELEASE138 successor to RELEASE137 PASS HEALTH159, ABSENT-SKIP here (audit appeared endprobe);
TMPIMAGE165 successor to TMPIMAGE164 PASS HEALTH159, PASS rc0 here;
HANGSYNTH120 ABSENT-SKIP HEALTH159, FAIL-STATE rc1 here (script appeared/in-flight edited);
ASSETS159 successor to ASSETS158 ABSENT-SKIP HEALTH159, ABSENT-SKIP here;
PITGATE25 PASS rc0 here (newly listed);
SHAFIX78 PASS rc0 both sweeps (subject assets155 disposition TRANSIENT-RACE above);
PUSH222 ABSENT-SKIP both sweeps; PUSH223 ABSENT-SKIP here (newly listed);
excluded obsolete exact4 unchanged, not run.

## Harness

- `scripts/test-health160.py` (stdlib): asserts count tokens
  (`PASS: 6`, `FAIL-STATE: 1`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 5`, `TOTAL: 13`), HEAD SHAs
  (`e4a84422b318396791844ca5145c050a64f6d06d`,
  `48d610439d81755b8c3f5e5fc09e04e59b72aecb`,
  `ef72667ca6c1926331402b69b3ece30be2c56a0f`,
  `2a64f82874cc876a5285328833c4f2f6d7e3f73a`,
  `debe2b90149ce9f3cb9ed2e55775b64c36700bc6`,
  `e276c21e949809d542cccb3b30e7c306f558fbc9`,
  `15978e1ad645d28ea456b66d77dfd1746214739e`),
  `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`, `FAIL harnesses (1): scripts/test-hangsynth120.py`,
  `FAIL-STATE harnesses (1): scripts/test-hangsynth120.py`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (5): scripts/test-push222.py, scripts/test-push223.py, scripts/test-release138.py, scripts/test-assets159.py, scripts/test-status132.py`,
  `PASS8/FAIL0/ABSENT4-push222,hangsynth120,assets158,status132`, `PASS6/FAIL1/ABSENT5-push222,push223,release138,assets159,status132`, `PASS8/ABSENT4-push222,hangsynth120,assets158,status132`, `PASS6/ABSENT5-push222,push223,release138,assets159,status132`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS: 0 failure(s), 50 checks`,
  `OVERALL PASS (0 fail)`,
  `RESULT PASS`,
  `PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`,
  `RESULT PASS 1116/1116`,
  `FAIL {name} in audit :: missing {tok!r}`,
  `FAIL tmp/{d} PRESENT in audit`,
  `TypeError: cannot use 'set' as a set element (unhashable type: 'set')`,
  `Traceback count: 0`,
  `MISSING token: 6457 B`, `MISSING token: 7574 B`, `MISSING token: STOCKSESS26-AUDIT.md`, `MISSING token: test-stocksess26.py`, `MISSING token: 12145 B`, `MISSING token: 9574 B`, `MISSING token: 4025 B`, `MISSING token: PITGATE22-AUDIT.md`, `MISSING token: test-pitgate22.py`, `MISSING token: RELEASE132-AUDIT.md`, `MISSING token: RELEASE131-AUDIT.md`, `MISSING token: RELEASE129-AUDIT.md`,
  `scripts/test-assets155.py`: TRANSIENT-RACE / in-flight-edit, no edit (SHAFIX77 pattern).
  `rc0x2 TRANSIENT-RACE in-flight-edit, no edits`,
  `ABSENT-SKIP scripts/test-push222.py absent at turn`,
  `ABSENT-SKIP scripts/test-push223.py absent at turn`,
  `ABSENT-SKIP scripts/test-release138.py absent at turn`,
  `ABSENT-SKIP scripts/test-assets159.py absent at turn`,
  `ABSENT-SKIP scripts/test-status132.py absent at turn`,
  `seed: flipped count PASS: 6->4 rejected`, `ok   seed: flipped count PASS: 6->4 rejected`, `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`, `PASS`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status132.py`,
  `STATUS132-AUDIT.md`, `scripts/test-release138.py`, `RELEASE138-AUDIT.md`,
  `scripts/test-hangsynth120.py`, `HANGSYNTH120-AUDIT.md`,
  `scripts/test-assets159.py`, `ASSETS159-AUDIT.md`,
  `scripts/test-tmpimage165.py`, `TMPIMAGE165-AUDIT.md`,
  `scripts/test-pitgate25.py`, `PITGATE25-AUDIT.md`,
  `scripts/test-shafix78.py`, `SHAFIX78-AUDIT.md`,
  `scripts/test-push222.py`, `PUSH222-AUDIT.md`,
  `scripts/test-push223.py`, `PUSH223-AUDIT.md`,
  `scripts/test-health159.py`, `HEALTH159-AUDIT.md`,
  `scripts/test-health158.py`, `HEALTH158-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-assets155.py`, `ASSETS155-AUDIT.md`,
  `scripts/test-release137.py`, `RELEASE137-AUDIT.md`,
  `scripts/test-assets158.py`, `ASSETS158-AUDIT.md`,
  `scripts/test-tmpimage164.py`, `TMPIMAGE164-AUDIT.md`,
  `scripts/test-push221.py`, `PUSH221-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health160/` with count token
  flipped (`PASS: 6` → `PASS: 4`) must FAIL rc1
  (`logs/phase-health160-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health160-test-health160.py.log`).

## Cleanup

Scratch `tmp/phase-health160/` removed at lane end, verified absent
(`logs/phase-health160-cleanup.log`).
Deliverables only: `HEALTH160-AUDIT.md`, `scripts/test-health160.py`,
`logs/phase-health160-*.log`.
