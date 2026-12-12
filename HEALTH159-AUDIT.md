# HEALTH159-AUDIT — harness health snapshot #159 (health158, health157, push221, push222, shafix78, stocksess28, hangsynth120, release137, assets158, tmpimage164, status132, safety1; 12 listed, 8 executed PASS listed, 0 executed FAIL listed, 4 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH159 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch
only `tmp/phase-health159/`, removed at end).
Evidence: `logs/phase-health159-*.log`, never staged by this lane.
Counts below are from the single sweep, one run each, no retry.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at end probe (5225 B, 10706 B, 4930 B, sizes unchanged);
forbidden-name file (short: outcome4) PRESENT 3673 B pre-existing, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push221 executed PASS rc0 with
`PASS remote-eq-HEAD remote=e4a84422b318396791844ca5145c050a64f6d06d HEAD=e4a84422b318396791844ca5145c050a64f6d06d COMMIT=e4a84422b318396791844ca5145c050a64f6d06d`;
push222 ABSENT-SKIP at turn.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH159 in-flight state: brief states in-flight
STATUS132/RELEASE137/HANGSYNTH120/ASSETS158/TMPIMAGE164/STOCKSESS28/SHAFIX78/PUSH221
(HEALTH158 HEAD start 2a64f82874cc876a5285328833c4f2f6d7e3f73a, end ef72667ca6c1926331402b69b3ece30be2c56a0f moved after endprobe; actual start governs).
HEAD first probe, prerun and all listed turns this lane:
`e4a84422b318396791844ca5145c050a64f6d06d`; no move during listed turns or to endprobe.
ABSENT-SKIP scripts (push222, hangsynth120, assets158, status132) absent at prerun/turn; endprobe HEAD unchanged (see HEAD section).

## HEAD (start/end)

- HEAD first probe (start): `e4a84422b318396791844ca5145c050a64f6d06d`
  (`logs/phase-health159-headstart.log`, `logs/phase-health159-prerun.log`).
- HEAD prerun: `e4a84422b318396791844ca5145c050a64f6d06d`.
- HEAD turns: all 12 listed + substitute at
  `e4a84422b318396791844ca5145c050a64f6d06d` (HEAD-at-turn in each log).
- HEAD endprobe: `e4a84422b318396791844ca5145c050a64f6d06d`
  (`logs/phase-health159-endprobe.log`);
  no move first-probe→turns→endprobe this lane.
- HEAD end: `e4a84422b318396791844ca5145c050a64f6d06d`
  (`logs/phase-health159-end.log`); no move first-probe→turns→endprobe→end this lane (re-probed after audit/harness write, before seed).
- HEALTH158 noted HEAD `2a64f82874cc876a5285328833c4f2f6d7e3f73a` at its start/turns/endprobe, end `ef72667ca6c1926331402b69b3ece30be2c56a0f` moved after endprobe; HEALTH159 actual start governs (`e4a84422b318396791844ca5145c050a64f6d06d`).
- Prior HEAD: HEALTH158 turns/endprobe `2a64f82874cc876a5285328833c4f2f6d7e3f73a`, end `ef72667ca6c1926331402b69b3ece30be2c56a0f`;
  HEALTH157 turns/endprobe `debe2b90149ce9f3cb9ed2e55775b64c36700bc6`, end `2a64f82874cc876a5285328833c4f2f6d7e3f73a`;
  HEALTH156 end `debe2b90149ce9f3cb9ed2e55775b64c36700bc6`;
  HEALTH155 end `e276c21e949809d542cccb3b30e7c306f558fbc9`;
  HEALTH154 end `15978e1ad645d28ea456b66d77dfd1746214739e`.
- ABSENT-SKIP: 4 at turn — `scripts/test-push222.py`,
  `scripts/test-hangsynth120.py`, `scripts/test-assets158.py`, `scripts/test-status132.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health159-test-shafix71-substitute.log`).

## Results (13 table rows: 12 listed, 4 ABSENT-SKIP at turn, 1 substitute extra; 9 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health158.py | 0 | (none) | logs/phase-health159-test-health158.py.log |
| scripts/test-health157.py | 0 | (none) | logs/phase-health159-test-health157.py.log |
| scripts/test-push221.py | 0 | (none) | logs/phase-health159-test-push221.py.log |
| scripts/test-push222.py | ABSENT-SKIP | (none) | logs/phase-health159-test-push222.py.log |
| scripts/test-shafix78.py | 0 | (none) | logs/phase-health159-test-shafix78.py.log |
| scripts/test-stocksess28.py | 0 | (none) | logs/phase-health159-test-stocksess28.py.log |
| scripts/test-hangsynth120.py | ABSENT-SKIP | (none) | logs/phase-health159-test-hangsynth120.py.log |
| scripts/test-release137.py | 0 | (none) | logs/phase-health159-test-release137.py.log |
| scripts/test-assets158.py | ABSENT-SKIP | (none) | logs/phase-health159-test-assets158.py.log |
| scripts/test-tmpimage164.py | 0 | (none) | logs/phase-health159-test-tmpimage164.py.log |
| scripts/test-status132.py | ABSENT-SKIP | (none) | logs/phase-health159-test-status132.py.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health159-test-safety1.py.log |
| scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health159-test-shafix71-substitute.log |

Per-log overall lines: health158 `PASS`;
health157 `PASS`;
push221 `OVERALL PASS (0 fail)`;
push222 `ABSENT-SKIP scripts/test-push222.py absent at turn`;
shafix78 `PASS`;
stocksess28 `PASS`;
hangsynth120 `ABSENT-SKIP scripts/test-hangsynth120.py absent at turn`;
release137 `RESULT PASS`;
assets158 `ABSENT-SKIP scripts/test-assets158.py absent at turn`;
tmpimage164 `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`;
status132 `ABSENT-SKIP scripts/test-status132.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push remote-eq-HEAD line this sweep: `PASS remote-eq-HEAD remote=e4a84422b318396791844ca5145c050a64f6d06d HEAD=e4a84422b318396791844ca5145c050a64f6d06d COMMIT=e4a84422b318396791844ca5145c050a64f6d06d` (push221 PASS, no lag failure); class definition verbatim above.

FAIL classification:

- FAIL-STATE: 0 — no executed rc1 this sweep, one run each, no retry.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push221 remote-eq-HEAD PASS at unchanged HEAD `e4a84422b318396791844ca5145c050a64f6d06d`; push222 ABSENT-SKIP).
- ENV: 0 (no rc 124/timeout), one executed run each, no retry.
- ABSENT: 4 — `scripts/test-push222.py`, `scripts/test-hangsynth120.py`, `scripts/test-assets158.py`, `scripts/test-status132.py` absent at turn.
- `scripts/test-health158.py` — PASS rc0: script PRESENT 4415 B; `HEALTH158-AUDIT.md` PRESENT 19438 B; `PASS`; seed line `ok   seed: flipped count PASS: 8->6 rejected`.
- `scripts/test-health157.py` — PASS rc0: script PRESENT 4098 B; `HEALTH157-AUDIT.md` PRESENT 17738 B; `PASS`; seed line `ok   seed: flipped count PASS: 8->6 rejected`.
- `scripts/test-push221.py` — PASS rc0: script PRESENT 10835 B; `PUSH221-AUDIT.md` PRESENT 4617 B; `OVERALL PASS (0 fail)`; remote line above.
- `scripts/test-push222.py` — ABSENT-SKIP: script ABSENT at prerun/turn; `PUSH222-AUDIT.md` ABSENT at prerun/end probe.
- `scripts/test-shafix78.py` — PASS rc0: script PRESENT 3498 B; `SHAFIX78-AUDIT.md` PRESENT 7284 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`.
- `scripts/test-stocksess28.py` — PASS rc0: script PRESENT 10005 B; `STOCKSESS28-AUDIT.md` PRESENT 13664 B; `PASS`; seed lines `ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected`, `ok   seed: flipped CP-PRESENT: NO token rejected`.
- `scripts/test-hangsynth120.py` — ABSENT-SKIP: script ABSENT at prerun/turn; `HANGSYNTH120-AUDIT.md` ABSENT at prerun/end probe.
- `scripts/test-release137.py` — PASS rc0: script PRESENT 14900 B; `RELEASE137-AUDIT.md` PRESENT 27027 B; `RESULT PASS`.
- `scripts/test-assets158.py` — ABSENT-SKIP: script ABSENT at prerun/turn; `ASSETS158-AUDIT.md` ABSENT at prerun/end probe.
- `scripts/test-tmpimage164.py` — PASS rc0: script PRESENT 7383 B; `TMPIMAGE164-AUDIT.md` PRESENT 23903 B; `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`.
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
- RELEASE137 — in flight per brief, listed here PASS rc0:
  `scripts/test-release137.py` PRESENT 14900 B; `RELEASE137-AUDIT.md` PRESENT 27027 B.
- HANGSYNTH120 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth120.py` ABSENT at turn; `HANGSYNTH120-AUDIT.md` ABSENT at prerun/end probe.
- ASSETS158 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets158.py` ABSENT at turn; `ASSETS158-AUDIT.md` ABSENT at prerun/end probe.
- TMPIMAGE164 — in flight per brief, listed here PASS rc0:
  `scripts/test-tmpimage164.py` PRESENT 7383 B; `TMPIMAGE164-AUDIT.md` PRESENT 23903 B.
- STOCKSESS28 — in flight per brief, listed here PASS rc0:
  `scripts/test-stocksess28.py` PRESENT 10005 B; `STOCKSESS28-AUDIT.md` PRESENT 13664 B.
- SHAFIX78 — in flight per brief, listed here PASS rc0:
  `scripts/test-shafix78.py` PRESENT 3498 B; `SHAFIX78-AUDIT.md` PRESENT 7284 B.
- PUSH221 — in flight per brief, listed here PASS rc0:
  `scripts/test-push221.py` PRESENT 10835 B; `PUSH221-AUDIT.md` PRESENT 4617 B; push222 successor ABSENT-SKIP here.

In-flight set per brief: STATUS132/RELEASE137/HANGSYNTH120/ASSETS158/TMPIMAGE164/STOCKSESS28/SHAFIX78/PUSH221 — state above each (HEALTH158 HEAD start 2a64f82874cc876a5285328833c4f2f6d7e3f73a all turns, end ef72667ca6c1926331402b69b3ece30be2c56a0f moved after endprobe; actual HEALTH159 start `e4a84422b318396791844ca5145c050a64f6d06d` governs, stable prerun→turns→endprobe).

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
ABSENT harnesses (4): scripts/test-push222.py, scripts/test-hangsynth120.py, scripts/test-assets158.py, scripts/test-status132.py

## Delta vs HEALTH158 (PASS8/FAIL-STATE1-assets155-TypeError-set/ABSENT3)

HEALTH158 counts: PASS: 8, FAIL-STATE: 1, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 3, TOTAL: 13. HEALTH159 counts:
PASS: 8, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 4, TOTAL: 13. PASS count 8 → 8, FAIL-STATE 1 → 0,
ABSENT 3 → 4, TOTAL 13 → 13 (both incl. 1 substitute extra PASS).
Shorthand: PASS8/FAIL1/ABSENT3-push220,tmpimage162,status130 HEALTH158 → PASS8/FAIL0/ABSENT4-push222,hangsynth120,assets158,status132 HEALTH159.
Compact: PASS8/ABSENT3-push220,tmpimage162,status130
Compact now: PASS8/ABSENT4-push222,hangsynth120,assets158,status132

Overlap PASS→PASS both sweeps (listed): `test-health157.py`, `test-safety1.py` PASS both sweeps; `test-health158.py` is new here (predecessor harness, PASS here).
Successor-slot ABSENT→PASS here: `test-push220.py` ABSENT-SKIP HEALTH158 → `test-push221.py` PASS rc0 here (slot successor); `test-tmpimage162.py` ABSENT-SKIP HEALTH158 → `test-tmpimage164.py` PASS rc0 here (slot successor).
Successor-slot PASS→PASS here: `test-push219.py` PASS HEALTH158 → `test-push221.py` PASS rc0 here; `test-release134.py` PASS HEALTH158 → `test-release137.py` PASS rc0 here.
Successor-slot FAIL-STATE→ABSENT here: `test-assets155.py` FAIL-STATE HEALTH158 (TypeError: cannot use 'set' as a set element (unhashable type: 'set')) → `test-assets158.py` ABSENT-SKIP here; SHAFIX78 disposition TRANSIENT-RACE / in-flight-edit quoted above.
Successor-slot ABSENT→ABSENT here: `test-status130.py` ABSENT-SKIP HEALTH158 → `test-status132.py` ABSENT-SKIP here.
Newly listed PASS here: `test-health158.py` (predecessor harness), `test-shafix78.py`, `test-stocksess28.py`, `test-release137.py`, `test-tmpimage164.py`.
Newly listed FAIL-STATE here: (none).
Newly listed ABSENT here: `test-push222.py`, `test-hangsynth120.py`, `test-assets158.py`, `test-status132.py`.
Not in this run list (in HEALTH158, no claim here): `test-health156.py`,
`test-push219.py`, `test-push220.py`, `test-shafix77.py`, `test-photorec25.py`,
`test-hangsynth118.py`, `test-release134.py`, `test-assets155.py`,
`test-tmpimage162.py`, `test-status130.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
Substitute in HEALTH158: `scripts/test-shafix71.py` extra PASS rc0.
Substitute designated here: `scripts/test-shafix71.py` substitute extra
row PASS rc0 (triggered by 4 ABSENT at turn).

In-flight state changes since HEALTH158: HEAD `ef72667ca6c1926331402b69b3ece30be2c56a0f` HEALTH158 end → `e4a84422b318396791844ca5145c050a64f6d06d` HEALTH159 start (actual start governs, no move at start);
STATUS132 successor to STATUS130 ABSENT-SKIP HEALTH158, ABSENT-SKIP here;
RELEASE137 successor to RELEASE134 PASS HEALTH158, PASS rc0 here;
TMPIMAGE164 successor-slot to TMPIMAGE162 ABSENT-SKIP HEALTH158, PASS rc0 here;
HANGSYNTH120 successor to HANGSYNTH118 PASS HEALTH158, ABSENT-SKIP here;
ASSETS158 successor to ASSETS155 FAIL-STATE HEALTH158, ABSENT-SKIP here;
STOCKSESS28 PASS rc0 here (newly listed);
SHAFIX78 PASS rc0 here (newly listed; subject assets155 disposition TRANSIENT-RACE above);
PUSH221 PASS HEALTH158-slot successor PASS rc0 here; PUSH222 ABSENT-SKIP here (newly listed);
excluded obsolete exact4 unchanged, not run.

## Harness

- `scripts/test-health159.py` (stdlib): asserts count tokens
  (`PASS: 8`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 4`, `TOTAL: 13`), HEAD SHAs
  (`e4a84422b318396791844ca5145c050a64f6d06d`,
  `ef72667ca6c1926331402b69b3ece30be2c56a0f`,
  `2a64f82874cc876a5285328833c4f2f6d7e3f73a`,
  `debe2b90149ce9f3cb9ed2e55775b64c36700bc6`,
  `e276c21e949809d542cccb3b30e7c306f558fbc9`,
  `15978e1ad645d28ea456b66d77dfd1746214739e`),
  `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`, `FAIL harnesses (0): (none)`,
  `FAIL-STATE harnesses (0): (none)`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (4): scripts/test-push222.py, scripts/test-hangsynth120.py, scripts/test-assets158.py, scripts/test-status132.py`,
  `PASS8/FAIL1/ABSENT3-push220,tmpimage162,status130`, `PASS8/FAIL0/ABSENT4-push222,hangsynth120,assets158,status132`, `PASS8/ABSENT3-push220,tmpimage162,status130`, `PASS8/ABSENT4-push222,hangsynth120,assets158,status132`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `OVERALL PASS (0 fail)`,
  `RESULT PASS`,
  `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`,
  `RESULT PASS 1116/1116`,
  `FAIL {name} in audit :: missing {tok!r}`,
  `FAIL tmp/{d} PRESENT in audit`,
  `TypeError: cannot use 'set' as a set element (unhashable type: 'set')`,
  `Traceback count: 0`,
  `PASS remote-eq-HEAD remote=e4a84422b318396791844ca5145c050a64f6d06d HEAD=e4a84422b318396791844ca5145c050a64f6d06d COMMIT=e4a84422b318396791844ca5145c050a64f6d06d`,
  `scripts/test-assets155.py`: TRANSIENT-RACE / in-flight-edit, no edit (SHAFIX77 pattern).
  `rc0x2 TRANSIENT-RACE in-flight-edit, no edits`,
  `ABSENT-SKIP scripts/test-push222.py absent at turn`,
  `ABSENT-SKIP scripts/test-hangsynth120.py absent at turn`,
  `ABSENT-SKIP scripts/test-assets158.py absent at turn`,
  `ABSENT-SKIP scripts/test-status132.py absent at turn`,
  `seed: flipped count PASS: 8->6 rejected`, `ok   seed: flipped count PASS: 8->6 rejected`, `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`, `ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected`, `ok   seed: flipped CP-PRESENT: NO token rejected`, `PASS`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status132.py`,
  `STATUS132-AUDIT.md`, `scripts/test-release137.py`, `RELEASE137-AUDIT.md`,
  `scripts/test-hangsynth120.py`, `HANGSYNTH120-AUDIT.md`,
  `scripts/test-assets158.py`, `ASSETS158-AUDIT.md`,
  `scripts/test-tmpimage164.py`, `TMPIMAGE164-AUDIT.md`,
  `scripts/test-stocksess28.py`, `STOCKSESS28-AUDIT.md`,
  `scripts/test-shafix78.py`, `SHAFIX78-AUDIT.md`,
  `scripts/test-push221.py`, `PUSH221-AUDIT.md`,
  `scripts/test-push222.py`, `PUSH222-AUDIT.md`,
  `scripts/test-health158.py`, `HEALTH158-AUDIT.md`,
  `scripts/test-health157.py`, `HEALTH157-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-assets155.py`, `ASSETS155-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health159/` with count token
  flipped (`PASS: 8` → `PASS: 6`) must FAIL rc1
  (`logs/phase-health159-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health159-test-health159.py.log`).

## Cleanup

Scratch `tmp/phase-health159/` removed at lane end, verified absent
(`logs/phase-health159-cleanup.log`).
Deliverables only: `HEALTH159-AUDIT.md`, `scripts/test-health159.py`,
`logs/phase-health159-*.log`.
