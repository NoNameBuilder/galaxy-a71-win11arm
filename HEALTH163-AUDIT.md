# HEALTH163-AUDIT — harness health snapshot #163 (health162, health161, push225, push226, shafix79, stocksess29, hangsynth123, release142, assets163, tmpimage170, status134, safety1; 12 listed, 7 executed PASS listed, 1 executed FAIL listed, 4 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH163 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch
only `tmp/phase-health163/`, removed at end).
Evidence: `logs/phase-health163-*.log`, never staged by this lane.
Counts below are from the single sweep, one run each, no retry.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at endprobe (5225 B, 10706 B, 4930 B, sizes unchanged);
forbidden-name file (short: outcome4) PRESENT 3673 B pre-existing, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: no push harness executed
(push225 and push226 ABSENT-SKIP at turn), no remote-eq-HEAD lag failure
line this sweep.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH163 in-flight state: brief states in-flight
STATUS134/RELEASE142/HANGSYNTH123/ASSETS163/TMPIMAGE170/STOCKSESS29/PUSH225
(HEALTH162 HEAD ec580bf3 stable, HEALTH162 start/turns/endprobe/end
`ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8`; actual start governs).
HEAD first probe, prerun, all listed turns and endprobe this lane:
`74dc6b17baab25dfb168ef098eaaa00c2b8c5807`; no move during listed turns or to endprobe.
ABSENT-SKIP scripts (push225, push226, hangsynth123, assets163) absent at turn; endprobe HEAD unchanged (see HEAD section).
PUSH225 script changed in-flight after its turn (ABSENT at prerun/turn → PRESENT 10476 B at endprobe); not executed, ABSENT-SKIP at turn governs, no retry.
RELEASE142 script changed in-flight after its turn (14878 B at prerun/turn → 14876 B at endprobe); executed once at turn size, FAIL-STATE rc1 below, no retry.

## HEAD (start/end)

- HEAD first probe (start): `74dc6b17baab25dfb168ef098eaaa00c2b8c5807`
  (`logs/phase-health163-headstart.log`, `logs/phase-health163-prerun.log`).
- HEAD prerun: `74dc6b17baab25dfb168ef098eaaa00c2b8c5807`.
- HEAD turns: all 12 listed + substitute at
  `74dc6b17baab25dfb168ef098eaaa00c2b8c5807` (HEAD-at-turn in each log).
- HEAD endprobe: `74dc6b17baab25dfb168ef098eaaa00c2b8c5807`
  (`logs/phase-health163-endprobe.log`);
  no move first-probe→turns→endprobe this lane.
- HEAD end: `74dc6b17baab25dfb168ef098eaaa00c2b8c5807`
  (`logs/phase-health163-end.log`); re-probed after audit/harness write, before seed (see that log for final value if moved after endprobe).
- HEALTH162 noted HEAD `ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8` stable first-probe→turns→endprobe→end; HEALTH163 actual start governs (`74dc6b17baab25dfb168ef098eaaa00c2b8c5807`).
- Prior HEAD: HEALTH162 start/turns/endprobe/end `ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8`;
  HEALTH161 start/turns/endprobe/end `b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f`;
  HEALTH160 start/turns/endprobe `e4a84422b318396791844ca5145c050a64f6d06d`, end `48d610439d81755b8c3f5e5fc09e04e59b72aecb`;
  HEALTH159 start/turns/endprobe/end `e4a84422b318396791844ca5145c050a64f6d06d`;
  HEALTH158 turns/endprobe `2a64f82874cc876a5285328833c4f2f6d7e3f73a`, end `ef72667ca6c1926331402b69b3ece30be2c56a0f`;
  HEALTH157 turns/endprobe `debe2b90149ce9f3cb9ed2e55775b64c36700bc6`, end `2a64f82874cc876a5285328833c4f2f6d7e3f73a`;
  HEALTH156 end `debe2b90149ce9f3cb9ed2e55775b64c36700bc6`;
  HEALTH155 end `e276c21e949809d542cccb3b30e7c306f558fbc9`;
  HEALTH154 end `15978e1ad645d28ea456b66d77dfd1746214739e`.
- ABSENT-SKIP: 4 at turn — `scripts/test-push225.py`,
  `scripts/test-push226.py`, `scripts/test-hangsynth123.py`, `scripts/test-assets163.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health163-test-shafix71-substitute.log`).

## Results (13 table rows: 12 listed, 4 ABSENT-SKIP at turn, 1 substitute extra; 9 executed runs; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health162.py | 0 | (none) | logs/phase-health163-test-health162.py.log |
 | scripts/test-health161.py | 0 | (none) | logs/phase-health163-test-health161.py.log |
 | scripts/test-push225.py | ABSENT-SKIP | (none) | logs/phase-health163-test-push225.py.log |
 | scripts/test-push226.py | ABSENT-SKIP | (none) | logs/phase-health163-test-push226.py.log |
 | scripts/test-shafix79.py | 0 | (none) | logs/phase-health163-test-shafix79.py.log |
 | scripts/test-stocksess29.py | 0 | (none) | logs/phase-health163-test-stocksess29.py.log |
 | scripts/test-hangsynth123.py | ABSENT-SKIP | (none) | logs/phase-health163-test-hangsynth123.py.log |
 | scripts/test-release142.py | 1 | FAIL  token 'tmp/phase-release141/' present; FAIL  token 'test-release141' present; FAIL  token 'RELEASE140' present; FAIL  token 'STOCKSESS28' present; FAIL  token 'PHONEREADY28' present | logs/phase-health163-test-release142.py.log |
 | scripts/test-assets163.py | ABSENT-SKIP | (none) | logs/phase-health163-test-assets163.py.log |
 | scripts/test-tmpimage170.py | 0 | (none) | logs/phase-health163-test-tmpimage170.py.log |
 | scripts/test-status134.py | 0 | (none) | logs/phase-health163-test-status134.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health163-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health163-test-shafix71-substitute.log |

Per-log overall lines: health162 `PASS`;
health161 `PASS`;
push225 `ABSENT-SKIP scripts/test-push225.py absent at turn`;
push226 `ABSENT-SKIP scripts/test-push226.py absent at turn`;
shafix79 `PASS`;
stocksess29 `PASS`;
hangsynth123 `ABSENT-SKIP scripts/test-hangsynth123.py absent at turn`;
release142 `RESULT FAIL: 5 checks failed`;
assets163 `ABSENT-SKIP scripts/test-assets163.py absent at turn`;
tmpimage170 `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`;
status134 `RESULT PASS`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push remote-eq-HEAD line this sweep: (none — no push harness executed, push225/push226 ABSENT-SKIP at turn, no lag failure line; class definition verbatim above).

FAIL classification:

- FAIL-STATE: 1 — `scripts/test-release142.py` rc1 this sweep, one run, no retry.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (no push harness executed).
- ENV: 0 (no rc 124/timeout), one executed run each, no retry.
- ABSENT: 4 — `scripts/test-push225.py`, `scripts/test-push226.py`, `scripts/test-hangsynth123.py`, `scripts/test-assets163.py` absent at turn.
- `scripts/test-health162.py` — PASS rc0: script PRESENT 5474 B; `HEALTH162-AUDIT.md` PRESENT 21583 B; `PASS`; seed line `ok   seed: flipped count PASS: 8->6 rejected`.
- `scripts/test-health161.py` — PASS rc0: script PRESENT 5514 B; `HEALTH161-AUDIT.md` PRESENT 21778 B; `PASS`; seed line `ok   seed: flipped count PASS: 7->5 rejected`.
- `scripts/test-push225.py` — ABSENT-SKIP: script ABSENT at prerun/turn, PRESENT 10476 B at endprobe (appeared in-flight after turn, before endprobe); `PUSH225-AUDIT.md` ABSENT at prerun/endprobe; not executed.
- `scripts/test-push226.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH226-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix79.py` — PASS rc0: script PRESENT 3857 B; `SHAFIX79-AUDIT.md` PRESENT 8226 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`.
- `scripts/test-stocksess29.py` — PASS rc0: script PRESENT 10198 B; `STOCKSESS29-AUDIT.md` PRESENT 14054 B; `PASS`; seed lines `ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected`, `ok   seed: flipped CP-PRESENT: NO token rejected`.
- `scripts/test-hangsynth123.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `HANGSYNTH123-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-release142.py` — FAIL-STATE rc1: script PRESENT 14878 B at prerun/turn, 14876 B at endprobe (changed in-flight after turn); `RELEASE142-AUDIT.md` PRESENT 27078 B at prerun/endprobe; `RESULT FAIL: 5 checks failed`; fail asserts verbatim: `FAIL  token 'tmp/phase-release141/' present`, `FAIL  token 'test-release141' present`, `FAIL  token 'RELEASE140' present`, `FAIL  token 'STOCKSESS28' present`, `FAIL  token 'PHONEREADY28' present`.
- `scripts/test-assets163.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `ASSETS163-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-tmpimage170.py` — PASS rc0: script PRESENT 4837 B; `TMPIMAGE170-AUDIT.md` PRESENT 20721 B; `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status134.py` — PASS rc0: script PRESENT 17810 B; `STATUS134-AUDIT.md` PRESENT 47933 B; `RESULT PASS`.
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
  PRESENT at endprobe (5225 B, 10706 B, 4930 B); forbidden-name PRESENT 3673 B pre-existing, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS134 — in flight per brief, listed here PASS rc0:
  `scripts/test-status134.py` PRESENT 17810 B; `STATUS134-AUDIT.md` PRESENT 47933 B at prerun/endprobe.
- RELEASE142 — in flight per brief, listed here FAIL-STATE rc1:
  `scripts/test-release142.py` PRESENT 14878 B at turn, 14876 B at endprobe; `RELEASE142-AUDIT.md` PRESENT 27078 B.
- HANGSYNTH123 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth123.py` ABSENT at turn/endprobe; `HANGSYNTH123-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS163 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets163.py` ABSENT at turn/endprobe; `ASSETS163-AUDIT.md` ABSENT at prerun/endprobe.
- TMPIMAGE170 — in flight per brief, listed here PASS rc0:
  `scripts/test-tmpimage170.py` PRESENT 4837 B; `TMPIMAGE170-AUDIT.md` PRESENT 20721 B.
- STOCKSESS29 — in flight per brief, listed here PASS rc0:
  `scripts/test-stocksess29.py` PRESENT 10198 B; `STOCKSESS29-AUDIT.md` PRESENT 14054 B.
- PUSH225 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push225.py` ABSENT at turn, PRESENT 10476 B at endprobe (appeared after turn); `PUSH225-AUDIT.md` ABSENT at prerun/endprobe; push226 successor ABSENT-SKIP here.

In-flight set per brief: STATUS134/RELEASE142/HANGSYNTH123/ASSETS163/TMPIMAGE170/STOCKSESS29/PUSH225 — state above each (HEALTH162 HEAD ec580bf3 stable; HEALTH163 actual start `74dc6b17baab25dfb168ef098eaaa00c2b8c5807` governs, stable prerun→turns→endprobe).

## Summary counts

- PASS: 7
- FAIL-STATE: 1
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 4
- TOTAL: 13

TOTAL 13 = 12 listed (7 present executed PASS, 1 present executed FAIL-STATE, 0 TRANSIENT-RACE, 4 ABSENT-SKIP at turn, 0 other)
+ 1 substitute extra row (`scripts/test-shafix71.py` PASS rc0);
9 executed runs, 1 FAIL-STATE among them.
PASS 7 + FAIL-STATE 1 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 4 = 12 listed; TOTAL 13 incl. substitute extra PASS.

FAIL harnesses (1): scripts/test-release142.py

FAIL-STATE harnesses (1): scripts/test-release142.py
TRANSIENT-RACE harnesses (0): (none)
ABSENT harnesses (4): scripts/test-push225.py, scripts/test-push226.py, scripts/test-hangsynth123.py, scripts/test-assets163.py

## Delta vs HEALTH162 (PASS8/ABSENT4-push225,assets162,tmpimage169,status134)

HEALTH162 counts: PASS: 8, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 4, TOTAL: 13. HEALTH163 counts:
PASS: 7, FAIL-STATE: 1, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 4, TOTAL: 13. PASS count 8 → 7, FAIL-STATE 0 → 1,
ABSENT 4 → 4, TOTAL 13 → 13 (both incl. 1 substitute extra PASS).
Shorthand: PASS8/FAIL0/ABSENT4-push225,assets162,tmpimage169,status134 HEALTH162 → PASS7/FAIL1/ABSENT4-push225,push226,hangsynth123,assets163 HEALTH163.
Compact: PASS8/FAIL0/ABSENT4-push225,assets162,tmpimage169,status134
Compact now: PASS7/FAIL1/ABSENT4-push225,push226,hangsynth123,assets163
Compact absent-only prior: PASS8/ABSENT4-push225,assets162,tmpimage169,status134
Compact absent-only now: PASS7/ABSENT4-push225,push226,hangsynth123,assets163

Overlap PASS→PASS both sweeps (listed): `test-health161.py`, `test-shafix79.py`, `test-safety1.py` PASS both sweeps; `test-health162.py` is new here (predecessor harness, PASS here).
Successor-slot ABSENT→PASS here: `test-status134.py` ABSENT-SKIP HEALTH162 → PASS rc0 here; `test-tmpimage169.py` ABSENT-SKIP HEALTH162 → `test-tmpimage170.py` PASS rc0 here (slot successor).
Successor-slot ABSENT→ABSENT here: `test-assets162.py` ABSENT-SKIP HEALTH162 → `test-assets163.py` ABSENT-SKIP here (slot successor); `test-push225.py` ABSENT-SKIP HEALTH162 → ABSENT-SKIP here (script appeared after turn, at endprobe).
Successor-slot PASS→FAIL-STATE here: `test-release141.py` PASS HEALTH162 → `test-release142.py` FAIL-STATE rc1 here (slot successor, 5 fail asserts verbatim above).
Successor-slot PASS→ABSENT here: `test-hangsynth122.py` PASS HEALTH162 → `test-hangsynth123.py` ABSENT-SKIP here (slot successor).
Newly listed PASS here: `test-health162.py` (predecessor harness), `test-stocksess29.py`.
Newly listed FAIL-STATE here: `test-release142.py`.
Newly listed ABSENT here: `test-push226.py`, `test-hangsynth123.py`, `test-assets163.py` (`test-push225.py` ABSENT-SKIP in both sweeps).
Not in this run list (in HEALTH162, no claim here): `test-health160.py`,
`test-push224.py`, `test-stockready31.py`,
`test-hangsynth122.py`, `test-release141.py`, `test-assets162.py`, `test-tmpimage169.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
Substitute in HEALTH162: `scripts/test-shafix71.py` extra PASS rc0.
Substitute designated here: `scripts/test-shafix71.py` substitute extra
row PASS rc0 (triggered by 4 ABSENT at turn).

In-flight state changes since HEALTH162: HEAD `ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8` HEALTH162 stable → `74dc6b17baab25dfb168ef098eaaa00c2b8c5807` HEALTH163 start (unchanged prerun→turns→endprobe);
STATUS134 ABSENT-SKIP HEALTH162, PASS rc0 here;
RELEASE142 successor to RELEASE141 PASS HEALTH162, FAIL-STATE rc1 here;
TMPIMAGE170 successor to TMPIMAGE169 ABSENT-SKIP HEALTH162, PASS rc0 here;
HANGSYNTH123 successor to HANGSYNTH122 PASS HEALTH162, ABSENT-SKIP here;
ASSETS163 successor to ASSETS162 ABSENT-SKIP HEALTH162, ABSENT-SKIP here;
STOCKSESS29 PASS rc0 here (newly listed);
SHAFIX79 PASS rc0 both sweeps;
PUSH225 ABSENT-SKIP both sweeps (appeared after turn here); PUSH226 ABSENT-SKIP here (newly listed);
excluded obsolete exact4 unchanged, not run.

## Harness

- `scripts/test-health163.py` (stdlib): asserts count tokens
  (`PASS: 7`, `FAIL-STATE: 1`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 4`, `TOTAL: 13`), HEAD SHAs
  (`74dc6b17baab25dfb168ef098eaaa00c2b8c5807`,
  `ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8`,
  `b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f`,
  `e4a84422b318396791844ca5145c050a64f6d06d`,
  `48d610439d81755b8c3f5e5fc09e04e59b72aecb`,
  `ef72667ca6c1926331402b69b3ece30be2c56a0f`,
  `2a64f82874cc876a5285328833c4f2f6d7e3f73a`,
  `debe2b90149ce9f3cb9ed2e55775b64c36700bc6`,
  `e276c21e949809d542cccb3b30e7c306f558fbc9`,
  `15978e1ad645d28ea456b66d77dfd1746214739e`),
  `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`, `FAIL harnesses (1): scripts/test-release142.py`,
  `FAIL-STATE harnesses (1): scripts/test-release142.py`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (4): scripts/test-push225.py, scripts/test-push226.py, scripts/test-hangsynth123.py, scripts/test-assets163.py`,
  `PASS8/FAIL0/ABSENT4-push225,assets162,tmpimage169,status134`, `PASS7/FAIL1/ABSENT4-push225,push226,hangsynth123,assets163`, `PASS8/ABSENT4-push225,assets162,tmpimage169,status134`, `PASS7/ABSENT4-push225,push226,hangsynth123,assets163`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT FAIL: 5 checks failed`,
  `FAIL  token 'tmp/phase-release141/' present`, `FAIL  token 'test-release141' present`, `FAIL  token 'RELEASE140' present`, `FAIL  token 'STOCKSESS28' present`, `FAIL  token 'PHONEREADY28' present`,
  `RESULT PASS`,
  `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`,
  `scripts/test-hangsynth120.py`: TRANSIENT-RACE / in-flight-edit, no edit (SHAFIX53-78 pattern).
  `rc0x2 TRANSIENT-RACE in-flight-edit, no edits`,
  `Decision: rc0×2 now → TRANSIENT-RACE/audit-tail, NO edits to subject harness/audit.`,
  `Traceback count: 0`,
  `MISSING token: 6457 B`, `MISSING token: 7574 B`, `MISSING token: STOCKSESS26-AUDIT.md`, `MISSING token: test-stocksess26.py`, `MISSING token: 12145 B`, `MISSING token: 9574 B`, `MISSING token: 4025 B`, `MISSING token: PITGATE22-AUDIT.md`, `MISSING token: test-pitgate22.py`, `MISSING token: RELEASE132-AUDIT.md`, `MISSING token: RELEASE131-AUDIT.md`, `MISSING token: RELEASE129-AUDIT.md`,
  `ABSENT-SKIP scripts/test-push225.py absent at turn`,
  `ABSENT-SKIP scripts/test-push226.py absent at turn`,
  `ABSENT-SKIP scripts/test-hangsynth123.py absent at turn`,
  `ABSENT-SKIP scripts/test-assets163.py absent at turn`,
  `seed: flipped count PASS: 7->5 rejected`, `ok   seed: flipped count PASS: 7->5 rejected`, `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`, `ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected`, `ok   seed: flipped CP-PRESENT: NO token rejected`, `PASS`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status134.py`,
  `STATUS134-AUDIT.md`, `scripts/test-release142.py`, `RELEASE142-AUDIT.md`,
  `scripts/test-hangsynth123.py`, `HANGSYNTH123-AUDIT.md`,
  `scripts/test-assets163.py`, `ASSETS163-AUDIT.md`,
  `scripts/test-tmpimage170.py`, `TMPIMAGE170-AUDIT.md`,
  `scripts/test-stocksess29.py`, `STOCKSESS29-AUDIT.md`,
  `scripts/test-shafix79.py`, `SHAFIX79-AUDIT.md`,
  `scripts/test-push225.py`, `PUSH225-AUDIT.md`,
  `scripts/test-push226.py`, `PUSH226-AUDIT.md`,
  `scripts/test-health162.py`, `HEALTH162-AUDIT.md`,
  `scripts/test-health161.py`, `HEALTH161-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-health160.py`, `HEALTH160-AUDIT.md`,
  `scripts/test-push224.py`, `PUSH224-AUDIT.md`,
  `scripts/test-stockready31.py`, `STOCKREADY31-AUDIT.md`,
  `scripts/test-hangsynth122.py`, `HANGSYNTH122-AUDIT.md`,
  `scripts/test-release141.py`, `RELEASE141-AUDIT.md`,
  `scripts/test-assets162.py`, `ASSETS162-AUDIT.md`,
  `scripts/test-tmpimage169.py`, `TMPIMAGE169-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health163/` with count token
  flipped (`PASS: 7` → `PASS: 5`) must FAIL rc1
  (`logs/phase-health163-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health163-test-health163.py.log`).

## Cleanup

Scratch `tmp/phase-health163/` removed at lane end, verified absent
(`logs/phase-health163-cleanup.log`).
Deliverables only: `HEALTH163-AUDIT.md`, `scripts/test-health163.py`,
`logs/phase-health163-*.log`.
