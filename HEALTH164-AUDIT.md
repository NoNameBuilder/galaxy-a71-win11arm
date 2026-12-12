# HEALTH164-AUDIT — harness health snapshot #164 (health163, health162, push226, push227, shafix80, devsess29, hangsynth125, release143, assets165, tmpimage172, status136, safety1; 12 listed, 8 executed PASS listed, 0 executed FAIL listed, 4 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH164 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch
only `tmp/phase-health164/`, removed at end).
Evidence: `logs/phase-health164-*.log`, never staged by this lane.
Counts below are from the single sweep, one run each, no retry.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at endprobe (5225 B, 10706 B, 4930 B, sizes unchanged);
forbidden-name file (short: outcome4) PRESENT 3673 B pre-existing, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push226 executed PASS rc0 with
`PASS remote-eq-HEAD remote=178e77456dd6293acb52d7cb56d6aca2bd24464a HEAD=178e77456dd6293acb52d7cb56d6aca2bd24464a COMMIT=178e77456dd6293acb52d7cb56d6aca2bd24464a`;
push227 ABSENT-SKIP at turn, no lag failure line this sweep.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH164 in-flight state: brief states in-flight
STATUS136/RELEASE143/HANGSYNTH125/ASSETS165/TMPIMAGE172/DEVSESS29/SHAFIX80/PUSH226
(HEALTH163 HEAD 74dc6b17 stable; SHAFIX80 race verdict quoted: rc0x2 TRANSIENT-RACE in-flight, no edits; actual start governs).
HEAD first probe, prerun, all listed turns and endprobe this lane:
`178e77456dd6293acb52d7cb56d6aca2bd24464a`; no move during listed turns or to endprobe.
ABSENT-SKIP scripts (push227, hangsynth125, assets165, status136) absent at turn; endprobe HEAD unchanged (see HEAD section).
TMPIMAGE172 script appeared in-flight after prerun: ABSENT at prerun → PRESENT 5022 B at turn/endprobe; executed once at turn, PASS rc0, no retry.

## HEAD (start/end)

- HEAD first probe (start): `178e77456dd6293acb52d7cb56d6aca2bd24464a`
  (`logs/phase-health164-headstart.log`, `logs/phase-health164-prerun.log`).
- HEAD prerun: `178e77456dd6293acb52d7cb56d6aca2bd24464a`.
- HEAD turns: all 12 listed + substitute at
  `178e77456dd6293acb52d7cb56d6aca2bd24464a` (HEAD-at-turn in each log).
- HEAD endprobe: `178e77456dd6293acb52d7cb56d6aca2bd24464a`
  (`logs/phase-health164-endprobe.log`);
  no move first-probe→turns→endprobe this lane.
- HEAD end: `178e77456dd6293acb52d7cb56d6aca2bd24464a`
  (`logs/phase-health164-end.log`); re-probed after audit/harness write, before seed (see that log for final value if moved after endprobe).
- HEALTH163 noted HEAD `74dc6b17baab25dfb168ef098eaaa00c2b8c5807` stable first-probe→turns→endprobe→end; HEALTH164 actual start governs (`178e77456dd6293acb52d7cb56d6aca2bd24464a`).
- Prior HEAD: HEALTH163 start/turns/endprobe/end `74dc6b17baab25dfb168ef098eaaa00c2b8c5807`;
  HEALTH162 start/turns/endprobe/end `ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8`;
  HEALTH161 start/turns/endprobe/end `b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f`;
  HEALTH160 start/turns/endprobe `e4a84422b318396791844ca5145c050a64f6d06d`, end `48d610439d81755b8c3f5e5fc09e04e59b72aecb`;
  HEALTH159 start/turns/endprobe/end `e4a84422b318396791844ca5145c050a64f6d06d`;
  HEALTH158 turns/endprobe `2a64f82874cc876a5285328833c4f2f6d7e3f73a`, end `ef72667ca6c1926331402b69b3ece30be2c56a0f`;
  HEALTH157 turns/endprobe `debe2b90149ce9f3cb9ed2e55775b64c36700bc6`, end `2a64f82874cc876a5285328833c4f2f6d7e3f73a`;
  HEALTH156 end `debe2b90149ce9f3cb9ed2e55775b64c36700bc6`;
  HEALTH155 end `e276c21e949809d542cccb3b30e7c306f558fbc9`;
  HEALTH154 end `15978e1ad645d28ea456b66d77dfd1746214739e`.
- ABSENT-SKIP: 4 at turn — `scripts/test-push227.py`,
  `scripts/test-hangsynth125.py`, `scripts/test-assets165.py`, `scripts/test-status136.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health164-test-shafix71-substitute.log`).

## Results (13 table rows: 12 listed, 4 ABSENT-SKIP at turn, 1 substitute extra; 9 executed runs; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health163.py | 0 | (none) | logs/phase-health164-test-health163.py.log |
 | scripts/test-health162.py | 0 | (none) | logs/phase-health164-test-health162.py.log |
 | scripts/test-push226.py | 0 | (none) | logs/phase-health164-test-push226.py.log |
 | scripts/test-push227.py | ABSENT-SKIP | (none) | logs/phase-health164-test-push227.py.log |
 | scripts/test-shafix80.py | 0 | (none) | logs/phase-health164-test-shafix80.py.log |
 | scripts/test-devsess29.py | 0 | (none) | logs/phase-health164-test-devsess29.py.log |
 | scripts/test-hangsynth125.py | ABSENT-SKIP | (none) | logs/phase-health164-test-hangsynth125.py.log |
 | scripts/test-release143.py | 0 | (none) | logs/phase-health164-test-release143.py.log |
 | scripts/test-assets165.py | ABSENT-SKIP | (none) | logs/phase-health164-test-assets165.py.log |
 | scripts/test-tmpimage172.py | 0 | (none) | logs/phase-health164-test-tmpimage172.py.log |
 | scripts/test-status136.py | ABSENT-SKIP | (none) | logs/phase-health164-test-status136.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health164-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health164-test-shafix71-substitute.log |

Per-log overall lines: health163 `PASS`;
health162 `PASS`;
push226 `OVERALL PASS (0 fail)`;
push227 `ABSENT-SKIP scripts/test-push227.py absent at turn`;
shafix80 `PASS`;
devsess29 `RESULT PASS: 0 failure(s), 89 checks`;
hangsynth125 `ABSENT-SKIP scripts/test-hangsynth125.py absent at turn`;
release143 `RESULT PASS`;
assets165 `ABSENT-SKIP scripts/test-assets165.py absent at turn`;
tmpimage172 `PASS PHASE_DIRS_EXCL_OWN 33 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 26 STALE_CANDIDATE_COUNT 0 1366644356`;
status136 `ABSENT-SKIP scripts/test-status136.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push remote-eq-HEAD line this sweep: `PASS remote-eq-HEAD remote=178e77456dd6293acb52d7cb56d6aca2bd24464a HEAD=178e77456dd6293acb52d7cb56d6aca2bd24464a COMMIT=178e77456dd6293acb52d7cb56d6aca2bd24464a` (push226 PASS, no lag; class definition verbatim above).

FAIL classification:

- FAIL-STATE: 0 — none rc1 this sweep, one run each, no retry.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push226 remote-eq PASS, push227 ABSENT-SKIP).
- ENV: 0 (no rc 124/timeout), one executed run each, no retry.
- ABSENT: 4 — `scripts/test-push227.py`, `scripts/test-hangsynth125.py`, `scripts/test-assets165.py`, `scripts/test-status136.py` absent at turn.
- `scripts/test-health163.py` — PASS rc0: script PRESENT 5540 B; `HEALTH163-AUDIT.md` PRESENT 21359 B; `PASS`; seed line `ok   seed: flipped count PASS: 7->5 rejected`.
- `scripts/test-health162.py` — PASS rc0: script PRESENT 5474 B; `HEALTH162-AUDIT.md` PRESENT 21583 B; `PASS`; seed line `ok   seed: flipped count PASS: 8->6 rejected`.
- `scripts/test-push226.py` — PASS rc0: script PRESENT 10538 B; `PUSH226-AUDIT.md` PRESENT 4420 B; `OVERALL PASS (0 fail)`; remote line `PASS remote-eq-HEAD remote=178e77456dd6293acb52d7cb56d6aca2bd24464a HEAD=178e77456dd6293acb52d7cb56d6aca2bd24464a COMMIT=178e77456dd6293acb52d7cb56d6aca2bd24464a`.
- `scripts/test-push227.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH227-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix80.py` — PASS rc0: script PRESENT 3409 B; `SHAFIX80-AUDIT.md` PRESENT 7583 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`.
- `scripts/test-devsess29.py` — PASS rc0: script PRESENT 6587 B; `DEVSESS29-AUDIT.md` PRESENT 19081 B; `RESULT PASS: 0 failure(s), 89 checks`.
- `scripts/test-hangsynth125.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `HANGSYNTH125-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-release143.py` — PASS rc0: script PRESENT 14847 B; `RELEASE143-AUDIT.md` PRESENT 27063 B; `RESULT PASS`.
- `scripts/test-assets165.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `ASSETS165-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-tmpimage172.py` — PASS rc0: script ABSENT at prerun, PRESENT 5022 B at turn/endprobe (appeared in-flight after prerun, before turn); `TMPIMAGE172-AUDIT.md` PRESENT 21644 B; `PASS PHASE_DIRS_EXCL_OWN 33 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 26 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status136.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `STATUS136-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

SHAFIX80 disposition (quoted verbatim from `SHAFIX80-AUDIT.md`):
`scripts/test-release142.py`: TRANSIENT-RACE / in-flight-edit, no edit (SHAFIX53-79 pattern).
Brief shorthand verbatim: rc0x2 TRANSIENT-RACE in-flight, no edits.
Decision line verbatim: Decision: rc0×2 now → TRANSIENT-RACE/audit-tail, NO edits to subject harness/audit.
HEALTH163 subject fails verbatim quoted there: `FAIL  token 'tmp/phase-release141/' present`, `FAIL  token 'test-release141' present`, `FAIL  token 'RELEASE140' present`, `FAIL  token 'STOCKSESS28' present`, `FAIL  token 'PHONEREADY28' present`.
HEALTH163 classification verbatim superseded by SHAFIX80 TRANSIENT-RACE above: `FAIL-STATE: 1` — `scripts/test-release142.py` rc1 this sweep (HEALTH163, not this sweep).

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at endprobe (5225 B, 10706 B, 4930 B); forbidden-name PRESENT 3673 B pre-existing, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS136 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status136.py` ABSENT at turn/endprobe; `STATUS136-AUDIT.md` ABSENT at prerun/endprobe.
- RELEASE143 — in flight per brief, listed here PASS rc0:
  `scripts/test-release143.py` PRESENT 14847 B; `RELEASE143-AUDIT.md` PRESENT 27063 B.
- HANGSYNTH125 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth125.py` ABSENT at turn/endprobe; `HANGSYNTH125-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS165 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets165.py` ABSENT at turn/endprobe; `ASSETS165-AUDIT.md` ABSENT at prerun/endprobe.
- TMPIMAGE172 — in flight per brief, listed here PASS rc0:
  `scripts/test-tmpimage172.py` ABSENT at prerun, PRESENT 5022 B at turn/endprobe; `TMPIMAGE172-AUDIT.md` PRESENT 21644 B.
- DEVSESS29 — in flight per brief, listed here PASS rc0:
  `scripts/test-devsess29.py` PRESENT 6587 B; `DEVSESS29-AUDIT.md` PRESENT 19081 B.
- SHAFIX80 — in flight per brief, listed here PASS rc0:
  `scripts/test-shafix80.py` PRESENT 3409 B; `SHAFIX80-AUDIT.md` PRESENT 7583 B; disposition verbatim above (rc0x2 TRANSIENT-RACE in-flight, no edits).
- PUSH226 — in flight per brief, listed here PASS rc0:
  `scripts/test-push226.py` PRESENT 10538 B; `PUSH226-AUDIT.md` PRESENT 4420 B; push227 successor ABSENT-SKIP here.

In-flight set per brief: STATUS136/RELEASE143/HANGSYNTH125/ASSETS165/TMPIMAGE172/DEVSESS29/SHAFIX80/PUSH226 — state above each (HEALTH163 HEAD 74dc6b17 stable; HEALTH164 actual start `178e77456dd6293acb52d7cb56d6aca2bd24464a` governs, stable prerun→turns→endprobe).

## Summary counts

- PASS: 8
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 4
- TOTAL: 13

TOTAL 13 = 12 listed (8 present executed PASS, 0 present executed FAIL-STATE, 0 TRANSIENT-RACE, 4 ABSENT-SKIP at turn, 0 other)
+ 1 substitute extra row (`scripts/test-shafix71.py` PASS rc0);
9 executed runs, 0 FAIL-STATE among them.
PASS 8 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 4 = 12 listed; TOTAL 13 incl. substitute extra PASS.

FAIL harnesses (0): (none)

FAIL-STATE harnesses (0): (none)
TRANSIENT-RACE harnesses (0): (none)
ABSENT harnesses (4): scripts/test-push227.py, scripts/test-hangsynth125.py, scripts/test-assets165.py, scripts/test-status136.py

## Delta vs HEALTH163 (PASS7/FAIL-STATE1-release142/ABSENT4)

HEALTH163 counts: PASS: 7, FAIL-STATE: 1, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 4, TOTAL: 13. HEALTH164 counts:
PASS: 8, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 4, TOTAL: 13. PASS count 7 → 8, FAIL-STATE 1 → 0,
ABSENT 4 → 4, TOTAL 13 → 13 (both incl. 1 substitute extra PASS).
Prior shorthand verbatim: PASS7/FAIL-STATE1-release142/ABSENT4
Shorthand: PASS7/FAIL1/ABSENT4-push225,push226,hangsynth123,assets163 HEALTH163 → PASS8/FAIL0/ABSENT4-push227,hangsynth125,assets165,status136 HEALTH164.
Compact: PASS7/FAIL1/ABSENT4-push225,push226,hangsynth123,assets163
Compact now: PASS8/FAIL0/ABSENT4-push227,hangsynth125,assets165,status136
Compact absent-only prior: PASS7/ABSENT4-push225,push226,hangsynth123,assets163
Compact absent-only now: PASS8/ABSENT4-push227,hangsynth125,assets165,status136

Overlap PASS→PASS both sweeps (listed): `test-health162.py`, `test-safety1.py` PASS both sweeps; `test-health163.py` is new here (predecessor harness, PASS here).
Successor-slot ABSENT→PASS here: `test-push226.py` ABSENT-SKIP HEALTH163 → PASS rc0 here; `test-tmpimage170.py` PASS HEALTH163 → `test-tmpimage172.py` PASS rc0 here (slot successor, appeared after prerun).
Successor-slot ABSENT→ABSENT here: `test-assets163.py` ABSENT-SKIP HEALTH163 → `test-assets165.py` ABSENT-SKIP here (slot successor); `test-hangsynth123.py` ABSENT-SKIP HEALTH163 → `test-hangsynth125.py` ABSENT-SKIP here (slot successor).
Successor-slot FAIL-STATE→PASS here: `test-release142.py` FAIL-STATE HEALTH163 → `test-release143.py` PASS rc0 here (slot successor); SHAFIX80 disposition verbatim above: `scripts/test-release142.py`: TRANSIENT-RACE / in-flight-edit, no edit (SHAFIX53-79 pattern).; rc0x2 TRANSIENT-RACE in-flight, no edits.
Successor-slot PASS→ABSENT here: `test-status134.py` PASS HEALTH163 → `test-status136.py` ABSENT-SKIP here (slot successor).
Newly listed PASS here: `test-health163.py` (predecessor harness), `test-shafix80.py`, `test-devsess29.py`, `test-push226.py`, `test-release143.py`, `test-tmpimage172.py`.
Newly listed FAIL-STATE here: (none)
Newly listed ABSENT here: `test-push227.py`, `test-hangsynth125.py`, `test-assets165.py`, `test-status136.py`.
Not in this run list (in HEALTH163, no claim here): `test-health161.py`,
`test-push225.py`, `test-shafix79.py`, `test-stocksess29.py`,
`test-hangsynth123.py`, `test-release142.py`, `test-assets163.py`, `test-tmpimage170.py`, `test-status134.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
Substitute in HEALTH163: `scripts/test-shafix71.py` extra PASS rc0.
Substitute designated here: `scripts/test-shafix71.py` substitute extra
row PASS rc0 (triggered by 4 ABSENT at turn).

In-flight state changes since HEALTH163: HEAD `74dc6b17baab25dfb168ef098eaaa00c2b8c5807` HEALTH163 stable → `178e77456dd6293acb52d7cb56d6aca2bd24464a` HEALTH164 start (unchanged prerun→turns→endprobe);
STATUS136 successor to STATUS134 PASS HEALTH163, ABSENT-SKIP here;
RELEASE143 successor to RELEASE142 FAIL-STATE HEALTH163, PASS rc0 here;
TMPIMAGE172 successor to TMPIMAGE170 PASS HEALTH163, PASS rc0 here (appeared after prerun);
HANGSYNTH125 successor to HANGSYNTH123 ABSENT-SKIP HEALTH163, ABSENT-SKIP here;
ASSETS165 successor to ASSETS163 ABSENT-SKIP HEALTH163, ABSENT-SKIP here;
DEVSESS29 PASS rc0 here (newly listed);
SHAFIX80 PASS rc0 here (newly listed; disposition verbatim above);
PUSH226 PASS rc0 here (ABSENT-SKIP HEALTH163); PUSH227 ABSENT-SKIP here (newly listed);
excluded obsolete exact4 unchanged, not run.

## Harness

- `scripts/test-health164.py` (stdlib): asserts count tokens
  (`PASS: 8`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 4`, `TOTAL: 13`), HEAD SHAs
  (`178e77456dd6293acb52d7cb56d6aca2bd24464a`,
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
  `OBSOLETE-BY-DESIGN`, `FAIL harnesses (0): (none)`,
  `FAIL-STATE harnesses (0): (none)`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (4): scripts/test-push227.py, scripts/test-hangsynth125.py, scripts/test-assets165.py, scripts/test-status136.py`,
  `PASS7/FAIL1/ABSENT4-push225,push226,hangsynth123,assets163`, `PASS8/FAIL0/ABSENT4-push227,hangsynth125,assets165,status136`, `PASS7/ABSENT4-push225,push226,hangsynth123,assets163`, `PASS8/ABSENT4-push227,hangsynth125,assets165,status136`,
  `PASS7/FAIL-STATE1-release142/ABSENT4`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS: 0 failure(s), 89 checks`,
  `OVERALL PASS (0 fail)`,
  `PASS remote-eq-HEAD remote=178e77456dd6293acb52d7cb56d6aca2bd24464a HEAD=178e77456dd6293acb52d7cb56d6aca2bd24464a COMMIT=178e77456dd6293acb52d7cb56d6aca2bd24464a`,
  `RESULT PASS`,
  `PASS PHASE_DIRS_EXCL_OWN 33 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 26 STALE_CANDIDATE_COUNT 0 1366644356`,
  `scripts/test-release142.py`: TRANSIENT-RACE / in-flight-edit, no edit (SHAFIX53-79 pattern).
  `rc0x2 TRANSIENT-RACE in-flight, no edits`,
  `Decision: rc0×2 now → TRANSIENT-RACE/audit-tail, NO edits to subject harness/audit.`,
  `Traceback count: 0`,
  `FAIL  token 'tmp/phase-release141/' present`, `FAIL  token 'test-release141' present`, `FAIL  token 'RELEASE140' present`, `FAIL  token 'STOCKSESS28' present`, `FAIL  token 'PHONEREADY28' present`,
  `ABSENT-SKIP scripts/test-push227.py absent at turn`,
  `ABSENT-SKIP scripts/test-hangsynth125.py absent at turn`,
  `ABSENT-SKIP scripts/test-assets165.py absent at turn`,
  `ABSENT-SKIP scripts/test-status136.py absent at turn`,
  `seed: flipped count PASS: 8->6 rejected`, `ok   seed: flipped count PASS: 8->6 rejected`, `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`, `ok   seed: flipped count PASS: 7->5 rejected`, `PASS`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status136.py`,
  `STATUS136-AUDIT.md`, `scripts/test-release143.py`, `RELEASE143-AUDIT.md`,
  `scripts/test-hangsynth125.py`, `HANGSYNTH125-AUDIT.md`,
  `scripts/test-assets165.py`, `ASSETS165-AUDIT.md`,
  `scripts/test-tmpimage172.py`, `TMPIMAGE172-AUDIT.md`,
  `scripts/test-devsess29.py`, `DEVSESS29-AUDIT.md`,
  `scripts/test-shafix80.py`, `SHAFIX80-AUDIT.md`,
  `scripts/test-push226.py`, `PUSH226-AUDIT.md`,
  `scripts/test-push227.py`, `PUSH227-AUDIT.md`,
  `scripts/test-health163.py`, `HEALTH163-AUDIT.md`,
  `scripts/test-health162.py`, `HEALTH162-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-health161.py`, `HEALTH161-AUDIT.md`,
  `scripts/test-push225.py`, `PUSH225-AUDIT.md`,
  `scripts/test-shafix79.py`, `SHAFIX79-AUDIT.md`,
  `scripts/test-stocksess29.py`, `STOCKSESS29-AUDIT.md`,
  `scripts/test-hangsynth123.py`, `HANGSYNTH123-AUDIT.md`,
  `scripts/test-release142.py`, `RELEASE142-AUDIT.md`,
  `scripts/test-assets163.py`, `ASSETS163-AUDIT.md`,
  `scripts/test-tmpimage170.py`, `TMPIMAGE170-AUDIT.md`,
  `scripts/test-status134.py`, `STATUS134-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health164/` with count token
  flipped (`PASS: 8` → `PASS: 6`) must FAIL rc1
  (`logs/phase-health164-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health164-test-health164.py.log`).

## Cleanup

Scratch `tmp/phase-health164/` removed at lane end, verified absent
(`logs/phase-health164-cleanup.log`).
Deliverables only: `HEALTH164-AUDIT.md`, `scripts/test-health164.py`,
`logs/phase-health164-*.log`.
