# HEALTH198-AUDIT — harness health snapshot #198 (health197, health196, push258, push259, shafix84, pitgate34, hangsynth149, release182, assets205, tmpimage214, status164, safety1; 12 listed, 6 executed PASS listed, 1 executed FAIL listed, 5 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH198 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health198/`, removed at end).
Evidence: `logs/phase-health198-*.log`, never staged by this lane.
Counts below are from the single sweep, one logged run each, no retry.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) pre-existing 3673 B, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push258 ABSENT-SKIP at turn,
push259 ABSENT-SKIP at turn, no push harness executed, no
remote-eq-HEAD lag failure line this sweep.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH198 in-flight state: brief states in-flight
STATUS164/RELEASE182/HANGSYNTH149/ASSETS205/TMPIMAGE214/PITGATE34/PUSH257
(HEALTH197 HEAD end 284f6d29fdc953532a21600ef5806147f109bac4; actual start governs).
HEAD start/prerun/turns/endprobe `284f6d29fdc953532a21600ef5806147f109bac4` (stable through sweep; actual start governs `284f6d29fdc953532a21600ef5806147f109bac4`).
HEALTH197 HEAD end 284f6d29fdc953532a21600ef5806147f109bac4; actual start governs

## HEAD (start/end)

- HEAD start (headstart): `284f6d29fdc953532a21600ef5806147f109bac4`
  (`logs/phase-health198-headstart.log`, `logs/phase-health198-prerun.log`).
- HEAD prerun: `284f6d29fdc953532a21600ef5806147f109bac4`.
- HEAD turns: all 12 listed + substitute at
  `284f6d29fdc953532a21600ef5806147f109bac4` (HEAD-at-turn in each log; stable through sweep turns).
- HEAD endprobe: `284f6d29fdc953532a21600ef5806147f109bac4`
  (`logs/phase-health198-endprobe.log`; stable through sweep).
- HEAD end: `284f6d29fdc953532a21600ef5806147f109bac4` at audit write (actual end governs in
  `logs/phase-health198-seed.log`, `logs/phase-health198-cleanup.log`, `logs/phase-health198-test-health198.py.log`).
- HEALTH197 HEAD start `602e99cc7348bc19f929ecffda51e51e50c3ee0b` / end `284f6d29fdc953532a21600ef5806147f109bac4` quoted for delta history.
- HEALTH197 HEAD end 284f6d29fdc953532a21600ef5806147f109bac4 quoted per brief (HEALTH197 HEAD end `284f6d29fdc953532a21600ef5806147f109bac4`; actual start here `284f6d29fdc953532a21600ef5806147f109bac4`).
- HEALTH196 HEAD start `627871049c702d252f444767e810e6df7c1eb1ca` / end `602e99cc7348bc19f929ecffda51e51e50c3ee0b` quoted for delta history.
- HEALTH195 HEAD start `f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2` / end `627871049c702d252f444767e810e6df7c1eb1ca` quoted for delta history.
- HEALTH194 HEAD start `8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4` / end `f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2` quoted for delta history.
- HEALTH193 HEAD start/end `8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e` quoted for delta history.
- `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4` quoted for delta history.
- `43511cb63f493157bea60e95539d6c957073e8ad` quoted for delta history.
- ABSENT-SKIP: 5 at turn — `scripts/test-push258.py`,
  `scripts/test-push259.py`, `scripts/test-pitgate34.py`, `scripts/test-release182.py`,
  `scripts/test-tmpimage214.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health198-test-shafix71-substitute.log`).
  `scripts/test-push258.py` ABSENT at prerun/turn/endprobe; `PUSH258-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-push259.py` ABSENT at prerun/turn/endprobe; `PUSH259-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix84.py` PRESENT 3653 B at prerun/turn/endprobe; `SHAFIX84-AUDIT.md` PRESENT 7583 B at prerun/endprobe;
  `scripts/test-pitgate34.py` ABSENT at prerun/turn/endprobe; `PITGATE34-AUDIT.md` PRESENT 8884 B at prerun/endprobe;
  `scripts/test-hangsynth149.py` PRESENT 28093 B at prerun, PRESENT 27889 B at endprobe; `HANGSYNTH149-AUDIT.md` ABSENT at prerun/endprobe (root path);
  `scripts/test-release182.py` ABSENT at prerun/turn/endprobe; `RELEASE182-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-assets205.py` PRESENT 10691 B at prerun/turn/endprobe; `ASSETS205-AUDIT.md` PRESENT 27893 B at prerun/endprobe;
  `scripts/test-tmpimage214.py` ABSENT at prerun/turn/endprobe; `TMPIMAGE214-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-status164.py` PRESENT 15508 B at prerun/turn/endprobe; `STATUS164-AUDIT.md` PRESENT 43410 B at prerun/endprobe;
  `scripts/test-health197.py` PRESENT 5348 B at prerun/turn/endprobe; `HEALTH197-AUDIT.md` PRESENT 24210 B at prerun/endprobe;
  `scripts/test-health196.py` PRESENT 5856 B at prerun/turn/endprobe; `HEALTH196-AUDIT.md` PRESENT 23861 B at prerun/endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/turn/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe.
  `scripts/test-push257.py` PRESENT 10025 B at prerun/endprobe; `PUSH257-AUDIT.md` PRESENT 3848 B at prerun/endprobe (in-flight per brief, not in run list).

## Results (13 table rows: 12 listed, 5 ABSENT-SKIP at turn, 1 substitute extra; 8 executed runs; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health197.py | 0 | (none) | logs/phase-health198-test-health197.py.log |
 | scripts/test-health196.py | 0 | (none) | logs/phase-health198-test-health196.py.log |
 | scripts/test-push258.py | ABSENT-SKIP | (none) | logs/phase-health198-test-push258.py.log |
 | scripts/test-push259.py | ABSENT-SKIP | (none) | logs/phase-health198-test-push259.py.log |
 | scripts/test-shafix84.py | 0 | (none) | logs/phase-health198-test-shafix84.py.log |
 | scripts/test-pitgate34.py | ABSENT-SKIP | (none) | logs/phase-health198-test-pitgate34.py.log |
 | scripts/test-hangsynth149.py | 1 | FAIL; - MISSING token: versions folded STOCKREADY38-at-v148+STOCKSESS36-at-v148; - MISSING token: RELEASE179-snapshot; - MISSING token: DEVSESS36-carried | logs/phase-health198-test-hangsynth149.py.log |
 | scripts/test-release182.py | ABSENT-SKIP | (none) | logs/phase-health198-test-release182.py.log |
 | scripts/test-assets205.py | 0 | (none) | logs/phase-health198-test-assets205.py.log |
 | scripts/test-tmpimage214.py | ABSENT-SKIP | (none) | logs/phase-health198-test-tmpimage214.py.log |
 | scripts/test-status164.py | 0 | (none) | logs/phase-health198-test-status164.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health198-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health198-test-shafix71-substitute.log |

Per-log overall lines: health197 `PASS`;
health196 `PASS`;
push258 `ABSENT-SKIP scripts/test-push258.py absent at turn`;
push259 `ABSENT-SKIP scripts/test-push259.py absent at turn`;
shafix84 `PASS`;
pitgate34 `ABSENT-SKIP scripts/test-pitgate34.py absent at turn`;
hangsynth149 `FAIL`;
release182 `ABSENT-SKIP scripts/test-release182.py absent at turn`;
assets205 `RESULT PASS`;
tmpimage214 `ABSENT-SKIP scripts/test-tmpimage214.py absent at turn`;
status164 `RESULT PASS`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push remote-eq-HEAD line this sweep: (none — push258/push259 ABSENT-SKIP at turn, no push execution; class definition verbatim above).

FAIL classification:

- FAIL-STATE: 1 — `scripts/test-hangsynth149.py` rc1 this sweep, one logged run, no retry.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push258/push259 ABSENT-SKIP).
- ENV: 0 (no rc 124/timeout), one executed run each, no retry.
- ABSENT: 5 — `scripts/test-push258.py`, `scripts/test-push259.py`, `scripts/test-pitgate34.py`, `scripts/test-release182.py`, `scripts/test-tmpimage214.py` absent at turn.
- `scripts/test-health197.py` — PASS rc0: script PRESENT 5348 B; `HEALTH197-AUDIT.md` PRESENT 24210 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 9->3 rejected`.
- `scripts/test-health196.py` — PASS rc0: script PRESENT 5856 B; `HEALTH196-AUDIT.md` PRESENT 23861 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 7->3 rejected`.
- `scripts/test-push258.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH258-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-push259.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH259-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix84.py` — PASS rc0: script PRESENT 3653 B; `SHAFIX84-AUDIT.md` PRESENT 7583 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live line `ok    live release174 PASS-live rc=0 RESULT PASS=True`; verdict verbatim `Verdict: TRANSIENT-RACE-STOP-no-edit`.
- `scripts/test-pitgate34.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PITGATE34-AUDIT.md` PRESENT 8884 B at prerun/endprobe.
- `scripts/test-hangsynth149.py` — FAIL-STATE rc1: script PRESENT 28093 B at prerun, 27889 B at endprobe; `HANGSYNTH149-AUDIT.md` ABSENT at prerun/endprobe; overall `FAIL`; fail asserts verbatim: ` - MISSING token: versions folded STOCKREADY38-at-v148+STOCKSESS36-at-v148`, ` - MISSING token: RELEASE179-snapshot`, ` - MISSING token: 68977 B`, ` - MISSING token: 411 lines`, ` - MISSING token: 19787 B`, ` - MISSING token: HANGSYNTH147-AUDIT.md`, ` - MISSING token: SHAFIX83 race verdict`, ` - MISSING token: LIVE-RESIDUALS-V147: 4`, ` - MISSING token: STOCKREADY38-folded-v148`, ` - MISSING token: STOCKSESS36-folded-v148`, ` - MISSING token: PITGATE33-carried`, ` - MISSING token: DEVSESS36-carried`.
- `scripts/test-release182.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `RELEASE182-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-assets205.py` — PASS rc0: script PRESENT 10691 B at prerun/endprobe; `ASSETS205-AUDIT.md` PRESENT 27893 B; overall `RESULT PASS`.
- `scripts/test-tmpimage214.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `TMPIMAGE214-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-status164.py` — PASS rc0: script PRESENT 15508 B; `STATUS164-AUDIT.md` PRESENT 43410 B; overall `RESULT PASS`.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name pre-existing 3673 B, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS164 — in flight per brief, listed here PASS rc0:
  `scripts/test-status164.py` PRESENT 15508 B at prerun/turn/endprobe; `STATUS164-AUDIT.md` PRESENT 43410 B at prerun/endprobe.
- RELEASE182 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-release182.py` ABSENT at prerun/turn/endprobe; `RELEASE182-AUDIT.md` ABSENT at prerun/endprobe.
- HANGSYNTH149 — in flight per brief, listed here FAIL-STATE rc1:
  `scripts/test-hangsynth149.py` PRESENT 28093 B at prerun, 27889 B at endprobe; `HANGSYNTH149-AUDIT.md` ABSENT at prerun/endprobe (root path).
- ASSETS205 — in flight per brief, listed here PASS rc0:
  `scripts/test-assets205.py` PRESENT 10691 B at prerun/turn/endprobe; `ASSETS205-AUDIT.md` PRESENT 27893 B at prerun/endprobe.
- TMPIMAGE214 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-tmpimage214.py` ABSENT at prerun/turn/endprobe; `TMPIMAGE214-AUDIT.md` ABSENT at prerun/endprobe.
- PITGATE34 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-pitgate34.py` ABSENT at prerun/turn/endprobe; `PITGATE34-AUDIT.md` PRESENT 8884 B at prerun/endprobe.
- PUSH257 — in flight per brief, not in run list (state only):
  `scripts/test-push257.py` PRESENT 10025 B at prerun/endprobe; `PUSH257-AUDIT.md` PRESENT 3848 B at prerun/endprobe.

In-flight set per brief: STATUS164/RELEASE182/HANGSYNTH149/ASSETS205/TMPIMAGE214/PITGATE34/PUSH257 — state above each (HEALTH197 HEAD end 284f6d29fdc953532a21600ef5806147f109bac4; actual start governs `284f6d29fdc953532a21600ef5806147f109bac4` headstart/prerun/turns/endprobe).

## Summary counts

- PASS: 6
- FAIL-STATE: 1
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 5
- TOTAL: 13

TOTAL 13 = 12 listed (6 present executed PASS, 1 present executed FAIL-STATE, 0 TRANSIENT-RACE, 5 ABSENT-SKIP at turn, 0 other)
+ 1 substitute extra row (`scripts/test-shafix71.py` PASS rc0);
8 executed runs, 1 FAIL-STATE among them.
PASS 6 + FAIL-STATE 1 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 5 = 12 listed; TOTAL 13 incl. substitute extra PASS.

FAIL harnesses (1): scripts/test-hangsynth149.py

FAIL-STATE harnesses (1): scripts/test-hangsynth149.py
TRANSIENT-RACE harnesses (0): (none)
ABSENT harnesses (5): scripts/test-push258.py, scripts/test-push259.py, scripts/test-pitgate34.py, scripts/test-release182.py, scripts/test-tmpimage214.py

## Delta vs HEALTH197 (PASS9/ABSENT3-push257,push258,assets205)

HEALTH197 counts: PASS: 9, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 3, TOTAL: 13. HEALTH198 counts:
PASS: 6, FAIL-STATE: 1, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 5, TOTAL: 13. PASS count 9 → 6, FAIL-STATE 0 → 1,
ABSENT 3 → 5, TOTAL 13 → 13 (both incl. 1 substitute extra PASS; composition changed, see below).
Prior shorthand verbatim (brief): PASS9/ABSENT3-push257,push258,assets205
Full prior: PASS9/ABSENT3-push257,push258,assets205
Full now: PASS6/ABSENT5-push258,push259,pitgate34,release182,tmpimage214
Compact: PASS9/ABSENT3-push257,push258,assets205
Compact now: PASS6/ABSENT5-push258,push259,pitgate34,release182,tmpimage214

Overlap PASS→PASS both sweeps (listed slots): `test-shafix84.py`, `test-safety1.py` PASS both sweeps; `test-health197.py` is new here (predecessor harness, PASS here, not a listed row HEALTH197); `test-assets205.py` PASS here (ABSENT-SKIP HEALTH197 at turn, same version landed).
ABSENT→PASS here: `test-assets205.py` PASS rc0 here (ABSENT-SKIP HEALTH197, same version).
PASS successor slots here: `test-status164.py` PASS rc0 here (STATUS163 PASS HEALTH197, successor slot).
FAIL successor slots here: `test-hangsynth149.py` FAIL-STATE rc1 here (HANGSYNTH148 PASS HEALTH197, successor slot).
ABSENT both sweeps: `test-push258.py` ABSENT-SKIP both sweeps.
Newly listed ABSENT here: `test-push259.py`, `test-pitgate34.py`, `test-release182.py` (successor of RELEASE181), `test-tmpimage214.py` (successor of TMPIMAGE212).
Newly listed PASS here: `test-health197.py` (predecessor harness), `test-assets205.py` (was ABSENT HEALTH197), `test-status164.py` (successor of STATUS163).
Newly listed FAIL here: `test-hangsynth149.py` (successor of HANGSYNTH148).
Not in this run list (in HEALTH197, no claim here): `test-health195.py`,
`test-push257.py`, `test-phoneready36.py`, `test-hangsynth148.py`, `test-release181.py`, `test-tmpimage212.py`, `test-status163.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).

In-flight state changes since HEALTH197: HEAD `284f6d29fdc953532a21600ef5806147f109bac4` HEALTH198 headstart/prerun/turns/endprobe (stable through sweep; actual start governs), HEAD end `284f6d29fdc953532a21600ef5806147f109bac4` at audit write;
STATUS164 successor to STATUS163 PASS HEALTH197 → PASS rc0 here (script PRESENT 15508 B, audit PRESENT 43410 B);
RELEASE182 successor to RELEASE181 PASS HEALTH197 → ABSENT-SKIP here (script ABSENT at turn, audit ABSENT);
HANGSYNTH149 successor to HANGSYNTH148 PASS HEALTH197 → FAIL-STATE rc1 here (script PRESENT 28093 B prerun / 27889 B endprobe, audit ABSENT root);
ASSETS205 ABSENT-SKIP HEALTH197 at turn → PASS rc0 here (script PRESENT 10691 B, audit PRESENT 27893 B);
TMPIMAGE214 successor to TMPIMAGE212 PASS HEALTH197 → ABSENT-SKIP here (script ABSENT, audit ABSENT);
PITGATE34 newly listed ABSENT-SKIP here (script ABSENT, audit PRESENT 8884 B);
PUSH257 in-flight per brief, not listed here (script PRESENT 10025 B, audit PRESENT 3848 B at prerun/endprobe);
SHAFIX84 PASS rc0 both sweeps; SAFETY1 PASS rc0 both sweeps; HEALTH196/HEALTH197 predecessor harnesses PASS here;
PUSH258 ABSENT-SKIP both sweeps; PUSH259 newly listed ABSENT-SKIP here;
excluded obsolete exact4 unchanged, not run.
Quoted prior overall (history only, not this sweep): hangsynth148 HEALTH197 `PASS hangsynth148: chain PASS-L5, STOCKREADY38+STOCKSESS36 folded (DELTA-ROWS 2) closure words flash STOP unchanged, RUNBOOK-CURRENT, residuals/tree/obsolete confirmed`.

FAIL-STATE detail prior sweep (for delta, not this sweep): 0 FAIL-STATE HEALTH197; this sweep 1 FAIL-STATE.

## Harness

- `scripts/test-health198.py` (stdlib): asserts count tokens
  (`PASS: 6`, `FAIL-STATE: 1`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 5`, `TOTAL: 13`), HEAD SHAs
  (`284f6d29fdc953532a21600ef5806147f109bac4`,
  `602e99cc7348bc19f929ecffda51e51e50c3ee0b`,
  `627871049c702d252f444767e810e6df7c1eb1ca`,
  `f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2`,
  `8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4`,
  `8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e`,
  `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4`,
  `43511cb63f493157bea60e95539d6c957073e8ad`),
  `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`, `FAIL harnesses (1): scripts/test-hangsynth149.py`,
  `FAIL-STATE harnesses (1): scripts/test-hangsynth149.py`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (5): scripts/test-push258.py, scripts/test-push259.py, scripts/test-pitgate34.py, scripts/test-release182.py, scripts/test-tmpimage214.py`,
  `PASS9/ABSENT3-push257,push258,assets205`, `PASS6/ABSENT5-push258,push259,pitgate34,release182,tmpimage214`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `HEALTH197 HEAD end 284f6d29fdc953532a21600ef5806147f109bac4; actual start governs`,
  `Verdict: TRANSIENT-RACE-STOP-no-edit`,
  `ok    live release174 PASS-live rc=0 RESULT PASS=True`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS`, `PASS`,
  ` - MISSING token: DEVSESS36-carried`,
  ` - MISSING token: versions folded STOCKREADY38-at-v148+STOCKSESS36-at-v148`,
  ` - MISSING token: RELEASE179-snapshot`,
  `Traceback count: 0`,
  `ABSENT-SKIP scripts/test-push258.py absent at turn`,
  `ABSENT-SKIP scripts/test-push259.py absent at turn`,
  `ABSENT-SKIP scripts/test-pitgate34.py absent at turn`,
  `ABSENT-SKIP scripts/test-release182.py absent at turn`,
  `ABSENT-SKIP scripts/test-tmpimage214.py absent at turn`,
  `seed: flipped count PASS: 6->3 rejected`, `ok   seed: flipped count PASS: 6->3 rejected`, `ok   seed: flipped count PASS: 9->3 rejected`, `ok   seed: flipped count PASS: 7->3 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`,
  `STATUS164/RELEASE182/HANGSYNTH149/ASSETS205/TMPIMAGE214/PITGATE34/PUSH257`,
  `EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status164.py`,
  `STATUS164-AUDIT.md`, `scripts/test-release182.py`, `RELEASE182-AUDIT.md`,
  `scripts/test-hangsynth149.py`, `HANGSYNTH149-AUDIT.md`,
  `scripts/test-assets205.py`, `ASSETS205-AUDIT.md`,
  `scripts/test-tmpimage214.py`, `TMPIMAGE214-AUDIT.md`,
  `scripts/test-pitgate34.py`, `PITGATE34-AUDIT.md`,
  `scripts/test-push257.py`, `PUSH257-AUDIT.md`,
  `scripts/test-push258.py`, `PUSH258-AUDIT.md`,
  `scripts/test-push259.py`, `PUSH259-AUDIT.md`,
  `scripts/test-health197.py`, `HEALTH197-AUDIT.md`,
  `scripts/test-health196.py`, `HEALTH196-AUDIT.md`,
  `scripts/test-shafix84.py`, `SHAFIX84-AUDIT.md`,
  `scripts/test-hangsynth148.py`, `scripts/test-release181.py`,
  `scripts/test-tmpimage212.py`, `scripts/test-status163.py`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health198/` with count token
  flipped (`PASS: 6` → `PASS: 3`) must FAIL rc1
  (`logs/phase-health198-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health198-test-health198.py.log`).

## Cleanup

Scratch `tmp/phase-health198/` removed at lane end, verified absent
(`logs/phase-health198-cleanup.log`).
Deliverables only: `HEALTH198-AUDIT.md`, `scripts/test-health198.py`,
`logs/phase-health198-*.log`.
