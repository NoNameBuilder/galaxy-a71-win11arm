# HEALTH165-AUDIT — harness health snapshot #165 (health164, health163, push227, push228, shafix80, photorec27, hangsynth125, release144, assets166, tmpimage173, status136, safety1; 12 listed, 9 executed PASS listed, 1 executed FAIL listed, 2 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH165 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch
only `tmp/phase-health165/`, removed at end).
Evidence: `logs/phase-health165-*.log`, never staged by this lane.
Counts below are from the single sweep, one run each, no retry.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at endprobe (5225 B, 10706 B, 4930 B, sizes unchanged);
forbidden-name file (short: outcome4) PRESENT 3673 B pre-existing, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push227 executed PASS rc0 with
`PASS remote-eq-HEAD remote=9a483dfe1cec786fc26dc355e25907ff7e03d99b HEAD=9a483dfe1cec786fc26dc355e25907ff7e03d99b COMMIT=9a483dfe1cec786fc26dc355e25907ff7e03d99b`;
push228 ABSENT-SKIP at turn, no lag failure line this sweep.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH165 in-flight state: brief states in-flight
STATUS136/RELEASE144/HANGSYNTH125/ASSETS166/TMPIMAGE173/PHOTOREC27/PUSH227
(HEALTH164 HEAD 178e7745 stable; actual start governs).
HEAD first probe, prerun, all listed turns and endprobe this lane:
`9a483dfe1cec786fc26dc355e25907ff7e03d99b`; no move during listed turns or to endprobe.
ABSENT-SKIP scripts (push228, hangsynth125) absent at turn; endprobe HEAD unchanged (see HEAD section).
PUSH227 script appeared in-flight after first probe: ABSENT at first probe → PRESENT 10671 B at prerun/turn/endprobe; executed once at turn, PASS rc0, no retry.
ASSETS166 script appeared in-flight after prerun: ABSENT at prerun → PRESENT 6239 B at turn/endprobe; executed once at turn, FAIL rc1, no retry.
TMPIMAGE173 script appeared in-flight after prerun: ABSENT at prerun → PRESENT 5307 B at turn/endprobe; executed once at turn, PASS rc0, no retry.
HANGSYNTH125 script appeared in-flight after turn: ABSENT at prerun/turn → PRESENT 21284 B at endprobe; ABSENT-SKIP at turn, not executed, no retry.
PHOTOREC27 script grew in-flight before turn: 7424 B at prerun → 7487 B at turn/endprobe; executed once at turn, PASS rc0, no retry.

## HEAD (start/end)

- HEAD first probe (start): `9a483dfe1cec786fc26dc355e25907ff7e03d99b`
  (`logs/phase-health165-headstart.log`, `logs/phase-health165-prerun.log`).
- HEAD prerun: `9a483dfe1cec786fc26dc355e25907ff7e03d99b`.
- HEAD turns: all 12 listed + substitute at
  `9a483dfe1cec786fc26dc355e25907ff7e03d99b` (HEAD-at-turn in each log).
- HEAD endprobe: `9a483dfe1cec786fc26dc355e25907ff7e03d99b`
  (`logs/phase-health165-endprobe.log`);
  no move first-probe→turns→endprobe this lane.
- HEAD end: `9a483dfe1cec786fc26dc355e25907ff7e03d99b`
  (`logs/phase-health165-end.log`); re-probed after audit/harness write, before seed (see that log for final value if moved after endprobe).
- HEALTH164 noted HEAD `178e77456dd6293acb52d7cb56d6aca2bd24464a` stable first-probe→turns→endprobe→end; HEALTH165 actual start governs (`9a483dfe1cec786fc26dc355e25907ff7e03d99b`).
- Prior HEAD: HEALTH164 start/turns/endprobe/end `178e77456dd6293acb52d7cb56d6aca2bd24464a`;
  HEALTH163 start/turns/endprobe/end `74dc6b17baab25dfb168ef098eaaa00c2b8c5807`;
  HEALTH162 start/turns/endprobe/end `ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8`;
  HEALTH161 start/turns/endprobe/end `b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f`;
  HEALTH160 start/turns/endprobe `e4a84422b318396791844ca5145c050a64f6d06d`, end `48d610439d81755b8c3f5e5fc09e04e59b72aecb`;
  HEALTH159 start/turns/endprobe/end `e4a84422b318396791844ca5145c050a64f6d06d`;
  HEALTH158 turns/endprobe `2a64f82874cc876a5285328833c4f2f6d7e3f73a`, end `ef72667ca6c1926331402b69b3ece30be2c56a0f`;
  HEALTH157 turns/endprobe `debe2b90149ce9f3cb9ed2e55775b64c36700bc6`, end `2a64f82874cc876a5285328833c4f2f6d7e3f73a`;
  HEALTH156 end `debe2b90149ce9f3cb9ed2e55775b64c36700bc6`;
  HEALTH155 end `e276c21e949809d542cccb3b30e7c306f558fbc9`;
  HEALTH154 end `15978e1ad645d28ea456b66d77dfd1746214739e`.
- ABSENT-SKIP: 2 at turn — `scripts/test-push228.py`,
  `scripts/test-hangsynth125.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health165-test-shafix71-substitute.log`).

## Results (13 table rows: 12 listed, 2 ABSENT-SKIP at turn, 1 substitute extra; 11 executed runs; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health164.py | 0 | (none) | logs/phase-health165-test-health164.py.log |
 | scripts/test-health163.py | 0 | (none) | logs/phase-health165-test-health163.py.log |
 | scripts/test-push227.py | 0 | (none) | logs/phase-health165-test-push227.py.log |
 | scripts/test-push228.py | ABSENT-SKIP | (none) | logs/phase-health165-test-push228.py.log |
 | scripts/test-shafix80.py | 0 | (none) | logs/phase-health165-test-shafix80.py.log |
 | scripts/test-photorec27.py | 0 | (none) | logs/phase-health165-test-photorec27.py.log |
 | scripts/test-hangsynth125.py | ABSENT-SKIP | (none) | logs/phase-health165-test-hangsynth125.py.log |
 | scripts/test-release144.py | 0 | (none) | logs/phase-health165-test-release144.py.log |
 | scripts/test-assets166.py | 1 | TOKEN_FAILS ['b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f', 'b0ba53a8', 'b0ba53a', '46899', '52314', '46913'] | logs/phase-health165-test-assets166.py.log |
 | scripts/test-tmpimage173.py | 0 | (none) | logs/phase-health165-test-tmpimage173.py.log |
 | scripts/test-status136.py | 0 | (none) | logs/phase-health165-test-status136.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health165-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health165-test-shafix71-substitute.log |

Per-log overall lines: health164 `PASS`;
health163 `PASS`;
push227 `OVERALL PASS (0 fail)`;
push228 `ABSENT-SKIP scripts/test-push228.py absent at turn`;
shafix80 `PASS`;
photorec27 `OVERALL PASS` (also `RESULT passes=90 fails=0 scratch_absent=True`);
hangsynth125 `ABSENT-SKIP scripts/test-hangsynth125.py absent at turn`;
release144 `RESULT PASS`;
assets166 `RESULT FAIL` with `TOKEN_FAILS ['b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f', 'b0ba53a8', 'b0ba53a', '46899', '52314', '46913']`;
tmpimage173 `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`;
status136 `RESULT PASS`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push remote-eq-HEAD line this sweep: `PASS remote-eq-HEAD remote=9a483dfe1cec786fc26dc355e25907ff7e03d99b HEAD=9a483dfe1cec786fc26dc355e25907ff7e03d99b COMMIT=9a483dfe1cec786fc26dc355e25907ff7e03d99b` (push227 PASS, no lag; class definition verbatim above).

FAIL classification:

- FAIL-STATE: 1 — `scripts/test-assets166.py` rc1 this sweep, one run each, no retry.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push227 remote-eq PASS, push228 ABSENT-SKIP).
- ENV: 0 (no rc 124/timeout), one executed run each, no retry.
- ABSENT: 2 — `scripts/test-push228.py`, `scripts/test-hangsynth125.py` absent at turn.
- `scripts/test-health164.py` — PASS rc0: script PRESENT 5404 B; `HEALTH164-AUDIT.md` PRESENT 21242 B; `PASS`; seed line `ok   seed: flipped count PASS: 8->6 rejected`.
- `scripts/test-health163.py` — PASS rc0: script PRESENT 5540 B; `HEALTH163-AUDIT.md` PRESENT 21359 B; `PASS`; seed line `ok   seed: flipped count PASS: 7->5 rejected`.
- `scripts/test-push227.py` — PASS rc0: script ABSENT at first probe, PRESENT 10671 B at prerun/turn/endprobe (appeared in-flight after first probe, before prerun); `PUSH227-AUDIT.md` ABSENT at first probe, PRESENT 4487 B at endprobe; `OVERALL PASS (0 fail)`; remote line `PASS remote-eq-HEAD remote=9a483dfe1cec786fc26dc355e25907ff7e03d99b HEAD=9a483dfe1cec786fc26dc355e25907ff7e03d99b COMMIT=9a483dfe1cec786fc26dc355e25907ff7e03d99b`.
- `scripts/test-push228.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH228-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix80.py` — PASS rc0: script PRESENT 3409 B; `SHAFIX80-AUDIT.md` PRESENT 7583 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`.
- `scripts/test-photorec27.py` — PASS rc0: script 7424 B at prerun, PRESENT 7487 B at turn/endprobe (grew in-flight before turn); `PHOTOREC27-AUDIT.md` PRESENT 12896 B; `OVERALL PASS`; `RESULT passes=90 fails=0 scratch_absent=True`.
- `scripts/test-hangsynth125.py` — ABSENT-SKIP: script ABSENT at prerun/turn, PRESENT 21284 B at endprobe (appeared in-flight after turn, not executed); `HANGSYNTH125-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-release144.py` — PASS rc0: script PRESENT 14847 B; `RELEASE144-AUDIT.md` PRESENT 27063 B; `RESULT PASS`.
- `scripts/test-assets166.py` — FAIL-STATE rc1: script ABSENT at prerun, PRESENT 6239 B at turn/endprobe (appeared in-flight after prerun, before turn); `ASSETS166-AUDIT.md` PRESENT 19013 B at endprobe (18910 B at headstart, drift during sweep); `RESULT FAIL`; fail asserts verbatim `TOKEN_FAILS ['b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f', 'b0ba53a8', 'b0ba53a', '46899', '52314', '46913']`.
- `scripts/test-tmpimage173.py` — PASS rc0: script ABSENT at prerun, PRESENT 5307 B at turn/endprobe (appeared in-flight after prerun, before turn); `TMPIMAGE173-AUDIT.md` PRESENT 21467 B; `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status136.py` — PASS rc0: script PRESENT 15973 B; `STATUS136-AUDIT.md` PRESENT 48360 B; `RESULT PASS`.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at endprobe (5225 B, 10706 B, 4930 B); forbidden-name PRESENT 3673 B pre-existing, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS136 — in flight per brief, listed here PASS rc0:
  `scripts/test-status136.py` PRESENT 15973 B; `STATUS136-AUDIT.md` PRESENT 48360 B.
- RELEASE144 — in flight per brief, listed here PASS rc0:
  `scripts/test-release144.py` PRESENT 14847 B; `RELEASE144-AUDIT.md` PRESENT 27063 B.
- HANGSYNTH125 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth125.py` ABSENT at turn, PRESENT 21284 B at endprobe (appeared after turn); `HANGSYNTH125-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS166 — in flight per brief, listed here FAIL-STATE rc1:
  `scripts/test-assets166.py` ABSENT at prerun, PRESENT 6239 B at turn/endprobe; `ASSETS166-AUDIT.md` PRESENT 19013 B at endprobe.
- TMPIMAGE173 — in flight per brief, listed here PASS rc0:
  `scripts/test-tmpimage173.py` ABSENT at prerun, PRESENT 5307 B at turn/endprobe; `TMPIMAGE173-AUDIT.md` PRESENT 21467 B.
- PHOTOREC27 — in flight per brief, listed here PASS rc0:
  `scripts/test-photorec27.py` 7424 B at prerun, PRESENT 7487 B at turn/endprobe; `PHOTOREC27-AUDIT.md` PRESENT 12896 B.
- PUSH227 — in flight per brief, listed here PASS rc0:
  `scripts/test-push227.py` ABSENT at first probe, PRESENT 10671 B at prerun/turn/endprobe; `PUSH227-AUDIT.md` PRESENT 4487 B at endprobe; push228 successor ABSENT-SKIP here.

In-flight set per brief: STATUS136/RELEASE144/HANGSYNTH125/ASSETS166/TMPIMAGE173/PHOTOREC27/PUSH227 — state above each (HEALTH164 HEAD 178e7745 stable; HEALTH165 actual start `9a483dfe1cec786fc26dc355e25907ff7e03d99b` governs, stable prerun→turns→endprobe).

## Summary counts

- PASS: 9
- FAIL-STATE: 1
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 2
- TOTAL: 13

TOTAL 13 = 12 listed (9 present executed PASS, 1 present executed FAIL-STATE, 0 TRANSIENT-RACE, 2 ABSENT-SKIP at turn, 0 other)
+ 1 substitute extra row (`scripts/test-shafix71.py` PASS rc0);
11 executed runs, 1 FAIL-STATE among them.
PASS 9 + FAIL-STATE 1 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 2 = 12 listed; TOTAL 13 incl. substitute extra PASS.

FAIL harnesses (1): scripts/test-assets166.py

FAIL-STATE harnesses (1): scripts/test-assets166.py
TRANSIENT-RACE harnesses (0): (none)
ABSENT harnesses (2): scripts/test-push228.py, scripts/test-hangsynth125.py

## Delta vs HEALTH164 (PASS8/ABSENT4-push227,hangsynth125,assets165,status136)

HEALTH164 counts: PASS: 8, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 4, TOTAL: 13. HEALTH165 counts:
PASS: 9, FAIL-STATE: 1, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 2, TOTAL: 13. PASS count 8 → 9, FAIL-STATE 0 → 1,
ABSENT 4 → 2, TOTAL 13 → 13 (both incl. 1 substitute extra PASS).
Prior shorthand verbatim: PASS8/ABSENT4-push227,hangsynth125,assets165,status136
Shorthand: PASS8/ABSENT4-push227,hangsynth125,assets165,status136 HEALTH164 → PASS9/FAIL1/ABSENT2-push228,hangsynth125 HEALTH165.
Compact: PASS8/ABSENT4-push227,hangsynth125,assets165,status136
Compact now: PASS9/FAIL1/ABSENT2-push228,hangsynth125
Compact absent-only prior: PASS8/ABSENT4-push227,hangsynth125,assets165,status136
Compact absent-only now: PASS9/ABSENT2-push228,hangsynth125

Overlap PASS→PASS both sweeps (listed): `test-health163.py`, `test-shafix80.py`, `test-safety1.py` PASS both sweeps; `test-health164.py` is new here (predecessor harness, PASS here).
Successor-slot ABSENT→PASS here: `test-push227.py` ABSENT-SKIP HEALTH164 → PASS rc0 here; `test-status136.py` ABSENT-SKIP HEALTH164 → PASS rc0 here.
Successor-slot ABSENT→FAIL-STATE here: `test-assets165.py` ABSENT-SKIP HEALTH164 → `test-assets166.py` FAIL-STATE rc1 here (slot successor, appeared after prerun).
Successor-slot ABSENT→ABSENT here: `test-hangsynth125.py` ABSENT-SKIP both sweeps (appeared after turn here, endprobe only).
Successor-slot PASS→PASS here: `test-release143.py` PASS HEALTH164 → `test-release144.py` PASS rc0 here (slot successor); `test-tmpimage172.py` PASS HEALTH164 → `test-tmpimage173.py` PASS rc0 here (slot successor, appeared after prerun).
Newly listed PASS here: `test-health164.py` (predecessor harness), `test-push227.py`, `test-photorec27.py`, `test-release144.py`, `test-tmpimage173.py`, `test-status136.py`.
Newly listed FAIL-STATE here: `test-assets166.py`.
Newly listed ABSENT here: `test-push228.py`, `test-hangsynth125.py`.
Not in this run list (in HEALTH164, no claim here): `test-health162.py`,
`test-push226.py`, `test-devsess29.py`,
`test-release143.py`, `test-assets165.py`, `test-tmpimage172.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
Substitute in HEALTH164: `scripts/test-shafix71.py` extra PASS rc0.
Substitute designated here: `scripts/test-shafix71.py` substitute extra
row PASS rc0 (triggered by 2 ABSENT at turn).

In-flight state changes since HEALTH164: HEAD `178e77456dd6293acb52d7cb56d6aca2bd24464a` HEALTH164 stable → `9a483dfe1cec786fc26dc355e25907ff7e03d99b` HEALTH165 start (unchanged prerun→turns→endprobe);
STATUS136 PASS rc0 here (ABSENT-SKIP HEALTH164);
RELEASE144 successor to RELEASE143 PASS HEALTH164, PASS rc0 here;
TMPIMAGE173 successor to TMPIMAGE172 PASS HEALTH164, PASS rc0 here (appeared after prerun);
HANGSYNTH125 ABSENT-SKIP at turn both sweeps (appeared after turn here);
ASSETS166 successor to ASSETS165 ABSENT-SKIP HEALTH164, FAIL-STATE rc1 here (appeared after prerun);
PHOTOREC27 PASS rc0 here (newly listed);
PUSH227 PASS rc0 here (ABSENT-SKIP HEALTH164); PUSH228 ABSENT-SKIP here (newly listed);
excluded obsolete exact4 unchanged, not run.

## Harness

- `scripts/test-health165.py` (stdlib): asserts count tokens
  (`PASS: 9`, `FAIL-STATE: 1`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 2`, `TOTAL: 13`), HEAD SHAs
  (`9a483dfe1cec786fc26dc355e25907ff7e03d99b`,
  `178e77456dd6293acb52d7cb56d6aca2bd24464a`,
  `74dc6b17baab25dfb168ef098eaaa00c2b8c5807`,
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
  `OBSOLETE-BY-DESIGN`, `FAIL harnesses (1): scripts/test-assets166.py`,
  `FAIL-STATE harnesses (1): scripts/test-assets166.py`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (2): scripts/test-push228.py, scripts/test-hangsynth125.py`,
  `PASS8/ABSENT4-push227,hangsynth125,assets165,status136`, `PASS9/FAIL1/ABSENT2-push228,hangsynth125`, `PASS9/ABSENT2-push228,hangsynth125`,
  `PASS8/ABSENT4-push227,hangsynth125,assets165,status136`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `OVERALL PASS (0 fail)`,
  `PASS remote-eq-HEAD remote=9a483dfe1cec786fc26dc355e25907ff7e03d99b HEAD=9a483dfe1cec786fc26dc355e25907ff7e03d99b COMMIT=9a483dfe1cec786fc26dc355e25907ff7e03d99b`,
  `RESULT PASS`,
  `RESULT passes=90 fails=0 scratch_absent=True`,
  `TOKEN_FAILS ['b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f', 'b0ba53a8', 'b0ba53a', '46899', '52314', '46913']`,
  `RESULT FAIL`,
  `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`,
  `Traceback count: 0`,
  `ABSENT-SKIP scripts/test-push228.py absent at turn`,
  `ABSENT-SKIP scripts/test-hangsynth125.py absent at turn`,
  `seed: flipped count PASS: 9->7 rejected`, `ok   seed: flipped count PASS: 9->7 rejected`, `ok   seed: flipped count PASS: 8->6 rejected`, `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`, `ok   seed: flipped count PASS: 7->5 rejected`, `PASS`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status136.py`,
  `STATUS136-AUDIT.md`, `scripts/test-release144.py`, `RELEASE144-AUDIT.md`,
  `scripts/test-hangsynth125.py`, `HANGSYNTH125-AUDIT.md`,
  `scripts/test-assets166.py`, `ASSETS166-AUDIT.md`,
  `scripts/test-tmpimage173.py`, `TMPIMAGE173-AUDIT.md`,
  `scripts/test-photorec27.py`, `PHOTOREC27-AUDIT.md`,
  `scripts/test-push227.py`, `PUSH227-AUDIT.md`,
  `scripts/test-push228.py`, `PUSH228-AUDIT.md`,
  `scripts/test-health164.py`, `HEALTH164-AUDIT.md`,
  `scripts/test-health163.py`, `HEALTH163-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-health162.py`, `HEALTH162-AUDIT.md`,
  `scripts/test-push226.py`, `PUSH226-AUDIT.md`,
  `scripts/test-devsess29.py`, `DEVSESS29-AUDIT.md`,
  `scripts/test-release143.py`, `RELEASE143-AUDIT.md`,
  `scripts/test-assets165.py`, `ASSETS165-AUDIT.md`,
  `scripts/test-tmpimage172.py`, `TMPIMAGE172-AUDIT.md`,
  `scripts/test-shafix80.py`, `SHAFIX80-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health165/` with count token
  flipped (`PASS: 9` → `PASS: 7`) must FAIL rc1
  (`logs/phase-health165-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health165-test-health165.py.log`).

## Cleanup

Scratch `tmp/phase-health165/` removed at lane end, verified absent
(`logs/phase-health165-cleanup.log`).
Deliverables only: `HEALTH165-AUDIT.md`, `scripts/test-health165.py`,
`logs/phase-health165-*.log`.
