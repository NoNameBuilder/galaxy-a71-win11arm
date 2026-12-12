# HEALTH162-AUDIT — harness health snapshot #162 (health161, health160, push224, push225, shafix79, stockready31, hangsynth122, release141, assets162, tmpimage169, status134, safety1; 12 listed, 8 executed PASS listed, 0 executed FAIL listed, 4 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH162 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch
only `tmp/phase-health162/`, removed at end).
Evidence: `logs/phase-health162-*.log`, never staged by this lane.
Counts below are from the single sweep, one run each, no retry.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at endprobe (5225 B, 10706 B, 4930 B, sizes unchanged);
forbidden-name file (short: outcome4) PRESENT 3673 B pre-existing, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push224 PASS remote-eq-HEAD at
unchanged HEAD, push225 ABSENT-SKIP at turn, no lag failure line this sweep.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH162 in-flight state: brief states in-flight
STATUS134/RELEASE141/HANGSYNTH122/ASSETS162/TMPIMAGE169/STOCKREADY31/PUSH224
(HEALTH161 HEAD b0ba53a8 stable, HEALTH161 start/turns/endprobe/end
`b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f`; actual start governs).
HEAD first probe, prerun, all listed turns and endprobe this lane:
`ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8`; no move during listed turns or to endprobe.
ABSENT-SKIP scripts (push225, assets162, tmpimage169, status134) absent at turn; endprobe HEAD unchanged (see HEAD section).
PUSH224 and RELEASE141 scripts changed in-flight between prerun and turn (ABSENT at prerun → PRESENT at turn/endprobe: push224 10658 B, release141 14881 B); executed once as present at turn, PASS rc0 below, no retry.
STOCKREADY31 script changed in-flight between prerun and turn (9782 B at prerun → 9841 B at turn/endprobe, audit 10522 B → 10647 B); executed once at turn size, PASS rc0 below, no retry.

## HEAD (start/end)

- HEAD first probe (start): `ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8`
  (`logs/phase-health162-headstart.log`, `logs/phase-health162-prerun.log`).
- HEAD prerun: `ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8`.
- HEAD turns: all 12 listed + substitute at
  `ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8` (HEAD-at-turn in each log).
- HEAD endprobe: `ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8`
  (`logs/phase-health162-endprobe.log`);
  no move first-probe→turns→endprobe this lane.
- HEAD end: `ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8`
  (`logs/phase-health162-end.log`); re-probed after audit/harness write, before seed (see that log for final value if moved after endprobe).
- HEALTH161 noted HEAD `b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f` stable first-probe→turns→endprobe→end; HEALTH162 actual start governs (`ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8`).
- Prior HEAD: HEALTH161 start/turns/endprobe/end `b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f`;
  HEALTH160 start/turns/endprobe `e4a84422b318396791844ca5145c050a64f6d06d`, end `48d610439d81755b8c3f5e5fc09e04e59b72aecb`;
  HEALTH159 start/turns/endprobe/end `e4a84422b318396791844ca5145c050a64f6d06d`;
  HEALTH158 turns/endprobe `2a64f82874cc876a5285328833c4f2f6d7e3f73a`, end `ef72667ca6c1926331402b69b3ece30be2c56a0f`;
  HEALTH157 turns/endprobe `debe2b90149ce9f3cb9ed2e55775b64c36700bc6`, end `2a64f82874cc876a5285328833c4f2f6d7e3f73a`;
  HEALTH156 end `debe2b90149ce9f3cb9ed2e55775b64c36700bc6`;
  HEALTH155 end `e276c21e949809d542cccb3b30e7c306f558fbc9`;
  HEALTH154 end `15978e1ad645d28ea456b66d77dfd1746214739e`.
- ABSENT-SKIP: 4 at turn — `scripts/test-push225.py`,
  `scripts/test-assets162.py`, `scripts/test-tmpimage169.py`, `scripts/test-status134.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health162-test-shafix71-substitute.log`).

## Results (13 table rows: 12 listed, 4 ABSENT-SKIP at turn, 1 substitute extra; 9 executed runs; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health161.py | 0 | (none) | logs/phase-health162-test-health161.py.log |
 | scripts/test-health160.py | 0 | (none) | logs/phase-health162-test-health160.py.log |
 | scripts/test-push224.py | 0 | (none) | logs/phase-health162-test-push224.py.log |
 | scripts/test-push225.py | ABSENT-SKIP | (none) | logs/phase-health162-test-push225.py.log |
 | scripts/test-shafix79.py | 0 | (none) | logs/phase-health162-test-shafix79.py.log |
 | scripts/test-stockready31.py | 0 | (none) | logs/phase-health162-test-stockready31.py.log |
 | scripts/test-hangsynth122.py | 0 | (none) | logs/phase-health162-test-hangsynth122.py.log |
 | scripts/test-release141.py | 0 | (none) | logs/phase-health162-test-release141.py.log |
 | scripts/test-assets162.py | ABSENT-SKIP | (none) | logs/phase-health162-test-assets162.py.log |
 | scripts/test-tmpimage169.py | ABSENT-SKIP | (none) | logs/phase-health162-test-tmpimage169.py.log |
 | scripts/test-status134.py | ABSENT-SKIP | (none) | logs/phase-health162-test-status134.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health162-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health162-test-shafix71-substitute.log |

Per-log overall lines: health161 `PASS`;
health160 `PASS`;
push224 `OVERALL PASS (0 fail)`;
push225 `ABSENT-SKIP scripts/test-push225.py absent at turn`;
shafix79 `PASS`;
stockready31 `PASS`;
hangsynth122 `PASS hangsynth122: chain PASS-L5, PITGATE25-folded D122-01 (PITGATE26 absent, DELTA-ROWS 1) gate words flash STOP unchanged, residuals/tree/obsolete confirmed`;
release141 `RESULT PASS`;
assets162 `ABSENT-SKIP scripts/test-assets162.py absent at turn`;
tmpimage169 `ABSENT-SKIP scripts/test-tmpimage169.py absent at turn`;
status134 `ABSENT-SKIP scripts/test-status134.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push remote-eq-HEAD line this sweep: `PASS remote-eq-HEAD remote=ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8 HEAD=ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8 COMMIT=ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8` (push224 PASS, no lag failure); class definition verbatim above.

FAIL classification:

- FAIL-STATE: 0 — no rc1 this sweep, one run each, no retry.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push224 PASS remote-eq-HEAD at unchanged HEAD `ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8`, push225 ABSENT-SKIP).
- ENV: 0 (no rc 124/timeout), one executed run each, no retry.
- ABSENT: 4 — `scripts/test-push225.py`, `scripts/test-assets162.py`, `scripts/test-tmpimage169.py`, `scripts/test-status134.py` absent at turn.
- `scripts/test-health161.py` — PASS rc0: script PRESENT 5514 B; `HEALTH161-AUDIT.md` PRESENT 21778 B; `PASS`; seed line `ok   seed: flipped count PASS: 7->5 rejected`.
- `scripts/test-health160.py` — PASS rc0: script PRESENT 5158 B; `HEALTH160-AUDIT.md` PRESENT 20369 B; `PASS`; seed line `ok   seed: flipped count PASS: 6->4 rejected`.
- `scripts/test-push224.py` — PASS rc0: script ABSENT at prerun, PRESENT 10658 B at turn/endprobe (appeared in-flight between prerun and turn); `PUSH224-AUDIT.md` ABSENT at prerun/endprobe; `OVERALL PASS (0 fail)`; `PASS remote-eq-HEAD remote=ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8 HEAD=ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8 COMMIT=ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8`.
- `scripts/test-push225.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH225-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix79.py` — PASS rc0: script PRESENT 3857 B; `SHAFIX79-AUDIT.md` PRESENT 8226 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`.
- `scripts/test-stockready31.py` — PASS rc0: script PRESENT 9782 B at prerun, 9841 B at turn/endprobe (changed in-flight between prerun and turn); `STOCKREADY31-AUDIT.md` PRESENT 10522 B at prerun, 10647 B at endprobe; `PASS`; seed line `ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected`.
- `scripts/test-hangsynth122.py` — PASS rc0: script PRESENT 16962 B at prerun/turn/endprobe; `HANGSYNTH122-AUDIT.md` ABSENT at prerun/endprobe; `PASS hangsynth122: chain PASS-L5, PITGATE25-folded D122-01 (PITGATE26 absent, DELTA-ROWS 1) gate words flash STOP unchanged, residuals/tree/obsolete confirmed`.
- `scripts/test-release141.py` — PASS rc0: script ABSENT at prerun, PRESENT 14881 B at turn/endprobe (appeared in-flight between prerun and turn); `RELEASE141-AUDIT.md` ABSENT at prerun/endprobe; `RESULT PASS`.
- `scripts/test-assets162.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `ASSETS162-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-tmpimage169.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `TMPIMAGE169-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-status134.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `STATUS134-AUDIT.md` ABSENT at prerun/endprobe.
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
- STATUS134 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status134.py` ABSENT at turn/endprobe; `STATUS134-AUDIT.md` ABSENT at prerun/endprobe.
- RELEASE141 — in flight per brief, listed here PASS rc0:
  `scripts/test-release141.py` ABSENT at prerun, PRESENT 14881 B at turn/endprobe; `RELEASE141-AUDIT.md` ABSENT at prerun/endprobe.
- HANGSYNTH122 — in flight per brief, listed here PASS rc0:
  `scripts/test-hangsynth122.py` PRESENT 16962 B; `HANGSYNTH122-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS162 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets162.py` ABSENT at turn/endprobe; `ASSETS162-AUDIT.md` ABSENT at prerun/endprobe.
- TMPIMAGE169 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-tmpimage169.py` ABSENT at turn/endprobe; `TMPIMAGE169-AUDIT.md` ABSENT at prerun/endprobe.
- STOCKREADY31 — in flight per brief, listed here PASS rc0:
  `scripts/test-stockready31.py` PRESENT 9782 B at prerun, 9841 B at turn/endprobe; `STOCKREADY31-AUDIT.md` PRESENT 10647 B at endprobe.
- PUSH224 — in flight per brief, listed here PASS rc0:
  `scripts/test-push224.py` ABSENT at prerun, PRESENT 10658 B at turn/endprobe; `PUSH224-AUDIT.md` ABSENT at prerun/endprobe; push225 successor ABSENT-SKIP here.

In-flight set per brief: STATUS134/RELEASE141/HANGSYNTH122/ASSETS162/TMPIMAGE169/STOCKREADY31/PUSH224 — state above each (HEALTH161 HEAD b0ba53a8 stable; HEALTH162 actual start `ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8` governs, stable prerun→turns→endprobe).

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
ABSENT harnesses (4): scripts/test-push225.py, scripts/test-assets162.py, scripts/test-tmpimage169.py, scripts/test-status134.py

## Delta vs HEALTH161 (PASS7/ABSENT5-push224,hangsynth122,release140,assets161,status133)

HEALTH161 counts: PASS: 7, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 5, TOTAL: 13. HEALTH162 counts:
PASS: 8, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 4, TOTAL: 13. PASS count 7 → 8, FAIL-STATE 0 → 0,
ABSENT 5 → 4, TOTAL 13 → 13 (both incl. 1 substitute extra PASS).
Shorthand: PASS7/FAIL0/ABSENT5-push224,hangsynth122,release140,assets161,status133 HEALTH161 → PASS8/FAIL0/ABSENT4-push225,assets162,tmpimage169,status134 HEALTH162.
Compact: PASS7/FAIL0/ABSENT5-push224,hangsynth122,release140,assets161,status133
Compact now: PASS8/FAIL0/ABSENT4-push225,assets162,tmpimage169,status134
Compact absent-only prior: PASS7/ABSENT5-push224,hangsynth122,release140,assets161,status133
Compact absent-only now: PASS8/ABSENT4-push225,assets162,tmpimage169,status134

Overlap PASS→PASS both sweeps (listed): `test-health160.py`, `test-shafix79.py`, `test-safety1.py` PASS both sweeps; `test-health161.py` is new here (predecessor harness, PASS here).
Successor-slot PASS→ABSENT here: `test-tmpimage167.py` PASS HEALTH161 → `test-tmpimage169.py` ABSENT-SKIP here (slot successor, via tmpimage168 not listed).
Successor-slot ABSENT→PASS here: `test-push224.py` ABSENT-SKIP HEALTH161 → PASS rc0 here (script appeared in-flight prerun→turn, audit still ABSENT); `test-hangsynth122.py` ABSENT-SKIP HEALTH161 → PASS rc0 here (script PRESENT prerun/turn); `test-release140.py` ABSENT-SKIP HEALTH161 → `test-release141.py` PASS rc0 here (slot successor, script appeared in-flight prerun→turn).
Successor-slot ABSENT→ABSENT here: `test-assets161.py` ABSENT-SKIP HEALTH161 → `test-assets162.py` ABSENT-SKIP here (slot successor); `test-status133.py` ABSENT-SKIP HEALTH161 → `test-status134.py` ABSENT-SKIP here (slot successor).
Newly listed PASS here: `test-health161.py` (predecessor harness), `test-stockready31.py`.
Newly listed FAIL-STATE here: (none).
Newly listed ABSENT here: `test-push225.py`, `test-assets162.py`, `test-tmpimage169.py`, `test-status134.py`.
Not in this run list (in HEALTH161, no claim here): `test-health159.py`,
`test-push223.py`, `test-phoneready28.py`,
`test-release140.py`, `test-assets161.py`, `test-tmpimage167.py`, `test-status133.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
Substitute in HEALTH161: `scripts/test-shafix71.py` extra PASS rc0.
Substitute designated here: `scripts/test-shafix71.py` substitute extra
row PASS rc0 (triggered by 4 ABSENT at turn).

In-flight state changes since HEALTH161: HEAD `b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f` HEALTH161 stable → `ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8` HEALTH162 start (unchanged prerun→turns→endprobe);
STATUS134 successor to STATUS133 ABSENT-SKIP HEALTH161, ABSENT-SKIP here;
RELEASE141 successor to RELEASE140 ABSENT-SKIP HEALTH161, PASS rc0 here (script appeared in-flight);
TMPIMAGE169 successor to TMPIMAGE167 PASS HEALTH161, ABSENT-SKIP here;
HANGSYNTH122 ABSENT-SKIP HEALTH161, PASS rc0 here;
ASSETS162 successor to ASSETS161 ABSENT-SKIP HEALTH161, ABSENT-SKIP here;
STOCKREADY31 PASS rc0 here (newly listed, script size changed in-flight prerun→turn);
SHAFIX79 PASS rc0 both sweeps;
PUSH224 ABSENT-SKIP HEALTH161, PASS rc0 here (script appeared in-flight); PUSH225 ABSENT-SKIP here (newly listed);
excluded obsolete exact4 unchanged, not run.

## Harness

- `scripts/test-health162.py` (stdlib): asserts count tokens
  (`PASS: 8`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 4`, `TOTAL: 13`), HEAD SHAs
  (`ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8`,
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
  `ABSENT harnesses (4): scripts/test-push225.py, scripts/test-assets162.py, scripts/test-tmpimage169.py, scripts/test-status134.py`,
  `PASS7/FAIL0/ABSENT5-push224,hangsynth122,release140,assets161,status133`, `PASS8/FAIL0/ABSENT4-push225,assets162,tmpimage169,status134`, `PASS7/ABSENT5-push224,hangsynth122,release140,assets161,status133`, `PASS8/ABSENT4-push225,assets162,tmpimage169,status134`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `OVERALL PASS (0 fail)`,
  `RESULT PASS`,
  `PASS remote-eq-HEAD remote=ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8 HEAD=ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8 COMMIT=ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8`,
  `PASS hangsynth122: chain PASS-L5, PITGATE25-folded D122-01 (PITGATE26 absent, DELTA-ROWS 1) gate words flash STOP unchanged, residuals/tree/obsolete confirmed`,
  `scripts/test-hangsynth120.py`: TRANSIENT-RACE / in-flight-edit, no edit (SHAFIX53-78 pattern).
  `rc0x2 TRANSIENT-RACE in-flight-edit, no edits`,
  `Decision: rc0×2 now → TRANSIENT-RACE/audit-tail, NO edits to subject harness/audit.`,
  `Traceback count: 0`,
  `MISSING token: 6457 B`, `MISSING token: 7574 B`, `MISSING token: STOCKSESS26-AUDIT.md`, `MISSING token: test-stocksess26.py`, `MISSING token: 12145 B`, `MISSING token: 9574 B`, `MISSING token: 4025 B`, `MISSING token: PITGATE22-AUDIT.md`, `MISSING token: test-pitgate22.py`, `MISSING token: RELEASE132-AUDIT.md`, `MISSING token: RELEASE131-AUDIT.md`, `MISSING token: RELEASE129-AUDIT.md`,
  `ABSENT-SKIP scripts/test-push225.py absent at turn`,
  `ABSENT-SKIP scripts/test-assets162.py absent at turn`,
  `ABSENT-SKIP scripts/test-tmpimage169.py absent at turn`,
  `ABSENT-SKIP scripts/test-status134.py absent at turn`,
  `seed: flipped count PASS: 8->6 rejected`, `ok   seed: flipped count PASS: 8->6 rejected`, `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`, `ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected`, `PASS`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status134.py`,
  `STATUS134-AUDIT.md`, `scripts/test-release141.py`, `RELEASE141-AUDIT.md`,
  `scripts/test-hangsynth122.py`, `HANGSYNTH122-AUDIT.md`,
  `scripts/test-assets162.py`, `ASSETS162-AUDIT.md`,
  `scripts/test-tmpimage169.py`, `TMPIMAGE169-AUDIT.md`,
  `scripts/test-stockready31.py`, `STOCKREADY31-AUDIT.md`,
  `scripts/test-shafix79.py`, `SHAFIX79-AUDIT.md`,
  `scripts/test-push224.py`, `PUSH224-AUDIT.md`,
  `scripts/test-push225.py`, `PUSH225-AUDIT.md`,
  `scripts/test-health161.py`, `HEALTH161-AUDIT.md`,
  `scripts/test-health160.py`, `HEALTH160-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-health159.py`, `HEALTH159-AUDIT.md`,
  `scripts/test-push223.py`, `PUSH223-AUDIT.md`,
  `scripts/test-phoneready28.py`, `PHONEREADY28-AUDIT.md`,
  `scripts/test-hangsynth120.py`, `HANGSYNTH120-AUDIT.md`,
  `scripts/test-release140.py`, `RELEASE140-AUDIT.md`,
  `scripts/test-assets161.py`, `ASSETS161-AUDIT.md`,
  `scripts/test-tmpimage167.py`, `TMPIMAGE167-AUDIT.md`,
  `scripts/test-status133.py`, `STATUS133-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health162/` with count token
  flipped (`PASS: 8` → `PASS: 6`) must FAIL rc1
  (`logs/phase-health162-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health162-test-health162.py.log`).

## Cleanup

Scratch `tmp/phase-health162/` removed at lane end, verified absent
(`logs/phase-health162-cleanup.log`).
Deliverables only: `HEALTH162-AUDIT.md`, `scripts/test-health162.py`,
`logs/phase-health162-*.log`.
