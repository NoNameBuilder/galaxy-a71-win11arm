# HEALTH201-AUDIT — harness health snapshot #201 (health200, health199, push260, push261, shafix85, phoneready37, hangsynth151, release184, assets208, tmpimage217, status167, safety1; 12 listed, 8 executed PASS listed, 1 executed FAIL listed, 3 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH201 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health201/`, removed at end).
Evidence: `logs/phase-health201-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) pre-existing 3673 B, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push260 ABSENT-SKIP at turn,
push261 ABSENT-SKIP at turn, no remote-eq-HEAD lag failure line this sweep.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH201 in-flight state: brief states in-flight
STATUS167/RELEASE184/HANGSYNTH151/ASSETS208/TMPIMAGE217/PHONEREADY37/PUSH260
(HEALTH200 HEAD 45cb09838371c3630578f654411dc52fe5c5a62e stable; actual start governs).
HEAD start/prerun/turns/endprobe `45cb09838371c3630578f654411dc52fe5c5a62e` (stable through sweep; actual start governs `45cb09838371c3630578f654411dc52fe5c5a62e`).
HEALTH200 HEAD 45cb09838371c3630578f654411dc52fe5c5a62e stable; actual start governs

## HEAD (start/end)

- HEAD start (headstart): `45cb09838371c3630578f654411dc52fe5c5a62e`
  (`logs/phase-health201-headstart.log`, `logs/phase-health201-prerun.log`).
- HEAD prerun: `45cb09838371c3630578f654411dc52fe5c5a62e`.
- HEAD turns: all 12 listed + substitute at
  `45cb09838371c3630578f654411dc52fe5c5a62e` (HEAD-at-turn in each log; stable through sweep turns).
- HEAD endprobe: `45cb09838371c3630578f654411dc52fe5c5a62e`
  (`logs/phase-health201-endprobe.log`; stable through sweep).
- HEAD end: `45cb09838371c3630578f654411dc52fe5c5a62e` at audit write (actual end governs in
  `logs/phase-health201-seed.log`, `logs/phase-health201-cleanup.log`, `logs/phase-health201-test-health201.py.log`).
- HEALTH200 HEAD start/end `45cb09838371c3630578f654411dc52fe5c5a62e` quoted for delta history.
- HEALTH199 HEAD start/end `15b63f7062dd51c688103bc94a31935d64574298` quoted for delta history.
- ABSENT-SKIP: 3 at turn — `scripts/test-push260.py`,
  `scripts/test-push261.py`, `scripts/test-tmpimage217.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health201-test-shafix71-substitute.log`).
  `scripts/test-health200.py` PRESENT 4490 B at prerun/turn/endprobe; `HEALTH200-AUDIT.md` PRESENT 19451 B at prerun/endprobe;
  `scripts/test-health199.py` PRESENT 5607 B at prerun/turn/endprobe; `HEALTH199-AUDIT.md` PRESENT 22729 B at prerun/endprobe;
  `scripts/test-push260.py` ABSENT at prerun/turn/endprobe; `PUSH260-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-push261.py` ABSENT at prerun/turn/endprobe; `PUSH261-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix85.py` PRESENT 3629 B at prerun/turn/endprobe; `SHAFIX85-AUDIT.md` PRESENT 6376 B at prerun/endprobe;
  `scripts/test-phoneready37.py` PRESENT 11133 B at prerun/turn/endprobe; `PHONEREADY37-AUDIT.md` PRESENT 12446 B at prerun/endprobe;
  `scripts/test-hangsynth151.py` PRESENT 37231 B at prerun/turn/endprobe; `HANGSYNTH151-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-release184.py` PRESENT 15962 B at prerun/turn/endprobe; `RELEASE184-AUDIT.md` PRESENT 30738 B at prerun/endprobe;
  `scripts/test-assets208.py` PRESENT 12693 B at prerun/turn/endprobe; `ASSETS208-AUDIT.md` PRESENT 32050 B at prerun/endprobe;
  `scripts/test-tmpimage217.py` ABSENT at prerun/turn/endprobe; `TMPIMAGE217-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-status167.py` PRESENT 15299 B at prerun/turn/endprobe (ABSENT at lane-start probe, landed before logged turn); `STATUS167-AUDIT.md` PRESENT 43436 B at prerun/endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/turn/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe.
  `scripts/test-push259.py` PRESENT 10470 B at prerun/endprobe; `PUSH259-AUDIT.md` PRESENT 4124 B at prerun/endprobe (not in run list).

## Results (13 table rows: 12 listed, 3 ABSENT-SKIP at turn, 1 substitute extra; 8 executed listed runs PASS + 1 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health200.py | 0 | (none) | logs/phase-health201-test-health200.py.log |
 | scripts/test-health199.py | 0 | (none) | logs/phase-health201-test-health199.py.log |
 | scripts/test-push260.py | ABSENT-SKIP | (none) | logs/phase-health201-test-push260.py.log |
 | scripts/test-push261.py | ABSENT-SKIP | (none) | logs/phase-health201-test-push261.py.log |
 | scripts/test-shafix85.py | 0 | (none) | logs/phase-health201-test-shafix85.py.log |
 | scripts/test-phoneready37.py | 0 | (none) | logs/phase-health201-test-phoneready37.py.log |
 | scripts/test-hangsynth151.py | 0 | (none) | logs/phase-health201-test-hangsynth151.py.log |
 | scripts/test-release184.py | 0 | (none) | logs/phase-health201-test-release184.py.log |
 | scripts/test-assets208.py | 0 | (none) | logs/phase-health201-test-assets208.py.log |
 | scripts/test-tmpimage217.py | ABSENT-SKIP | (none) | logs/phase-health201-test-tmpimage217.py.log |
 | scripts/test-status167.py | 1 | RESULT FAIL (48 fails) — 48 FAIL lines verbatim in FAIL classification below | logs/phase-health201-test-status167.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health201-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health201-test-shafix71-substitute.log |

Per-log overall lines: health200 `PASS`;
health199 `PASS`;
push260 `ABSENT-SKIP scripts/test-push260.py absent at turn`;
push261 `ABSENT-SKIP scripts/test-push261.py absent at turn`;
shafix85 `PASS`;
phoneready37 `OVERALL PASS`;
hangsynth151 `PASS hangsynth151: chain PASS-L5, STOCKREADY39+STOCKSESS37 folded (DELTA-ROWS 2) closure words flash STOP unchanged, RUNBOOK-CURRENT, residuals/tree/obsolete confirmed`;
release184 `RESULT PASS`;
assets208 `RESULT PASS`;
tmpimage217 `ABSENT-SKIP scripts/test-tmpimage217.py absent at turn`;
status167 `RESULT FAIL (48 fails)`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push remote-eq-HEAD line this sweep: none (push260 ABSENT-SKIP, push261 ABSENT-SKIP; class definition verbatim above).

FAIL classification:

- FAIL-STATE: 1 — `scripts/test-status167.py` rc1, one logged run, no retry.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push260/push261 ABSENT-SKIP).
- ENV: 0 (no rc 124/timeout), one executed run each, FAIL not retried.
- ABSENT: 3 — `scripts/test-push260.py`, `scripts/test-push261.py`, `scripts/test-tmpimage217.py` absent at turn.
- `scripts/test-health200.py` — PASS rc0: script PRESENT 4490 B; `HEALTH200-AUDIT.md` PRESENT 19451 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 7->3 rejected`.
- `scripts/test-health199.py` — PASS rc0: script PRESENT 5607 B; `HEALTH199-AUDIT.md` PRESENT 22729 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 10->3 rejected`.
- `scripts/test-push260.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH260-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-push261.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH261-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix85.py` — PASS rc0: script PRESENT 3629 B; `SHAFIX85-AUDIT.md` PRESENT 6376 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live line `ok    live hangsynth149 PASS-live rc=0 PASS=True`; verdict verbatim `Verdict: TRANSIENT-RACE-STOP-no-edit`.
- `scripts/test-phoneready37.py` — PASS rc0: script PRESENT 11133 B; `PHONEREADY37-AUDIT.md` PRESENT 12446 B; `RESULT passes=180 fails=0 scratch_absent=True`; `OVERALL PASS`.
- `scripts/test-hangsynth151.py` — PASS rc0: script PRESENT 37231 B; `HANGSYNTH151-AUDIT.md` ABSENT at prerun/endprobe; overall `PASS hangsynth151: chain PASS-L5, STOCKREADY39+STOCKSESS37 folded (DELTA-ROWS 2) closure words flash STOP unchanged, RUNBOOK-CURRENT, residuals/tree/obsolete confirmed`.
- `scripts/test-release184.py` — PASS rc0: script PRESENT 15962 B; `RELEASE184-AUDIT.md` PRESENT 30738 B; overall `RESULT PASS`.
- `scripts/test-assets208.py` — PASS rc0: script PRESENT 12693 B; `ASSETS208-AUDIT.md` PRESENT 32050 B; overall `RESULT PASS`.
- `scripts/test-tmpimage217.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `TMPIMAGE217-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-status167.py` — FAIL-STATE rc1: script PRESENT 15299 B; `STATUS167-AUDIT.md` PRESENT 43436 B; overall `RESULT FAIL (48 fails)`. FAIL asserts verbatim:

```
FAIL audit token missing: '12 files changed, 2403 insertions(+)'
FAIL audit token missing: 'STATUS165-AUDIT.md` PRESENT settled'
FAIL audit token missing: 'PHOTOREC35-AUDIT.md` ABSENT'
FAIL audit token missing: 'PUSH259-AUDIT.md` ABSENT'
FAIL audit token missing: 'PUSH257-AUDIT.md` PRESENT settled'
FAIL audit token missing: '-5382144'
FAIL audit token missing: '-5480448'
FAIL audit token missing: '-5394432'
FAIL audit token missing: '-131072'
FAIL audit token missing: '-53248'
FAIL audit token missing: '7540785152'
FAIL audit token missing: '98865152'
FAIL audit token missing: '7552602112'
FAIL audit token missing: '110682112'
FAIL audit token missing: '7567454208'
FAIL audit token missing: '125534208'
FAIL audit token missing: '7573606400'
FAIL audit token missing: '131686400'
FAIL audit token missing: '11.73'
FAIL audit token missing: '13.23'
FAIL audit token missing: '11:43'
FAIL audit token missing: '13:13'
FAIL audit token missing: '42212'
FAIL audit token missing: '42226'
FAIL audit token missing: '47627'
FAIL audit token missing: '11.76'
FAIL audit token missing: '11.77'
FAIL audit token missing: '13.27'
FAIL audit token missing: '11:45'
FAIL audit token missing: '13:15'
FAIL audit token missing: '42343'
FAIL audit token missing: '42357'
FAIL audit token missing: '47758'
FAIL audit token missing: '2026-12-12T08:45:13.747051+02:00'
FAIL audit token missing: '2026-12-12T08:45:14.584197+02:00'
FAIL audit token missing: 'scripts/test-status165.py'
FAIL audit token missing: 'tmp/phase-status165'
FAIL audit token missing: 'scripts/test-hangsynth150.py'
FAIL audit token missing: 'scripts/test-photorec35.py'
FAIL audit token missing: 'scripts/test-push257.py'
FAIL audit token missing: '42070'
FAIL audit token missing: '14709'
FAIL audit token missing: '30529'
FAIL audit token missing: '99110'
FAIL audit token missing: '31545'
FAIL audit token missing: '3848'
FAIL audit token missing: '10025'
FAIL audit token missing: 'brief-expected HEAD token `15b63f70`'
```

- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name pre-existing 3673 B, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS167 — in flight per brief, listed here FAIL-STATE rc1:
  `scripts/test-status167.py` PRESENT 15299 B at prerun/turn/endprobe; `STATUS167-AUDIT.md` PRESENT 43436 B at prerun/endprobe.
- RELEASE184 — in flight per brief, listed here PASS rc0:
  `scripts/test-release184.py` PRESENT 15962 B at prerun/turn/endprobe; `RELEASE184-AUDIT.md` PRESENT 30738 B at prerun/endprobe.
- HANGSYNTH151 — in flight per brief, listed here PASS rc0:
  `scripts/test-hangsynth151.py` PRESENT 37231 B at prerun/turn/endprobe; `HANGSYNTH151-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS208 — in flight per brief, listed here PASS rc0:
  `scripts/test-assets208.py` PRESENT 12693 B at prerun/turn/endprobe; `ASSETS208-AUDIT.md` PRESENT 32050 B at prerun/endprobe.
- TMPIMAGE217 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-tmpimage217.py` ABSENT at prerun/turn/endprobe; `TMPIMAGE217-AUDIT.md` ABSENT at prerun/endprobe.
- PHONEREADY37 — in flight per brief, listed here PASS rc0:
  `scripts/test-phoneready37.py` PRESENT 11133 B at prerun/turn/endprobe; `PHONEREADY37-AUDIT.md` PRESENT 12446 B at prerun/endprobe.
- PUSH260 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push260.py` ABSENT at prerun/turn/endprobe; `PUSH260-AUDIT.md` ABSENT at prerun/endprobe.

In-flight set per brief: STATUS167/RELEASE184/HANGSYNTH151/ASSETS208/TMPIMAGE217/PHONEREADY37/PUSH260 — state above each (HEALTH200 HEAD 45cb09838371c3630578f654411dc52fe5c5a62e stable; actual start governs `45cb09838371c3630578f654411dc52fe5c5a62e` headstart/prerun/turns/endprobe).

## Summary counts

- PASS: 8
- FAIL-STATE: 1
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 3
- TOTAL: 13

TOTAL 13 = 12 listed (8 present executed PASS, 1 present executed FAIL-STATE, 0 TRANSIENT-RACE, 3 ABSENT-SKIP at turn, 0 other)
+ 1 substitute extra row (`scripts/test-shafix71.py` PASS rc0);
8 listed executed PASS runs + 1 FAIL-STATE + substitute, 1 FAIL-STATE among listed.
PASS 8 + FAIL-STATE 1 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 3 = 12 listed; TOTAL 13 incl. substitute extra PASS.

FAIL harnesses (1): scripts/test-status167.py

FAIL-STATE harnesses (1): scripts/test-status167.py
TRANSIENT-RACE harnesses (0): (none)
ABSENT harnesses (3): scripts/test-push260.py, scripts/test-push261.py, scripts/test-tmpimage217.py

## Delta vs HEALTH200 (PASS7/ABSENT5-push259,push260,hangsynth151,release184,assets208)

HEALTH200 counts: PASS: 7, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 5, TOTAL: 13. HEALTH201 counts:
PASS: 8, FAIL-STATE: 1, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 3, TOTAL: 13. PASS count 7 → 8, FAIL-STATE 0 → 1,
ABSENT 5 → 3, TOTAL 13 → 13 (both incl. 1 substitute extra PASS; composition changed, see below).
Prior shorthand verbatim (brief): PASS7/ABSENT5-push259,push260,hangsynth151,release184,assets208
Full prior: PASS7/ABSENT5-push259,push260,hangsynth151,release184,assets208
Full now: PASS8/FAIL-STATE1/ABSENT3-push260,push261,tmpimage217
Compact: PASS7/ABSENT5-push259,push260,hangsynth151,release184,assets208
Compact now: PASS8/FAIL-STATE1/ABSENT3-push260,push261,tmpimage217

Overlap PASS→PASS both sweeps (listed slots): `test-health199.py`, `test-shafix85.py`, `test-safety1.py` PASS both sweeps; `test-health200.py` is new here (predecessor harness, PASS here, not a listed row HEALTH200).
PASS successor slots here (ABSENT HEALTH200 → PASS here): `test-hangsynth151.py`, `test-release184.py`, `test-assets208.py`.
ABSENT both sweeps: `test-push260.py` ABSENT-SKIP both sweeps.
Newly listed ABSENT here: `test-push261.py`, `test-tmpimage217.py` (successor slot of TMPIMAGE216 PASS HEALTH200).
Newly listed PASS here: `test-health200.py` (predecessor harness), `test-phoneready37.py`.
Newly listed FAIL-STATE here: `test-status167.py` rc1 (successor slot of STATUS166 PASS HEALTH200).
Not in this run list (in HEALTH200, no claim here): `test-health198.py`,
`test-push259.py`, `test-photorec35.py`, `test-tmpimage216.py`, `test-status166.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
Probe only here: `scripts/test-health198.py` PRESENT 4622 B; `HEALTH198-AUDIT.md` PRESENT 21477 B at HEALTH200 (not probed HEALTH201 prerun beyond script);
`scripts/test-push259.py` PRESENT 10470 B, `PUSH259-AUDIT.md` PRESENT 4124 B at prerun/endprobe;
`scripts/test-photorec35.py` PRESENT 7446 B, `PHOTOREC35-AUDIT.md` PRESENT 12411 B;
`scripts/test-tmpimage216.py` PRESENT 4046 B, `TMPIMAGE216-AUDIT.md` PRESENT 21024 B;
`scripts/test-status166.py` PRESENT 15299 B, `STATUS166-AUDIT.md` PRESENT 43548 B.

In-flight state changes since HEALTH200: HEAD `45cb09838371c3630578f654411dc52fe5c5a62e` HEALTH201 headstart/prerun/turns/endprobe (stable through sweep; actual start governs), HEAD end `45cb09838371c3630578f654411dc52fe5c5a62e` at audit write;
STATUS167 successor slot of STATUS166 PASS HEALTH200 → FAIL-STATE rc1 here (script PRESENT 15299 B, audit PRESENT 43436 B);
RELEASE184 ABSENT-SKIP HEALTH200 → PASS rc0 here (script PRESENT 15962 B, audit PRESENT 30738 B);
HANGSYNTH151 ABSENT-SKIP HEALTH200 → PASS rc0 here (script PRESENT 37231 B, audit ABSENT);
ASSETS208 ABSENT-SKIP HEALTH200 → PASS rc0 here (script PRESENT 12693 B, audit PRESENT 32050 B);
TMPIMAGE217 successor slot of TMPIMAGE216 PASS HEALTH200 → ABSENT-SKIP here (script ABSENT, audit ABSENT);
PHONEREADY37 ABSENT prerun/endprobe HEALTH200 (not listed) → PASS rc0 here listed (script PRESENT 11133 B, audit PRESENT 12446 B);
PUSH260 ABSENT-SKIP HEALTH200 → ABSENT-SKIP here; PUSH261 newly listed → ABSENT-SKIP here;
SHAFIX85 PASS rc0 both sweeps; SAFETY1 PASS rc0 both sweeps; HEALTH199/HEALTH200 predecessor harnesses PASS here;
excluded obsolete exact4 unchanged, not run.

FAIL-STATE detail prior sweep (for delta, not this sweep): 0 FAIL-STATE HEALTH200; this sweep 1 FAIL-STATE (`scripts/test-status167.py` rc1, RESULT FAIL (48 fails)).

## Harness

- `scripts/test-health201.py` (stdlib): asserts count tokens
  (`PASS: 8`, `FAIL-STATE: 1`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 3`, `TOTAL: 13`), HEAD SHAs
  (`45cb09838371c3630578f654411dc52fe5c5a62e`,
  `15b63f7062dd51c688103bc94a31935d64574298`),
  `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`, `FAIL harnesses (1): scripts/test-status167.py`,
  `FAIL-STATE harnesses (1): scripts/test-status167.py`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (3): scripts/test-push260.py, scripts/test-push261.py, scripts/test-tmpimage217.py`,
  `PASS7/ABSENT5-push259,push260,hangsynth151,release184,assets208`, `PASS8/FAIL-STATE1/ABSENT3-push260,push261,tmpimage217`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `HEALTH200 HEAD 45cb09838371c3630578f654411dc52fe5c5a62e stable; actual start governs`,
  `Verdict: TRANSIENT-RACE-STOP-no-edit`,
  `ok    live hangsynth149 PASS-live rc=0 PASS=True`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT passes=180 fails=0 scratch_absent=True`,
  `OVERALL PASS`,
  `PASS hangsynth151: chain PASS-L5, STOCKREADY39+STOCKSESS37 folded (DELTA-ROWS 2) closure words flash STOP unchanged, RUNBOOK-CURRENT, residuals/tree/obsolete confirmed`,
  `RESULT FAIL (48 fails)`,
  `FAIL audit token missing: '12 files changed, 2403 insertions(+)'`,
  `FAIL audit token missing: 'brief-expected HEAD token \`15b63f70\`'`,
  `RESULT PASS`, `PASS`,
  `Traceback count: 0`,
  `ABSENT-SKIP scripts/test-push260.py absent at turn`,
  `ABSENT-SKIP scripts/test-push261.py absent at turn`,
  `ABSENT-SKIP scripts/test-tmpimage217.py absent at turn`,
  `seed: flipped count PASS: 8->3 rejected`, `ok   seed: flipped count PASS: 8->3 rejected`, `ok   seed: flipped count PASS: 7->3 rejected`, `ok   seed: flipped count PASS: 10->3 rejected`, `ok   seed: flipped count PASS: 6->3 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`,
  `STATUS167/RELEASE184/HANGSYNTH151/ASSETS208/TMPIMAGE217/PHONEREADY37/PUSH260`,
  `EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status167.py`,
  `STATUS167-AUDIT.md`, `scripts/test-release184.py`, `RELEASE184-AUDIT.md`,
  `scripts/test-hangsynth151.py`, `HANGSYNTH151-AUDIT.md`,
  `scripts/test-assets208.py`, `ASSETS208-AUDIT.md`,
  `scripts/test-tmpimage217.py`, `TMPIMAGE217-AUDIT.md`,
  `scripts/test-phoneready37.py`, `PHONEREADY37-AUDIT.md`,
  `scripts/test-push260.py`, `PUSH260-AUDIT.md`,
  `scripts/test-push261.py`, `PUSH261-AUDIT.md`,
  `scripts/test-health200.py`, `HEALTH200-AUDIT.md`,
  `scripts/test-health199.py`, `HEALTH199-AUDIT.md`,
  `scripts/test-shafix85.py`, `SHAFIX85-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`,
  `scripts/test-health198.py`, `scripts/test-push259.py`,
  `scripts/test-photorec35.py`, `scripts/test-tmpimage216.py`,
  `scripts/test-status166.py`, `HEALTH198-AUDIT.md`,
  `PUSH259-AUDIT.md`, `PHOTOREC35-AUDIT.md`, `TMPIMAGE216-AUDIT.md`,
  `STATUS166-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health201/` with count token
  flipped (`PASS: 8` → `PASS: 3`) must FAIL rc1
  (`logs/phase-health201-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health201-test-health201.py.log`).

## Cleanup

Scratch `tmp/phase-health201/` removed at lane end, verified absent
(`logs/phase-health201-cleanup.log`).
Deliverables only: `HEALTH201-AUDIT.md`, `scripts/test-health201.py`,
`logs/phase-health201-*.log`.
