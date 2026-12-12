# HEALTH170-AUDIT — harness health snapshot #170 (health169, health168, push235, push236, shafix83, stocksess31, hangsynth130, release152, assets174, tmpimage182, status142, safety1; 12 listed, 6 executed PASS listed, 0 executed FAIL listed, 6 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH170 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch
only `tmp/phase-health170/`, removed at end).
Evidence: `logs/phase-health170-*.log`, never staged by this lane.
Counts below are from the single sweep, one run each, no retry.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B, sizes unchanged);
forbidden-name file (short: outcome4) PRESENT 3673 B pre-existing, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push235 ABSENT-SKIP at turn,
push236 ABSENT-SKIP at turn, no push harness executed, no
remote-eq-HEAD lag failure line this sweep.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH170 in-flight state: brief states in-flight
STATUS142/RELEASE152/HANGSYNTH130/ASSETS174/TMPIMAGE182/STOCKSESS31/PUSH235
(HEALTH169 HEAD start a2aa749d164da4df6faaab91f65fe6ef3becaf55, end 2e7d736edfa59509ec5025d7c664f8d6a2c4f77f moved after endprobe; HEALTH170 actual start governs).
SHAFIX83 race verdict quoted: rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits
SHAFIX83 disposition verbatim: `Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.`
SHAFIX83 this sweep PASS rc0 (single run, no retry, no edits here).
HEAD first probe, prerun, all listed turns and endprobe this lane:
`2e7d736edfa59509ec5025d7c664f8d6a2c4f77f`; no move during listed turns or to endprobe.

## HEAD (start/end)

- HEAD first probe (start): `2e7d736edfa59509ec5025d7c664f8d6a2c4f77f`
  (`logs/phase-health170-headstart.log`, `logs/phase-health170-prerun.log`).
- HEAD prerun: `2e7d736edfa59509ec5025d7c664f8d6a2c4f77f`.
- HEAD turns: all 12 listed + substitute at
  `2e7d736edfa59509ec5025d7c664f8d6a2c4f77f` (HEAD-at-turn in each log).
- HEAD endprobe: `2e7d736edfa59509ec5025d7c664f8d6a2c4f77f`
  (`logs/phase-health170-endprobe.log`);
  no move first-probe→turns→endprobe this lane.
- HEAD end: `2e7d736edfa59509ec5025d7c664f8d6a2c4f77f`
  (`logs/phase-health170-end.log`); re-probed after audit/harness write, before seed; turns/endprobe/end stable at 2e7d736edfa59509ec5025d7c664f8d6a2c4f77f.
- HEALTH169 noted HEAD start `a2aa749d164da4df6faaab91f65fe6ef3becaf55`, end `2e7d736edfa59509ec5025d7c664f8d6a2c4f77f` moved after endprobe; HEALTH170 actual start governs (`2e7d736edfa59509ec5025d7c664f8d6a2c4f77f`, equal to HEALTH169 end).
- Prior HEAD: HEALTH169 start/turns/endprobe `a2aa749d164da4df6faaab91f65fe6ef3becaf55`, end `2e7d736edfa59509ec5025d7c664f8d6a2c4f77f`;
  HEALTH168 start/turns/endprobe `0c07af97866a1133a8acaa23a5c8ae37c56579ac`, end `abaa5edc9a314386a75e4422dfe3fca5ed8b737c`;
  HEALTH167 start/turns/endprobe `fb043f043a1b461c2142c02deaaffe4ab57be320`, end `0c07af97866a1133a8acaa23a5c8ae37c56579ac`;
  HEALTH166 start/turns/endprobe/end `67187280a58b5349dda8b4e67b6e7c73b024ab10`;
  HEALTH165 start/turns/endprobe/end `9a483dfe1cec786fc26dc355e25907ff7e03d99b`;
  HEALTH164 start/turns/endprobe/end `178e77456dd6293acb52d7cb56d6aca2bd24464a`.
- ABSENT-SKIP: 6 at turn — `scripts/test-push235.py`,
  `scripts/test-push236.py`, `scripts/test-stocksess31.py`,
  `scripts/test-hangsynth130.py`, `scripts/test-release152.py`,
  `scripts/test-status142.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health170-test-shafix71-substitute.log`).

## Results (13 table rows: 12 listed, 6 ABSENT-SKIP at turn, 1 substitute extra; 7 executed runs; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health169.py | 0 | (none) | logs/phase-health170-test-health169.py.log |
 | scripts/test-health168.py | 0 | (none) | logs/phase-health170-test-health168.py.log |
 | scripts/test-push235.py | ABSENT-SKIP | (none) | logs/phase-health170-test-push235.py.log |
 | scripts/test-push236.py | ABSENT-SKIP | (none) | logs/phase-health170-test-push236.py.log |
 | scripts/test-shafix83.py | 0 | (none) | logs/phase-health170-test-shafix83.py.log |
 | scripts/test-stocksess31.py | ABSENT-SKIP | (none) | logs/phase-health170-test-stocksess31.py.log |
 | scripts/test-hangsynth130.py | ABSENT-SKIP | (none) | logs/phase-health170-test-hangsynth130.py.log |
 | scripts/test-release152.py | ABSENT-SKIP | (none) | logs/phase-health170-test-release152.py.log |
 | scripts/test-assets174.py | 0 | (none) | logs/phase-health170-test-assets174.py.log |
 | scripts/test-tmpimage182.py | 0 | (none) | logs/phase-health170-test-tmpimage182.py.log |
 | scripts/test-status142.py | ABSENT-SKIP | (none) | logs/phase-health170-test-status142.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health170-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health170-test-shafix71-substitute.log |

Per-log overall lines: health169 `PASS`;
health168 `PASS`;
push235 `ABSENT-SKIP scripts/test-push235.py absent at turn`;
push236 `ABSENT-SKIP scripts/test-push236.py absent at turn`;
shafix83 `PASS`;
stocksess31 `ABSENT-SKIP scripts/test-stocksess31.py absent at turn`;
hangsynth130 `ABSENT-SKIP scripts/test-hangsynth130.py absent at turn`;
release152 `ABSENT-SKIP scripts/test-release152.py absent at turn`;
assets174 `RESULT PASS`;
tmpimage182 `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`;
status142 `ABSENT-SKIP scripts/test-status142.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push remote-eq-HEAD line this sweep: (none — push235/push236 ABSENT-SKIP at turn, no push execution; class definition verbatim above).

FAIL classification:

- FAIL-STATE: 0 — none rc1 this sweep, one run each, no retry.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push235/push236 ABSENT-SKIP).
- ENV: 0 (no rc 124/timeout), one executed run each, no retry.
- ABSENT: 6 — `scripts/test-push235.py`, `scripts/test-push236.py`, `scripts/test-stocksess31.py`, `scripts/test-hangsynth130.py`, `scripts/test-release152.py`, `scripts/test-status142.py` absent at turn.
- `scripts/test-health169.py` — PASS rc0: script PRESENT 4372 B; `HEALTH169-AUDIT.md` PRESENT 19763 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 9->7 rejected`.
- `scripts/test-health168.py` — PASS rc0: script PRESENT 4234 B; `HEALTH168-AUDIT.md` PRESENT 21057 B; `PASS`; seed line `ok   seed: flipped count PASS: 8->6 rejected`.
- `scripts/test-push235.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH235-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-push236.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH236-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix83.py` — PASS rc0: script PRESENT 3339 B; `SHAFIX83-AUDIT.md` PRESENT 10870 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`; disposition verbatim `Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.`; race verdict quoted: rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits.
- `scripts/test-stocksess31.py` — ABSENT-SKIP at turn: script ABSENT at prerun/turn, PRESENT 10600 B at endprobe (landed after its turn, not run here, no retry); `STOCKSESS31-AUDIT.md` ABSENT at prerun, PRESENT 15150 B at endprobe.
- `scripts/test-hangsynth130.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `HANGSYNTH130-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-release152.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `RELEASE152-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-assets174.py` — PASS rc0: script PRESENT 5831 B at prerun/turn/endprobe; `ASSETS174-AUDIT.md` PRESENT 19283 B; `RESULT PASS`.
- `scripts/test-tmpimage182.py` — PASS rc0: script PRESENT 4483 B; `TMPIMAGE182-AUDIT.md` PRESENT 20894 B; `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status142.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `STATUS142-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name PRESENT 3673 B pre-existing, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS142 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status142.py` ABSENT at prerun/turn/endprobe; `STATUS142-AUDIT.md` ABSENT at prerun/endprobe.
- RELEASE152 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-release152.py` ABSENT at prerun/turn/endprobe; `RELEASE152-AUDIT.md` ABSENT at prerun/endprobe.
- HANGSYNTH130 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth130.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH130-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS174 — in flight per brief, listed here PASS rc0:
  `scripts/test-assets174.py` PRESENT 5831 B; `ASSETS174-AUDIT.md` PRESENT 19283 B; `RESULT PASS`.
- TMPIMAGE182 — in flight per brief, listed here PASS rc0:
  `scripts/test-tmpimage182.py` PRESENT 4483 B; `TMPIMAGE182-AUDIT.md` PRESENT 20894 B.
- STOCKSESS31 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-stocksess31.py` ABSENT at prerun/turn, PRESENT 10600 B at endprobe (landed after turn, not run); `STOCKSESS31-AUDIT.md` ABSENT prerun, PRESENT 15150 B endprobe.
- PUSH235 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push235.py` ABSENT at prerun/turn/endprobe; `PUSH235-AUDIT.md` ABSENT at prerun/endprobe.

In-flight set per brief: STATUS142/RELEASE152/HANGSYNTH130/ASSETS174/TMPIMAGE182/STOCKSESS31/PUSH235 — state above each (HEALTH169 HEAD start a2aa749d164da4df6faaab91f65fe6ef3becaf55, end 2e7d736edfa59509ec5025d7c664f8d6a2c4f77f moved after endprobe; HEALTH170 actual start `2e7d736edfa59509ec5025d7c664f8d6a2c4f77f` governs, stable prerun→turns→endprobe).

## Summary counts

- PASS: 6
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 6
- TOTAL: 13

TOTAL 13 = 12 listed (6 present executed PASS, 0 present executed FAIL-STATE, 0 TRANSIENT-RACE, 6 ABSENT-SKIP at turn, 0 other)
+ 1 substitute extra row (`scripts/test-shafix71.py` PASS rc0);
7 executed runs, 0 FAIL-STATE among them.
PASS 6 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 6 = 12 listed; TOTAL 13 incl. substitute extra PASS.

FAIL harnesses (0): (none)

FAIL-STATE harnesses (0): (none)
TRANSIENT-RACE harnesses (0): (none)
ABSENT harnesses (6): scripts/test-push235.py, scripts/test-push236.py, scripts/test-stocksess31.py, scripts/test-hangsynth130.py, scripts/test-release152.py, scripts/test-status142.py

## Delta vs HEALTH169 (PASS9/ABSENT3-push234,hangsynth129,status141)

HEALTH169 counts: PASS: 9, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 3, TOTAL: 13. HEALTH170 counts:
PASS: 6, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 6, TOTAL: 13. PASS count 9 → 6, FAIL-STATE 0 → 0,
ABSENT 3 → 6, TOTAL 13 → 13 (both incl. 1 substitute extra PASS).
Prior shorthand verbatim: PASS9/ABSENT3-push234,hangsynth129,status141
Shorthand: PASS9/ABSENT3-push234,hangsynth129,status141 HEALTH169 → PASS6/ABSENT6-push235,push236,stocksess31,hangsynth130,release152,status142 HEALTH170.
Full prior: PASS9/FAIL-STATE0/ABSENT3-push234,hangsynth129,status141
Full now: PASS6/FAIL-STATE0/ABSENT6-push235,push236,stocksess31,hangsynth130,release152,status142
Compact: PASS9/ABSENT3-push234,hangsynth129,status141
Compact now: PASS6/ABSENT6-push235,push236,stocksess31,hangsynth130,release152,status142
Compact absent-only prior: PASS9/ABSENT3-push234,hangsynth129,status141
Compact absent-only now: PASS6/ABSENT6-push235,push236,stocksess31,hangsynth130,release152,status142

Overlap PASS→PASS both sweeps (listed slots): `test-health168.py`, `test-safety1.py`, `test-shafix83.py` PASS both sweeps; `test-health169.py` is new here (predecessor harness, PASS here).
Successor-slot ABSENT→PASS here: (none for push/hangsynth/status/release slots — all ABSENT-SKIP here); `test-assets174.py` PASS rc0 here (slot successor, ASSETS173 PASS HEALTH169); `test-tmpimage182.py` PASS rc0 here (slot successor, TMPIMAGE181 PASS HEALTH169).
Successor-slot changes: `test-push234.py` ABSENT HEALTH169 → `test-push235.py` ABSENT-SKIP here (slot successor) plus newly listed `test-push236.py` ABSENT-SKIP here; `test-push233.py` PASS HEALTH169 not in this run list; `test-status141.py` ABSENT-SKIP HEALTH169 → `test-status142.py` ABSENT-SKIP here (slot successor); `test-hangsynth129.py` ABSENT-SKIP HEALTH169 → `test-hangsynth130.py` ABSENT-SKIP here (slot successor); `test-release150.py` PASS HEALTH169 → `test-release152.py` ABSENT-SKIP here (slot successor); `test-phoneready30.py` PASS HEALTH169 → `test-stocksess31.py` ABSENT-SKIP here (slot successor, script landed after turn present endprobe 10600 B, not run).
Newly listed PASS here: `test-health169.py` (predecessor harness), `test-assets174.py`, `test-tmpimage182.py`.
Newly listed FAIL-STATE here: (none)
Newly listed ABSENT here: `test-push235.py`, `test-push236.py`, `test-stocksess31.py`, `test-hangsynth130.py`, `test-release152.py`, `test-status142.py`.
Not in this run list (in HEALTH169, no claim here): `test-health167.py`,
`test-push233.py`, `test-push234.py`, `test-phoneready30.py`,
`test-hangsynth129.py`, `test-release150.py`, `test-assets173.py`, `test-tmpimage181.py`, `test-status141.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
Substitute in HEALTH169: `scripts/test-shafix71.py` extra PASS rc0.
Substitute designated here: `scripts/test-shafix71.py` substitute extra
row PASS rc0 (triggered by 6 ABSENT at turn).

In-flight state changes since HEALTH169: HEAD `a2aa749d164da4df6faaab91f65fe6ef3becaf55` turns/endprobe HEALTH169 (end `2e7d736edfa59509ec5025d7c664f8d6a2c4f77f` moved after endprobe) → `2e7d736edfa59509ec5025d7c664f8d6a2c4f77f` HEALTH170 start (unchanged prerun→turns→endprobe);
STATUS142 ABSENT-SKIP here (successor to STATUS141 ABSENT-SKIP HEALTH169);
RELEASE152 ABSENT-SKIP here (successor to RELEASE150 PASS HEALTH169);
TMPIMAGE182 successor slot to TMPIMAGE181 PASS HEALTH169, PASS rc0 here;
HANGSYNTH130 ABSENT-SKIP here (successor to HANGSYNTH129 ABSENT-SKIP HEALTH169);
ASSETS174 successor to ASSETS173 PASS HEALTH169, PASS rc0 here;
STOCKSESS31 ABSENT-SKIP at turn here (script PRESENT 10600 B at endprobe, landed after turn, not run; successor slot to PHONEREADY30 PASS HEALTH169);
SHAFIX83 PASS rc0 here (race verdict quoted rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits);
PUSH235 ABSENT-SKIP here (successor to PUSH234 ABSENT-SKIP HEALTH169, PUSH233 PASS HEALTH169 not listed); PUSH236 ABSENT-SKIP here (newly listed);
excluded obsolete exact4 unchanged, not run.

FAIL-STATE detail prior sweep (for delta, not this sweep): (none HEALTH169 FAIL-STATE 0); this sweep 0 FAIL-STATE.

## Harness

- `scripts/test-health170.py` (stdlib): asserts count tokens
  (`PASS: 6`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 6`, `TOTAL: 13`), HEAD SHAs
  (`2e7d736edfa59509ec5025d7c664f8d6a2c4f77f`,
  `a2aa749d164da4df6faaab91f65fe6ef3becaf55`,
  `0c07af97866a1133a8acaa23a5c8ae37c56579ac`,
  `abaa5edc9a314386a75e4422dfe3fca5ed8b737c`,
  `fb043f043a1b461c2142c02deaaffe4ab57be320`,
  `67187280a58b5349dda8b4e67b6e7c73b024ab10`,
  `9a483dfe1cec786fc26dc355e25907ff7e03d99b`,
  `178e77456dd6293acb52d7cb56d6aca2bd24464a`),
  `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`, `FAIL harnesses (0): (none)`,
  `FAIL-STATE harnesses (0): (none)`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (6): scripts/test-push235.py, scripts/test-push236.py, scripts/test-stocksess31.py, scripts/test-hangsynth130.py, scripts/test-release152.py, scripts/test-status142.py`,
  `PASS9/ABSENT3-push234,hangsynth129,status141`, `PASS6/ABSENT6-push235,push236,stocksess31,hangsynth130,release152,status142`, `PASS6/FAIL-STATE0/ABSENT6-push235,push236,stocksess31,hangsynth130,release152,status142`,
  `PASS9/FAIL-STATE0/ABSENT3-push234,hangsynth129,status141`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS`,
  `OVERALL PASS (0 fail)` prior push233 token absent this sweep (no push run),
  `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`,
  `Traceback count: 0`,
  `ABSENT-SKIP scripts/test-push235.py absent at turn`,
  `ABSENT-SKIP scripts/test-push236.py absent at turn`,
  `ABSENT-SKIP scripts/test-stocksess31.py absent at turn`,
  `ABSENT-SKIP scripts/test-hangsynth130.py absent at turn`,
  `ABSENT-SKIP scripts/test-release152.py absent at turn`,
  `ABSENT-SKIP scripts/test-status142.py absent at turn`,
  `rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits`,
  `Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.`,
  `seed: flipped count PASS: 6->4 rejected`, `ok   seed: flipped count PASS: 6->4 rejected`, `ok   seed: flipped count PASS: 9->7 rejected`, `ok   seed: flipped count PASS: 8->6 rejected`, `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`, `PASS`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status142.py`,
  `STATUS142-AUDIT.md`, `scripts/test-release152.py`, `RELEASE152-AUDIT.md`,
  `scripts/test-hangsynth130.py`, `HANGSYNTH130-AUDIT.md`,
  `scripts/test-assets174.py`, `ASSETS174-AUDIT.md`,
  `scripts/test-tmpimage182.py`, `TMPIMAGE182-AUDIT.md`,
  `scripts/test-stocksess31.py`, `STOCKSESS31-AUDIT.md`,
  `scripts/test-shafix83.py`, `SHAFIX83-AUDIT.md`,
  `scripts/test-push235.py`, `PUSH235-AUDIT.md`,
  `scripts/test-push236.py`, `PUSH236-AUDIT.md`,
  `scripts/test-health169.py`, `HEALTH169-AUDIT.md`,
  `scripts/test-health168.py`, `HEALTH168-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-health167.py`,
  `scripts/test-push233.py`,
  `scripts/test-push234.py`,
  `scripts/test-phoneready30.py`,
  `scripts/test-hangsynth129.py`,
  `scripts/test-release150.py`, `scripts/test-assets173.py`,
  `scripts/test-tmpimage181.py`,
  `scripts/test-status141.py`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health170/` with count token
  flipped (`PASS: 6` → `PASS: 4`) must FAIL rc1
  (`logs/phase-health170-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health170-test-health170.py.log`).

## Cleanup

Scratch `tmp/phase-health170/` removed at lane end, verified absent
(`logs/phase-health170-cleanup.log`).
Deliverables only: `HEALTH170-AUDIT.md`, `scripts/test-health170.py`,
`logs/phase-health170-*.log`.
