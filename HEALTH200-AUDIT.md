# HEALTH200-AUDIT — harness health snapshot #200 (health199, health198, push259, push260, shafix85, photorec35, hangsynth151, release184, assets208, tmpimage216, status166, safety1; 12 listed, 7 executed PASS listed, 0 executed FAIL listed, 5 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH200 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health200/`, removed at end).
Evidence: `logs/phase-health200-*.log`, never staged by this lane.
Counts below are from the single sweep, one logged run each, no retry.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) pre-existing 3673 B, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push259 ABSENT-SKIP at turn,
push260 ABSENT-SKIP at turn, no remote-eq-HEAD lag failure line this sweep.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH200 in-flight state: brief states in-flight
STATUS166/RELEASE184/HANGSYNTH151/ASSETS208/TMPIMAGE216/PHONEREADY37/PUSH259
(HEALTH199 HEAD end 15b63f7062dd51c688103bc94a31935d64574298; actual start governs).
HEAD start/prerun/turns/endprobe `45cb09838371c3630578f654411dc52fe5c5a62e` (stable through sweep; actual start governs `45cb09838371c3630578f654411dc52fe5c5a62e`).

## HEAD (start/end)

- HEAD start (headstart): `45cb09838371c3630578f654411dc52fe5c5a62e`
  (`logs/phase-health200-headstart.log`, `logs/phase-health200-prerun.log`).
- HEAD prerun: `45cb09838371c3630578f654411dc52fe5c5a62e`.
- HEAD turns: all 12 listed + substitute at
  `45cb09838371c3630578f654411dc52fe5c5a62e` (HEAD-at-turn in each log; stable through sweep turns).
- HEAD endprobe: `45cb09838371c3630578f654411dc52fe5c5a62e`
  (`logs/phase-health200-endprobe.log`; stable through sweep).
- HEAD end: `45cb09838371c3630578f654411dc52fe5c5a62e` at audit write (actual end governs in
  `logs/phase-health200-seed.log`, `logs/phase-health200-cleanup.log`, `logs/phase-health200-test-health200.py.log`).
- HEALTH199 HEAD start/end `15b63f7062dd51c688103bc94a31935d64574298` quoted for delta history.
- HEALTH199 HEAD end 15b63f7062dd51c688103bc94a31935d64574298; actual start governs
- HEALTH198 HEAD start/end `284f6d29fdc953532a21600ef5806147f109bac4` quoted for delta history.
- ABSENT-SKIP: 5 at turn — `scripts/test-push259.py`,
  `scripts/test-push260.py`, `scripts/test-hangsynth151.py`,
  `scripts/test-release184.py`, `scripts/test-assets208.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health200-test-shafix71-substitute.log`).
  `scripts/test-health199.py` PRESENT 5607 B at prerun/turn/endprobe; `HEALTH199-AUDIT.md` PRESENT 22729 B at prerun/endprobe;
  `scripts/test-health198.py` PRESENT 4622 B at prerun/turn/endprobe; `HEALTH198-AUDIT.md` PRESENT 21477 B at prerun/endprobe;
  `scripts/test-push259.py` ABSENT at prerun/turn/endprobe; `PUSH259-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-push260.py` ABSENT at prerun/turn/endprobe; `PUSH260-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix85.py` PRESENT 3629 B at prerun/turn/endprobe; `SHAFIX85-AUDIT.md` PRESENT 6376 B at prerun/endprobe;
  `scripts/test-photorec35.py` PRESENT 7446 B at prerun/turn/endprobe; `PHOTOREC35-AUDIT.md` PRESENT 12411 B at prerun/endprobe;
  `scripts/test-hangsynth151.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH151-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-release184.py` ABSENT at prerun/turn, PRESENT 15962 B at endprobe (landed after turn, not run here, no retry); `RELEASE184-AUDIT.md` PRESENT 30738 B at prerun/endprobe;
  `scripts/test-assets208.py` ABSENT at prerun/turn/endprobe; `ASSETS208-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-tmpimage216.py` PRESENT 4046 B at prerun/turn/endprobe; `TMPIMAGE216-AUDIT.md` PRESENT 21024 B at prerun/endprobe;
  `scripts/test-status166.py` PRESENT 15299 B at prerun/turn/endprobe; `STATUS166-AUDIT.md` PRESENT 43548 B at prerun/endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/turn/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe.
  `scripts/test-phoneready37.py` ABSENT at prerun/endprobe; `PHONEREADY37-AUDIT.md` ABSENT at prerun/endprobe (in-flight, not in run list).

## Results (13 table rows: 12 listed, 5 ABSENT-SKIP at turn, 1 substitute extra; 7 executed listed runs + 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health199.py | 0 | (none) | logs/phase-health200-test-health199.py.log |
 | scripts/test-health198.py | 0 | (none) | logs/phase-health200-test-health198.py.log |
 | scripts/test-push259.py | ABSENT-SKIP | (none) | logs/phase-health200-test-push259.py.log |
 | scripts/test-push260.py | ABSENT-SKIP | (none) | logs/phase-health200-test-push260.py.log |
 | scripts/test-shafix85.py | 0 | (none) | logs/phase-health200-test-shafix85.py.log |
 | scripts/test-photorec35.py | 0 | (none) | logs/phase-health200-test-photorec35.py.log |
 | scripts/test-hangsynth151.py | ABSENT-SKIP | (none) | logs/phase-health200-test-hangsynth151.py.log |
 | scripts/test-release184.py | ABSENT-SKIP | (none) | logs/phase-health200-test-release184.py.log |
 | scripts/test-assets208.py | ABSENT-SKIP | (none) | logs/phase-health200-test-assets208.py.log |
 | scripts/test-tmpimage216.py | 0 | (none) | logs/phase-health200-test-tmpimage216.py.log |
 | scripts/test-status166.py | 0 | (none) | logs/phase-health200-test-status166.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health200-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health200-test-shafix71-substitute.log |

Per-log overall lines: health199 `PASS`;
health198 `PASS`;
push259 `ABSENT-SKIP scripts/test-push259.py absent at turn`;
push260 `ABSENT-SKIP scripts/test-push260.py absent at turn`;
shafix85 `PASS`;
photorec35 `OVERALL PASS`;
hangsynth151 `ABSENT-SKIP scripts/test-hangsynth151.py absent at turn`;
release184 `ABSENT-SKIP scripts/test-release184.py absent at turn`;
assets208 `ABSENT-SKIP scripts/test-assets208.py absent at turn`;
tmpimage216 `PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 25 STALE_CANDIDATE_COUNT 0 1366644356`;
status166 `RESULT PASS`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push remote-eq-HEAD line this sweep: none (push259 ABSENT-SKIP, push260 ABSENT-SKIP; class definition verbatim above).

FAIL classification:

- FAIL-STATE: 0 — none this sweep, one logged run each, no retry.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push259/push260 ABSENT-SKIP).
- ENV: 0 (no rc 124/timeout), one executed run each, no retry.
- ABSENT: 5 — `scripts/test-push259.py`, `scripts/test-push260.py`, `scripts/test-hangsynth151.py`, `scripts/test-release184.py`, `scripts/test-assets208.py` absent at turn.
- `scripts/test-health199.py` — PASS rc0: script PRESENT 5607 B; `HEALTH199-AUDIT.md` PRESENT 22729 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 10->3 rejected`.
- `scripts/test-health198.py` — PASS rc0: script PRESENT 4622 B; `HEALTH198-AUDIT.md` PRESENT 21477 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 6->3 rejected`.
- `scripts/test-push259.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH259-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-push260.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH260-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix85.py` — PASS rc0: script PRESENT 3629 B; `SHAFIX85-AUDIT.md` PRESENT 6376 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live line `ok    live hangsynth149 PASS-live rc=0 PASS=True`; verdict verbatim `Verdict: TRANSIENT-RACE-STOP-no-edit`.
- `scripts/test-photorec35.py` — PASS rc0: script PRESENT 7446 B; `PHOTOREC35-AUDIT.md` PRESENT 12411 B; `RESULT passes=88 fails=0 scratch_absent=True`; `OVERALL PASS`.
- `scripts/test-hangsynth151.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `HANGSYNTH151-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-release184.py` — ABSENT-SKIP: script ABSENT at prerun/turn, PRESENT 15962 B at endprobe (landed after turn, not run, no retry); `RELEASE184-AUDIT.md` PRESENT 30738 B.
- `scripts/test-assets208.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `ASSETS208-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-tmpimage216.py` — PASS rc0: script PRESENT 4046 B; `TMPIMAGE216-AUDIT.md` PRESENT 21024 B; overall `PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 25 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status166.py` — PASS rc0: script PRESENT 15299 B; `STATUS166-AUDIT.md` PRESENT 43548 B; overall `RESULT PASS`.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name pre-existing 3673 B, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS166 — in flight per brief, listed here PASS rc0:
  `scripts/test-status166.py` PRESENT 15299 B at prerun/turn/endprobe; `STATUS166-AUDIT.md` PRESENT 43548 B at prerun/endprobe.
- RELEASE184 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-release184.py` ABSENT at prerun/turn, PRESENT 15962 B at endprobe; `RELEASE184-AUDIT.md` PRESENT 30738 B at prerun/endprobe.
- HANGSYNTH151 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth151.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH151-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS208 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets208.py` ABSENT at prerun/turn/endprobe; `ASSETS208-AUDIT.md` ABSENT at prerun/endprobe.
- TMPIMAGE216 — in flight per brief, listed here PASS rc0:
  `scripts/test-tmpimage216.py` PRESENT 4046 B at prerun/turn/endprobe; `TMPIMAGE216-AUDIT.md` PRESENT 21024 B at prerun/endprobe.
- PHONEREADY37 — in flight per brief, not in run list:
  `scripts/test-phoneready37.py` ABSENT at prerun/endprobe; `PHONEREADY37-AUDIT.md` ABSENT at prerun/endprobe.
- PUSH259 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push259.py` ABSENT at prerun/turn/endprobe; `PUSH259-AUDIT.md` ABSENT at prerun/endprobe.

In-flight set per brief: STATUS166/RELEASE184/HANGSYNTH151/ASSETS208/TMPIMAGE216/PHONEREADY37/PUSH259 — state above each (HEALTH199 HEAD end 15b63f7062dd51c688103bc94a31935d64574298; actual start governs `45cb09838371c3630578f654411dc52fe5c5a62e` headstart/prerun/turns/endprobe).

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
7 listed executed runs + substitute, 0 FAIL-STATE among them.
PASS 7 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 5 = 12 listed; TOTAL 13 incl. substitute extra PASS.

FAIL harnesses (0): (none)

FAIL-STATE harnesses (0): (none)
TRANSIENT-RACE harnesses (0): (none)
ABSENT harnesses (5): scripts/test-push259.py, scripts/test-push260.py, scripts/test-hangsynth151.py, scripts/test-release184.py, scripts/test-assets208.py

## Delta vs HEALTH199 (PASS10/ABSENT2-push259,assets207)

HEALTH199 counts: PASS: 10, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 2, TOTAL: 13. HEALTH200 counts:
PASS: 7, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 5, TOTAL: 13. PASS count 10 → 7, FAIL-STATE 0 → 0,
ABSENT 2 → 5, TOTAL 13 → 13 (both incl. 1 substitute extra PASS; composition changed, see below).
Prior shorthand verbatim (brief): PASS10/ABSENT2-push259,assets207
Full prior: PASS10/ABSENT2-push259,assets207
Full now: PASS7/ABSENT5-push259,push260,hangsynth151,release184,assets208
Compact: PASS10/ABSENT2-push259,assets207
Compact now: PASS7/ABSENT5-push259,push260,hangsynth151,release184,assets208

Overlap PASS→PASS both sweeps (listed slots): `test-health198.py`, `test-shafix85.py`, `test-safety1.py` PASS both sweeps; `test-health199.py` is new here (predecessor harness, PASS here, not a listed row HEALTH199).
PASS successor slots here: `test-status166.py` PASS rc0 here (STATUS165 PASS HEALTH199, successor slot); `test-tmpimage216.py` PASS rc0 here (TMPIMAGE215 PASS HEALTH199, successor slot).
ABSENT both sweeps: `test-push259.py` ABSENT-SKIP both sweeps.
ABSENT successor slots here: `test-assets208.py` ABSENT-SKIP here (successor slot of ASSETS207 ABSENT-SKIP HEALTH199).
Newly listed ABSENT here: `test-push260.py`, `test-hangsynth151.py`, `test-release184.py`.
Newly listed PASS here: `test-health199.py` (predecessor harness), `test-photorec35.py`.
Newly listed FAIL here: none.
Not in this run list (in HEALTH199, no claim here): `test-health197.py`,
`test-push258.py`, `test-devsess37.py`, `test-hangsynth150.py`, `test-assets207.py`, `test-tmpimage215.py`, `test-status165.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).

In-flight state changes since HEALTH199: HEAD `45cb09838371c3630578f654411dc52fe5c5a62e` HEALTH200 headstart/prerun/turns/endprobe (stable through sweep; actual start governs), HEAD end `45cb09838371c3630578f654411dc52fe5c5a62e` at audit write;
STATUS166 successor to STATUS165 PASS HEALTH199 → PASS rc0 here (script PRESENT 15299 B, audit PRESENT 43548 B);
RELEASE184 newly listed successor slot → ABSENT-SKIP at turn here (script ABSENT prerun/turn, PRESENT 15962 B endprobe, audit PRESENT 30738 B);
HANGSYNTH151 newly listed successor slot → ABSENT-SKIP here (script ABSENT, audit ABSENT);
ASSETS208 successor slot of ASSETS207 ABSENT-SKIP HEALTH199 → ABSENT-SKIP here (script ABSENT, audit ABSENT);
TMPIMAGE216 successor to TMPIMAGE215 PASS HEALTH199 → PASS rc0 here (script PRESENT 4046 B, audit PRESENT 21024 B);
PHONEREADY37 in-flight not listed → ABSENT prerun/endprobe (script ABSENT, audit ABSENT);
PUSH259 ABSENT-SKIP HEALTH199 → ABSENT-SKIP here (script ABSENT, audit ABSENT); PUSH260 newly listed → ABSENT-SKIP here;
SHAFIX85 PASS rc0 both sweeps; SAFETY1 PASS rc0 both sweeps; HEALTH198/HEALTH199 predecessor harnesses PASS here;
excluded obsolete exact4 unchanged, not run.

FAIL-STATE detail prior sweep (for delta, not this sweep): 0 FAIL-STATE HEALTH199; this sweep 0 FAIL-STATE.

## Harness

- `scripts/test-health200.py` (stdlib): asserts count tokens
  (`PASS: 7`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 5`, `TOTAL: 13`), HEAD SHAs
  (`45cb09838371c3630578f654411dc52fe5c5a62e`,
  `15b63f7062dd51c688103bc94a31935d64574298`,
  `284f6d29fdc953532a21600ef5806147f109bac4`),
  `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`, `FAIL harnesses (0): (none)`,
  `FAIL-STATE harnesses (0): (none)`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (5): scripts/test-push259.py, scripts/test-push260.py, scripts/test-hangsynth151.py, scripts/test-release184.py, scripts/test-assets208.py`,
  `PASS10/ABSENT2-push259,assets207`, `PASS7/ABSENT5-push259,push260,hangsynth151,release184,assets208`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `HEALTH199 HEAD end 15b63f7062dd51c688103bc94a31935d64574298; actual start governs`,
  `Verdict: TRANSIENT-RACE-STOP-no-edit`,
  `ok    live hangsynth149 PASS-live rc=0 PASS=True`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT passes=88 fails=0 scratch_absent=True`,
  `OVERALL PASS`,
  `PASS remote-eq-HEAD`,
  `PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 25 STALE_CANDIDATE_COUNT 0 1366644356`,
  `RESULT PASS`, `PASS`,
  `Traceback count: 0`,
  `ABSENT-SKIP scripts/test-push259.py absent at turn`,
  `ABSENT-SKIP scripts/test-push260.py absent at turn`,
  `ABSENT-SKIP scripts/test-hangsynth151.py absent at turn`,
  `ABSENT-SKIP scripts/test-release184.py absent at turn`,
  `ABSENT-SKIP scripts/test-assets208.py absent at turn`,
  `seed: flipped count PASS: 7->3 rejected`, `ok   seed: flipped count PASS: 7->3 rejected`, `ok   seed: flipped count PASS: 10->3 rejected`, `ok   seed: flipped count PASS: 6->3 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`,
  `STATUS166/RELEASE184/HANGSYNTH151/ASSETS208/TMPIMAGE216/PHONEREADY37/PUSH259`,
  `EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status166.py`,
  `STATUS166-AUDIT.md`, `scripts/test-release184.py`, `RELEASE184-AUDIT.md`,
  `scripts/test-hangsynth151.py`, `HANGSYNTH151-AUDIT.md`,
  `scripts/test-assets208.py`, `ASSETS208-AUDIT.md`,
  `scripts/test-tmpimage216.py`, `TMPIMAGE216-AUDIT.md`,
  `scripts/test-phoneready37.py`, `PHONEREADY37-AUDIT.md`,
  `scripts/test-push259.py`, `PUSH259-AUDIT.md`,
  `scripts/test-push260.py`, `PUSH260-AUDIT.md`,
  `scripts/test-health199.py`, `HEALTH199-AUDIT.md`,
  `scripts/test-health198.py`, `HEALTH198-AUDIT.md`,
  `scripts/test-photorec35.py`, `PHOTOREC35-AUDIT.md`,
  `scripts/test-shafix85.py`, `SHAFIX85-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`,
  `scripts/test-health197.py`, `scripts/test-push258.py`,
  `scripts/test-devsess37.py`, `scripts/test-hangsynth150.py`,
  `scripts/test-assets207.py`, `scripts/test-tmpimage215.py`,
  `scripts/test-status165.py`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health200/` with count token
  flipped (`PASS: 7` → `PASS: 3`) must FAIL rc1
  (`logs/phase-health200-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health200-test-health200.py.log`).

## Cleanup

Scratch `tmp/phase-health200/` removed at lane end, verified absent
(`logs/phase-health200-cleanup.log`).
Deliverables only: `HEALTH200-AUDIT.md`, `scripts/test-health200.py`,
`logs/phase-health200-*.log`.
