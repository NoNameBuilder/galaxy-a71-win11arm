# HEALTH172-AUDIT — harness health snapshot #172 (health171, health170, push236, push237, shafix83, devsess31, hangsynth131, release154, assets176, tmpimage184, status143, safety1; 12 listed, 7 executed PASS listed, 0 executed FAIL listed, 5 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH172 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health172/`, removed at end).
Evidence: `logs/phase-health172-*.log`, never staged by this lane.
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

NOTE HEALTH172 in-flight state: brief states in-flight
STATUS143/RELEASE154/HANGSYNTH131/ASSETS176/TMPIMAGE184/DEVSESS31/PUSH235
(HEALTH171 HEAD start 2e7d736edfa59509ec5025d7c664f8d6a2c4f77f stable prerun→turns→endprobe, end 106f87e2628c54c5cf884cc8444c5c431adb8d8d moved after endprobe; HEALTH172 actual start governs, see HEAD section).
SHAFIX83 race verdict quoted in HEALTH171: rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits
SHAFIX83 disposition verbatim: `Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.`
SHAFIX83 this sweep PASS rc0 (single run, no retry, no edits here).
HEAD first probe, prerun, all listed turns and endprobe this lane:
`106f87e2628c54c5cf884cc8444c5c431adb8d8d`; HEAD moved after endprobe to
`9f6aa7f446d6d734eb48143b6feb99d0d99c5a52` (re-probed after sweep, before seed).

## HEAD (start/end)

- HEAD first probe (start): `106f87e2628c54c5cf884cc8444c5c431adb8d8d`
  (`logs/phase-health172-headstart.log`, `logs/phase-health172-prerun.log`).
- HEAD prerun: `106f87e2628c54c5cf884cc8444c5c431adb8d8d`.
- HEAD turns: all 12 listed + substitute at
  `106f87e2628c54c5cf884cc8444c5c431adb8d8d` (HEAD-at-turn in each log).
- HEAD endprobe: `106f87e2628c54c5cf884cc8444c5c431adb8d8d`
  (`logs/phase-health172-endprobe.log`).
- HEAD end: `9f6aa7f446d6d734eb48143b6feb99d0d99c5a52`
  (`logs/phase-health172-end.log` re-probed before seed); start/turns/endprobe at 106f87e2628c54c5cf884cc8444c5c431adb8d8d, end at 9f6aa7f446d6d734eb48143b6feb99d0d99c5a52.
- HEALTH171 noted HEAD start/turns/endprobe `2e7d736edfa59509ec5025d7c664f8d6a2c4f77f`, end `106f87e2628c54c5cf884cc8444c5c431adb8d8d` (moved after endprobe); HEALTH172 actual start governs (`106f87e2628c54c5cf884cc8444c5c431adb8d8d`, equal to HEALTH171 end).
- Prior HEAD: HEALTH171 start/turns/endprobe `2e7d736edfa59509ec5025d7c664f8d6a2c4f77f`, end `106f87e2628c54c5cf884cc8444c5c431adb8d8d`;
  HEALTH170 start/turns/endprobe/end `2e7d736edfa59509ec5025d7c664f8d6a2c4f77f`;
  HEALTH169 start/turns/endprobe `a2aa749d164da4df6faaab91f65fe6ef3becaf55`, end `2e7d736edfa59509ec5025d7c664f8d6a2c4f77f`;
  HEALTH168 start/turns/endprobe `0c07af97866a1133a8acaa23a5c8ae37c56579ac`, end `abaa5edc9a314386a75e4422dfe3fca5ed8b737c`;
  HEALTH167 start/turns/endprobe `fb043f043a1b461c2142c02deaaffe4ab57be320`, end `0c07af97866a1133a8acaa23a5c8ae37c56579ac`;
  HEALTH166 start/turns/endprobe/end `67187280a58b5349dda8b4e67b6e7c73b024ab10`;
  HEALTH165 start/turns/endprobe/end `9a483dfe1cec786fc26dc355e25907ff7e03d99b`;
  HEALTH164 start/turns/endprobe/end `178e77456dd6293acb52d7cb56d6aca2bd24464a`.
- ABSENT-SKIP: 5 at turn — `scripts/test-push236.py`,
  `scripts/test-push237.py`, `scripts/test-hangsynth131.py`,
  `scripts/test-release154.py`, `scripts/test-status143.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health172-test-shafix71-substitute.log`).
  `scripts/test-status143.py` PRESENT 16615 B at endprobe (ABSENT at turn, no retry).

## Results (13 table rows: 12 listed, 5 ABSENT-SKIP at turn, 1 substitute extra; 8 executed runs; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health171.py | 0 | (none) | logs/phase-health172-test-health171.py.log |
 | scripts/test-health170.py | 0 | (none) | logs/phase-health172-test-health170.py.log |
 | scripts/test-push236.py | ABSENT-SKIP | (none) | logs/phase-health172-test-push236.py.log |
 | scripts/test-push237.py | ABSENT-SKIP | (none) | logs/phase-health172-test-push237.py.log |
 | scripts/test-shafix83.py | 0 | (none) | logs/phase-health172-test-shafix83.py.log |
 | scripts/test-devsess31.py | 0 | (none) | logs/phase-health172-test-devsess31.py.log |
 | scripts/test-hangsynth131.py | ABSENT-SKIP | (none) | logs/phase-health172-test-hangsynth131.py.log |
 | scripts/test-release154.py | ABSENT-SKIP | (none) | logs/phase-health172-test-release154.py.log |
 | scripts/test-assets176.py | 0 | (none) | logs/phase-health172-test-assets176.py.log |
 | scripts/test-tmpimage184.py | 0 | (none) | logs/phase-health172-test-tmpimage184.py.log |
 | scripts/test-status143.py | ABSENT-SKIP | (none) | logs/phase-health172-test-status143.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health172-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health172-test-shafix71-substitute.log |

Per-log overall lines: health171 `PASS`;
health170 `PASS`;
push236 `ABSENT-SKIP scripts/test-push236.py absent at turn`;
push237 `ABSENT-SKIP scripts/test-push237.py absent at turn`;
shafix83 `PASS`;
devsess31 `RESULT PASS: 0 failure(s), 95 checks`;
hangsynth131 `ABSENT-SKIP scripts/test-hangsynth131.py absent at turn`;
release154 `ABSENT-SKIP scripts/test-release154.py absent at turn`;
assets176 `RESULT PASS`;
tmpimage184 `PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`;
status143 `ABSENT-SKIP scripts/test-status143.py absent at turn`;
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
- ABSENT: 5 — `scripts/test-push236.py`, `scripts/test-push237.py`, `scripts/test-hangsynth131.py`, `scripts/test-release154.py`, `scripts/test-status143.py` absent at turn.
- `scripts/test-health171.py` — PASS rc0: script PRESENT 4471 B; `HEALTH171-AUDIT.md` PRESENT 18982 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 10->8 rejected`.
- `scripts/test-health170.py` — PASS rc0: script PRESENT 4704 B; `HEALTH170-AUDIT.md` PRESENT 20473 B; `PASS`; seed line `ok   seed: flipped count PASS: 6->4 rejected`.
- `scripts/test-push236.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH236-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-push237.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH237-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix83.py` — PASS rc0: script PRESENT 3339 B; `SHAFIX83-AUDIT.md` PRESENT 10870 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`; disposition verbatim `Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.`; race verdict quoted in HEALTH171: rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits.
- `scripts/test-devsess31.py` — PASS rc0: script PRESENT 6808 B; `DEVSESS31-AUDIT.md` PRESENT 19202 B; `RESULT PASS: 0 failure(s), 95 checks`.
- `scripts/test-hangsynth131.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `HANGSYNTH131-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-release154.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `RELEASE154-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-assets176.py` — PASS rc0: script PRESENT 6238 B; `ASSETS176-AUDIT.md` PRESENT 20463 B; `RESULT PASS`.
- `scripts/test-tmpimage184.py` — PASS rc0: script PRESENT 4404 B; `TMPIMAGE184-AUDIT.md` PRESENT 20364 B; `PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status143.py` — ABSENT-SKIP at turn: script ABSENT at prerun/turn, PRESENT 16615 B at endprobe (landed after its turn, no retry per brief); `STATUS143-AUDIT.md` PRESENT 50964 B at prerun/endprobe.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name PRESENT 3673 B pre-existing, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS143 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-status143.py` ABSENT at prerun/turn, PRESENT 16615 B at endprobe; `STATUS143-AUDIT.md` PRESENT 50964 B.
- RELEASE154 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-release154.py` ABSENT at prerun/turn/endprobe; `RELEASE154-AUDIT.md` ABSENT at prerun/endprobe.
- HANGSYNTH131 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth131.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH131-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS176 — in flight per brief, listed here PASS rc0:
  `scripts/test-assets176.py` PRESENT 6238 B; `ASSETS176-AUDIT.md` PRESENT 20463 B.
- TMPIMAGE184 — in flight per brief, listed here PASS rc0:
  `scripts/test-tmpimage184.py` PRESENT 4404 B; `TMPIMAGE184-AUDIT.md` PRESENT 20364 B.
- DEVSESS31 — in flight per brief, listed here PASS rc0:
  `scripts/test-devsess31.py` PRESENT 6808 B; `DEVSESS31-AUDIT.md` PRESENT 19202 B.
- PUSH235 — in flight per brief, not in this run list, state only:
  `scripts/test-push235.py` PRESENT 10927 B; `PUSH235-AUDIT.md` PRESENT 4574 B at prerun/endprobe.

In-flight set per brief: STATUS143/RELEASE154/HANGSYNTH131/ASSETS176/TMPIMAGE184/DEVSESS31/PUSH235 — state above each (HEALTH171 HEAD start 2e7d736edfa59509ec5025d7c664f8d6a2c4f77f, end 106f87e2628c54c5cf884cc8444c5c431adb8d8d moved after endprobe; HEALTH172 actual start `106f87e2628c54c5cf884cc8444c5c431adb8d8d` governs, stable prerun→turns→endprobe, moved after endprobe to 9f6aa7f446d6d734eb48143b6feb99d0d99c5a52).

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
ABSENT harnesses (5): scripts/test-push236.py, scripts/test-push237.py, scripts/test-hangsynth131.py, scripts/test-release154.py, scripts/test-status143.py

## Delta vs HEALTH171 (PASS10/ABSENT2-push236,push237)

HEALTH171 counts: PASS: 10, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 2, TOTAL: 13. HEALTH172 counts:
PASS: 7, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 5, TOTAL: 13. PASS count 10 → 7, FAIL-STATE 0 → 0,
ABSENT 2 → 5, TOTAL 13 → 13 (both incl. 1 substitute extra PASS).
Prior shorthand verbatim: PASS10/ABSENT2-push236,push237
Shorthand: PASS10/ABSENT2-push236,push237 HEALTH171 → PASS7/ABSENT5-push236,push237,hangsynth131,release154,status143 HEALTH172.
Full prior: PASS10/FAIL-STATE0/ABSENT2-push236,push237
Full now: PASS7/FAIL-STATE0/ABSENT5-push236,push237,hangsynth131,release154,status143
Compact: PASS10/ABSENT2-push236,push237
Compact now: PASS7/ABSENT5-push236,push237,hangsynth131,release154,status143
Compact absent-only prior: PASS10/ABSENT2-push236,push237
Compact absent-only now: PASS7/ABSENT5-push236,push237,hangsynth131,release154,status143

Overlap PASS→PASS both sweeps (listed/successor slots): `test-health170.py`, `test-shafix83.py`, `test-safety1.py` PASS both sweeps; `test-assets176.py` PASS here (successor slot, ASSETS175 PASS HEALTH171); `test-tmpimage184.py` PASS here (successor slot, TMPIMAGE183 PASS HEALTH171); `test-health171.py` is new here (predecessor harness, PASS here, successor to `test-health170.py` slot).
Successor-slot PASS→ABSENT here: `test-hangsynth131.py` ABSENT-SKIP here (successor, HANGSYNTH130 PASS HEALTH171); `test-release154.py` ABSENT-SKIP here (successor, RELEASE152 PASS HEALTH171); `test-status143.py` ABSENT-SKIP at turn here (successor, STATUS142 PASS HEALTH171; script landed PRESENT 16615 B at endprobe, no retry).
Successor-slot changes: `test-push236.py` ABSENT-SKIP both sweeps; `test-push237.py` ABSENT-SKIP both sweeps (newly listed HEALTH171); `test-devsess31.py` newly listed PASS here; `test-pitgate28.py` PASS HEALTH171 not in this run list (state only, PRESENT 7549 B, `PITGATE28-AUDIT.md` PRESENT 8743 B); `test-health169.py` PASS HEALTH171 not in this run list.
Newly listed PASS here: `test-health171.py` (predecessor harness), `test-devsess31.py`, `test-assets176.py`, `test-tmpimage184.py`.
Newly listed FAIL-STATE here: (none)
Newly listed ABSENT here: `test-hangsynth131.py`, `test-release154.py`, `test-status143.py` (successor slots); `test-assets176.py`/`test-tmpimage184.py` successors PASS here.
Not in this run list (in HEALTH171, no claim here): `test-health169.py`,
`test-pitgate28.py`, `test-hangsynth130.py`, `test-release152.py`,
`test-assets175.py`, `test-tmpimage183.py`, `test-status142.py`,
`test-push235.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
Substitute in HEALTH171: `scripts/test-shafix71.py` extra PASS rc0.
Substitute designated here: `scripts/test-shafix71.py` substitute extra
row PASS rc0 (triggered by 5 ABSENT at turn).

In-flight state changes since HEALTH171: HEAD `2e7d736edfa59509ec5025d7c664f8d6a2c4f77f` HEALTH171 start/turns/endprobe, end `106f87e2628c54c5cf884cc8444c5c431adb8d8d` (moved after endprobe) → `106f87e2628c54c5cf884cc8444c5c431adb8d8d` HEALTH172 start (stable prerun→turns→endprobe, moved after endprobe to `9f6aa7f446d6d734eb48143b6feb99d0d99c5a52`);
STATUS143 successor to STATUS142 PASS HEALTH171, ABSENT-SKIP at turn here (landed endprobe, no retry);
RELEASE154 successor to RELEASE152 PASS HEALTH171, ABSENT-SKIP here;
HANGSYNTH131 successor to HANGSYNTH130 PASS HEALTH171, ABSENT-SKIP here;
ASSETS176 successor to ASSETS175 PASS HEALTH171, PASS rc0 here;
TMPIMAGE184 successor to TMPIMAGE183 PASS HEALTH171, PASS rc0 here;
DEVSESS31 newly listed PASS rc0 here;
SHAFIX83 PASS rc0 here (race verdict quoted rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits);
PUSH235 not in run list here (PRESENT 10927 B post-sweep, was ABSENT HEALTH171); PUSH236 ABSENT-SKIP here; PUSH237 ABSENT-SKIP here;
excluded obsolete exact4 unchanged, not run.

FAIL-STATE detail prior sweep (for delta, not this sweep): (none HEALTH171 FAIL-STATE 0); this sweep 0 FAIL-STATE.

## Harness

- `scripts/test-health172.py` (stdlib): asserts count tokens
  (`PASS: 7`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 5`, `TOTAL: 13`), HEAD SHAs
  (`9f6aa7f446d6d734eb48143b6feb99d0d99c5a52`,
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
  `ABSENT harnesses (5): scripts/test-push236.py, scripts/test-push237.py, scripts/test-hangsynth131.py, scripts/test-release154.py, scripts/test-status143.py`,
  `PASS10/ABSENT2-push236,push237`, `PASS7/ABSENT5-push236,push237,hangsynth131,release154,status143`, `PASS7/FAIL-STATE0/ABSENT5-push236,push237,hangsynth131,release154,status143`,
  `PASS10/FAIL-STATE0/ABSENT2-push236,push237`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS: 0 failure(s), 95 checks`,
  `RESULT PASS`,
  `PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`,
  `Traceback count: 0`,
  `ABSENT-SKIP scripts/test-push236.py absent at turn`,
  `ABSENT-SKIP scripts/test-push237.py absent at turn`,
  `ABSENT-SKIP scripts/test-hangsynth131.py absent at turn`,
  `ABSENT-SKIP scripts/test-release154.py absent at turn`,
  `ABSENT-SKIP scripts/test-status143.py absent at turn`,
  `rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits`,
  `Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.`,
  `seed: flipped count PASS: 7->5 rejected`, `ok   seed: flipped count PASS: 7->5 rejected`, `ok   seed: flipped count PASS: 10->8 rejected`, `ok   seed: flipped count PASS: 6->4 rejected`, `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`, `PASS`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status143.py`,
  `STATUS143-AUDIT.md`, `scripts/test-release154.py`, `RELEASE154-AUDIT.md`,
  `scripts/test-hangsynth131.py`, `HANGSYNTH131-AUDIT.md`,
  `scripts/test-assets176.py`, `ASSETS176-AUDIT.md`,
  `scripts/test-tmpimage184.py`, `TMPIMAGE184-AUDIT.md`,
  `scripts/test-devsess31.py`, `DEVSESS31-AUDIT.md`,
  `scripts/test-shafix83.py`, `SHAFIX83-AUDIT.md`,
  `scripts/test-push235.py`, `PUSH235-AUDIT.md`,
  `scripts/test-push236.py`, `PUSH236-AUDIT.md`,
  `scripts/test-push237.py`, `PUSH237-AUDIT.md`,
  `scripts/test-health171.py`, `HEALTH171-AUDIT.md`,
  `scripts/test-health170.py`, `HEALTH170-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-health169.py`, `HEALTH169-AUDIT.md`,
  `scripts/test-pitgate28.py`, `PITGATE28-AUDIT.md`,
  `scripts/test-hangsynth130.py`, `scripts/test-release152.py`,
  `scripts/test-assets175.py`, `scripts/test-tmpimage183.py`,
  `scripts/test-status142.py`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health172/` with count token
  flipped (`PASS: 7` → `PASS: 5`) must FAIL rc1
  (`logs/phase-health172-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health172-test-health172.py.log`).

## Cleanup

Scratch `tmp/phase-health172/` removed at lane end, verified absent
(`logs/phase-health172-cleanup.log`).
Deliverables only: `HEALTH172-AUDIT.md`, `scripts/test-health172.py`,
`logs/phase-health172-*.log`.
