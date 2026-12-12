# HEALTH180-AUDIT — harness health snapshot #180 (health179, health178, push242, push243, shafix83, stocksess33, hangsynth137, release161, assets186, tmpimage192, status149, safety1; 12 listed, 7 executed PASS listed, 0 executed FAIL listed, 5 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH180 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health180/`, removed at end).
Evidence: `logs/phase-health180-*.log`, never staged by this lane.
Counts below are from the single sweep, one run each, no retry.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B, sizes unchanged);
forbidden-name file (short: outcome4) pre-existing, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push242 ABSENT-SKIP at turn,
push243 ABSENT-SKIP at turn, no push harness executed, no
remote-eq-HEAD lag failure line this sweep.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH180 in-flight state: brief states in-flight
STATUS149/RELEASE161/HANGSYNTH137/ASSETS186/TMPIMAGE192/STOCKSESS33/PUSH241
(HEALTH179 HEAD sweep d9d4d043 stable, final probe 1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1 post-sweep; actual start governs, see HEAD section).
SHAFIX83 race verdict quoted in HEALTH171: rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits
SHAFIX83 disposition verbatim: `Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.`
SHAFIX83 this sweep PASS rc0 (single run, no retry, no edits here).
HEAD headstart, prerun, all listed turns, endprobe and end this lane:
`1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` (stable, no move during sweep).

## HEAD (start/end)

- HEAD start (headstart): `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1`
  (`logs/phase-health180-headstart.log`, `logs/phase-health180-prerun.log`).
  Actual sweep start `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` governs.
- HEAD prerun: `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1`.
- HEAD turns: all 12 listed + substitute at
  `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` (HEAD-at-turn in each log).
- HEAD endprobe: `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1`
  (`logs/phase-health180-endprobe.log`).
- HEAD end: `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1`
  (re-probed before seed/cleanup); headstart/turns/endprobe/end all 1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1.
- HEALTH179 HEAD sweep `d9d4d043dd335c2238209c6cd0811a5a7e02c3ca` stable, final probe `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` post-sweep;
  HEALTH178 HEAD start/turns/endprobe/end `d9d4d043dd335c2238209c6cd0811a5a7e02c3ca`;
  HEALTH180 actual start governs (`1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1`, equal to HEALTH179 final post-sweep probe).
- ABSENT-SKIP: 5 at turn — `scripts/test-push242.py`,
  `scripts/test-push243.py`, `scripts/test-hangsynth137.py`,
  `scripts/test-assets186.py`, `scripts/test-status149.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health180-test-shafix71-substitute.log`).
  `scripts/test-push242.py` ABSENT at prerun/turn/endprobe/end; `PUSH242-AUDIT.md` ABSENT at prerun/endprobe/end;
  `scripts/test-push243.py` ABSENT at prerun/turn/endprobe/end; `PUSH243-AUDIT.md` ABSENT at prerun/endprobe/end;
  `scripts/test-stocksess33.py` PRESENT 11186 B at prerun/turn/endprobe/end; `STOCKSESS33-AUDIT.md` PRESENT 14610 B at prerun/endprobe/end;
  `scripts/test-release161.py` PRESENT 15980 B at prerun/turn/endprobe/end; `RELEASE161-AUDIT.md` PRESENT 30462 B at prerun/endprobe/end;
  `scripts/test-tmpimage192.py` PRESENT 4962 B at prerun/turn/endprobe/end; `TMPIMAGE192-AUDIT.md` PRESENT 21565 B at prerun/endprobe/end;
  `scripts/test-hangsynth137.py` ABSENT at prerun/turn/endprobe/end; `HANGSYNTH137-AUDIT.md` ABSENT at prerun/endprobe/end;
  `scripts/test-assets186.py` ABSENT at prerun/turn, PRESENT 8532 B at endprobe (in-flight landing between turn and endprobe, not rerun); `ASSETS186-AUDIT.md` ABSENT at prerun, PRESENT 24125 B at endprobe;
  `scripts/test-status149.py` ABSENT at prerun/turn/endprobe/end; `STATUS149-AUDIT.md` ABSENT at prerun/endprobe/end;
  `scripts/test-push241.py` PRESENT 10860 B at prerun/endprobe/end (state only, in-flight per brief, not in run list); `PUSH241-AUDIT.md` PRESENT 4493 B at prerun/endprobe/end.

## Results (13 table rows: 12 listed, 5 ABSENT-SKIP at turn, 1 substitute extra; 8 executed runs; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health179.py | 0 | (none) | logs/phase-health180-test-health179.log |
 | scripts/test-health178.py | 0 | (none) | logs/phase-health180-test-health178.log |
 | scripts/test-push242.py | ABSENT-SKIP | (none) | logs/phase-health180-test-push242.log |
 | scripts/test-push243.py | ABSENT-SKIP | (none) | logs/phase-health180-test-push243.log |
 | scripts/test-shafix83.py | 0 | (none) | logs/phase-health180-test-shafix83.log |
 | scripts/test-stocksess33.py | 0 | (none) | logs/phase-health180-test-stocksess33.log |
 | scripts/test-hangsynth137.py | ABSENT-SKIP | (none) | logs/phase-health180-test-hangsynth137.log |
 | scripts/test-release161.py | 0 | (none) | logs/phase-health180-test-release161.log |
 | scripts/test-assets186.py | ABSENT-SKIP | (none) | logs/phase-health180-test-assets186.log |
 | scripts/test-tmpimage192.py | 0 | (none) | logs/phase-health180-test-tmpimage192.log |
 | scripts/test-status149.py | ABSENT-SKIP | (none) | logs/phase-health180-test-status149.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health180-test-safety1.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health180-test-shafix71-substitute.log |

Per-log overall lines: health179 `PASS`;
health178 `PASS`;
push242 `ABSENT-SKIP scripts/test-push242.py absent at turn`;
push243 `ABSENT-SKIP scripts/test-push243.py absent at turn`;
shafix83 `PASS`;
stocksess33 `PASS`;
hangsynth137 `ABSENT-SKIP scripts/test-hangsynth137.py absent at turn`;
release161 `RESULT PASS`;
assets186 `ABSENT-SKIP scripts/test-assets186.py absent at turn`;
tmpimage192 `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`;
status149 `ABSENT-SKIP scripts/test-status149.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push remote-eq-HEAD line this sweep: (none — push242/push243 ABSENT-SKIP at turn, no push execution; class definition verbatim above).

FAIL classification:

- FAIL-STATE: 0 — none rc1 this sweep, one run each, no retry.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push242/push243 ABSENT-SKIP).
- ENV: 0 (no rc 124/timeout), one executed run each, no retry.
- ABSENT: 5 — `scripts/test-push242.py`, `scripts/test-push243.py`, `scripts/test-hangsynth137.py`, `scripts/test-assets186.py`, `scripts/test-status149.py` absent at turn.
- `scripts/test-health179.py` — PASS rc0: script PRESENT 4142 B; `HEALTH179-AUDIT.md` PRESENT 20183 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 7->3 rejected`.
- `scripts/test-health178.py` — PASS rc0: script PRESENT 5073 B; `HEALTH178-AUDIT.md` PRESENT 23445 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 6->3 rejected`.
- `scripts/test-push242.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe/end; `PUSH242-AUDIT.md` ABSENT at prerun/endprobe/end.
- `scripts/test-push243.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe/end; `PUSH243-AUDIT.md` ABSENT at prerun/endprobe/end.
- `scripts/test-shafix83.py` — PASS rc0: script PRESENT 3339 B; `SHAFIX83-AUDIT.md` PRESENT 10870 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`; disposition verbatim `Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.`; race verdict quoted in HEALTH171: rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits.
- `scripts/test-stocksess33.py` — PASS rc0: script PRESENT 11186 B at prerun/turn/endprobe/end; `STOCKSESS33-AUDIT.md` PRESENT 14610 B at prerun/endprobe/end; `PASS`.
- `scripts/test-hangsynth137.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe/end; `HANGSYNTH137-AUDIT.md` ABSENT at prerun/endprobe/end.
- `scripts/test-release161.py` — PASS rc0: script PRESENT 15980 B at prerun/turn/endprobe/end; `RELEASE161-AUDIT.md` PRESENT 30462 B at prerun/endprobe/end; `RESULT PASS`.
- `scripts/test-assets186.py` — ABSENT-SKIP at turn: script ABSENT at prerun/turn, PRESENT 8532 B at endprobe (in-flight landing, not rerun); `ASSETS186-AUDIT.md` ABSENT at prerun, PRESENT 24125 B at endprobe.
- `scripts/test-tmpimage192.py` — PASS rc0: script PRESENT 4962 B at prerun/turn/endprobe/end; `TMPIMAGE192-AUDIT.md` PRESENT 21565 B at prerun/endprobe/end; `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status149.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe/end; `STATUS149-AUDIT.md` ABSENT at prerun/endprobe/end.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name pre-existing 3673 B, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS149 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status149.py` ABSENT at prerun/turn/endprobe/end; `STATUS149-AUDIT.md` ABSENT at prerun/endprobe/end.
- RELEASE161 — in flight per brief, listed here PASS rc0:
  `scripts/test-release161.py` PRESENT 15980 B at prerun/turn/endprobe/end; `RELEASE161-AUDIT.md` PRESENT 30462 B at prerun/endprobe/end.
- HANGSYNTH137 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth137.py` ABSENT at prerun/turn/endprobe/end; `HANGSYNTH137-AUDIT.md` ABSENT at prerun/endprobe/end.
- ASSETS186 — in flight per brief, listed here ABSENT-SKIP at turn (landed endprobe, not rerun):
  `scripts/test-assets186.py` ABSENT at prerun/turn, PRESENT 8532 B at endprobe; `ASSETS186-AUDIT.md` ABSENT at prerun, PRESENT 24125 B at endprobe.
- TMPIMAGE192 — in flight per brief, listed here PASS rc0:
  `scripts/test-tmpimage192.py` PRESENT 4962 B at prerun/turn/endprobe/end; `TMPIMAGE192-AUDIT.md` PRESENT 21565 B at prerun/endprobe/end.
- STOCKSESS33 — in flight per brief, listed here PASS rc0:
  `scripts/test-stocksess33.py` PRESENT 11186 B at prerun/turn/endprobe/end; `STOCKSESS33-AUDIT.md` PRESENT 14610 B at prerun/endprobe/end.
- PUSH241 — in flight per brief, not in this run list, state only:
  `scripts/test-push241.py` PRESENT 10860 B at prerun/endprobe/end; `PUSH241-AUDIT.md` PRESENT 4493 B at prerun/endprobe/end.

In-flight set per brief: STATUS149/RELEASE161/HANGSYNTH137/ASSETS186/TMPIMAGE192/STOCKSESS33/PUSH241 — state above each (HEALTH179 HEAD sweep d9d4d043 stable, final probe 1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1 post-sweep; actual start governs `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1`, stable headstart→prerun→turns→endprobe→end).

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
ABSENT harnesses (5): scripts/test-push242.py, scripts/test-push243.py, scripts/test-hangsynth137.py, scripts/test-assets186.py, scripts/test-status149.py

## Delta vs HEALTH179 (PASS7/ABSENT5-push242,push243,stocksess33,release161,tmpimage192)

HEALTH179 counts: PASS: 7, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 5, TOTAL: 13. HEALTH180 counts:
PASS: 7, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 5, TOTAL: 13. PASS count 7 → 7, FAIL-STATE 0 → 0,
ABSENT 5 → 5, TOTAL 13 → 13 (both incl. 1 substitute extra PASS; composition changed, see below).
Prior shorthand verbatim: PASS7/ABSENT5-push242,push243,stocksess33,release161,tmpimage192
Shorthand: PASS7/ABSENT5-push242,push243,stocksess33,release161,tmpimage192 HEALTH179 → PASS7/ABSENT5-push242,push243,hangsynth137,assets186,status149 HEALTH180.
Full prior: PASS7/FAIL-STATE0/ABSENT5-push242,push243,stocksess33,release161,tmpimage192
Full now: PASS7/FAIL-STATE0/ABSENT5-push242,push243,hangsynth137,assets186,status149
Compact: PASS7/ABSENT5-push242,push243,stocksess33,release161,tmpimage192
Compact now: PASS7/ABSENT5-push242,push243,hangsynth137,assets186,status149
Compact absent-only prior: PASS7/ABSENT5-push242,push243,stocksess33,release161,tmpimage192
Compact absent-only now: PASS7/ABSENT5-push242,push243,hangsynth137,assets186,status149

Overlap PASS→PASS both sweeps (listed/successor slots): `test-health178.py`, `test-shafix83.py`, `test-safety1.py` PASS both sweeps; `test-health179.py` is new here (predecessor harness, PASS here, successor to `test-health178.py` slot's predecessor); `test-health177.py` PASS HEALTH179, not in this run list here.
PASS here, ABSENT HEALTH179: `test-stocksess33.py`, `test-release161.py`, `test-tmpimage192.py` PASS rc0 here (ABSENT-SKIP HEALTH179, scripts PRESENT here).
ABSENT here, PASS HEALTH179 (successor slots): `test-hangsynth137.py` ABSENT here (HANGSYNTH136 PASS HEALTH179); `test-assets186.py` ABSENT-SKIP at turn here (ASSETS185 PASS HEALTH179, script landed endprobe, not rerun); `test-status149.py` ABSENT here (STATUS148 PASS HEALTH179).
ABSENT both sweeps: `test-push242.py`, `test-push243.py` ABSENT-SKIP both sweeps.
Newly listed PASS here: `test-health179.py` (predecessor harness), `test-stocksess33.py`, `test-release161.py`, `test-tmpimage192.py`.
Newly listed FAIL-STATE here: (none)
Newly listed ABSENT here: `test-hangsynth137.py` (successor), `test-assets186.py` (successor), `test-status149.py` (successor); `test-push242.py`, `test-push243.py` ABSENT both sweeps.
Not in this run list (in HEALTH179, no claim here): `test-health177.py`,
`test-hangsynth136.py`, `test-assets185.py`, `test-status148.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
Substitute in HEALTH179: `scripts/test-shafix71.py` extra PASS rc0.
Substitute designated here: `scripts/test-shafix71.py` substitute extra
row PASS rc0 (triggered by 5 ABSENT at turn).

In-flight state changes since HEALTH179: HEAD `d9d4d043dd335c2238209c6cd0811a5a7e02c3ca` HEALTH179 sweep stable, final probe `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` post-sweep → headstart `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` HEALTH180 start (stable headstart→prerun→turns→endprobe→end);
STATUS149 successor to STATUS148 PASS HEALTH179, ABSENT-SKIP here;
RELEASE161 ABSENT-SKIP HEALTH179, PASS rc0 here (script PRESENT);
HANGSYNTH137 successor to HANGSYNTH136 PASS HEALTH179, ABSENT-SKIP here;
ASSETS186 successor to ASSETS185 PASS HEALTH179, ABSENT-SKIP at turn here (landed endprobe, not rerun);
TMPIMAGE192 ABSENT-SKIP HEALTH179, PASS rc0 here (script PRESENT);
STOCKSESS33 ABSENT-SKIP HEALTH179, PASS rc0 here (script PRESENT);
SHAFIX83 PASS rc0 here (race verdict quoted rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits);
PUSH242/PUSH243 ABSENT-SKIP both sweeps; PUSH241 not in run list here (script PRESENT 10860 B, audit PRESENT 4493 B, state only);
excluded obsolete exact4 unchanged, not run.

FAIL-STATE detail prior sweep (for delta, not this sweep): (none HEALTH179 FAIL-STATE 0); this sweep 0 FAIL-STATE.

## Harness

- `scripts/test-health180.py` (stdlib): asserts count tokens
  (`PASS: 7`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 5`, `TOTAL: 13`), HEAD SHAs
  (`1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1`,
  `d9d4d043dd335c2238209c6cd0811a5a7e02c3ca`),
  `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`, `FAIL harnesses (0): (none)`,
  `FAIL-STATE harnesses (0): (none)`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (5): scripts/test-push242.py, scripts/test-push243.py, scripts/test-hangsynth137.py, scripts/test-assets186.py, scripts/test-status149.py`,
  `PASS7/ABSENT5-push242,push243,stocksess33,release161,tmpimage192`, `PASS7/ABSENT5-push242,push243,hangsynth137,assets186,status149`, `PASS7/FAIL-STATE0/ABSENT5-push242,push243,stocksess33,release161,tmpimage192`,
  `PASS7/FAIL-STATE0/ABSENT5-push242,push243,hangsynth137,assets186,status149`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS`,
  `Traceback count: 0`,
  `ABSENT-SKIP scripts/test-push242.py absent at turn`,
  `ABSENT-SKIP scripts/test-push243.py absent at turn`,
  `ABSENT-SKIP scripts/test-hangsynth137.py absent at turn`,
  `ABSENT-SKIP scripts/test-assets186.py absent at turn`,
  `ABSENT-SKIP scripts/test-status149.py absent at turn`,
  `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`,
  `rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits`,
  `Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.`,
  `seed: flipped count PASS: 7->3 rejected`, `ok   seed: flipped count PASS: 7->3 rejected`, `ok   seed: flipped count PASS: 6->3 rejected`, `ok   seed: flipped count PASS: 5->3 rejected`, `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`, `PASS`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status149.py`,
  `STATUS149-AUDIT.md`, `scripts/test-release161.py`, `RELEASE161-AUDIT.md`,
  `scripts/test-hangsynth137.py`, `HANGSYNTH137-AUDIT.md`,
  `scripts/test-assets186.py`, `ASSETS186-AUDIT.md`,
  `scripts/test-tmpimage192.py`, `TMPIMAGE192-AUDIT.md`,
  `scripts/test-stocksess33.py`, `STOCKSESS33-AUDIT.md`,
  `scripts/test-shafix83.py`, `SHAFIX83-AUDIT.md`,
  `scripts/test-push241.py`, `PUSH241-AUDIT.md`,
  `scripts/test-push242.py`, `PUSH242-AUDIT.md`,
  `scripts/test-push243.py`, `PUSH243-AUDIT.md`,
  `scripts/test-health179.py`, `HEALTH179-AUDIT.md`,
  `scripts/test-health178.py`, `HEALTH178-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-health177.py`, `scripts/test-hangsynth136.py`,
  `scripts/test-assets185.py`, `scripts/test-status148.py`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health180/` with count token
  flipped (`PASS: 7` → `PASS: 3`) must FAIL rc1
  (`logs/phase-health180-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health180-test-health180.py.log`).

## Cleanup

Scratch `tmp/phase-health180/` removed at lane end, verified absent
(`logs/phase-health180-cleanup.log`).
Deliverables only: `HEALTH180-AUDIT.md`, `scripts/test-health180.py`,
`logs/phase-health180-*.log`.
