# HEALTH167-AUDIT — harness health snapshot #167 (health166, health165, push230, push231, shafix82, stocksess30, hangsynth127, release147, assets170, tmpimage177, status139, safety1; 12 listed, 9 executed PASS listed, 0 executed FAIL listed, 3 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH167 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch
only `tmp/phase-health167/`, removed at end).
Evidence: `logs/phase-health167-*.log`, never staged by this lane.
Counts below are from the single sweep, one run each, no retry.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at endprobe (5225 B, 10706 B, 4930 B, sizes unchanged);
forbidden-name file (short: outcome4) PRESENT 3673 B pre-existing, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push230 executed PASS rc0 with
`PASS remote-eq-HEAD remote=fb043f043a1b461c2142c02deaaffe4ab57be320 HEAD=fb043f043a1b461c2142c02deaaffe4ab57be320 COMMIT=fb043f043a1b461c2142c02deaaffe4ab57be320`;
push231 ABSENT-SKIP at turn, no lag failure line this sweep.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH167 in-flight state: brief states in-flight
STATUS139/RELEASE147/HANGSYNTH127/ASSETS170/TMPIMAGE177/STOCKSESS30/SHAFIX82/PUSH230
(HEALTH166 HEAD 67187280 stable turns; actual start governs).
SHAFIX82 race verdict quoted: rc0x2 TRANSIENT-RACE audit-tail, no edits
SHAFIX82 disposition verbatim: `Decision: rc0×2 now → TRANSIENT-RACE/audit-tail, NO edits to subject harness/audit.`
SHAFIX82 this sweep PASS rc0 (single run, no retry, no edits here).
HEAD first probe, prerun, all listed turns and endprobe this lane:
`fb043f043a1b461c2142c02deaaffe4ab57be320`; no move during listed turns or to endprobe.
ASSETS170 script appeared in-flight after turn: ABSENT at prerun/turn → PRESENT 7912 B at endprobe; ABSENT-SKIP at turn, not executed, no retry.
STATUS139 script appeared in-flight after turn: ABSENT at prerun/turn → PRESENT 14873 B at endprobe; ABSENT-SKIP at turn, not executed, no retry.

## HEAD (start/end)

- HEAD first probe (start): `fb043f043a1b461c2142c02deaaffe4ab57be320`
  (`logs/phase-health167-headstart.log`, `logs/phase-health167-prerun.log`).
- HEAD prerun: `fb043f043a1b461c2142c02deaaffe4ab57be320`.
- HEAD turns: all 12 listed + substitute at
  `fb043f043a1b461c2142c02deaaffe4ab57be320` (HEAD-at-turn in each log).
- HEAD endprobe: `fb043f043a1b461c2142c02deaaffe4ab57be320`
  (`logs/phase-health167-endprobe.log`);
  no move first-probe→turns→endprobe this lane.
- HEAD end: `0c07af97866a1133a8acaa23a5c8ae37c56579ac`
  (`logs/phase-health167-end.log`); re-probed after audit/harness write, before seed; moved fb043f043a1b461c2142c02deaaffe4ab57be320 → `0c07af97866a1133a8acaa23a5c8ae37c56579ac` after endprobe (push230 commit landed in-flight), turns/endprobe stable at fb043f043a1b461c2142c02deaaffe4ab57be320.
- HEALTH166 noted HEAD `67187280a58b5349dda8b4e67b6e7c73b024ab10` stable first-probe→turns→endprobe→end; HEALTH167 actual start governs (`fb043f043a1b461c2142c02deaaffe4ab57be320`).
- Prior HEAD: HEALTH166 start/turns/endprobe/end `67187280a58b5349dda8b4e67b6e7c73b024ab10`;
  HEALTH165 start/turns/endprobe/end `9a483dfe1cec786fc26dc355e25907ff7e03d99b`;
  HEALTH164 start/turns/endprobe/end `178e77456dd6293acb52d7cb56d6aca2bd24464a`.
- ABSENT-SKIP: 3 at turn — `scripts/test-push231.py`,
  `scripts/test-assets170.py`, `scripts/test-status139.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health167-test-shafix71-substitute.log`).

## Results (13 table rows: 12 listed, 3 ABSENT-SKIP at turn, 1 substitute extra; 10 executed runs; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health166.py | 0 | (none) | logs/phase-health167-test-health166.py.log |
 | scripts/test-health165.py | 0 | (none) | logs/phase-health167-test-health165.py.log |
 | scripts/test-push230.py | 0 | (none) | logs/phase-health167-test-push230.py.log |
 | scripts/test-push231.py | ABSENT-SKIP | (none) | logs/phase-health167-test-push231.py.log |
 | scripts/test-shafix82.py | 0 | (none) | logs/phase-health167-test-shafix82.py.log |
 | scripts/test-stocksess30.py | 0 | (none) | logs/phase-health167-test-stocksess30.py.log |
 | scripts/test-hangsynth127.py | 0 | (none) | logs/phase-health167-test-hangsynth127.py.log |
 | scripts/test-release147.py | 0 | (none) | logs/phase-health167-test-release147.py.log |
 | scripts/test-assets170.py | ABSENT-SKIP | (none) | logs/phase-health167-test-assets170.py.log |
 | scripts/test-tmpimage177.py | 0 | (none) | logs/phase-health167-test-tmpimage177.py.log |
 | scripts/test-status139.py | ABSENT-SKIP | (none) | logs/phase-health167-test-status139.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health167-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health167-test-shafix71-substitute.log |

Per-log overall lines: health166 `PASS`;
health165 `PASS`;
push230 `OVERALL PASS (0 fail)`;
push231 `ABSENT-SKIP scripts/test-push231.py absent at turn`;
shafix82 `PASS`;
stocksess30 `PASS`;
hangsynth127 `PASS hangsynth127: chain PASS-L5, STOCKSESS30-folded D127-01 (STOCKSESS31 absent, DELTA-ROWS 1) closure words flash STOP unchanged, residuals/tree/obsolete confirmed`;
release147 `RESULT PASS`;
assets170 `ABSENT-SKIP scripts/test-assets170.py absent at turn`;
tmpimage177 `PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`;
status139 `ABSENT-SKIP scripts/test-status139.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push remote-eq-HEAD line this sweep: `PASS remote-eq-HEAD remote=fb043f043a1b461c2142c02deaaffe4ab57be320 HEAD=fb043f043a1b461c2142c02deaaffe4ab57be320 COMMIT=fb043f043a1b461c2142c02deaaffe4ab57be320` (push230 PASS, no lag; class definition verbatim above).

FAIL classification:

- FAIL-STATE: 0 — none this sweep, one run each, no retry.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push230 remote-eq PASS, push231 ABSENT-SKIP).
- ENV: 0 (no rc 124/timeout), one executed run each, no retry.
- ABSENT: 3 — `scripts/test-push231.py`, `scripts/test-assets170.py`, `scripts/test-status139.py` absent at turn.
- `scripts/test-health166.py` — PASS rc0: script PRESENT 4422 B; `HEALTH166-AUDIT.md` PRESENT 19860 B at prerun; `PASS`; seed line `ok   seed: flipped count PASS: 7->5 rejected`.
- `scripts/test-health165.py` — PASS rc0: script PRESENT 4718 B; `HEALTH165-AUDIT.md` PRESENT 20610 B; `PASS`; seed line `ok   seed: flipped count PASS: 9->7 rejected`.
- `scripts/test-push230.py` — PASS rc0: script PRESENT 10628 B; `PUSH230-AUDIT.md` PRESENT 4405 B; `OVERALL PASS (0 fail)`; remote line `PASS remote-eq-HEAD remote=fb043f043a1b461c2142c02deaaffe4ab57be320 HEAD=fb043f043a1b461c2142c02deaaffe4ab57be320 COMMIT=fb043f043a1b461c2142c02deaaffe4ab57be320`.
- `scripts/test-push231.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH231-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix82.py` — PASS rc0: script PRESENT 3200 B; `SHAFIX82-AUDIT.md` PRESENT 8113 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`; disposition verbatim `Decision: rc0×2 now → TRANSIENT-RACE/audit-tail, NO edits to subject harness/audit.`
- `scripts/test-stocksess30.py` — PASS rc0: script PRESENT 11336 B; `STOCKSESS30-AUDIT.md` PRESENT 14774 B; `PASS`.
- `scripts/test-hangsynth127.py` — PASS rc0: script PRESENT 11994 B; `HANGSYNTH127-AUDIT.md` ABSENT at prerun/endprobe; `PASS hangsynth127: chain PASS-L5`.
- `scripts/test-release147.py` — PASS rc0: script PRESENT 14974 B; `RELEASE147-AUDIT.md` PRESENT 27835 B; `RESULT PASS`.
- `scripts/test-assets170.py` — ABSENT-SKIP: script ABSENT at prerun/turn, PRESENT 7912 B at endprobe (appeared in-flight after turn, not executed); `ASSETS170-AUDIT.md` ABSENT at prerun, PRESENT 22714 B at endprobe.
- `scripts/test-tmpimage177.py` — PASS rc0: script PRESENT 5785 B; `TMPIMAGE177-AUDIT.md` PRESENT 22352 B; `PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status139.py` — ABSENT-SKIP: script ABSENT at prerun/turn, PRESENT 14873 B at endprobe (appeared in-flight after turn, not executed); `STATUS139-AUDIT.md` ABSENT at prerun, PRESENT 45260 B at endprobe.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at endprobe (5225 B, 10706 B, 4930 B); forbidden-name PRESENT 3673 B pre-existing, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS139 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status139.py` ABSENT at turn, PRESENT 14873 B at endprobe; `STATUS139-AUDIT.md` PRESENT 45260 B at endprobe.
- RELEASE147 — in flight per brief, listed here PASS rc0:
  `scripts/test-release147.py` PRESENT 14974 B; `RELEASE147-AUDIT.md` PRESENT 27835 B.
- HANGSYNTH127 — in flight per brief, listed here PASS rc0:
  `scripts/test-hangsynth127.py` PRESENT 11994 B; `HANGSYNTH127-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS170 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets170.py` ABSENT at turn, PRESENT 7912 B at endprobe; `ASSETS170-AUDIT.md` PRESENT 22714 B at endprobe.
- TMPIMAGE177 — in flight per brief, listed here PASS rc0:
  `scripts/test-tmpimage177.py` PRESENT 5785 B; `TMPIMAGE177-AUDIT.md` PRESENT 22352 B.
- STOCKSESS30 — in flight per brief, listed here PASS rc0:
  `scripts/test-stocksess30.py` PRESENT 11336 B; `STOCKSESS30-AUDIT.md` PRESENT 14774 B.
- SHAFIX82 — in flight per brief, listed here PASS rc0:
  `scripts/test-shafix82.py` PRESENT 3200 B; `SHAFIX82-AUDIT.md` PRESENT 8113 B; race verdict quoted rc0x2 TRANSIENT-RACE audit-tail, no edits; disposition verbatim `Decision: rc0×2 now → TRANSIENT-RACE/audit-tail, NO edits to subject harness/audit.`
- PUSH230 — in flight per brief, listed here PASS rc0:
  `scripts/test-push230.py` PRESENT 10628 B; `PUSH230-AUDIT.md` PRESENT 4405 B; push231 successor ABSENT-SKIP here.

In-flight set per brief: STATUS139/RELEASE147/HANGSYNTH127/ASSETS170/TMPIMAGE177/STOCKSESS30/SHAFIX82/PUSH230 — state above each (HEALTH166 HEAD 67187280 stable turns; HEALTH167 actual start `fb043f043a1b461c2142c02deaaffe4ab57be320` governs, stable prerun→turns→endprobe).

## Summary counts

- PASS: 9
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 3
- TOTAL: 13

TOTAL 13 = 12 listed (9 present executed PASS, 0 present executed FAIL-STATE, 0 TRANSIENT-RACE, 3 ABSENT-SKIP at turn, 0 other)
+ 1 substitute extra row (`scripts/test-shafix71.py` PASS rc0);
10 executed runs, 0 FAIL-STATE among them.
PASS 9 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 3 = 12 listed; TOTAL 13 incl. substitute extra PASS.

FAIL harnesses (0): (none)

FAIL-STATE harnesses (0): (none)
TRANSIENT-RACE harnesses (0): (none)
ABSENT harnesses (3): scripts/test-push231.py, scripts/test-assets170.py, scripts/test-status139.py

## Delta vs HEALTH166 (PASS7/FAIL-STATE1-hangsynth126-MISSING/ABSENT4)

HEALTH166 counts: PASS: 7, FAIL-STATE: 1, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 4, TOTAL: 13. HEALTH167 counts:
PASS: 9, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 3, TOTAL: 13. PASS count 7 → 9, FAIL-STATE 1 → 0,
ABSENT 4 → 3, TOTAL 13 → 13 (both incl. 1 substitute extra PASS).
Prior shorthand verbatim: PASS7/FAIL-STATE1-hangsynth126-MISSING/ABSENT4
Shorthand: PASS7/FAIL-STATE1-hangsynth126-MISSING/ABSENT4 HEALTH166 → PASS9/FAIL-STATE0/ABSENT3-push231,assets170,status139 HEALTH167.
Compact: PASS7/FAIL-STATE1-hangsynth126-MISSING/ABSENT4
Compact now: PASS9/FAIL-STATE0/ABSENT3-push231,assets170,status139
Compact absent-only prior: PASS7/ABSENT4-push229,assets168,tmpimage175,status138
Compact absent-only now: PASS9/ABSENT3-push231,assets170,status139

Overlap PASS→PASS both sweeps (listed slots): `test-health165.py`, `test-safety1.py` PASS both sweeps; `test-health166.py` is new here (predecessor harness, PASS here).
Successor-slot ABSENT→PASS here: `test-tmpimage177.py` PASS rc0 here (successor to TMPIMAGE175 ABSENT HEALTH166, newly listed); `test-hangsynth127.py` FAIL-STATE HEALTH166 slot → PASS rc0 here (slot successor).
Successor-slot changes: `test-push229.py` ABSENT HEALTH166 → `test-push231.py` ABSENT-SKIP here (slot successor); `test-assets168.py` ABSENT HEALTH166 → `test-assets170.py` ABSENT-SKIP here (slot successor, appeared after turn); `test-status138.py` ABSENT HEALTH166 → `test-status139.py` ABSENT-SKIP here (slot successor, appeared after turn).
Newly listed PASS here: `test-health166.py` (predecessor harness), `test-push230.py`, `test-shafix82.py`, `test-stocksess30.py`, `test-hangsynth127.py`, `test-release147.py`, `test-tmpimage177.py`.
Newly listed FAIL-STATE here: (none).
Newly listed ABSENT here: `test-push231.py`, `test-assets170.py`, `test-status139.py`.
Not in this run list (in HEALTH166, no claim here): `test-health164.py`,
`test-push228.py`, `test-push229.py`, `test-stockready32.py`,
`test-hangsynth126.py`, `test-release146.py`, `test-assets168.py`, `test-tmpimage175.py`, `test-status138.py`, `test-shafix81.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
Substitute in HEALTH166: `scripts/test-shafix71.py` extra PASS rc0.
Substitute designated here: `scripts/test-shafix71.py` substitute extra
row PASS rc0 (triggered by 3 ABSENT at turn).

In-flight state changes since HEALTH166: HEAD `67187280a58b5349dda8b4e67b6e7c73b024ab10` HEALTH166 stable → `fb043f043a1b461c2142c02deaaffe4ab57be320` HEALTH167 start (unchanged prerun→turns→endprobe);
STATUS139 ABSENT-SKIP here (successor to STATUS138 ABSENT HEALTH166);
RELEASE147 successor to RELEASE146 PASS HEALTH166, PASS rc0 here;
TMPIMAGE177 successor to TMPIMAGE175 ABSENT HEALTH166, PASS rc0 here;
HANGSYNTH127 successor to HANGSYNTH126 FAIL-STATE HEALTH166, PASS rc0 here;
ASSETS170 successor to ASSETS168 ABSENT HEALTH166, ABSENT-SKIP here (appeared after turn);
STOCKSESS30 PASS rc0 here (newly listed successor slot);
SHAFIX82 PASS rc0 here (successor to SHAFIX81 PASS HEALTH166; race verdict quoted rc0x2 TRANSIENT-RACE audit-tail, no edits);
PUSH230 PASS rc0 here (successor to PUSH228 PASS HEALTH166); PUSH231 ABSENT-SKIP here (newly listed);
excluded obsolete exact4 unchanged, not run.

## Harness

- `scripts/test-health167.py` (stdlib): asserts count tokens
  (`PASS: 9`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 3`, `TOTAL: 13`), HEAD SHAs
  (`fb043f043a1b461c2142c02deaaffe4ab57be320`,
  `67187280a58b5349dda8b4e67b6e7c73b024ab10`,
  `9a483dfe1cec786fc26dc355e25907ff7e03d99b`,
  `178e77456dd6293acb52d7cb56d6aca2bd24464a`),
  `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`, `FAIL harnesses (0): (none)`,
  `FAIL-STATE harnesses (0): (none)`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (3): scripts/test-push231.py, scripts/test-assets170.py, scripts/test-status139.py`,
  `PASS7/FAIL-STATE1-hangsynth126-MISSING/ABSENT4`, `PASS9/FAIL-STATE0/ABSENT3-push231,assets170,status139`, `PASS9/ABSENT3-push231,assets170,status139`,
  `PASS7/ABSENT4-push229,assets168,tmpimage175,status138`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `OVERALL PASS (0 fail)`,
  `PASS remote-eq-HEAD remote=fb043f043a1b461c2142c02deaaffe4ab57be320 HEAD=fb043f043a1b461c2142c02deaaffe4ab57be320 COMMIT=fb043f043a1b461c2142c02deaaffe4ab57be320`,
  `RESULT PASS`,
  `PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`,
  `PASS hangsynth127: chain PASS-L5`,
  `Traceback count: 0`,
  `ABSENT-SKIP scripts/test-push231.py absent at turn`,
  `ABSENT-SKIP scripts/test-assets170.py absent at turn`,
  `ABSENT-SKIP scripts/test-status139.py absent at turn`,
  `rc0x2 TRANSIENT-RACE audit-tail, no edits`,
  `Decision: rc0×2 now → TRANSIENT-RACE/audit-tail, NO edits to subject harness/audit.`,
  `seed: flipped count PASS: 9->7 rejected`, `ok   seed: flipped count PASS: 9->7 rejected`, `ok   seed: flipped count PASS: 7->5 rejected`, `ok   seed: flipped count PASS: 9->7 rejected`, `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`, `PASS`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status139.py`,
  `STATUS139-AUDIT.md`, `scripts/test-release147.py`, `RELEASE147-AUDIT.md`,
  `scripts/test-hangsynth127.py`, `HANGSYNTH127-AUDIT.md`,
  `scripts/test-assets170.py`, `ASSETS170-AUDIT.md`,
  `scripts/test-tmpimage177.py`, `TMPIMAGE177-AUDIT.md`,
  `scripts/test-stocksess30.py`, `STOCKSESS30-AUDIT.md`,
  `scripts/test-shafix82.py`, `SHAFIX82-AUDIT.md`,
  `scripts/test-push230.py`, `PUSH230-AUDIT.md`,
  `scripts/test-push231.py`, `PUSH231-AUDIT.md`,
  `scripts/test-health166.py`, `HEALTH166-AUDIT.md`,
  `scripts/test-health165.py`, `HEALTH165-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-hangsynth126.py`, `HANGSYNTH126-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health167/` with count token
  flipped (`PASS: 9` → `PASS: 7`) must FAIL rc1
  (`logs/phase-health167-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health167-test-health167.py.log`).

## Cleanup

Scratch `tmp/phase-health167/` removed at lane end, verified absent
(`logs/phase-health167-cleanup.log`).
Deliverables only: `HEALTH167-AUDIT.md`, `scripts/test-health167.py`,
`logs/phase-health167-*.log`.
