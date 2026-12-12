# HEALTH178-AUDIT — harness health snapshot #178 (health177, health176, push241, push242, shafix83, stockready35, hangsynth136, release160, assets184, tmpimage191, status148, safety1; 12 listed, 6 executed PASS listed, 0 executed FAIL listed, 6 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH178 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health178/`, removed at end).
Evidence: `logs/phase-health178-*.log`, never staged by this lane.
Counts below are from the single sweep, one run each, no retry.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B, sizes unchanged);
forbidden-name file (short: outcome4) PRESENT 3673 B pre-existing, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push241 ABSENT-SKIP at turn,
push242 ABSENT-SKIP at turn, no push harness executed, no
remote-eq-HEAD lag failure line this sweep.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH178 in-flight state: brief states in-flight
STATUS148/RELEASE160/HANGSYNTH136/ASSETS184/TMPIMAGE191/STOCKREADY35/PUSH240
(HEALTH177 HEAD start/sweep-end 922e45fc stable, final probe d9d4d043 post-sweep; actual start governs, see HEAD section).
SHAFIX83 race verdict quoted in HEALTH171: rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits
SHAFIX83 disposition verbatim: `Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.`
SHAFIX83 this sweep PASS rc0 (single run, no retry, no edits here).
HEAD headstart, prerun, all listed turns, endprobe and end this lane:
`d9d4d043dd335c2238209c6cd0811a5a7e02c3ca` (stable, no move during sweep).

## HEAD (start/end)

- HEAD initial probe (pre-sweep): `d9d4d043dd335c2238209c6cd0811a5a7e02c3ca`
  (brief stated `HEALTH177 HEAD start/sweep-end 922e45fc stable, final probe d9d4d043 post-sweep; actual start governs`).
- HEAD start (headstart): `d9d4d043dd335c2238209c6cd0811a5a7e02c3ca`
  (`logs/phase-health178-headstart.log`, `logs/phase-health178-prerun.log`).
  Actual sweep start `d9d4d043dd335c2238209c6cd0811a5a7e02c3ca` governs.
- HEAD prerun: `d9d4d043dd335c2238209c6cd0811a5a7e02c3ca`.
- HEAD turns: all 12 listed + substitute at
  `d9d4d043dd335c2238209c6cd0811a5a7e02c3ca` (HEAD-at-turn in each log).
- HEAD endprobe: `d9d4d043dd335c2238209c6cd0811a5a7e02c3ca`
  (`logs/phase-health178-endprobe.log`).
- HEAD end: `d9d4d043dd335c2238209c6cd0811a5a7e02c3ca`
  (`logs/phase-health178-end.log` re-probed before seed); headstart/turns/endprobe/end all d9d4d043dd335c2238209c6cd0811a5a7e02c3ca.
- HEALTH177 noted HEAD start/sweep-end `922e45fc4ac9995de5bff6fe60388457b6404590` (stable), final probe `d9d4d043dd335c2238209c6cd0811a5a7e02c3ca` post-sweep;
  HEALTH178 actual start governs (`d9d4d043dd335c2238209c6cd0811a5a7e02c3ca`, same as HEALTH177 final probe).
- Prior HEAD: HEALTH177 start/turns/endprobe/end `922e45fc4ac9995de5bff6fe60388457b6404590`;
  HEALTH176 start/turns/endprobe/end `922e45fc4ac9995de5bff6fe60388457b6404590`;
  HEALTH175 start/turns/endprobe/end `7d53cd4c9c24e4e6f2d6a5a319a96479d2ce992f`;
  HEALTH174 start/turns/endprobe/end `a3078cf82f89862211c657b8a780f5773d711774`;
  HEALTH173 start/turns/endprobe `9f6aa7f446d6d734eb48143b6feb99d0d99c5a52`, end `a3078cf82f89862211c657b8a780f5773d711774`;
  HEALTH172 start/turns/endprobe `106f87e2628c54c5cf884cc8444c5c431adb8d8d`, end `9f6aa7f446d6d734eb48143b6feb99d0d99c5a52`;
  HEALTH171 start/turns/endprobe `2e7d736edfa59509ec5025d7c664f8d6a2c4f77f`, end `106f87e2628c54c5cf884cc8444c5c431adb8d8d`;
  HEALTH170 start/turns/endprobe/end `2e7d736edfa59509ec5025d7c664f8d6a2c4f77f`;
  HEALTH169 start/turns/endprobe `a2aa749d164da4df6faaab91f65fe6ef3becaf55`, end `2e7d736edfa59509ec5025d7c664f8d6a2c4f77f`;
  HEALTH168 start/turns/endprobe `0c07af97866a1133a8acaa23a5c8ae37c56579ac`, end `abaa5edc9a314386a75e4422dfe3fca5ed8b737c`;
  HEALTH167 start/turns/endprobe `fb043f043a1b461c2142c02deaaffe4ab57be320`, end `0c07af97866a1133a8acaa23a5c8ae37c56579ac`;
  HEALTH166 start/turns/endprobe/end `67187280a58b5349dda8b4e67b6e7c73b024ab10`;
  HEALTH165 start/turns/endprobe/end `9a483dfe1cec786fc26dc355e25907ff7e03d99b`;
  HEALTH164 start/turns/endprobe/end `178e77456dd6293acb52d7cb56d6aca2bd24464a`.
- ABSENT-SKIP: 6 at turn — `scripts/test-push241.py`,
  `scripts/test-push242.py`, `scripts/test-stockready35.py`,
  `scripts/test-hangsynth136.py`, `scripts/test-tmpimage191.py`,
  `scripts/test-status148.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health178-test-shafix71-substitute.log`).
  `scripts/test-push241.py` ABSENT at prerun/turn/endprobe/end; `PUSH241-AUDIT.md` ABSENT at prerun/endprobe/end;
  `scripts/test-push242.py` ABSENT at prerun/turn/endprobe/end; `PUSH242-AUDIT.md` ABSENT at prerun/endprobe/end;
  `scripts/test-stockready35.py` ABSENT at prerun/turn/endprobe/end; `STOCKREADY35-AUDIT.md` PRESENT 9360 B at prerun/endprobe/end;
  `scripts/test-hangsynth136.py` ABSENT at prerun/turn/endprobe/end; `HANGSYNTH136-AUDIT.md` ABSENT at prerun/endprobe/end;
  `scripts/test-tmpimage191.py` ABSENT at prerun/turn/endprobe/end; `TMPIMAGE191-AUDIT.md` PRESENT 21409 B at prerun/endprobe/end;
  `scripts/test-status148.py` ABSENT at prerun/turn/endprobe/end; `STATUS148-AUDIT.md` ABSENT at prerun/endprobe/end;
  `scripts/test-push240.py` PRESENT 10599 B at prerun/endprobe/end (state only, not in run list); `PUSH240-AUDIT.md` PRESENT 4216 B at prerun/endprobe/end;
  `scripts/test-phoneready32.py` PRESENT 9602 B at prerun/endprobe/end (prior-list state only); `PHONEREADY32-AUDIT.md` PRESENT 10471 B at prerun/endprobe/end;
  `scripts/test-hangsynth135.py` PRESENT 11688 B at prerun/endprobe/end (prior-list state only); `HANGSYNTH135-AUDIT.md` ABSENT at prerun/endprobe/end;
  `scripts/test-tmpimage190.py` PRESENT 4669 B at prerun/endprobe/end (prior-list state only); `TMPIMAGE190-AUDIT.md` PRESENT 20964 B at prerun/endprobe/end;
  `scripts/test-status147.py` PRESENT 17705 B at prerun/endprobe/end (prior-list state only); `STATUS147-AUDIT.md` PRESENT 56031 B at prerun/endprobe/end.

## Results (13 table rows: 12 listed, 6 ABSENT-SKIP at turn, 1 substitute extra; 7 executed runs; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health177.py | 0 | (none) | logs/phase-health178-test-health177.log |
 | scripts/test-health176.py | 0 | (none) | logs/phase-health178-test-health176.log |
 | scripts/test-push241.py | ABSENT-SKIP | (none) | logs/phase-health178-test-push241.log |
 | scripts/test-push242.py | ABSENT-SKIP | (none) | logs/phase-health178-test-push242.log |
 | scripts/test-shafix83.py | 0 | (none) | logs/phase-health178-test-shafix83.log |
 | scripts/test-stockready35.py | ABSENT-SKIP | (none) | logs/phase-health178-test-stockready35.log |
 | scripts/test-hangsynth136.py | ABSENT-SKIP | (none) | logs/phase-health178-test-hangsynth136.log |
 | scripts/test-release160.py | 0 | (none) | logs/phase-health178-test-release160.log |
 | scripts/test-assets184.py | 0 | (none) | logs/phase-health178-test-assets184.log |
 | scripts/test-tmpimage191.py | ABSENT-SKIP | (none) | logs/phase-health178-test-tmpimage191.log |
 | scripts/test-status148.py | ABSENT-SKIP | (none) | logs/phase-health178-test-status148.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health178-test-safety1.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health178-test-shafix71-substitute.log |

Per-log overall lines: health177 `PASS`;
health176 `PASS`;
push241 `ABSENT-SKIP scripts/test-push241.py absent at turn`;
push242 `ABSENT-SKIP scripts/test-push242.py absent at turn`;
shafix83 `PASS`;
stockready35 `ABSENT-SKIP scripts/test-stockready35.py absent at turn`;
hangsynth136 `ABSENT-SKIP scripts/test-hangsynth136.py absent at turn`;
release160 `RESULT PASS`;
assets184 `RESULT PASS`;
tmpimage191 `ABSENT-SKIP scripts/test-tmpimage191.py absent at turn`;
status148 `ABSENT-SKIP scripts/test-status148.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push remote-eq-HEAD line this sweep: (none — push241/push242 ABSENT-SKIP at turn, no push execution; class definition verbatim above).

FAIL classification:

- FAIL-STATE: 0 — none rc1 this sweep, one run each, no retry.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push241/push242 ABSENT-SKIP).
- ENV: 0 (no rc 124/timeout), one executed run each, no retry.
- ABSENT: 6 — `scripts/test-push241.py`, `scripts/test-push242.py`, `scripts/test-stockready35.py`, `scripts/test-hangsynth136.py`, `scripts/test-tmpimage191.py`, `scripts/test-status148.py` absent at turn.
- `scripts/test-health177.py` — PASS rc0: script PRESENT 4927 B; `HEALTH177-AUDIT.md` PRESENT 23140 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 5->3 rejected`.
- `scripts/test-health176.py` — PASS rc0: script PRESENT 5017 B; `HEALTH176-AUDIT.md` PRESENT 23084 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 5->3 rejected`; historical seed line `ok   seed: flipped count PASS: 7->5 rejected`.
- `scripts/test-push241.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe/end; `PUSH241-AUDIT.md` ABSENT at prerun/endprobe/end.
- `scripts/test-push242.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe/end; `PUSH242-AUDIT.md` ABSENT at prerun/endprobe/end.
- `scripts/test-shafix83.py` — PASS rc0: script PRESENT 3339 B; `SHAFIX83-AUDIT.md` PRESENT 10870 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`; disposition verbatim `Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.`; race verdict quoted in HEALTH171: rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits.
- `scripts/test-stockready35.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe/end; `STOCKREADY35-AUDIT.md` PRESENT 9360 B at prerun/endprobe/end.
- `scripts/test-hangsynth136.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe/end; `HANGSYNTH136-AUDIT.md` ABSENT at prerun/endprobe/end.
- `scripts/test-release160.py` — PASS rc0: script PRESENT 15318 B at prerun/turn/endprobe/end; `RELEASE160-AUDIT.md` PRESENT 28028 B at prerun/endprobe/end; `RESULT PASS`.
- `scripts/test-assets184.py` — PASS rc0: script PRESENT 7344 B at prerun/turn/endprobe/end; `ASSETS184-AUDIT.md` PRESENT 22174 B at prerun/endprobe/end; `RESULT PASS`.
- `scripts/test-tmpimage191.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe/end; `TMPIMAGE191-AUDIT.md` PRESENT 21409 B at prerun/endprobe/end.
- `scripts/test-status148.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe/end; `STATUS148-AUDIT.md` ABSENT at prerun/endprobe/end.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name PRESENT 3673 B pre-existing, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS148 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status148.py` ABSENT at prerun/turn/endprobe/end; `STATUS148-AUDIT.md` ABSENT at prerun/endprobe/end.
- RELEASE160 — in flight per brief, listed here PASS rc0:
  `scripts/test-release160.py` PRESENT 15318 B at prerun/turn/endprobe/end; `RELEASE160-AUDIT.md` PRESENT 28028 B at prerun/endprobe/end.
- HANGSYNTH136 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth136.py` ABSENT at prerun/turn/endprobe/end; `HANGSYNTH136-AUDIT.md` ABSENT at prerun/endprobe/end.
- ASSETS184 — in flight per brief, listed here PASS rc0:
  `scripts/test-assets184.py` PRESENT 7344 B at prerun/turn/endprobe/end; `ASSETS184-AUDIT.md` PRESENT 22174 B at prerun/endprobe/end.
- TMPIMAGE191 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-tmpimage191.py` ABSENT at prerun/turn/endprobe/end; `TMPIMAGE191-AUDIT.md` PRESENT 21409 B at prerun/endprobe/end.
- STOCKREADY35 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-stockready35.py` ABSENT at prerun/turn/endprobe/end; `STOCKREADY35-AUDIT.md` PRESENT 9360 B at prerun/endprobe/end.
- PUSH240 — in flight per brief, not in this run list, state only:
  `scripts/test-push240.py` PRESENT 10599 B at prerun/endprobe/end; `PUSH240-AUDIT.md` PRESENT 4216 B at prerun/endprobe/end.

In-flight set per brief: STATUS148/RELEASE160/HANGSYNTH136/ASSETS184/TMPIMAGE191/STOCKREADY35/PUSH240 — state above each (HEALTH177 HEAD start/sweep-end 922e45fc stable, final probe d9d4d043 post-sweep; actual start governs `d9d4d043dd335c2238209c6cd0811a5a7e02c3ca`, stable headstart→prerun→turns→endprobe→end).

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
ABSENT harnesses (6): scripts/test-push241.py, scripts/test-push242.py, scripts/test-stockready35.py, scripts/test-hangsynth136.py, scripts/test-tmpimage191.py, scripts/test-status148.py

## Delta vs HEALTH177 (PASS5/ABSENT7-push241,push242,phoneready32,hangsynth135,assets184,tmpimage190,status147)

HEALTH177 counts: PASS: 5, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 7, TOTAL: 13. HEALTH178 counts:
PASS: 6, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 6, TOTAL: 13. PASS count 5 → 6, FAIL-STATE 0 → 0,
ABSENT 7 → 6, TOTAL 13 → 13 (both incl. 1 substitute extra PASS).
Prior shorthand verbatim: PASS5/ABSENT7-push241,push242,phoneready32,hangsynth135,assets184,tmpimage190,status147
Shorthand: PASS5/ABSENT7-push241,push242,phoneready32,hangsynth135,assets184,tmpimage190,status147 HEALTH177 → PASS6/ABSENT6-push241,push242,stockready35,hangsynth136,tmpimage191,status148 HEALTH178.
Full prior: PASS5/FAIL-STATE0/ABSENT7-push241,push242,phoneready32,hangsynth135,assets184,tmpimage190,status147
Full now: PASS6/FAIL-STATE0/ABSENT6-push241,push242,stockready35,hangsynth136,tmpimage191,status148
Compact: PASS5/ABSENT7-push241,push242,phoneready32,hangsynth135,assets184,tmpimage190,status147
Compact now: PASS6/ABSENT6-push241,push242,stockready35,hangsynth136,tmpimage191,status148
Compact absent-only prior: PASS5/ABSENT7-push241,push242,phoneready32,hangsynth135,assets184,tmpimage190,status147
Compact absent-only now: PASS6/ABSENT6-push241,push242,stockready35,hangsynth136,tmpimage191,status148

Overlap PASS→PASS both sweeps (listed/successor slots): `test-health176.py`, `test-shafix83.py`, `test-release160.py`, `test-safety1.py` PASS both sweeps; `test-health177.py` is new here (predecessor harness, PASS here, successor to `test-health176.py` slot's predecessor); `test-assets184.py` PASS here (was ABSENT-SKIP at turn HEALTH177, script PRESENT here).
Successor-slot changes: `test-stockready35.py` newly listed ABSENT-SKIP here; `test-hangsynth136.py` ABSENT-SKIP here (successor, HANGSYNTH135 ABSENT-SKIP at turn HEALTH177, script PRESENT 11688 B state-only here); `test-assets184.py` PASS here (ABSENT-SKIP HEALTH177); `test-tmpimage191.py` ABSENT-SKIP here (successor, TMPIMAGE190 ABSENT-SKIP at turn HEALTH177, script PRESENT state-only here); `test-status148.py` ABSENT-SKIP here (successor, STATUS147 ABSENT-SKIP HEALTH177, script PRESENT state-only here); `test-push241.py` ABSENT-SKIP both sweeps; `test-push242.py` ABSENT-SKIP both sweeps; `test-phoneready32.py` ABSENT-SKIP at turn HEALTH177 not in this run list (state only, PRESENT here); `test-push240.py` ABSENT HEALTH177 not in this run list here (state only, PRESENT here).
Newly listed PASS here: `test-health177.py` (predecessor harness), `test-assets184.py` (now PRESENT).
Newly listed FAIL-STATE here: (none)
Newly listed ABSENT here: `test-stockready35.py`, `test-hangsynth136.py` (successor), `test-tmpimage191.py` (successor), `test-status148.py` (successor); `test-push241.py`, `test-push242.py` ABSENT both sweeps.
Not in this run list (in HEALTH177, no claim here): `test-health175.py`,
`test-phoneready32.py`, `test-hangsynth135.py`,
`test-tmpimage190.py`, `test-status147.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
Substitute in HEALTH177: `scripts/test-shafix71.py` extra PASS rc0.
Substitute designated here: `scripts/test-shafix71.py` substitute extra
row PASS rc0 (triggered by 6 ABSENT at turn).

In-flight state changes since HEALTH177: HEAD `922e45fc4ac9995de5bff6fe60388457b6404590` HEALTH177 start/turns/endprobe/end (stable) → initial probe `d9d4d043dd335c2238209c6cd0811a5a7e02c3ca`, headstart `d9d4d043dd335c2238209c6cd0811a5a7e02c3ca` HEALTH178 start (stable headstart→prerun→turns→endprobe→end);
STATUS148 successor to STATUS147 ABSENT-SKIP HEALTH177, ABSENT-SKIP here (STATUS147 script PRESENT state-only here);
RELEASE160 PASS rc0 both sweeps (script PRESENT 15318 B here, audit PRESENT here);
HANGSYNTH136 successor to HANGSYNTH135 ABSENT-SKIP at turn HEALTH177, ABSENT-SKIP here;
ASSETS184 ABSENT-SKIP HEALTH177, PASS rc0 here (script PRESENT);
TMPIMAGE191 successor to TMPIMAGE190 ABSENT-SKIP at turn HEALTH177, ABSENT-SKIP here;
STOCKREADY35 newly listed ABSENT-SKIP here;
SHAFIX83 PASS rc0 here (race verdict quoted rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits);
PUSH241 ABSENT-SKIP both sweeps; PUSH242 ABSENT-SKIP both sweeps; PUSH240 not in run list here (script PRESENT 10599 B, audit PRESENT 4216 B, state only);
excluded obsolete exact4 unchanged, not run.

FAIL-STATE detail prior sweep (for delta, not this sweep): (none HEALTH177 FAIL-STATE 0); this sweep 0 FAIL-STATE.

## Harness

- `scripts/test-health178.py` (stdlib): asserts count tokens
  (`PASS: 6`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 6`, `TOTAL: 13`), HEAD SHAs
  (`d9d4d043dd335c2238209c6cd0811a5a7e02c3ca`,
  `922e45fc4ac9995de5bff6fe60388457b6404590`,
  `7d53cd4c9c24e4e6f2d6a5a319a96479d2ce992f`,
  `a3078cf82f89862211c657b8a780f5773d711774`,
  `9f6aa7f446d6d734eb48143b6feb99d0d99c5a52`,
  `106f87e2628c54c5cf884cc8444c5c431adb8d8d`,
  `2e7d736edfa59509ec5025d7c664f8d6a2c4f77f`,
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
  `ABSENT harnesses (6): scripts/test-push241.py, scripts/test-push242.py, scripts/test-stockready35.py, scripts/test-hangsynth136.py, scripts/test-tmpimage191.py, scripts/test-status148.py`,
  `PASS5/ABSENT7-push241,push242,phoneready32,hangsynth135,assets184,tmpimage190,status147`, `PASS6/ABSENT6-push241,push242,stockready35,hangsynth136,tmpimage191,status148`, `PASS5/FAIL-STATE0/ABSENT7-push241,push242,phoneready32,hangsynth135,assets184,tmpimage190,status147`,
  `PASS6/FAIL-STATE0/ABSENT6-push241,push242,stockready35,hangsynth136,tmpimage191,status148`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS`,
  `Traceback count: 0`,
  `ABSENT-SKIP scripts/test-push241.py absent at turn`,
  `ABSENT-SKIP scripts/test-push242.py absent at turn`,
  `ABSENT-SKIP scripts/test-stockready35.py absent at turn`,
  `ABSENT-SKIP scripts/test-hangsynth136.py absent at turn`,
  `ABSENT-SKIP scripts/test-tmpimage191.py absent at turn`,
  `ABSENT-SKIP scripts/test-status148.py absent at turn`,
  `rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits`,
  `Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.`,
  `seed: flipped count PASS: 6->3 rejected`, `ok   seed: flipped count PASS: 6->3 rejected`, `ok   seed: flipped count PASS: 5->3 rejected`, `ok   seed: flipped count PASS: 7->5 rejected`, `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`, `PASS`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status148.py`,
  `STATUS148-AUDIT.md`, `scripts/test-release160.py`, `RELEASE160-AUDIT.md`,
  `scripts/test-hangsynth136.py`, `HANGSYNTH136-AUDIT.md`,
  `scripts/test-assets184.py`, `ASSETS184-AUDIT.md`,
  `scripts/test-tmpimage191.py`, `TMPIMAGE191-AUDIT.md`,
  `scripts/test-stockready35.py`, `STOCKREADY35-AUDIT.md`,
  `scripts/test-shafix83.py`, `SHAFIX83-AUDIT.md`,
  `scripts/test-push240.py`, `PUSH240-AUDIT.md`,
  `scripts/test-push241.py`, `PUSH241-AUDIT.md`,
  `scripts/test-push242.py`, `PUSH242-AUDIT.md`,
  `scripts/test-health177.py`, `HEALTH177-AUDIT.md`,
  `scripts/test-health176.py`, `HEALTH176-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-health175.py`,
  `scripts/test-phoneready32.py`, `PHONEREADY32-AUDIT.md`,
  `scripts/test-hangsynth135.py`, `HANGSYNTH135-AUDIT.md`,
  `scripts/test-release159.py`,
  `scripts/test-assets183.py`, `scripts/test-tmpimage190.py`, `TMPIMAGE190-AUDIT.md`,
  `scripts/test-status147.py`, `STATUS147-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health178/` with count token
  flipped (`PASS: 6` → `PASS: 3`) must FAIL rc1
  (`logs/phase-health178-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health178-test-health178.py.log`).

## Cleanup

Scratch `tmp/phase-health178/` removed at lane end, verified absent
(`logs/phase-health178-cleanup.log`).
Deliverables only: `HEALTH178-AUDIT.md`, `scripts/test-health178.py`,
`logs/phase-health178-*.log`.
