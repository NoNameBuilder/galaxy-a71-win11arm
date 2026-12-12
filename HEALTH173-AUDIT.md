# HEALTH173-AUDIT — harness health snapshot #173 (health172, health171, push237, push238, shafix83, phoneready31, hangsynth132, release155, assets178, tmpimage185, status144, safety1; 12 listed, 8 executed PASS listed, 0 executed FAIL listed, 4 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH173 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health173/`, removed at end).
Evidence: `logs/phase-health173-*.log`, never staged by this lane.
Counts below are from the single sweep, one run each, no retry.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B, sizes unchanged);
forbidden-name file (short: outcome4) PRESENT 3673 B pre-existing, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push237 ABSENT-SKIP at turn,
push238 ABSENT-SKIP at turn, no push harness executed, no
remote-eq-HEAD lag failure line this sweep.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH173 in-flight state: brief states in-flight
STATUS144/RELEASE155/HANGSYNTH132/ASSETS178/TMPIMAGE185/PHONEREADY31/PUSH237
(HEALTH172 HEAD start 106f87e2628c54c5cf884cc8444c5c431adb8d8d, end 9f6aa7f446d6d734eb48143b6feb99d0d99c5a52 moved after endprobe; HEALTH173 actual start governs, see HEAD section).
SHAFIX83 race verdict quoted in HEALTH171: rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits
SHAFIX83 disposition verbatim: `Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.`
SHAFIX83 this sweep PASS rc0 (single run, no retry, no edits here).
HEAD first probe, prerun, all listed turns and endprobe this lane:
`9f6aa7f446d6d734eb48143b6feb99d0d99c5a52`; HEAD moved after endprobe to
`a3078cf82f89862211c657b8a780f5773d711774` (re-probed after sweep, before seed).

## HEAD (start/end)

- HEAD first probe (start): `9f6aa7f446d6d734eb48143b6feb99d0d99c5a52`
  (`logs/phase-health173-headstart.log`, `logs/phase-health173-prerun.log`).
- HEAD prerun: `9f6aa7f446d6d734eb48143b6feb99d0d99c5a52`.
- HEAD turns: all 12 listed + substitute at
  `9f6aa7f446d6d734eb48143b6feb99d0d99c5a52` (HEAD-at-turn in each log).
- HEAD endprobe: `9f6aa7f446d6d734eb48143b6feb99d0d99c5a52`
  (`logs/phase-health173-endprobe.log`).
- HEAD end: `a3078cf82f89862211c657b8a780f5773d711774`
  (`logs/phase-health173-end.log` re-probed before seed); start/turns/endprobe at 9f6aa7f446d6d734eb48143b6feb99d0d99c5a52, end at a3078cf82f89862211c657b8a780f5773d711774.
- HEALTH172 noted HEAD start/turns/endprobe `106f87e2628c54c5cf884cc8444c5c431adb8d8d`, end `9f6aa7f446d6d734eb48143b6feb99d0d99c5a52` (moved after endprobe); HEALTH173 actual start governs (`9f6aa7f446d6d734eb48143b6feb99d0d99c5a52`, equal to HEALTH172 end).
- Prior HEAD: HEALTH172 start/turns/endprobe `106f87e2628c54c5cf884cc8444c5c431adb8d8d`, end `9f6aa7f446d6d734eb48143b6feb99d0d99c5a52`;
  HEALTH171 start/turns/endprobe `2e7d736edfa59509ec5025d7c664f8d6a2c4f77f`, end `106f87e2628c54c5cf884cc8444c5c431adb8d8d`;
  HEALTH170 start/turns/endprobe/end `2e7d736edfa59509ec5025d7c664f8d6a2c4f77f`;
  HEALTH169 start/turns/endprobe `a2aa749d164da4df6faaab91f65fe6ef3becaf55`, end `2e7d736edfa59509ec5025d7c664f8d6a2c4f77f`;
  HEALTH168 start/turns/endprobe `0c07af97866a1133a8acaa23a5c8ae37c56579ac`, end `abaa5edc9a314386a75e4422dfe3fca5ed8b737c`;
  HEALTH167 start/turns/endprobe `fb043f043a1b461c2142c02deaaffe4ab57be320`, end `0c07af97866a1133a8acaa23a5c8ae37c56579ac`;
  HEALTH166 start/turns/endprobe/end `67187280a58b5349dda8b4e67b6e7c73b024ab10`;
  HEALTH165 start/turns/endprobe/end `9a483dfe1cec786fc26dc355e25907ff7e03d99b`;
  HEALTH164 start/turns/endprobe/end `178e77456dd6293acb52d7cb56d6aca2bd24464a`.
- ABSENT-SKIP: 4 at turn — `scripts/test-push237.py`,
  `scripts/test-push238.py`, `scripts/test-phoneready31.py`,
  `scripts/test-hangsynth132.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health173-test-shafix71-substitute.log`).
  `scripts/test-phoneready31.py` PRESENT 9490 B at endprobe (ABSENT at turn, no retry);
  `scripts/test-release155.py` ABSENT at prerun, PRESENT at turn (15343 B at endprobe, first turn, no retry);
  `scripts/test-assets178.py` ABSENT at prerun, PRESENT at turn (6040 B at endprobe);
  `scripts/test-status144.py` ABSENT at prerun, PRESENT at turn (16347 B at endprobe).

## Results (13 table rows: 12 listed, 4 ABSENT-SKIP at turn, 1 substitute extra; 9 executed runs; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health172.py | 0 | (none) | logs/phase-health173-test-health172.py.log |
 | scripts/test-health171.py | 0 | (none) | logs/phase-health173-test-health171.py.log |
 | scripts/test-push237.py | ABSENT-SKIP | (none) | logs/phase-health173-test-push237.py.log |
 | scripts/test-push238.py | ABSENT-SKIP | (none) | logs/phase-health173-test-push238.py.log |
 | scripts/test-shafix83.py | 0 | (none) | logs/phase-health173-test-shafix83.py.log |
 | scripts/test-phoneready31.py | ABSENT-SKIP | (none) | logs/phase-health173-test-phoneready31.py.log |
 | scripts/test-hangsynth132.py | ABSENT-SKIP | (none) | logs/phase-health173-test-hangsynth132.py.log |
 | scripts/test-release155.py | 0 | (none) | logs/phase-health173-test-release155.py.log |
 | scripts/test-assets178.py | 0 | (none) | logs/phase-health173-test-assets178.py.log |
 | scripts/test-tmpimage185.py | 0 | (none) | logs/phase-health173-test-tmpimage185.py.log |
 | scripts/test-status144.py | 0 | (none) | logs/phase-health173-test-status144.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health173-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health173-test-shafix71-substitute.log |

Per-log overall lines: health172 `PASS`;
health171 `PASS`;
push237 `ABSENT-SKIP scripts/test-push237.py absent at turn`;
push238 `ABSENT-SKIP scripts/test-push238.py absent at turn`;
shafix83 `PASS`;
phoneready31 `ABSENT-SKIP scripts/test-phoneready31.py absent at turn`;
hangsynth132 `ABSENT-SKIP scripts/test-hangsynth132.py absent at turn`;
release155 `RESULT PASS`;
assets178 `RESULT PASS`;
tmpimage185 `PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`;
status144 `RESULT PASS`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push remote-eq-HEAD line this sweep: (none — push237/push238 ABSENT-SKIP at turn, no push execution; class definition verbatim above).

FAIL classification:

- FAIL-STATE: 0 — none rc1 this sweep, one run each, no retry.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push237/push238 ABSENT-SKIP).
- ENV: 0 (no rc 124/timeout), one executed run each, no retry.
- ABSENT: 4 — `scripts/test-push237.py`, `scripts/test-push238.py`, `scripts/test-phoneready31.py`, `scripts/test-hangsynth132.py` absent at turn.
- `scripts/test-health172.py` — PASS rc0: script PRESENT 4740 B; `HEALTH172-AUDIT.md` PRESENT 20418 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 7->5 rejected`.
- `scripts/test-health171.py` — PASS rc0: script PRESENT 4471 B; `HEALTH171-AUDIT.md` PRESENT 18982 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 10->8 rejected`.
- `scripts/test-push237.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH237-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-push238.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH238-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix83.py` — PASS rc0: script PRESENT 3339 B; `SHAFIX83-AUDIT.md` PRESENT 10870 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`; disposition verbatim `Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.`; race verdict quoted in HEALTH171: rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits.
- `scripts/test-phoneready31.py` — ABSENT-SKIP at turn: script ABSENT at prerun/turn, PRESENT 9490 B at endprobe (landed after its turn, no retry per brief); `PHONEREADY31-AUDIT.md` PRESENT 10336 B at endprobe (ABSENT at prerun).
- `scripts/test-hangsynth132.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `HANGSYNTH132-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-release155.py` — PASS rc0: script ABSENT at prerun, PRESENT at turn, 15343 B at endprobe; `RELEASE155-AUDIT.md` PRESENT 29002 B at prerun, 29316 B at endprobe; `RESULT PASS`.
- `scripts/test-assets178.py` — PASS rc0: script ABSENT at prerun, PRESENT at turn, 6040 B at endprobe; `ASSETS178-AUDIT.md` PRESENT 19340 B at prerun/endprobe; `RESULT PASS`.
- `scripts/test-tmpimage185.py` — PASS rc0: script PRESENT 4404 B; `TMPIMAGE185-AUDIT.md` PRESENT 20367 B; `PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status144.py` — PASS rc0: script ABSENT at prerun, PRESENT at turn, 16347 B at endprobe; `STATUS144-AUDIT.md` ABSENT at prerun, PRESENT 52031 B at endprobe; `RESULT PASS`.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name PRESENT 3673 B pre-existing, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS144 — in flight per brief, listed here PASS rc0:
  `scripts/test-status144.py` ABSENT at prerun, PRESENT at turn (16347 B at endprobe); `STATUS144-AUDIT.md` ABSENT at prerun, PRESENT 52031 B at endprobe.
- RELEASE155 — in flight per brief, listed here PASS rc0:
  `scripts/test-release155.py` ABSENT at prerun, PRESENT at turn (15343 B at endprobe); `RELEASE155-AUDIT.md` PRESENT 29002 B at prerun, 29316 B at endprobe.
- HANGSYNTH132 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth132.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH132-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS178 — in flight per brief, listed here PASS rc0:
  `scripts/test-assets178.py` ABSENT at prerun, PRESENT at turn (6040 B at endprobe); `ASSETS178-AUDIT.md` PRESENT 19340 B at prerun/endprobe.
- TMPIMAGE185 — in flight per brief, listed here PASS rc0:
  `scripts/test-tmpimage185.py` PRESENT 4404 B; `TMPIMAGE185-AUDIT.md` PRESENT 20367 B.
- PHONEREADY31 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-phoneready31.py` ABSENT at prerun/turn, PRESENT 9490 B at endprobe; `PHONEREADY31-AUDIT.md` ABSENT at prerun, PRESENT 10336 B at endprobe.
- PUSH237 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push237.py` ABSENT at prerun/turn/endprobe; `PUSH237-AUDIT.md` ABSENT at prerun/endprobe.

In-flight set per brief: STATUS144/RELEASE155/HANGSYNTH132/ASSETS178/TMPIMAGE185/PHONEREADY31/PUSH237 — state above each (HEALTH172 HEAD start 106f87e2628c54c5cf884cc8444c5c431adb8d8d, end 9f6aa7f446d6d734eb48143b6feb99d0d99c5a52 moved after endprobe; HEALTH173 actual start `9f6aa7f446d6d734eb48143b6feb99d0d99c5a52` governs, stable prerun→turns→endprobe, moved after endprobe to a3078cf82f89862211c657b8a780f5773d711774).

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
ABSENT harnesses (4): scripts/test-push237.py, scripts/test-push238.py, scripts/test-phoneready31.py, scripts/test-hangsynth132.py

## Delta vs HEALTH172 (PASS7/ABSENT5-push236,push237,hangsynth131,release154,status143)

HEALTH172 counts: PASS: 7, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 5, TOTAL: 13. HEALTH173 counts:
PASS: 8, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 4, TOTAL: 13. PASS count 7 → 8, FAIL-STATE 0 → 0,
ABSENT 5 → 4, TOTAL 13 → 13 (both incl. 1 substitute extra PASS).
Prior shorthand verbatim: PASS7/ABSENT5-push236,push237,hangsynth131,release154,status143
Shorthand: PASS7/ABSENT5-push236,push237,hangsynth131,release154,status143 HEALTH172 → PASS8/ABSENT4-push237,push238,phoneready31,hangsynth132 HEALTH173.
Full prior: PASS7/FAIL-STATE0/ABSENT5-push236,push237,hangsynth131,release154,status143
Full now: PASS8/FAIL-STATE0/ABSENT4-push237,push238,phoneready31,hangsynth132
Compact: PASS7/ABSENT5-push236,push237,hangsynth131,release154,status143
Compact now: PASS8/ABSENT4-push237,push238,phoneready31,hangsynth132
Compact absent-only prior: PASS7/ABSENT5-push236,push237,hangsynth131,release154,status143
Compact absent-only now: PASS8/ABSENT4-push237,push238,phoneready31,hangsynth132

Overlap PASS→PASS both sweeps (listed/successor slots): `test-health171.py`, `test-shafix83.py`, `test-safety1.py` PASS both sweeps; `test-assets178.py` PASS here (successor slot, ASSETS176 PASS HEALTH172, script landed before turn); `test-tmpimage185.py` PASS here (successor slot, TMPIMAGE184 PASS HEALTH172); `test-health172.py` is new here (predecessor harness, PASS here, successor to `test-health171.py` slot).
Successor-slot changes: `test-release155.py` PASS here (successor, RELEASE154 ABSENT-SKIP HEALTH172, script landed before turn); `test-status144.py` PASS here (successor, STATUS143 ABSENT-SKIP at turn HEALTH172, script landed before turn); `test-hangsynth132.py` ABSENT-SKIP here (successor, HANGSYNTH131 ABSENT-SKIP HEALTH172); `test-push237.py` ABSENT-SKIP both sweeps; `test-push238.py` newly listed ABSENT-SKIP here (successor slot to PUSH237); `test-phoneready31.py` newly listed ABSENT-SKIP at turn here (landed PRESENT 9490 B at endprobe, no retry); `test-health170.py` PASS HEALTH172 not in this run list (state only); `test-devsess31.py` PASS HEALTH172 not in this run list.
Newly listed PASS here: `test-health172.py` (predecessor harness), `test-release155.py`, `test-assets178.py`, `test-tmpimage185.py`, `test-status144.py`.
Newly listed FAIL-STATE here: (none)
Newly listed ABSENT here: `test-push238.py`, `test-phoneready31.py` (newly listed slots); `test-hangsynth132.py` successor ABSENT here.
Not in this run list (in HEALTH172, no claim here): `test-health170.py`,
`test-devsess31.py`, `test-hangsynth131.py`, `test-release154.py`,
`test-assets176.py`, `test-tmpimage184.py`, `test-status143.py`,
`test-push236.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
Substitute in HEALTH172: `scripts/test-shafix71.py` extra PASS rc0.
Substitute designated here: `scripts/test-shafix71.py` substitute extra
row PASS rc0 (triggered by 4 ABSENT at turn).

In-flight state changes since HEALTH172: HEAD `106f87e2628c54c5cf884cc8444c5c431adb8d8d` HEALTH172 start/turns/endprobe, end `9f6aa7f446d6d734eb48143b6feb99d0d99c5a52` (moved after endprobe) → `9f6aa7f446d6d734eb48143b6feb99d0d99c5a52` HEALTH173 start (stable prerun→turns→endprobe, moved after endprobe to `a3078cf82f89862211c657b8a780f5773d711774`);
STATUS144 successor to STATUS143 ABSENT-SKIP at turn HEALTH172, PASS rc0 here (script landed before turn);
RELEASE155 successor to RELEASE154 ABSENT-SKIP HEALTH172, PASS rc0 here (script landed before turn);
HANGSYNTH132 successor to HANGSYNTH131 ABSENT-SKIP HEALTH172, ABSENT-SKIP here;
ASSETS178 successor to ASSETS176 PASS HEALTH172, PASS rc0 here (script landed before turn);
TMPIMAGE185 successor to TMPIMAGE184 PASS HEALTH172, PASS rc0 here;
PHONEREADY31 newly listed ABSENT-SKIP at turn here (landed endprobe, no retry);
SHAFIX83 PASS rc0 here (race verdict quoted rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits);
PUSH237 ABSENT-SKIP here (also ABSENT HEALTH172 list); PUSH238 newly listed ABSENT-SKIP here; PUSH236 not in run list here (PRESENT 10790 B post-sweep);
excluded obsolete exact4 unchanged, not run.

FAIL-STATE detail prior sweep (for delta, not this sweep): (none HEALTH172 FAIL-STATE 0); this sweep 0 FAIL-STATE.

## Harness

- `scripts/test-health173.py` (stdlib): asserts count tokens
  (`PASS: 8`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 4`, `TOTAL: 13`), HEAD SHAs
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
  `ABSENT harnesses (4): scripts/test-push237.py, scripts/test-push238.py, scripts/test-phoneready31.py, scripts/test-hangsynth132.py`,
  `PASS7/ABSENT5-push236,push237,hangsynth131,release154,status143`, `PASS8/ABSENT4-push237,push238,phoneready31,hangsynth132`, `PASS8/FAIL-STATE0/ABSENT4-push237,push238,phoneready31,hangsynth132`,
  `PASS7/FAIL-STATE0/ABSENT5-push236,push237,hangsynth131,release154,status143`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS`,
  `PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`,
  `Traceback count: 0`,
  `ABSENT-SKIP scripts/test-push237.py absent at turn`,
  `ABSENT-SKIP scripts/test-push238.py absent at turn`,
  `ABSENT-SKIP scripts/test-phoneready31.py absent at turn`,
  `ABSENT-SKIP scripts/test-hangsynth132.py absent at turn`,
  `rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits`,
  `Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.`,
  `seed: flipped count PASS: 8->6 rejected`, `ok   seed: flipped count PASS: 8->6 rejected`, `ok   seed: flipped count PASS: 7->5 rejected`, `ok   seed: flipped count PASS: 10->8 rejected`, `ok   seed: flipped count PASS: 6->4 rejected`, `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`, `PASS`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status144.py`,
  `STATUS144-AUDIT.md`, `scripts/test-release155.py`, `RELEASE155-AUDIT.md`,
  `scripts/test-hangsynth132.py`, `HANGSYNTH132-AUDIT.md`,
  `scripts/test-assets178.py`, `ASSETS178-AUDIT.md`,
  `scripts/test-tmpimage185.py`, `TMPIMAGE185-AUDIT.md`,
  `scripts/test-phoneready31.py`, `PHONEREADY31-AUDIT.md`,
  `scripts/test-shafix83.py`, `SHAFIX83-AUDIT.md`,
  `scripts/test-push237.py`, `PUSH237-AUDIT.md`,
  `scripts/test-push238.py`, `PUSH238-AUDIT.md`,
  `scripts/test-health172.py`, `HEALTH172-AUDIT.md`,
  `scripts/test-health171.py`, `HEALTH171-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-health170.py`, `HEALTH170-AUDIT.md`,
  `scripts/test-devsess31.py`, `DEVSESS31-AUDIT.md`,
  `scripts/test-hangsynth131.py`, `scripts/test-release154.py`,
  `scripts/test-assets176.py`, `ASSETS176-AUDIT.md`,
  `scripts/test-tmpimage184.py`, `TMPIMAGE184-AUDIT.md`,
  `scripts/test-status143.py`, `STATUS143-AUDIT.md`,
  `scripts/test-push236.py`, `PUSH236-AUDIT.md`,
  `scripts/test-push235.py`, `PUSH235-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health173/` with count token
  flipped (`PASS: 8` → `PASS: 6`) must FAIL rc1
  (`logs/phase-health173-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health173-test-health173.py.log`).

## Cleanup

Scratch `tmp/phase-health173/` removed at lane end, verified absent
(`logs/phase-health173-cleanup.log`).
Deliverables only: `HEALTH173-AUDIT.md`, `scripts/test-health173.py`,
`logs/phase-health173-*.log`.
