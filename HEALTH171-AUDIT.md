# HEALTH171-AUDIT — harness health snapshot #171 (health170, health169, push236, push237, shafix83, pitgate28, hangsynth130, release152, assets175, tmpimage183, status142, safety1; 12 listed, 10 executed PASS listed, 0 executed FAIL listed, 2 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH171 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health171/`, removed at end).
Evidence: `logs/phase-health171-*.log`, never staged by this lane.
Counts below are from the single sweep, one run each, no retry.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B, sizes unchanged);
forbidden-name file (short: outcome4) PRESENT 3673 B pre-existing, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push236 ABSENT-SKIP at turn,
push237 ABSENT-SKIP at turn, no push harness executed, no
remote-eq-HEAD lag failure line this sweep.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH171 in-flight state: brief states in-flight
STATUS142/RELEASE152/HANGSYNTH130/ASSETS175/TMPIMAGE183/PITGATE28/PUSH235
(HEALTH170 HEAD 2e7d736edfa59509ec5025d7c664f8d6a2c4f77f stable; HEALTH171 actual start governs).
SHAFIX83 race verdict quoted: rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits
SHAFIX83 disposition verbatim: `Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.`
SHAFIX83 this sweep PASS rc0 (single run, no retry, no edits here).
HEAD first probe, prerun, all listed turns and endprobe this lane:
`2e7d736edfa59509ec5025d7c664f8d6a2c4f77f`; HEAD moved after endprobe to
`106f87e2628c54c5cf884cc8444c5c431adb8d8d` (re-probed after sweep, before audit write completion).

## HEAD (start/end)

- HEAD first probe (start): `2e7d736edfa59509ec5025d7c664f8d6a2c4f77f`
  (`logs/phase-health171-headstart.log`, `logs/phase-health171-prerun.log`).
- HEAD prerun: `2e7d736edfa59509ec5025d7c664f8d6a2c4f77f`.
- HEAD turns: all 12 listed + substitute at
  `2e7d736edfa59509ec5025d7c664f8d6a2c4f77f` (HEAD-at-turn in each log).
- HEAD endprobe: `2e7d736edfa59509ec5025d7c664f8d6a2c4f77f`
  (`logs/phase-health171-endprobe.log`); HEAD moved after endprobe.
- HEAD end: `106f87e2628c54c5cf884cc8444c5c431adb8d8d`
  (`logs/phase-health171-end.log` re-probed before seed); turns/endprobe at 2e7d736edfa59509ec5025d7c664f8d6a2c4f77f, end at 106f87e2628c54c5cf884cc8444c5c431adb8d8d.
- HEALTH170 noted HEAD start/turns/endprobe/end `2e7d736edfa59509ec5025d7c664f8d6a2c4f77f`; HEALTH171 actual start governs (`2e7d736edfa59509ec5025d7c664f8d6a2c4f77f`, equal to HEALTH170 start/end).
- Prior HEAD: HEALTH170 start/turns/endprobe/end `2e7d736edfa59509ec5025d7c664f8d6a2c4f77f`;
  HEALTH169 start/turns/endprobe `a2aa749d164da4df6faaab91f65fe6ef3becaf55`, end `2e7d736edfa59509ec5025d7c664f8d6a2c4f77f`;
  HEALTH168 start/turns/endprobe `0c07af97866a1133a8acaa23a5c8ae37c56579ac`, end `abaa5edc9a314386a75e4422dfe3fca5ed8b737c`;
  HEALTH167 start/turns/endprobe `fb043f043a1b461c2142c02deaaffe4ab57be320`, end `0c07af97866a1133a8acaa23a5c8ae37c56579ac`;
  HEALTH166 start/turns/endprobe/end `67187280a58b5349dda8b4e67b6e7c73b024ab10`;
  HEALTH165 start/turns/endprobe/end `9a483dfe1cec786fc26dc355e25907ff7e03d99b`;
  HEALTH164 start/turns/endprobe/end `178e77456dd6293acb52d7cb56d6aca2bd24464a`.
- ABSENT-SKIP: 2 at turn — `scripts/test-push236.py`,
  `scripts/test-push237.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health171-test-shafix71-substitute.log`).

## Results (13 table rows: 12 listed, 2 ABSENT-SKIP at turn, 1 substitute extra; 11 executed runs; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health170.py | 0 | (none) | logs/phase-health171-test-health170.py.log |
 | scripts/test-health169.py | 0 | (none) | logs/phase-health171-test-health169.py.log |
 | scripts/test-push236.py | ABSENT-SKIP | (none) | logs/phase-health171-test-push236.py.log |
 | scripts/test-push237.py | ABSENT-SKIP | (none) | logs/phase-health171-test-push237.py.log |
 | scripts/test-shafix83.py | 0 | (none) | logs/phase-health171-test-shafix83.py.log |
 | scripts/test-pitgate28.py | 0 | (none) | logs/phase-health171-test-pitgate28.py.log |
 | scripts/test-hangsynth130.py | 0 | (none) | logs/phase-health171-test-hangsynth130.py.log |
 | scripts/test-release152.py | 0 | (none) | logs/phase-health171-test-release152.py.log |
 | scripts/test-assets175.py | 0 | (none) | logs/phase-health171-test-assets175.py.log |
 | scripts/test-tmpimage183.py | 0 | (none) | logs/phase-health171-test-tmpimage183.py.log |
 | scripts/test-status142.py | 0 | (none) | logs/phase-health171-test-status142.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health171-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health171-test-shafix71-substitute.log |

Per-log overall lines: health170 `PASS`;
health169 `PASS`;
push236 `ABSENT-SKIP scripts/test-push236.py absent at turn`;
push237 `ABSENT-SKIP scripts/test-push237.py absent at turn`;
shafix83 `PASS`;
pitgate28 `RESULT PASS: 0 failure(s), 51 checks`;
hangsynth130 `PASS hangsynth130: chain PASS-L5, STOCKSESS30-folded D130-01 (STOCKSESS31 absent, DELTA-ROWS 1) closure words flash STOP unchanged, residuals/tree/obsolete confirmed`;
release152 `RESULT PASS`;
assets175 `RESULT PASS`;
tmpimage183 `PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 9 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`;
status142 `RESULT PASS`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push remote-eq-HEAD line this sweep: (none — push236/push237 ABSENT-SKIP at turn, no push execution; class definition verbatim above).

FAIL classification:

- FAIL-STATE: 0 — none rc1 this sweep, one run each, no retry.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push236/push237 ABSENT-SKIP).
- ENV: 0 (no rc 124/timeout), one executed run each, no retry.
- ABSENT: 2 — `scripts/test-push236.py`, `scripts/test-push237.py` absent at turn.
- `scripts/test-health170.py` — PASS rc0: script PRESENT 4704 B; `HEALTH170-AUDIT.md` PRESENT 20473 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 6->4 rejected`.
- `scripts/test-health169.py` — PASS rc0: script PRESENT 4372 B; `HEALTH169-AUDIT.md` PRESENT 19763 B; `PASS`; seed line `ok   seed: flipped count PASS: 9->7 rejected`.
- `scripts/test-push236.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH236-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-push237.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH237-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix83.py` — PASS rc0: script PRESENT 3339 B; `SHAFIX83-AUDIT.md` PRESENT 10870 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`; disposition verbatim `Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.`; race verdict quoted: rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits.
- `scripts/test-pitgate28.py` — PASS rc0: script PRESENT 7549 B; `PITGATE28-AUDIT.md` PRESENT 8743 B; `RESULT PASS: 0 failure(s), 51 checks`.
- `scripts/test-hangsynth130.py` — PASS rc0: script PRESENT 15163 B; `HANGSYNTH130-AUDIT.md` ABSENT at prerun/endprobe; `PASS hangsynth130: chain PASS-L5, STOCKSESS30-folded D130-01 (STOCKSESS31 absent, DELTA-ROWS 1) closure words flash STOP unchanged, residuals/tree/obsolete confirmed`.
- `scripts/test-release152.py` — PASS rc0: script PRESENT 15385 B; `RELEASE152-AUDIT.md` PRESENT 30151 B; `RESULT PASS`.
- `scripts/test-assets175.py` — PASS rc0: script PRESENT 5916 B; `ASSETS175-AUDIT.md` PRESENT 19258 B; `RESULT PASS`.
- `scripts/test-tmpimage183.py` — PASS rc0: script PRESENT 4591 B; `TMPIMAGE183-AUDIT.md` PRESENT 20825 B; `PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 9 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status142.py` — PASS rc0: script PRESENT 15950 B; `STATUS142-AUDIT.md` PRESENT 49654 B; `RESULT PASS`.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name PRESENT 3673 B pre-existing, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS142 — in flight per brief, listed here PASS rc0:
  `scripts/test-status142.py` PRESENT 15950 B; `STATUS142-AUDIT.md` PRESENT 49654 B.
- RELEASE152 — in flight per brief, listed here PASS rc0:
  `scripts/test-release152.py` PRESENT 15385 B; `RELEASE152-AUDIT.md` PRESENT 30151 B.
- HANGSYNTH130 — in flight per brief, listed here PASS rc0:
  `scripts/test-hangsynth130.py` PRESENT 15163 B; `HANGSYNTH130-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS175 — in flight per brief, listed here PASS rc0:
  `scripts/test-assets175.py` PRESENT 5916 B; `ASSETS175-AUDIT.md` PRESENT 19258 B.
- TMPIMAGE183 — in flight per brief, listed here PASS rc0:
  `scripts/test-tmpimage183.py` PRESENT 4591 B; `TMPIMAGE183-AUDIT.md` PRESENT 20825 B.
- PITGATE28 — in flight per brief, listed here PASS rc0:
  `scripts/test-pitgate28.py` PRESENT 7549 B; `PITGATE28-AUDIT.md` PRESENT 8743 B.
- PUSH235 — in flight per brief, not in this run list, state only:
  `scripts/test-push235.py` ABSENT at post-sweep probe; `PUSH235-AUDIT.md` ABSENT.

In-flight set per brief: STATUS142/RELEASE152/HANGSYNTH130/ASSETS175/TMPIMAGE183/PITGATE28/PUSH235 — state above each (HEALTH170 HEAD 2e7d736edfa59509ec5025d7c664f8d6a2c4f77f stable; HEALTH171 actual start `2e7d736edfa59509ec5025d7c664f8d6a2c4f77f` governs, stable prerun→turns→endprobe, moved after endprobe to 106f87e2628c54c5cf884cc8444c5c431adb8d8d).

## Summary counts

- PASS: 10
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 2
- TOTAL: 13

TOTAL 13 = 12 listed (10 present executed PASS, 0 present executed FAIL-STATE, 0 TRANSIENT-RACE, 2 ABSENT-SKIP at turn, 0 other)
+ 1 substitute extra row (`scripts/test-shafix71.py` PASS rc0);
11 executed runs, 0 FAIL-STATE among them.
PASS 10 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 2 = 12 listed; TOTAL 13 incl. substitute extra PASS.

FAIL harnesses (0): (none)

FAIL-STATE harnesses (0): (none)
TRANSIENT-RACE harnesses (0): (none)
ABSENT harnesses (2): scripts/test-push236.py, scripts/test-push237.py

## Delta vs HEALTH170 (PASS6/ABSENT6-push235,push236,stocksess31,hangsynth130,release152,status142)

HEALTH170 counts: PASS: 6, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 6, TOTAL: 13. HEALTH171 counts:
PASS: 10, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 2, TOTAL: 13. PASS count 6 → 10, FAIL-STATE 0 → 0,
ABSENT 6 → 2, TOTAL 13 → 13 (both incl. 1 substitute extra PASS).
Prior shorthand verbatim: PASS6/ABSENT6-push235,push236,stocksess31,hangsynth130,release152,status142
Shorthand: PASS6/ABSENT6-push235,push236,stocksess31,hangsynth130,release152,status142 HEALTH170 → PASS10/ABSENT2-push236,push237 HEALTH171.
Full prior: PASS6/FAIL-STATE0/ABSENT6-push235,push236,stocksess31,hangsynth130,release152,status142
Full now: PASS10/FAIL-STATE0/ABSENT2-push236,push237
Compact: PASS6/ABSENT6-push235,push236,stocksess31,hangsynth130,release152,status142
Compact now: PASS10/ABSENT2-push236,push237
Compact absent-only prior: PASS6/ABSENT6-push235,push236,stocksess31,hangsynth130,release152,status142
Compact absent-only now: PASS10/ABSENT2-push236,push237

Overlap PASS→PASS both sweeps (listed slots): `test-health169.py`, `test-shafix83.py`, `test-safety1.py` PASS both sweeps; `test-health170.py` is new here (predecessor harness, PASS here).
Successor-slot ABSENT→PASS here: `test-hangsynth130.py` PASS here (was ABSENT-SKIP HEALTH170); `test-release152.py` PASS here (was ABSENT-SKIP HEALTH170); `test-status142.py` PASS here (was ABSENT-SKIP HEALTH170); `test-assets175.py` PASS rc0 here (slot successor, ASSETS174 PASS HEALTH170); `test-tmpimage183.py` PASS rc0 here (slot successor, TMPIMAGE182 PASS HEALTH170); `test-pitgate28.py` newly listed PASS here.
Successor-slot changes: `test-push235.py` ABSENT HEALTH170 not in this run list (in-flight state only, ABSENT post-sweep); `test-push236.py` ABSENT-SKIP both sweeps; `test-push237.py` newly listed ABSENT-SKIP here; `test-stocksess31.py` ABSENT-SKIP HEALTH170 not in this run list.
Newly listed PASS here: `test-health170.py` (predecessor harness), `test-pitgate28.py`, `test-assets175.py`, `test-tmpimage183.py`.
Newly listed FAIL-STATE here: (none)
Newly listed ABSENT here: `test-push237.py`.
Not in this run list (in HEALTH170, no claim here): `test-health168.py`,
`test-push235.py`, `test-stocksess31.py`,
`test-assets174.py`, `test-tmpimage182.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
Substitute in HEALTH170: `scripts/test-shafix71.py` extra PASS rc0.
Substitute designated here: `scripts/test-shafix71.py` substitute extra
row PASS rc0 (triggered by 2 ABSENT at turn).

In-flight state changes since HEALTH170: HEAD `2e7d736edfa59509ec5025d7c664f8d6a2c4f77f` HEALTH170 start/turns/endprobe/end → `2e7d736edfa59509ec5025d7c664f8d6a2c4f77f` HEALTH171 start (unchanged prerun→turns→endprobe, moved after endprobe to `106f87e2628c54c5cf884cc8444c5c431adb8d8d`);
STATUS142 PASS here (was ABSENT-SKIP HEALTH170);
RELEASE152 PASS here (was ABSENT-SKIP HEALTH170);
TMPIMAGE183 successor slot to TMPIMAGE182 PASS HEALTH170, PASS rc0 here;
HANGSYNTH130 PASS here (was ABSENT-SKIP HEALTH170);
ASSETS175 successor to ASSETS174 PASS HEALTH170, PASS rc0 here;
PITGATE28 newly listed PASS rc0 here;
SHAFIX83 PASS rc0 here (race verdict quoted rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits);
PUSH235 not in run list here (ABSENT-SKIP HEALTH170); PUSH236 ABSENT-SKIP here; PUSH237 newly listed ABSENT-SKIP here;
excluded obsolete exact4 unchanged, not run.

FAIL-STATE detail prior sweep (for delta, not this sweep): (none HEALTH170 FAIL-STATE 0); this sweep 0 FAIL-STATE.

## Harness

- `scripts/test-health171.py` (stdlib): asserts count tokens
  (`PASS: 10`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 2`, `TOTAL: 13`), HEAD SHAs
  (`2e7d736edfa59509ec5025d7c664f8d6a2c4f77f`,
  `106f87e2628c54c5cf884cc8444c5c431adb8d8d`,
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
  `ABSENT harnesses (2): scripts/test-push236.py, scripts/test-push237.py`,
  `PASS6/ABSENT6-push235,push236,stocksess31,hangsynth130,release152,status142`, `PASS10/ABSENT2-push236,push237`, `PASS10/FAIL-STATE0/ABSENT2-push236,push237`,
  `PASS6/FAIL-STATE0/ABSENT6-push235,push236,stocksess31,hangsynth130,release152,status142`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS: 0 failure(s), 51 checks`,
  `RESULT PASS`,
  `PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 9 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`,
  `PASS hangsynth130: chain PASS-L5, STOCKSESS30-folded D130-01 (STOCKSESS31 absent, DELTA-ROWS 1) closure words flash STOP unchanged, residuals/tree/obsolete confirmed`,
  `Traceback count: 0`,
  `ABSENT-SKIP scripts/test-push236.py absent at turn`,
  `ABSENT-SKIP scripts/test-push237.py absent at turn`,
  `rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits`,
  `Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.`,
  `seed: flipped count PASS: 10->8 rejected`, `ok   seed: flipped count PASS: 10->8 rejected`, `ok   seed: flipped count PASS: 6->4 rejected`, `ok   seed: flipped count PASS: 9->7 rejected`, `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`, `PASS`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status142.py`,
  `STATUS142-AUDIT.md`, `scripts/test-release152.py`, `RELEASE152-AUDIT.md`,
  `scripts/test-hangsynth130.py`, `HANGSYNTH130-AUDIT.md`,
  `scripts/test-assets175.py`, `ASSETS175-AUDIT.md`,
  `scripts/test-tmpimage183.py`, `TMPIMAGE183-AUDIT.md`,
  `scripts/test-pitgate28.py`, `PITGATE28-AUDIT.md`,
  `scripts/test-shafix83.py`, `SHAFIX83-AUDIT.md`,
  `scripts/test-push235.py`, `PUSH235-AUDIT.md`,
  `scripts/test-push236.py`, `PUSH236-AUDIT.md`,
  `scripts/test-push237.py`, `PUSH237-AUDIT.md`,
  `scripts/test-health170.py`, `HEALTH170-AUDIT.md`,
  `scripts/test-health169.py`, `HEALTH169-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-health168.py`,
  `scripts/test-stocksess31.py`,
  `scripts/test-assets174.py`,
  `scripts/test-tmpimage182.py`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health171/` with count token
  flipped (`PASS: 10` → `PASS: 8`) must FAIL rc1
  (`logs/phase-health171-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health171-test-health171.py.log`).

## Cleanup

Scratch `tmp/phase-health171/` removed at lane end, verified absent
(`logs/phase-health171-cleanup.log`).
Deliverables only: `HEALTH171-AUDIT.md`, `scripts/test-health171.py`,
`logs/phase-health171-*.log`.
