# HEALTH174-AUDIT — harness health snapshot #174 (health173, health172, push238, push239, shafix83, stockready34, hangsynth133, release156, assets179, tmpimage187, status145, safety1; 12 listed, 7 executed PASS listed, 0 executed FAIL listed, 5 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH174 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health174/`, removed at end).
Evidence: `logs/phase-health174-*.log`, never staged by this lane.
Counts below are from the single sweep, one run each, no retry.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B, sizes unchanged);
forbidden-name file (short: outcome4) PRESENT 3673 B pre-existing, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push238 ABSENT-SKIP at turn,
push239 ABSENT-SKIP at turn, no push harness executed, no
remote-eq-HEAD lag failure line this sweep.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH174 in-flight state: brief states in-flight
STATUS145/RELEASE156/HANGSYNTH133/ASSETS179/TMPIMAGE187/STOCKREADY34/PUSH237
(HEALTH173 HEAD start 9f6aa7f446d6d734eb48143b6feb99d0d99c5a52, end a3078cf82f89862211c657b8a780f5773d711774 moved after endprobe; HEALTH174 actual start governs, see HEAD section).
SHAFIX83 race verdict quoted in HEALTH171: rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits
SHAFIX83 disposition verbatim: `Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.`
SHAFIX83 this sweep PASS rc0 (single run, no retry, no edits here).
HEAD first probe, prerun, all listed turns, endprobe and end this lane:
`a3078cf82f89862211c657b8a780f5773d711774` (stable, no move).

## HEAD (start/end)

- HEAD first probe (start): `a3078cf82f89862211c657b8a780f5773d711774`
  (`logs/phase-health174-headstart.log`, `logs/phase-health174-prerun.log`).
- HEAD prerun: `a3078cf82f89862211c657b8a780f5773d711774`.
- HEAD turns: all 12 listed + substitute at
  `a3078cf82f89862211c657b8a780f5773d711774` (HEAD-at-turn in each log).
- HEAD endprobe: `a3078cf82f89862211c657b8a780f5773d711774`
  (`logs/phase-health174-endprobe.log`).
- HEAD end: `a3078cf82f89862211c657b8a780f5773d711774`
  (`logs/phase-health174-end.log` re-probed before seed); start/turns/endprobe/end all a3078cf82f89862211c657b8a780f5773d711774.
- HEALTH173 noted HEAD start/turns/endprobe `9f6aa7f446d6d734eb48143b6feb99d0d99c5a52`, end `a3078cf82f89862211c657b8a780f5773d711774` (moved after endprobe); HEALTH174 actual start governs (`a3078cf82f89862211c657b8a780f5773d711774`, equal to HEALTH173 end).
- Prior HEAD: HEALTH173 start/turns/endprobe `9f6aa7f446d6d734eb48143b6feb99d0d99c5a52`, end `a3078cf82f89862211c657b8a780f5773d711774`;
  HEALTH172 start/turns/endprobe `106f87e2628c54c5cf884cc8444c5c431adb8d8d`, end `9f6aa7f446d6d734eb48143b6feb99d0d99c5a52`;
  HEALTH171 start/turns/endprobe `2e7d736edfa59509ec5025d7c664f8d6a2c4f77f`, end `106f87e2628c54c5cf884cc8444c5c431adb8d8d`;
  HEALTH170 start/turns/endprobe/end `2e7d736edfa59509ec5025d7c664f8d6a2c4f77f`;
  HEALTH169 start/turns/endprobe `a2aa749d164da4df6faaab91f65fe6ef3becaf55`, end `2e7d736edfa59509ec5025d7c664f8d6a2c4f77f`;
  HEALTH168 start/turns/endprobe `0c07af97866a1133a8acaa23a5c8ae37c56579ac`, end `abaa5edc9a314386a75e4422dfe3fca5ed8b737c`;
  HEALTH167 start/turns/endprobe `fb043f043a1b461c2142c02deaaffe4ab57be320`, end `0c07af97866a1133a8acaa23a5c8ae37c56579ac`;
  HEALTH166 start/turns/endprobe/end `67187280a58b5349dda8b4e67b6e7c73b024ab10`;
  HEALTH165 start/turns/endprobe/end `9a483dfe1cec786fc26dc355e25907ff7e03d99b`;
  HEALTH164 start/turns/endprobe/end `178e77456dd6293acb52d7cb56d6aca2bd24464a`.
- ABSENT-SKIP: 5 at turn — `scripts/test-push238.py`,
  `scripts/test-push239.py`, `scripts/test-hangsynth133.py`,
  `scripts/test-tmpimage187.py`, `scripts/test-status145.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health174-test-shafix71-substitute.log`).
  `scripts/test-tmpimage187.py` ABSENT at prerun/turn/endprobe, PRESENT 4518 B at end (`logs/phase-health174-end.log`, landed after its turn, no retry); `TMPIMAGE187-AUDIT.md` PRESENT 20540 B at end (ABSENT at prerun/endprobe);
  `scripts/test-status145.py` ABSENT at prerun/turn/endprobe/end; `STATUS145-AUDIT.md` ABSENT at prerun, PRESENT 54337 B at endprobe/end;
  `scripts/test-stockready34.py` PRESENT at prerun/turn/endprobe (10380 B); `STOCKREADY34-AUDIT.md` PRESENT 11648 B at prerun/endprobe/end;
  `scripts/test-release156.py` PRESENT at prerun/turn/endprobe (15464 B); `RELEASE156-AUDIT.md` PRESENT 29261 B;
  `scripts/test-assets179.py` PRESENT at prerun/turn/endprobe (6022 B); `ASSETS179-AUDIT.md` PRESENT 19017 B.

## Results (13 table rows: 12 listed, 5 ABSENT-SKIP at turn, 1 substitute extra; 8 executed runs; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health173.py | 0 | (none) | logs/phase-health174-test-health173.log |
 | scripts/test-health172.py | 0 | (none) | logs/phase-health174-test-health172.log |
 | scripts/test-push238.py | ABSENT-SKIP | (none) | logs/phase-health174-test-push238.log |
 | scripts/test-push239.py | ABSENT-SKIP | (none) | logs/phase-health174-test-push239.log |
 | scripts/test-shafix83.py | 0 | (none) | logs/phase-health174-test-shafix83.log |
 | scripts/test-stockready34.py | 0 | (none) | logs/phase-health174-test-stockready34.log |
 | scripts/test-hangsynth133.py | ABSENT-SKIP | (none) | logs/phase-health174-test-hangsynth133.log |
 | scripts/test-release156.py | 0 | (none) | logs/phase-health174-test-release156.log |
 | scripts/test-assets179.py | 0 | (none) | logs/phase-health174-test-assets179.log |
 | scripts/test-tmpimage187.py | ABSENT-SKIP | (none) | logs/phase-health174-test-tmpimage187.log |
 | scripts/test-status145.py | ABSENT-SKIP | (none) | logs/phase-health174-test-status145.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health174-test-safety1.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health174-test-shafix71-substitute.log |

Per-log overall lines: health173 `PASS`;
health172 `PASS`;
push238 `ABSENT-SKIP scripts/test-push238.py absent at turn`;
push239 `ABSENT-SKIP scripts/test-push239.py absent at turn`;
shafix83 `PASS`;
stockready34 `PASS`;
hangsynth133 `ABSENT-SKIP scripts/test-hangsynth133.py absent at turn`;
release156 `RESULT PASS`;
assets179 `RESULT PASS`;
tmpimage187 `ABSENT-SKIP scripts/test-tmpimage187.py absent at turn`;
status145 `ABSENT-SKIP scripts/test-status145.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push remote-eq-HEAD line this sweep: (none — push238/push239 ABSENT-SKIP at turn, no push execution; class definition verbatim above).

FAIL classification:

- FAIL-STATE: 0 — none rc1 this sweep, one run each, no retry.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push238/push239 ABSENT-SKIP).
- ENV: 0 (no rc 124/timeout), one executed run each, no retry.
- ABSENT: 5 — `scripts/test-push238.py`, `scripts/test-push239.py`, `scripts/test-hangsynth133.py`, `scripts/test-tmpimage187.py`, `scripts/test-status145.py` absent at turn.
- `scripts/test-health173.py` — PASS rc0: script PRESENT 4904 B; `HEALTH173-AUDIT.md` PRESENT 21511 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 8->6 rejected`.
- `scripts/test-health172.py` — PASS rc0: script PRESENT 4740 B; `HEALTH172-AUDIT.md` PRESENT 20418 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 7->5 rejected`.
- `scripts/test-push238.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe/end; `PUSH238-AUDIT.md` ABSENT at prerun/endprobe/end.
- `scripts/test-push239.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe/end; `PUSH239-AUDIT.md` ABSENT at prerun/endprobe/end.
- `scripts/test-shafix83.py` — PASS rc0: script PRESENT 3339 B; `SHAFIX83-AUDIT.md` PRESENT 10870 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`; disposition verbatim `Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.`; race verdict quoted in HEALTH171: rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits.
- `scripts/test-stockready34.py` — PASS rc0: script PRESENT 10380 B; `STOCKREADY34-AUDIT.md` PRESENT 11648 B; `PASS`; seed line `ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected`.
- `scripts/test-hangsynth133.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe/end; `HANGSYNTH133-AUDIT.md` ABSENT at prerun/endprobe/end.
- `scripts/test-release156.py` — PASS rc0: script PRESENT 15464 B at prerun/turn/endprobe/end; `RELEASE156-AUDIT.md` PRESENT 29261 B; `RESULT PASS`.
- `scripts/test-assets179.py` — PASS rc0: script PRESENT 6022 B at prerun/turn/endprobe/end; `ASSETS179-AUDIT.md` PRESENT 19017 B; `RESULT PASS`.
- `scripts/test-tmpimage187.py` — ABSENT-SKIP at turn: script ABSENT at prerun/turn/endprobe, PRESENT 4518 B at end (landed after its turn, no retry per brief); `TMPIMAGE187-AUDIT.md` ABSENT at prerun/endprobe, PRESENT 20540 B at end.
- `scripts/test-status145.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe/end; `STATUS145-AUDIT.md` ABSENT at prerun, PRESENT 54337 B at endprobe/end.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name PRESENT 3673 B pre-existing, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS145 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status145.py` ABSENT at prerun/turn/endprobe/end; `STATUS145-AUDIT.md` ABSENT at prerun, PRESENT 54337 B at endprobe/end.
- RELEASE156 — in flight per brief, listed here PASS rc0:
  `scripts/test-release156.py` PRESENT 15464 B; `RELEASE156-AUDIT.md` PRESENT 29261 B.
- HANGSYNTH133 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth133.py` ABSENT at prerun/turn/endprobe/end; `HANGSYNTH133-AUDIT.md` ABSENT at prerun/endprobe/end.
- ASSETS179 — in flight per brief, listed here PASS rc0:
  `scripts/test-assets179.py` PRESENT 6022 B; `ASSETS179-AUDIT.md` PRESENT 19017 B.
- TMPIMAGE187 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-tmpimage187.py` ABSENT at prerun/turn/endprobe, PRESENT 4518 B at end; `TMPIMAGE187-AUDIT.md` ABSENT at prerun/endprobe, PRESENT 20540 B at end.
- STOCKREADY34 — in flight per brief, listed here PASS rc0:
  `scripts/test-stockready34.py` PRESENT 10380 B; `STOCKREADY34-AUDIT.md` PRESENT 11648 B.
- PUSH237 — in flight per brief, not in this run list, state only:
  `scripts/test-push237.py` PRESENT 10747 B at end; `PUSH237-AUDIT.md` PRESENT 4273 B at prerun/endprobe/end.

In-flight set per brief: STATUS145/RELEASE156/HANGSYNTH133/ASSETS179/TMPIMAGE187/STOCKREADY34/PUSH237 — state above each (HEALTH173 HEAD start 9f6aa7f446d6d734eb48143b6feb99d0d99c5a52, end a3078cf82f89862211c657b8a780f5773d711774 moved after endprobe; HEALTH174 actual start `a3078cf82f89862211c657b8a780f5773d711774` governs, stable prerun→turns→endprobe→end).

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
ABSENT harnesses (5): scripts/test-push238.py, scripts/test-push239.py, scripts/test-hangsynth133.py, scripts/test-tmpimage187.py, scripts/test-status145.py

## Delta vs HEALTH173 (PASS8/ABSENT4-push237,push238,phoneready31,hangsynth132)

HEALTH173 counts: PASS: 8, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 4, TOTAL: 13. HEALTH174 counts:
PASS: 7, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 5, TOTAL: 13. PASS count 8 → 7, FAIL-STATE 0 → 0,
ABSENT 4 → 5, TOTAL 13 → 13 (both incl. 1 substitute extra PASS).
Prior shorthand verbatim: PASS8/ABSENT4-push237,push238,phoneready31,hangsynth132
Shorthand: PASS8/ABSENT4-push237,push238,phoneready31,hangsynth132 HEALTH173 → PASS7/ABSENT5-push238,push239,hangsynth133,tmpimage187,status145 HEALTH174.
Full prior: PASS8/FAIL-STATE0/ABSENT4-push237,push238,phoneready31,hangsynth132
Full now: PASS7/FAIL-STATE0/ABSENT5-push238,push239,hangsynth133,tmpimage187,status145
Compact: PASS8/ABSENT4-push237,push238,phoneready31,hangsynth132
Compact now: PASS7/ABSENT5-push238,push239,hangsynth133,tmpimage187,status145
Compact absent-only prior: PASS8/ABSENT4-push237,push238,phoneready31,hangsynth132
Compact absent-only now: PASS7/ABSENT5-push238,push239,hangsynth133,tmpimage187,status145

Overlap PASS→PASS both sweeps (listed/successor slots): `test-health172.py`, `test-shafix83.py`, `test-safety1.py` PASS both sweeps; `test-release156.py` PASS here (successor slot, RELEASE155 PASS HEALTH173); `test-assets179.py` PASS here (successor slot, ASSETS178 PASS HEALTH173); `test-health173.py` is new here (predecessor harness, PASS here, successor to `test-health172.py` slot).
Successor-slot changes: `test-stockready34.py` PASS here (newly listed); `test-hangsynth133.py` ABSENT-SKIP here (successor, HANGSYNTH132 ABSENT-SKIP HEALTH173); `test-tmpimage187.py` ABSENT-SKIP at turn here (successor, TMPIMAGE185 PASS HEALTH173, script+audit landed after turn at end, no retry); `test-status145.py` ABSENT-SKIP here (successor, STATUS144 PASS HEALTH173, audit landed endprobe, script still ABSENT at end); `test-push238.py` ABSENT-SKIP both sweeps; `test-push239.py` newly listed ABSENT-SKIP here (successor slot to PUSH238); `test-health171.py` PASS HEALTH173 not in this run list (state only); `test-push237.py` ABSENT-SKIP HEALTH173 not in this run list here (PRESENT 10747 B at end, state only); `test-phoneready31.py` ABSENT-SKIP HEALTH173 not in this run list here.
Newly listed PASS here: `test-health173.py` (predecessor harness), `test-stockready34.py`.
Newly listed FAIL-STATE here: (none)
Newly listed ABSENT here: `test-push239.py`, `test-status145.py`, `test-tmpimage187.py` (successor/new slots); `test-hangsynth133.py` successor ABSENT here.
Not in this run list (in HEALTH173, no claim here): `test-health171.py`,
`test-push237.py`, `test-phoneready31.py`, `test-hangsynth132.py`, `test-release155.py`,
`test-assets178.py`, `test-tmpimage185.py`, `test-status144.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
Substitute in HEALTH173: `scripts/test-shafix71.py` extra PASS rc0.
Substitute designated here: `scripts/test-shafix71.py` substitute extra
row PASS rc0 (triggered by 5 ABSENT at turn).

In-flight state changes since HEALTH173: HEAD `9f6aa7f446d6d734eb48143b6feb99d0d99c5a52` HEALTH173 start/turns/endprobe, end `a3078cf82f89862211c657b8a780f5773d711774` (moved after endprobe) → `a3078cf82f89862211c657b8a780f5773d711774` HEALTH174 start (stable prerun→turns→endprobe→end);
STATUS145 successor to STATUS144 PASS HEALTH173, ABSENT-SKIP here (audit landed endprobe, script ABSENT at end);
RELEASE156 successor to RELEASE155 PASS HEALTH173, PASS rc0 here;
HANGSYNTH133 successor to HANGSYNTH132 ABSENT-SKIP HEALTH173, ABSENT-SKIP here;
ASSETS179 successor to ASSETS178 PASS HEALTH173, PASS rc0 here;
TMPIMAGE187 successor to TMPIMAGE185 PASS HEALTH173, ABSENT-SKIP at turn here (script+audit landed after turn, no retry);
STOCKREADY34 newly listed PASS rc0 here;
SHAFIX83 PASS rc0 here (race verdict quoted rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits);
PUSH238 ABSENT-SKIP here (also ABSENT HEALTH173 list); PUSH239 newly listed ABSENT-SKIP here; PUSH237 not in run list here (PRESENT 10747 B at end, state only); PHONEREADY31 not in run list here;
excluded obsolete exact4 unchanged, not run.

FAIL-STATE detail prior sweep (for delta, not this sweep): (none HEALTH173 FAIL-STATE 0); this sweep 0 FAIL-STATE.

## Harness

- `scripts/test-health174.py` (stdlib): asserts count tokens
  (`PASS: 7`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 5`, `TOTAL: 13`), HEAD SHAs
  (`a3078cf82f89862211c657b8a780f5773d711774`,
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
  `ABSENT harnesses (5): scripts/test-push238.py, scripts/test-push239.py, scripts/test-hangsynth133.py, scripts/test-tmpimage187.py, scripts/test-status145.py`,
  `PASS8/ABSENT4-push237,push238,phoneready31,hangsynth132`, `PASS7/ABSENT5-push238,push239,hangsynth133,tmpimage187,status145`, `PASS7/FAIL-STATE0/ABSENT5-push238,push239,hangsynth133,tmpimage187,status145`,
  `PASS8/FAIL-STATE0/ABSENT4-push237,push238,phoneready31,hangsynth132`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS`,
  `Traceback count: 0`,
  `ABSENT-SKIP scripts/test-push238.py absent at turn`,
  `ABSENT-SKIP scripts/test-push239.py absent at turn`,
  `ABSENT-SKIP scripts/test-hangsynth133.py absent at turn`,
  `ABSENT-SKIP scripts/test-tmpimage187.py absent at turn`,
  `ABSENT-SKIP scripts/test-status145.py absent at turn`,
  `rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits`,
  `Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.`,
  `seed: flipped count PASS: 7->5 rejected`, `ok   seed: flipped count PASS: 7->5 rejected`, `ok   seed: flipped count PASS: 8->6 rejected`, `ok   seed: flipped count PASS: 10->8 rejected`, `ok   seed: flipped count PASS: 6->4 rejected`, `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`, `ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected`, `PASS`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status145.py`,
  `STATUS145-AUDIT.md`, `scripts/test-release156.py`, `RELEASE156-AUDIT.md`,
  `scripts/test-hangsynth133.py`, `HANGSYNTH133-AUDIT.md`,
  `scripts/test-assets179.py`, `ASSETS179-AUDIT.md`,
  `scripts/test-tmpimage187.py`, `TMPIMAGE187-AUDIT.md`,
  `scripts/test-stockready34.py`, `STOCKREADY34-AUDIT.md`,
  `scripts/test-shafix83.py`, `SHAFIX83-AUDIT.md`,
  `scripts/test-push237.py`, `PUSH237-AUDIT.md`,
  `scripts/test-push238.py`, `PUSH238-AUDIT.md`,
  `scripts/test-push239.py`, `PUSH239-AUDIT.md`,
  `scripts/test-health173.py`, `HEALTH173-AUDIT.md`,
  `scripts/test-health172.py`, `HEALTH172-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-health171.py`,
  `scripts/test-phoneready31.py`,
  `scripts/test-hangsynth132.py`, `scripts/test-release155.py`,
  `scripts/test-assets178.py`, `scripts/test-tmpimage185.py`,
  `scripts/test-status144.py`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health174/` with count token
  flipped (`PASS: 7` → `PASS: 5`) must FAIL rc1
  (`logs/phase-health174-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health174-test-health174.py.log`).

## Cleanup

Scratch `tmp/phase-health174/` removed at lane end, verified absent
(`logs/phase-health174-cleanup.log`).
Deliverables only: `HEALTH174-AUDIT.md`, `scripts/test-health174.py`,
`logs/phase-health174-*.log`.
