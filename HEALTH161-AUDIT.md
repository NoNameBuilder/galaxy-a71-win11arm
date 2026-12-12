# HEALTH161-AUDIT — harness health snapshot #161 (health160, health159, push223, push224, shafix79, phoneready28, hangsynth122, release140, assets161, tmpimage167, status133, safety1; 12 listed, 7 executed PASS listed, 0 executed FAIL listed, 5 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH161 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch
only `tmp/phase-health161/`, removed at end).
Evidence: `logs/phase-health161-*.log`, never staged by this lane.
Counts below are from the single sweep, one run each, no retry.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at end probe (5225 B, 10706 B, 4930 B, sizes unchanged);
forbidden-name file (short: outcome4) PRESENT 3673 B pre-existing, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push223 PASS remote-eq-HEAD at
unchanged HEAD, push224 ABSENT-SKIP at turn, no lag failure line this sweep.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH161 in-flight state: brief states in-flight
STATUS133/RELEASE140/HANGSYNTH122/ASSETS161/TMPIMAGE167/PHONEREADY28/SHAFIX79/PUSH223
(HEALTH160 HEAD start e4a84422, end 48d61043 moved after endprobe; SHAFIX79 race verdict quoted: rc0x2 TRANSIENT-RACE in-flight-edit, no edits; actual start governs).
HEAD first probe, prerun, all listed turns and endprobe this lane:
`b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f`; no move during listed turns or to endprobe.
ABSENT-SKIP scripts (push224, hangsynth122, release140, assets161, status133) absent at turn; endprobe HEAD unchanged (see HEAD section).
PHONEREADY28 script changed in-flight between prerun and turn (ABSENT at prerun → PRESENT 9386 B at turn/endprobe); executed once as present at turn, PASS rc0 below, no retry.

## HEAD (start/end)

- HEAD first probe (start): `b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f`
  (`logs/phase-health161-headstart.log`, `logs/phase-health161-prerun.log`).
- HEAD prerun: `b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f`.
- HEAD turns: all 12 listed + substitute at
  `b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f` (HEAD-at-turn in each log).
- HEAD endprobe: `b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f`
  (`logs/phase-health161-endprobe.log`);
  no move first-probe→turns→endprobe this lane.
- HEAD end: `b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f`
  (`logs/phase-health161-end.log`); re-probed after audit/harness write, before seed (see that log for final value if moved after endprobe).
- HEALTH160 noted HEAD start `e4a84422b318396791844ca5145c050a64f6d06d`, end `48d610439d81755b8c3f5e5fc09e04e59b72aecb` moved after endprobe; HEALTH161 actual start governs (`b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f`).
- Prior HEAD: HEALTH160 start/turns/endprobe `e4a84422b318396791844ca5145c050a64f6d06d`, end `48d610439d81755b8c3f5e5fc09e04e59b72aecb`;
  HEALTH159 start/turns/endprobe/end `e4a84422b318396791844ca5145c050a64f6d06d`;
  HEALTH158 turns/endprobe `2a64f82874cc876a5285328833c4f2f6d7e3f73a`, end `ef72667ca6c1926331402b69b3ece30be2c56a0f`;
  HEALTH157 turns/endprobe `debe2b90149ce9f3cb9ed2e55775b64c36700bc6`, end `2a64f82874cc876a5285328833c4f2f6d7e3f73a`;
  HEALTH156 end `debe2b90149ce9f3cb9ed2e55775b64c36700bc6`;
  HEALTH155 end `e276c21e949809d542cccb3b30e7c306f558fbc9`;
  HEALTH154 end `15978e1ad645d28ea456b66d77dfd1746214739e`.
- ABSENT-SKIP: 5 at turn — `scripts/test-push224.py`,
  `scripts/test-hangsynth122.py`, `scripts/test-release140.py`, `scripts/test-assets161.py`, `scripts/test-status133.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health161-test-shafix71-substitute.log`).

## Results (13 table rows: 12 listed, 5 ABSENT-SKIP at turn, 1 substitute extra; 8 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health160.py | 0 | (none) | logs/phase-health161-test-health160.py.log |
| scripts/test-health159.py | 0 | (none) | logs/phase-health161-test-health159.py.log |
| scripts/test-push223.py | 0 | (none) | logs/phase-health161-test-push223.py.log |
| scripts/test-push224.py | ABSENT-SKIP | (none) | logs/phase-health161-test-push224.py.log |
| scripts/test-shafix79.py | 0 | (none) | logs/phase-health161-test-shafix79.py.log |
| scripts/test-phoneready28.py | 0 | (none) | logs/phase-health161-test-phoneready28.py.log |
| scripts/test-hangsynth122.py | ABSENT-SKIP | (none) | logs/phase-health161-test-hangsynth122.py.log |
| scripts/test-release140.py | ABSENT-SKIP | (none) | logs/phase-health161-test-release140.py.log |
| scripts/test-assets161.py | ABSENT-SKIP | (none) | logs/phase-health161-test-assets161.py.log |
| scripts/test-tmpimage167.py | 0 | (none) | logs/phase-health161-test-tmpimage167.py.log |
| scripts/test-status133.py | ABSENT-SKIP | (none) | logs/phase-health161-test-status133.py.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health161-test-safety1.py.log |
| scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health161-test-shafix71-substitute.log |

Per-log overall lines: health160 `PASS`;
health159 `PASS`;
push223 `OVERALL PASS (0 fail)`;
push224 `ABSENT-SKIP scripts/test-push224.py absent at turn`;
shafix79 `PASS`;
phoneready28 `RESULT passes=134 fails=0 scratch_absent=True`; phoneready28 `OVERALL PASS`;
hangsynth122 `ABSENT-SKIP scripts/test-hangsynth122.py absent at turn`;
release140 `ABSENT-SKIP scripts/test-release140.py absent at turn`;
assets161 `ABSENT-SKIP scripts/test-assets161.py absent at turn`;
tmpimage167 `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`;
status133 `ABSENT-SKIP scripts/test-status133.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push remote-eq-HEAD line this sweep: `PASS remote-eq-HEAD remote=b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f HEAD=b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f COMMIT=b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f` (push223 PASS, no lag failure); class definition verbatim above.

FAIL classification:

- FAIL-STATE: 0 — no rc1 this sweep, one run each, no retry.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push223 PASS remote-eq-HEAD at unchanged HEAD `b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f`, push224 ABSENT-SKIP).
- ENV: 0 (no rc 124/timeout), one executed run each, no retry.
- ABSENT: 5 — `scripts/test-push224.py`, `scripts/test-hangsynth122.py`, `scripts/test-release140.py`, `scripts/test-assets161.py`, `scripts/test-status133.py` absent at turn.
- `scripts/test-health160.py` — PASS rc0: script PRESENT 5158 B; `HEALTH160-AUDIT.md` PRESENT 20369 B; `PASS`; seed line `ok   seed: flipped count PASS: 6->4 rejected`.
- `scripts/test-health159.py` — PASS rc0: script PRESENT 4523 B; `HEALTH159-AUDIT.md` PRESENT 19211 B; `PASS`; seed line `ok   seed: flipped count PASS: 8->6 rejected`.
- `scripts/test-push223.py` — PASS rc0: script PRESENT 11019 B; `PUSH223-AUDIT.md` PRESENT 4713 B; `OVERALL PASS (0 fail)`; `PASS remote-eq-HEAD remote=b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f HEAD=b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f COMMIT=b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f`.
- `scripts/test-push224.py` — ABSENT-SKIP: script ABSENT at prerun/turn; `PUSH224-AUDIT.md` ABSENT at prerun/end probe.
- `scripts/test-shafix79.py` — PASS rc0: script PRESENT 3857 B; `SHAFIX79-AUDIT.md` PRESENT 8226 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`.
- `scripts/test-phoneready28.py` — PASS rc0: script ABSENT at prerun, PRESENT 9386 B at turn/endprobe (appeared in-flight between prerun and turn); `PHONEREADY28-AUDIT.md` PRESENT 10186 B; `RESULT passes=134 fails=0 scratch_absent=True`; `OVERALL PASS`.
- `scripts/test-hangsynth122.py` — ABSENT-SKIP: script ABSENT at prerun/turn; `HANGSYNTH122-AUDIT.md` ABSENT at prerun/end probe (root-form probe).
- `scripts/test-release140.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end probe; `RELEASE140-AUDIT.md` ABSENT at prerun/end probe.
- `scripts/test-assets161.py` — ABSENT-SKIP: script ABSENT at prerun/turn; `ASSETS161-AUDIT.md` ABSENT at prerun/end probe.
- `scripts/test-tmpimage167.py` — PASS rc0: script PRESENT 5094 B; `TMPIMAGE167-AUDIT.md` PRESENT 20777 B; `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status133.py` — ABSENT-SKIP: script ABSENT at prerun/turn; `STATUS133-AUDIT.md` PRESENT 45714 B at prerun/end probe.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

SHAFIX79 disposition (quoted verbatim from `SHAFIX79-AUDIT.md`):
`scripts/test-hangsynth120.py`: TRANSIENT-RACE / in-flight-edit, no edit (SHAFIX53-78 pattern).
Brief shorthand verbatim: rc0x2 TRANSIENT-RACE in-flight-edit, no edits.
Decision line verbatim: Decision: rc0×2 now → TRANSIENT-RACE/audit-tail, NO edits to subject harness/audit.
HEALTH160 subject fails verbatim quoted there: `MISSING token: 6457 B`, `MISSING token: 7574 B`, `MISSING token: STOCKSESS26-AUDIT.md`, `MISSING token: test-stocksess26.py`, `MISSING token: 12145 B`, `MISSING token: 9574 B`, `MISSING token: 4025 B`, `MISSING token: PITGATE22-AUDIT.md`, `MISSING token: test-pitgate22.py`, `MISSING token: RELEASE132-AUDIT.md`, `MISSING token: RELEASE131-AUDIT.md`, `MISSING token: RELEASE129-AUDIT.md`.
HEALTH160 classification verbatim superseded by SHAFIX79 TRANSIENT-RACE above: `FAIL-STATE: 1` — `scripts/test-hangsynth120.py` rc1 this sweep (HEALTH160, not this sweep).

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at end probe (5225 B, 10706 B, 4930 B); forbidden-name PRESENT 3673 B pre-existing, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS133 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status133.py` ABSENT at turn; `STATUS133-AUDIT.md` PRESENT 45714 B at prerun/end probe.
- RELEASE140 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-release140.py` ABSENT at turn/end probe; `RELEASE140-AUDIT.md` ABSENT at prerun/end probe.
- HANGSYNTH122 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth122.py` ABSENT at turn; `HANGSYNTH122-AUDIT.md` ABSENT at prerun/end probe (root-form probe).
- ASSETS161 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets161.py` ABSENT at turn; `ASSETS161-AUDIT.md` ABSENT at prerun/end probe.
- TMPIMAGE167 — in flight per brief, listed here PASS rc0:
  `scripts/test-tmpimage167.py` PRESENT 5094 B; `TMPIMAGE167-AUDIT.md` PRESENT 20777 B.
- PHONEREADY28 — in flight per brief, listed here PASS rc0:
  `scripts/test-phoneready28.py` ABSENT at prerun, PRESENT 9386 B at turn/endprobe; `PHONEREADY28-AUDIT.md` PRESENT 10186 B.
- SHAFIX79 — in flight per brief, listed here PASS rc0:
  `scripts/test-shafix79.py` PRESENT 3857 B; `SHAFIX79-AUDIT.md` PRESENT 8226 B; disposition verbatim above.
- PUSH223 — in flight per brief, listed here PASS rc0:
  `scripts/test-push223.py` PRESENT 11019 B; `PUSH223-AUDIT.md` PRESENT 4713 B; push224 successor ABSENT-SKIP here.

In-flight set per brief: STATUS133/RELEASE140/HANGSYNTH122/ASSETS161/TMPIMAGE167/PHONEREADY28/SHAFIX79/PUSH223 — state above each (HEALTH160 HEAD start e4a84422, end 48d61043 moved after endprobe; HEALTH161 actual start `b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f` governs, stable prerun→turns→endprobe).

## Summary counts

- PASS: 7
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 5
- TOTAL: 13

TOTAL 13 = 12 listed (7 present executed PASS, 0 present executed FAIL-STATE, 0 TRANSIENT-RACE, 5 ABSENT-SKIP at turn, 0 other)
+ 1 substitute extra row (`scripts/test-shafix71.py` PASS rc0);
8 executed runs, 0 FAIL-STATE among them.
PASS 7 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 5 = 12 listed; TOTAL 13 incl. substitute extra PASS.

FAIL harnesses (0): (none)

FAIL-STATE harnesses (0): (none)
TRANSIENT-RACE harnesses (0): (none)
ABSENT harnesses (5): scripts/test-push224.py, scripts/test-hangsynth122.py, scripts/test-release140.py, scripts/test-assets161.py, scripts/test-status133.py

## Delta vs HEALTH160 (PASS6/FAIL-STATE1-hangsynth120-MISSING/ABSENT5)

HEALTH160 counts: PASS: 6, FAIL-STATE: 1, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 5, TOTAL: 13. HEALTH161 counts:
PASS: 7, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 5, TOTAL: 13. PASS count 6 → 7, FAIL-STATE 1 → 0,
ABSENT 5 → 5, TOTAL 13 → 13 (both incl. 1 substitute extra PASS).
Shorthand: PASS6/FAIL1/ABSENT5-push222,push223,release138,assets159,status132 HEALTH160 → PASS7/FAIL0/ABSENT5-push224,hangsynth122,release140,assets161,status133 HEALTH161.
Compact: PASS6/FAIL-STATE1-hangsynth120-MISSING/ABSENT5
Compact now: PASS7/FAIL0/ABSENT5-push224,hangsynth122,release140,assets161,status133
Compact absent-only prior: PASS6/ABSENT5-push222,push223,release138,assets159,status132
Compact absent-only now: PASS7/ABSENT5-push224,hangsynth122,release140,assets161,status133

Overlap PASS→PASS both sweeps (listed): `test-health159.py`, `test-safety1.py` PASS both sweeps; `test-health160.py` is new here (predecessor harness, PASS here).
Successor-slot PASS→PASS here: `test-tmpimage165.py` PASS HEALTH160 → `test-tmpimage167.py` PASS rc0 here (slot successor, via tmpimage166 not listed); `test-shafix78.py` PASS HEALTH160 → `test-shafix79.py` PASS rc0 here (slot successor).
Successor-slot ABSENT→PASS here: `test-push223.py` ABSENT-SKIP HEALTH160 → PASS rc0 here (script+audit PRESENT at prerun/turn).
Successor-slot ABSENT→ABSENT here: `test-release138.py` ABSENT-SKIP HEALTH160 → `test-release140.py` ABSENT-SKIP here (slot successor, via release139 not listed); `test-assets159.py` ABSENT-SKIP HEALTH160 → `test-assets161.py` ABSENT-SKIP here (slot successor, via assets160 not listed); `test-status132.py` ABSENT-SKIP HEALTH160 → `test-status133.py` ABSENT-SKIP here (script ABSENT, audit PRESENT 45714 B).
Successor-slot FAIL-STATE→ABSENT here: `test-hangsynth120.py` FAIL-STATE rc1 HEALTH160 (MISSING tokens verbatim above, since dispositioned TRANSIENT-RACE by SHAFIX79) → `test-hangsynth122.py` ABSENT-SKIP here (slot successor, via hangsynth121 not listed).
Newly listed PASS here: `test-health160.py` (predecessor harness), `test-phoneready28.py`, `test-push223.py`.
Newly listed FAIL-STATE here: (none).
Newly listed ABSENT here: `test-push224.py`, `test-hangsynth122.py`, `test-release140.py`, `test-assets161.py`, `test-status133.py`.
Not in this run list (in HEALTH160, no claim here): `test-health158.py`,
`test-push222.py`, `test-shafix78.py`, `test-pitgate25.py`,
`test-hangsynth120.py`, `test-release138.py`, `test-assets159.py`,
`test-tmpimage165.py`, `test-status132.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
Substitute in HEALTH160: `scripts/test-shafix71.py` extra PASS rc0.
Substitute designated here: `scripts/test-shafix71.py` substitute extra
row PASS rc0 (triggered by 5 ABSENT at turn).

In-flight state changes since HEALTH160: HEAD `e4a84422b318396791844ca5145c050a64f6d06d` HEALTH160 start/turns/endprobe, end `48d610439d81755b8c3f5e5fc09e04e59b72aecb` → `b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f` HEALTH161 start (unchanged prerun→turns→endprobe);
STATUS133 successor to STATUS132 ABSENT-SKIP HEALTH160, ABSENT-SKIP here;
RELEASE140 successor to RELEASE138 ABSENT-SKIP HEALTH160, ABSENT-SKIP here;
TMPIMAGE167 successor to TMPIMAGE165 PASS HEALTH160, PASS rc0 here;
HANGSYNTH122 successor to HANGSYNTH120 FAIL-STATE HEALTH160, ABSENT-SKIP here;
ASSETS161 successor to ASSETS159 ABSENT-SKIP HEALTH160, ABSENT-SKIP here;
PHONEREADY28 PASS rc0 here (newly listed, script appeared in-flight prerun→turn);
SHAFIX79 PASS rc0 here (newly listed; subject hangsynth120 disposition TRANSIENT-RACE above);
PUSH223 ABSENT-SKIP HEALTH160, PASS rc0 here; PUSH224 ABSENT-SKIP here (newly listed);
excluded obsolete exact4 unchanged, not run.

## Harness

- `scripts/test-health161.py` (stdlib): asserts count tokens
  (`PASS: 7`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 5`, `TOTAL: 13`), HEAD SHAs
  (`b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f`,
  `e4a84422b318396791844ca5145c050a64f6d06d`,
  `48d610439d81755b8c3f5e5fc09e04e59b72aecb`,
  `ef72667ca6c1926331402b69b3ece30be2c56a0f`,
  `2a64f82874cc876a5285328833c4f2f6d7e3f73a`,
  `debe2b90149ce9f3cb9ed2e55775b64c36700bc6`,
  `e276c21e949809d542cccb3b30e7c306f558fbc9`,
  `15978e1ad645d28ea456b66d77dfd1746214739e`),
  `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`, `FAIL harnesses (0): (none)`,
  `FAIL-STATE harnesses (0): (none)`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (5): scripts/test-push224.py, scripts/test-hangsynth122.py, scripts/test-release140.py, scripts/test-assets161.py, scripts/test-status133.py`,
  `PASS6/FAIL1/ABSENT5-push222,push223,release138,assets159,status132`, `PASS7/FAIL0/ABSENT5-push224,hangsynth122,release140,assets161,status133`, `PASS6/FAIL-STATE1-hangsynth120-MISSING/ABSENT5`, `PASS7/ABSENT5-push224,hangsynth122,release140,assets161,status133`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `OVERALL PASS (0 fail)`,
  `RESULT PASS`,
  `PASS remote-eq-HEAD remote=b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f HEAD=b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f COMMIT=b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f`,
  `RESULT passes=134 fails=0 scratch_absent=True`,
  `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`,
  `scripts/test-hangsynth120.py`: TRANSIENT-RACE / in-flight-edit, no edit (SHAFIX53-78 pattern).
  `rc0x2 TRANSIENT-RACE in-flight-edit, no edits`,
  `Decision: rc0×2 now → TRANSIENT-RACE/audit-tail, NO edits to subject harness/audit.`,
  `Traceback count: 0`,
  `MISSING token: 6457 B`, `MISSING token: 7574 B`, `MISSING token: STOCKSESS26-AUDIT.md`, `MISSING token: test-stocksess26.py`, `MISSING token: 12145 B`, `MISSING token: 9574 B`, `MISSING token: 4025 B`, `MISSING token: PITGATE22-AUDIT.md`, `MISSING token: test-pitgate22.py`, `MISSING token: RELEASE132-AUDIT.md`, `MISSING token: RELEASE131-AUDIT.md`, `MISSING token: RELEASE129-AUDIT.md`,
  `ABSENT-SKIP scripts/test-push224.py absent at turn`,
  `ABSENT-SKIP scripts/test-hangsynth122.py absent at turn`,
  `ABSENT-SKIP scripts/test-release140.py absent at turn`,
  `ABSENT-SKIP scripts/test-assets161.py absent at turn`,
  `ABSENT-SKIP scripts/test-status133.py absent at turn`,
  `seed: flipped count PASS: 7->5 rejected`, `ok   seed: flipped count PASS: 7->5 rejected`, `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`, `PASS`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status133.py`,
  `STATUS133-AUDIT.md`, `scripts/test-release140.py`, `RELEASE140-AUDIT.md`,
  `scripts/test-hangsynth122.py`, `HANGSYNTH122-AUDIT.md`,
  `scripts/test-assets161.py`, `ASSETS161-AUDIT.md`,
  `scripts/test-tmpimage167.py`, `TMPIMAGE167-AUDIT.md`,
  `scripts/test-phoneready28.py`, `PHONEREADY28-AUDIT.md`,
  `scripts/test-shafix79.py`, `SHAFIX79-AUDIT.md`,
  `scripts/test-push223.py`, `PUSH223-AUDIT.md`,
  `scripts/test-push224.py`, `PUSH224-AUDIT.md`,
  `scripts/test-health160.py`, `HEALTH160-AUDIT.md`,
  `scripts/test-health159.py`, `HEALTH159-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-health158.py`, `HEALTH158-AUDIT.md`,
  `scripts/test-push222.py`, `PUSH222-AUDIT.md`,
  `scripts/test-shafix78.py`, `SHAFIX78-AUDIT.md`,
  `scripts/test-hangsynth120.py`, `HANGSYNTH120-AUDIT.md`,
  `scripts/test-release138.py`, `RELEASE138-AUDIT.md`,
  `scripts/test-assets159.py`, `ASSETS159-AUDIT.md`,
  `scripts/test-tmpimage165.py`, `TMPIMAGE165-AUDIT.md`,
  `scripts/test-status132.py`, `STATUS132-AUDIT.md`,
  `scripts/test-pitgate25.py`, `PITGATE25-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health161/` with count token
  flipped (`PASS: 7` → `PASS: 5`) must FAIL rc1
  (`logs/phase-health161-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health161-test-health161.py.log`).

## Cleanup

Scratch `tmp/phase-health161/` removed at lane end, verified absent
(`logs/phase-health161-cleanup.log`).
Deliverables only: `HEALTH161-AUDIT.md`, `scripts/test-health161.py`,
`logs/phase-health161-*.log`.
