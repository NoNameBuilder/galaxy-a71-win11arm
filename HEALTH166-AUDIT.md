# HEALTH166-AUDIT — harness health snapshot #166 (health165, health164, push228, push229, shafix81, stockready32, hangsynth126, release146, assets168, tmpimage175, status138, safety1; 12 listed, 7 executed PASS listed, 1 executed FAIL listed, 4 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH166 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch
only `tmp/phase-health166/`, removed at end).
Evidence: `logs/phase-health166-*.log`, never staged by this lane.
Counts below are from the single sweep, one run each, no retry.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at endprobe (5225 B, 10706 B, 4930 B, sizes unchanged);
forbidden-name file (short: outcome4) PRESENT 3673 B pre-existing, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push228 executed PASS rc0 with
`PASS remote-eq-HEAD remote=67187280a58b5349dda8b4e67b6e7c73b024ab10 HEAD=67187280a58b5349dda8b4e67b6e7c73b024ab10 COMMIT=67187280a58b5349dda8b4e67b6e7c73b024ab10`;
push229 ABSENT-SKIP at turn, no lag failure line this sweep.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH166 in-flight state: brief states in-flight
STATUS138/RELEASE146/HANGSYNTH126/ASSETS168/TMPIMAGE175/STOCKREADY32/SHAFIX81/PUSH228
(HEALTH165 HEAD 9a483dfe stable; actual start governs).
SHAFIX81 race verdict quoted: rc0x2 TRANSIENT-RACE in-flight audit-tail, no edits
SHAFIX81 disposition verbatim: `Decision: rc0×2 now → TRANSIENT-RACE/audit-tail, NO edits to subject harness/audit.`
SHAFIX81 this sweep PASS rc0 (single run, no retry, no edits here).
HEAD first probe, prerun, all listed turns and endprobe this lane:
`67187280a58b5349dda8b4e67b6e7c73b024ab10`; no move during listed turns or to endprobe.
STOCKREADY32 script appeared in-flight after prerun: ABSENT at prerun → PRESENT 9900 B at turn/endprobe; executed once at turn, PASS rc0, no retry.
HANGSYNTH126 script grew in-flight before turn: 10759 B at prerun → 10949 B at turn/endprobe; executed once at turn, FAIL rc1, no retry.
ASSETS168 script appeared in-flight after turn: ABSENT at prerun/turn → PRESENT 7008 B at endprobe; ABSENT-SKIP at turn, not executed, no retry.
TMPIMAGE175 script appeared in-flight after turn: ABSENT at prerun/turn → PRESENT 5336 B at endprobe; ABSENT-SKIP at turn, not executed, no retry.

## HEAD (start/end)

- HEAD first probe (start): `67187280a58b5349dda8b4e67b6e7c73b024ab10`
  (`logs/phase-health166-headstart.log`, `logs/phase-health166-prerun.log`).
- HEAD prerun: `67187280a58b5349dda8b4e67b6e7c73b024ab10`.
- HEAD turns: all 12 listed + substitute at
  `67187280a58b5349dda8b4e67b6e7c73b024ab10` (HEAD-at-turn in each log).
- HEAD endprobe: `67187280a58b5349dda8b4e67b6e7c73b024ab10`
  (`logs/phase-health166-endprobe.log`);
  no move first-probe→turns→endprobe this lane.
- HEAD end: `67187280a58b5349dda8b4e67b6e7c73b024ab10`
  (`logs/phase-health166-end.log`); re-probed after audit/harness write, before seed (see that log for final value if moved after endprobe).
- HEALTH165 noted HEAD `9a483dfe1cec786fc26dc355e25907ff7e03d99b` stable first-probe→turns→endprobe→end; HEALTH166 actual start governs (`67187280a58b5349dda8b4e67b6e7c73b024ab10`).
- Prior HEAD: HEALTH165 start/turns/endprobe/end `9a483dfe1cec786fc26dc355e25907ff7e03d99b`;
  HEALTH164 start/turns/endprobe/end `178e77456dd6293acb52d7cb56d6aca2bd24464a`;
  HEALTH163 start/turns/endprobe/end `74dc6b17baab25dfb168ef098eaaa00c2b8c5807`.
- ABSENT-SKIP: 4 at turn — `scripts/test-push229.py`,
  `scripts/test-assets168.py`, `scripts/test-tmpimage175.py`, `scripts/test-status138.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health166-test-shafix71-substitute.log`).

## Results (13 table rows: 12 listed, 4 ABSENT-SKIP at turn, 1 substitute extra; 9 executed runs; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health165.py | 0 | (none) | logs/phase-health166-test-health165.py.log |
 | scripts/test-health164.py | 0 | (none) | logs/phase-health166-test-health164.py.log |
 | scripts/test-push228.py | 0 | (none) | logs/phase-health166-test-push228.py.log |
 | scripts/test-push229.py | ABSENT-SKIP | (none) | logs/phase-health166-test-push229.py.log |
 | scripts/test-shafix81.py | 0 | (none) | logs/phase-health166-test-shafix81.py.log |
 | scripts/test-stockready32.py | 0 | (none) | logs/phase-health166-test-stockready32.py.log |
 | scripts/test-hangsynth126.py | 1 | MISSING token: version folded PITGATE26; MISSING token: acpi/RELEASE145-AUDIT.md | logs/phase-health166-test-hangsynth126.py.log |
 | scripts/test-release146.py | 0 | (none) | logs/phase-health166-test-release146.py.log |
 | scripts/test-assets168.py | ABSENT-SKIP | (none) | logs/phase-health166-test-assets168.py.log |
 | scripts/test-tmpimage175.py | ABSENT-SKIP | (none) | logs/phase-health166-test-tmpimage175.py.log |
 | scripts/test-status138.py | ABSENT-SKIP | (none) | logs/phase-health166-test-status138.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health166-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health166-test-shafix71-substitute.log |

Per-log overall lines: health165 `PASS`;
health164 `PASS`;
push228 `OVERALL PASS (0 fail)`;
push229 `ABSENT-SKIP scripts/test-push229.py absent at turn`;
shafix81 `PASS`;
stockready32 `PASS`;
hangsynth126 `FAIL` with ` - MISSING token: version folded PITGATE26` and ` - MISSING token: acpi/RELEASE145-AUDIT.md`;
release146 `RESULT PASS`;
assets168 `ABSENT-SKIP scripts/test-assets168.py absent at turn`;
tmpimage175 `ABSENT-SKIP scripts/test-tmpimage175.py absent at turn`;
status138 `ABSENT-SKIP scripts/test-status138.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push remote-eq-HEAD line this sweep: `PASS remote-eq-HEAD remote=67187280a58b5349dda8b4e67b6e7c73b024ab10 HEAD=67187280a58b5349dda8b4e67b6e7c73b024ab10 COMMIT=67187280a58b5349dda8b4e67b6e7c73b024ab10` (push228 PASS, no lag; class definition verbatim above).

FAIL classification:

- FAIL-STATE: 1 — `scripts/test-hangsynth126.py` rc1 this sweep, one run each, no retry.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push228 remote-eq PASS, push229 ABSENT-SKIP).
- ENV: 0 (no rc 124/timeout), one executed run each, no retry.
- ABSENT: 4 — `scripts/test-push229.py`, `scripts/test-assets168.py`, `scripts/test-tmpimage175.py`, `scripts/test-status138.py` absent at turn.
- `scripts/test-health165.py` — PASS rc0: script PRESENT 4718 B; `HEALTH165-AUDIT.md` PRESENT 20610 B at prerun; `PASS`; seed line `ok   seed: flipped count PASS: 9->7 rejected`.
- `scripts/test-health164.py` — PASS rc0: script PRESENT 5404 B; `HEALTH164-AUDIT.md` PRESENT 21242 B; `PASS`; seed line `ok   seed: flipped count PASS: 8->6 rejected`.
- `scripts/test-push228.py` — PASS rc0: script PRESENT 10651 B; `PUSH228-AUDIT.md` ABSENT at prerun, PRESENT 4451 B at endprobe; `OVERALL PASS (0 fail)`; remote line `PASS remote-eq-HEAD remote=67187280a58b5349dda8b4e67b6e7c73b024ab10 HEAD=67187280a58b5349dda8b4e67b6e7c73b024ab10 COMMIT=67187280a58b5349dda8b4e67b6e7c73b024ab10`.
- `scripts/test-push229.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH229-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix81.py` — PASS rc0: script PRESENT 3196 B; `SHAFIX81-AUDIT.md` PRESENT 7903 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`; disposition verbatim `Decision: rc0×2 now → TRANSIENT-RACE/audit-tail, NO edits to subject harness/audit.`
- `scripts/test-stockready32.py` — PASS rc0: script ABSENT at prerun, PRESENT 9900 B at turn/endprobe (appeared in-flight after prerun); `STOCKREADY32-AUDIT.md` PRESENT 10498 B; `PASS`.
- `scripts/test-hangsynth126.py` — FAIL-STATE rc1: script 10759 B at prerun, PRESENT 10949 B at turn/endprobe (grew in-flight before turn); `HANGSYNTH126-AUDIT.md` ABSENT at prerun/endprobe; `FAIL`; fail asserts verbatim ` - MISSING token: version folded PITGATE26`, ` - MISSING token: acpi/RELEASE145-AUDIT.md`.
- `scripts/test-release146.py` — PASS rc0: script PRESENT 14700 B; `RELEASE146-AUDIT.md` PRESENT 26897 B; `RESULT PASS`.
- `scripts/test-assets168.py` — ABSENT-SKIP: script ABSENT at prerun/turn, PRESENT 7008 B at endprobe (appeared in-flight after turn, not executed); `ASSETS168-AUDIT.md` ABSENT at prerun, PRESENT 20983 B at endprobe.
- `scripts/test-tmpimage175.py` — ABSENT-SKIP: script ABSENT at prerun/turn, PRESENT 5336 B at endprobe (appeared in-flight after turn, not executed); `TMPIMAGE175-AUDIT.md` ABSENT at prerun, PRESENT 21650 B at endprobe.
- `scripts/test-status138.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `STATUS138-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at endprobe (5225 B, 10706 B, 4930 B); forbidden-name PRESENT 3673 B pre-existing, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS138 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status138.py` ABSENT at prerun/turn/endprobe; `STATUS138-AUDIT.md` ABSENT at prerun/endprobe.
- RELEASE146 — in flight per brief, listed here PASS rc0:
  `scripts/test-release146.py` PRESENT 14700 B; `RELEASE146-AUDIT.md` PRESENT 26897 B.
- HANGSYNTH126 — in flight per brief, listed here FAIL-STATE rc1:
  `scripts/test-hangsynth126.py` 10759 B at prerun, PRESENT 10949 B at turn/endprobe; `HANGSYNTH126-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS168 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets168.py` ABSENT at turn, PRESENT 7008 B at endprobe; `ASSETS168-AUDIT.md` PRESENT 20983 B at endprobe.
- TMPIMAGE175 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-tmpimage175.py` ABSENT at turn, PRESENT 5336 B at endprobe; `TMPIMAGE175-AUDIT.md` PRESENT 21650 B at endprobe.
- STOCKREADY32 — in flight per brief, listed here PASS rc0:
  `scripts/test-stockready32.py` ABSENT at prerun, PRESENT 9900 B at turn/endprobe; `STOCKREADY32-AUDIT.md` PRESENT 10498 B.
- SHAFIX81 — in flight per brief, listed here PASS rc0:
  `scripts/test-shafix81.py` PRESENT 3196 B; `SHAFIX81-AUDIT.md` PRESENT 7903 B; race verdict quoted rc0x2 TRANSIENT-RACE in-flight audit-tail, no edits; disposition verbatim `Decision: rc0×2 now → TRANSIENT-RACE/audit-tail, NO edits to subject harness/audit.`
- PUSH228 — in flight per brief, listed here PASS rc0:
  `scripts/test-push228.py` PRESENT 10651 B; `PUSH228-AUDIT.md` ABSENT at prerun, PRESENT 4451 B at endprobe; push229 successor ABSENT-SKIP here.

In-flight set per brief: STATUS138/RELEASE146/HANGSYNTH126/ASSETS168/TMPIMAGE175/STOCKREADY32/SHAFIX81/PUSH228 — state above each (HEALTH165 HEAD 9a483dfe stable; HEALTH166 actual start `67187280a58b5349dda8b4e67b6e7c73b024ab10` governs, stable prerun→turns→endprobe).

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

FAIL harnesses (1): scripts/test-hangsynth126.py

FAIL-STATE harnesses (1): scripts/test-hangsynth126.py
TRANSIENT-RACE harnesses (0): (none)
ABSENT harnesses (4): scripts/test-push229.py, scripts/test-assets168.py, scripts/test-tmpimage175.py, scripts/test-status138.py

## Delta vs HEALTH165 (PASS9/FAIL-STATE1-assets166-TOKEN_FAILS/ABSENT2)

HEALTH165 counts: PASS: 9, FAIL-STATE: 1, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 2, TOTAL: 13. HEALTH166 counts:
PASS: 7, FAIL-STATE: 1, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 4, TOTAL: 13. PASS count 9 → 7, FAIL-STATE 1 → 1,
ABSENT 2 → 4, TOTAL 13 → 13 (both incl. 1 substitute extra PASS).
Prior shorthand verbatim: PASS9/FAIL-STATE1-assets166-TOKEN_FAILS/ABSENT2
Shorthand: PASS9/FAIL-STATE1-assets166-TOKEN_FAILS/ABSENT2 HEALTH165 → PASS7/FAIL-STATE1-hangsynth126/ABSENT4-push229,assets168,tmpimage175,status138 HEALTH166.
Compact: PASS9/FAIL-STATE1-assets166-TOKEN_FAILS/ABSENT2
Compact now: PASS7/FAIL-STATE1-hangsynth126/ABSENT4-push229,assets168,tmpimage175,status138
Compact absent-only prior: PASS9/ABSENT2-push228,hangsynth125
Compact absent-only now: PASS7/ABSENT4-push229,assets168,tmpimage175,status138

Overlap PASS→PASS both sweeps (listed slots): `test-health164.py`, `test-safety1.py` PASS both sweeps; `test-health165.py` is new here (predecessor harness, PASS here).
Successor-slot ABSENT→PASS here: `test-push228.py` ABSENT-SKIP HEALTH165 → PASS rc0 here; `test-stockready32.py` newly listed PASS rc0 here (appeared after prerun).
Successor-slot FAIL→ABSENT/FAIL changes: `test-assets166.py` FAIL-STATE HEALTH165 → `test-assets168.py` ABSENT-SKIP here (slot successor, appeared after turn); `test-hangsynth125.py` ABSENT-SKIP HEALTH165 → `test-hangsynth126.py` FAIL-STATE rc1 here (slot successor, grew before turn).
Newly listed PASS here: `test-health165.py` (predecessor harness), `test-push228.py`, `test-shafix81.py`, `test-stockready32.py`, `test-release146.py`.
Newly listed FAIL-STATE here: `test-hangsynth126.py`.
Newly listed ABSENT here: `test-push229.py`, `test-assets168.py`, `test-tmpimage175.py`, `test-status138.py`.
Not in this run list (in HEALTH165, no claim here): `test-health163.py`,
`test-push227.py`, `test-photorec27.py`,
`test-release144.py`, `test-assets166.py`, `test-tmpimage173.py`, `test-status136.py`, `test-shafix80.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
Substitute in HEALTH165: `scripts/test-shafix71.py` extra PASS rc0.
Substitute designated here: `scripts/test-shafix71.py` substitute extra
row PASS rc0 (triggered by 4 ABSENT at turn).

In-flight state changes since HEALTH165: HEAD `9a483dfe1cec786fc26dc355e25907ff7e03d99b` HEALTH165 stable → `67187280a58b5349dda8b4e67b6e7c73b024ab10` HEALTH166 start (unchanged prerun→turns→endprobe);
STATUS138 ABSENT-SKIP here (successor to STATUS136 PASS HEALTH165);
RELEASE146 successor to RELEASE144 PASS HEALTH165, PASS rc0 here;
TMPIMAGE175 successor to TMPIMAGE173 PASS HEALTH165, ABSENT-SKIP here (appeared after turn);
HANGSYNTH126 successor to HANGSYNTH125 ABSENT-SKIP HEALTH165, FAIL-STATE rc1 here (grew before turn);
ASSETS168 successor to ASSETS166 FAIL-STATE HEALTH165, ABSENT-SKIP here (appeared after turn);
STOCKREADY32 PASS rc0 here (appeared after prerun, newly listed);
SHAFIX81 PASS rc0 here (successor to SHAFIX80 PASS HEALTH165; race verdict quoted rc0x2 TRANSIENT-RACE in-flight audit-tail, no edits);
PUSH228 PASS rc0 here (ABSENT-SKIP HEALTH165); PUSH229 ABSENT-SKIP here (newly listed);
excluded obsolete exact4 unchanged, not run.

## Harness

- `scripts/test-health166.py` (stdlib): asserts count tokens
  (`PASS: 7`, `FAIL-STATE: 1`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 4`, `TOTAL: 13`), HEAD SHAs
  (`67187280a58b5349dda8b4e67b6e7c73b024ab10`,
  `9a483dfe1cec786fc26dc355e25907ff7e03d99b`,
  `178e77456dd6293acb52d7cb56d6aca2bd24464a`,
  `74dc6b17baab25dfb168ef098eaaa00c2b8c5807`),
  `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`, `FAIL harnesses (1): scripts/test-hangsynth126.py`,
  `FAIL-STATE harnesses (1): scripts/test-hangsynth126.py`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (4): scripts/test-push229.py, scripts/test-assets168.py, scripts/test-tmpimage175.py, scripts/test-status138.py`,
  `PASS9/FAIL-STATE1-assets166-TOKEN_FAILS/ABSENT2`, `PASS7/FAIL-STATE1-hangsynth126/ABSENT4-push229,assets168,tmpimage175,status138`, `PASS7/ABSENT4-push229,assets168,tmpimage175,status138`,
  `PASS9/ABSENT2-push228,hangsynth125`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `OVERALL PASS (0 fail)`,
  `PASS remote-eq-HEAD remote=67187280a58b5349dda8b4e67b6e7c73b024ab10 HEAD=67187280a58b5349dda8b4e67b6e7c73b024ab10 COMMIT=67187280a58b5349dda8b4e67b6e7c73b024ab10`,
  `RESULT PASS`,
  `TOKEN_FAILS ['b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f', 'b0ba53a8', 'b0ba53a', '46899', '52314', '46913']`,
  `MISSING token: version folded PITGATE26`,
  `MISSING token: acpi/RELEASE145-AUDIT.md`,
  `RESULT FAIL`,
  `Traceback count: 0`,
  `ABSENT-SKIP scripts/test-push229.py absent at turn`,
  `ABSENT-SKIP scripts/test-assets168.py absent at turn`,
  `ABSENT-SKIP scripts/test-tmpimage175.py absent at turn`,
  `ABSENT-SKIP scripts/test-status138.py absent at turn`,
  `rc0x2 TRANSIENT-RACE in-flight audit-tail, no edits`,
  `Decision: rc0×2 now → TRANSIENT-RACE/audit-tail, NO edits to subject harness/audit.`,
  `seed: flipped count PASS: 7->5 rejected`, `ok   seed: flipped count PASS: 7->5 rejected`, `ok   seed: flipped count PASS: 9->7 rejected`, `ok   seed: flipped count PASS: 8->6 rejected`, `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`, `PASS`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status138.py`,
  `STATUS138-AUDIT.md`, `scripts/test-release146.py`, `RELEASE146-AUDIT.md`,
  `scripts/test-hangsynth126.py`, `HANGSYNTH126-AUDIT.md`,
  `scripts/test-assets168.py`, `ASSETS168-AUDIT.md`,
  `scripts/test-tmpimage175.py`, `TMPIMAGE175-AUDIT.md`,
  `scripts/test-stockready32.py`, `STOCKREADY32-AUDIT.md`,
  `scripts/test-shafix81.py`, `SHAFIX81-AUDIT.md`,
  `scripts/test-push228.py`, `PUSH228-AUDIT.md`,
  `scripts/test-push229.py`, `PUSH229-AUDIT.md`,
  `scripts/test-health165.py`, `HEALTH165-AUDIT.md`,
  `scripts/test-health164.py`, `HEALTH164-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-assets166.py`, `ASSETS166-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health166/` with count token
  flipped (`PASS: 7` → `PASS: 5`) must FAIL rc1
  (`logs/phase-health166-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health166-test-health166.py.log`).

## Cleanup

Scratch `tmp/phase-health166/` removed at lane end, verified absent
(`logs/phase-health166-cleanup.log`).
Deliverables only: `HEALTH166-AUDIT.md`, `scripts/test-health166.py`,
`logs/phase-health166-*.log`.
