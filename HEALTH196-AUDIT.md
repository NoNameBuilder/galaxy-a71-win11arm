# HEALTH196-AUDIT — harness health snapshot #196 (health195, health194, push256, push257, shafix84, photorec34, hangsynth148, release180, assets203, tmpimage211, status162, safety1; 12 listed, 7 executed PASS listed, 0 executed FAIL listed, 5 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH196 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health196/`, removed at end).
Evidence: `logs/phase-health196-*.log`, never staged by this lane.
Counts below are from the single sweep, one logged run each, no retry.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun (5225 B, 10706 B, 4930 B, sizes unchanged at endprobe);
forbidden-name file (short: outcome4) pre-existing 3673 B, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push256 ABSENT-SKIP at turn,
push257 ABSENT-SKIP at turn, no push harness executed, no
remote-eq-HEAD lag failure line this sweep.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH196 in-flight state: brief states in-flight
STATUS162/RELEASE180/HANGSYNTH148/ASSETS203/TMPIMAGE211/PHONEREADY36/PUSH256
(HEALTH195 HEAD end 62787104; actual start governs).
HEAD start/prerun/turns/endprobe `627871049c702d252f444767e810e6df7c1eb1ca` (stable through sweep; actual start governs `627871049c702d252f444767e810e6df7c1eb1ca`).
HEALTH195 HEAD end 62787104; actual start governs

## HEAD (start/end)

- HEAD start (headstart): `627871049c702d252f444767e810e6df7c1eb1ca`
  (`logs/phase-health196-headstart.log`, `logs/phase-health196-prerun.log`).
- HEAD prerun: `627871049c702d252f444767e810e6df7c1eb1ca`.
- HEAD turns: all 12 listed + substitute at
  `627871049c702d252f444767e810e6df7c1eb1ca` (HEAD-at-turn in each log; stable through sweep turns).
- HEAD endprobe: `627871049c702d252f444767e810e6df7c1eb1ca`
  (`logs/phase-health196-endprobe.log`; stable through sweep).
- HEAD end: `602e99cc7348bc19f929ecffda51e51e50c3ee0b` at audit write (moved after endprobe; re-probed in
  `logs/phase-health196-seed.log`, `logs/phase-health196-cleanup.log`, `logs/phase-health196-test-health196.py.log`)
  — actual end governs in those logs.
- HEALTH195 HEAD start `f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2` / end `627871049c702d252f444767e810e6df7c1eb1ca` quoted for delta history.
- HEALTH195 HEAD end 62787104 quoted per brief (HEALTH195 HEAD end `627871049c702d252f444767e810e6df7c1eb1ca`; actual start here `627871049c702d252f444767e810e6df7c1eb1ca`).
- HEALTH194 HEAD start `8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4` / end `f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2` quoted for delta history.
- HEALTH193 HEAD start/end `8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e` quoted for delta history.
- HEALTH192 HEAD start `9e44f179874847c369589714d11e4745a37d5726` / end `21bbaf8a2caf9f324c745787262741a194301691` quoted for delta history.
- HEALTH191 HEAD 9e44f179874847c369589714d11e4745a37d5726 stable quoted for delta history.
- HEALTH190 HEAD 159c2d4fe1cc7454448015c3d9ad5a972ec7b77b quoted for delta history.
- HEALTH189 HEAD start 159c2d4fe1cc7454448015c3d9ad5a972ec7b77b / end 36925baae5644921d928475fb7de253ab37776fd quoted for delta history.
- `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4` quoted for delta history.
- `43511cb63f493157bea60e95539d6c957073e8ad` quoted for delta history.
- ABSENT-SKIP: 5 at turn — `scripts/test-push256.py`,
  `scripts/test-push257.py`, `scripts/test-hangsynth148.py`, `scripts/test-release180.py`, `scripts/test-tmpimage211.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health196-test-shafix71-substitute.log`).
  `scripts/test-push256.py` ABSENT at prerun/turn/endprobe; `PUSH256-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-push257.py` ABSENT at prerun/turn/endprobe; `PUSH257-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix84.py` PRESENT 3653 B at prerun/turn/endprobe; `SHAFIX84-AUDIT.md` PRESENT 7583 B at prerun/endprobe;
  `scripts/test-photorec34.py` PRESENT 7446 B at prerun/turn/endprobe; `PHOTOREC34-AUDIT.md` PRESENT 12441 B at prerun/endprobe;
  `scripts/test-hangsynth148.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH148-AUDIT.md` ABSENT at prerun/endprobe (root path);
  `scripts/test-release180.py` ABSENT at prerun/turn/endprobe; `RELEASE180-AUDIT.md` PRESENT 29817 B at prerun, PRESENT 29818 B at endprobe;
  `scripts/test-assets203.py` PRESENT 10780 B at prerun/turn/endprobe; `ASSETS203-AUDIT.md` PRESENT 27669 B at prerun/endprobe;
  `scripts/test-tmpimage211.py` ABSENT at prerun/turn/endprobe; `TMPIMAGE211-AUDIT.md` PRESENT 20311 B at prerun/endprobe;
  `scripts/test-status162.py` PRESENT 14927 B at prerun/turn/endprobe; `STATUS162-AUDIT.md` PRESENT 42825 B at prerun/endprobe;
  `scripts/test-health195.py` PRESENT 5456 B at prerun/turn/endprobe; `HEALTH195-AUDIT.md` PRESENT 23080 B at prerun/endprobe;
  `scripts/test-health194.py` PRESENT 4913 B at prerun/turn/endprobe; `HEALTH194-AUDIT.md` PRESENT 21505 B at prerun/endprobe.
  `scripts/test-phoneready36.py` ABSENT at first post-sweep probe, PRESENT 10771 B at audit-write probe (landed after sweep); `PHONEREADY36-AUDIT.md` PRESENT 11650 B at post-sweep probe (in-flight per brief, not in run list).

## Results (13 table rows: 12 listed, 5 ABSENT-SKIP at turn, 1 substitute extra; 8 executed runs; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health195.py | 0 | (none) | logs/phase-health196-test-health195.py.log |
 | scripts/test-health194.py | 0 | (none) | logs/phase-health196-test-health194.py.log |
 | scripts/test-push256.py | ABSENT-SKIP | (none) | logs/phase-health196-test-push256.py.log |
 | scripts/test-push257.py | ABSENT-SKIP | (none) | logs/phase-health196-test-push257.py.log |
 | scripts/test-shafix84.py | 0 | (none) | logs/phase-health196-test-shafix84.py.log |
 | scripts/test-photorec34.py | 0 | (none) | logs/phase-health196-test-photorec34.py.log |
 | scripts/test-hangsynth148.py | ABSENT-SKIP | (none) | logs/phase-health196-test-hangsynth148.py.log |
 | scripts/test-release180.py | ABSENT-SKIP | (none) | logs/phase-health196-test-release180.py.log |
 | scripts/test-assets203.py | 0 | (none) | logs/phase-health196-test-assets203.py.log |
 | scripts/test-tmpimage211.py | ABSENT-SKIP | (none) | logs/phase-health196-test-tmpimage211.py.log |
 | scripts/test-status162.py | 0 | (none) | logs/phase-health196-test-status162.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health196-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health196-test-shafix71-substitute.log |

Per-log overall lines: health195 `PASS`;
health194 `PASS`;
push256 `ABSENT-SKIP scripts/test-push256.py absent at turn`;
push257 `ABSENT-SKIP scripts/test-push257.py absent at turn`;
shafix84 `PASS`;
photorec34 `OVERALL PASS`;
hangsynth148 `ABSENT-SKIP scripts/test-hangsynth148.py absent at turn`;
release180 `ABSENT-SKIP scripts/test-release180.py absent at turn`;
assets203 `RESULT PASS`;
tmpimage211 `ABSENT-SKIP scripts/test-tmpimage211.py absent at turn`;
status162 `RESULT PASS`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push remote-eq-HEAD line this sweep: (none — push256/push257 ABSENT-SKIP at turn, no push execution; class definition verbatim above).

FAIL classification:

- FAIL-STATE: 0 — none rc1 this sweep, one logged run each, no retry.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push256/push257 ABSENT-SKIP).
- ENV: 0 (no rc 124/timeout), one executed run each, no retry.
- ABSENT: 5 — `scripts/test-push256.py`, `scripts/test-push257.py`, `scripts/test-hangsynth148.py`, `scripts/test-release180.py`, `scripts/test-tmpimage211.py` absent at turn.
- `scripts/test-health195.py` — PASS rc0: script PRESENT 5456 B; `HEALTH195-AUDIT.md` PRESENT 23080 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 7->3 rejected`.
- `scripts/test-health194.py` — PASS rc0: script PRESENT 4913 B; `HEALTH194-AUDIT.md` PRESENT 21505 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 9->3 rejected`.
- `scripts/test-push256.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH256-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-push257.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH257-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix84.py` — PASS rc0: script PRESENT 3653 B; `SHAFIX84-AUDIT.md` PRESENT 7583 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live line `ok    live release174 PASS-live rc=0 RESULT PASS=True`; verdict verbatim `Verdict: TRANSIENT-RACE-STOP-no-edit`.
- `scripts/test-photorec34.py` — PASS rc0: script PRESENT 7446 B; `PHOTOREC34-AUDIT.md` PRESENT 12441 B; overall `OVERALL PASS`, `RESULT passes=88 fails=0 scratch_absent=True`; `PASS live PHOTOREC33 PHOTO-CURRENT token`.
- `scripts/test-hangsynth148.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `HANGSYNTH148-AUDIT.md` ABSENT at prerun/endprobe (root path).
- `scripts/test-release180.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `RELEASE180-AUDIT.md` PRESENT 29817 B at prerun, PRESENT 29818 B at endprobe.
- `scripts/test-assets203.py` — PASS rc0: script PRESENT 10780 B; `ASSETS203-AUDIT.md` PRESENT 27669 B; overall `RESULT PASS`.
- `scripts/test-tmpimage211.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `TMPIMAGE211-AUDIT.md` PRESENT 20311 B at prerun/endprobe.
- `scripts/test-status162.py` — PASS rc0: script PRESENT 14927 B; `STATUS162-AUDIT.md` PRESENT 42825 B; overall `RESULT PASS`.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun (5225 B, 10706 B, 4930 B); forbidden-name pre-existing 3673 B, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS162 — in flight per brief, listed here PASS rc0:
  `scripts/test-status162.py` PRESENT 14927 B at prerun/turn/endprobe; `STATUS162-AUDIT.md` PRESENT 42825 B at prerun/endprobe.
- RELEASE180 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-release180.py` ABSENT at prerun/turn/endprobe; `RELEASE180-AUDIT.md` PRESENT 29817 B at prerun, PRESENT 29818 B at endprobe.
- HANGSYNTH148 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth148.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH148-AUDIT.md` ABSENT at prerun/endprobe (root path).
- ASSETS203 — in flight per brief, listed here PASS rc0:
  `scripts/test-assets203.py` PRESENT 10780 B at prerun/turn/endprobe; `ASSETS203-AUDIT.md` PRESENT 27669 B at prerun/endprobe.
- TMPIMAGE211 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-tmpimage211.py` ABSENT at prerun/turn/endprobe; `TMPIMAGE211-AUDIT.md` PRESENT 20311 B at prerun/endprobe.
- PHONEREADY36 — in flight per brief, not in run list (state only):
  `scripts/test-phoneready36.py` ABSENT at first post-sweep probe, PRESENT 10771 B at audit-write probe; `PHONEREADY36-AUDIT.md` PRESENT 11650 B at post-sweep probe.
- PUSH256 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push256.py` ABSENT at prerun/turn/endprobe; `PUSH256-AUDIT.md` ABSENT at prerun/endprobe.

In-flight set per brief: STATUS162/RELEASE180/HANGSYNTH148/ASSETS203/TMPIMAGE211/PHONEREADY36/PUSH256 — state above each (HEALTH195 HEAD end 62787104; actual start governs `627871049c702d252f444767e810e6df7c1eb1ca` headstart/prerun/turns/endprobe).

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
ABSENT harnesses (5): scripts/test-push256.py, scripts/test-push257.py, scripts/test-hangsynth148.py, scripts/test-release180.py, scripts/test-tmpimage211.py

## Delta vs HEALTH195 (PASS7/ABSENT5-push255,push256,devsess36,assets202,status161)

HEALTH195 counts: PASS: 7, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 5, TOTAL: 13. HEALTH196 counts:
PASS: 7, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 5, TOTAL: 13. PASS count 7 → 7, FAIL-STATE 0 → 0,
ABSENT 5 → 5, TOTAL 13 → 13 (both incl. 1 substitute extra PASS; composition changed, see below).
Prior shorthand verbatim (brief): PASS7/ABSENT5-push255,push256,devsess36,assets202,status161
Full prior: PASS7/ABSENT5-push255,push256,devsess36,assets202,status161
Full now: PASS7/ABSENT5-push256,push257,hangsynth148,release180,tmpimage211
Compact: PASS7/ABSENT5-push255,push256,devsess36,assets202,status161
Compact now: PASS7/ABSENT5-push256,push257,hangsynth148,release180,tmpimage211

Overlap PASS→PASS both sweeps (listed slots): `test-health194.py`, `test-shafix84.py`, `test-safety1.py` PASS both sweeps; `test-health195.py` is new here (predecessor harness, PASS here, created HEALTH195, not a listed row HEALTH195).
ABSENT→PASS here: `test-assets203.py` PASS rc0 here (ASSETS202 ABSENT-SKIP HEALTH195, successor slot); `test-status162.py` PASS rc0 here (STATUS161 ABSENT-SKIP HEALTH195, successor slot).
PASS successor slots here: none carried over at same version; `test-photorec34.py` newly listed PASS rc0 here.
ABSENT both sweeps: `test-push256.py` ABSENT-SKIP both sweeps.
Newly listed PASS here: `test-health195.py` (predecessor harness), `test-photorec34.py` (new), `test-assets203.py` (successor of ASSETS202), `test-status162.py` (successor of STATUS161).
Newly listed ABSENT here: `test-push257.py` (successor of PUSH256), `test-hangsynth148.py` (successor of HANGSYNTH147 PASS HEALTH195), `test-release180.py` (successor of RELEASE178 PASS HEALTH195), `test-tmpimage211.py` (successor of TMPIMAGE208 PASS HEALTH195).
Not in this run list (in HEALTH195, no claim here): `test-health193.py`,
`test-push255.py`, `test-devsess36.py`, `test-hangsynth147.py`, `test-release178.py`, `test-assets202.py`, `test-tmpimage208.py`, `test-status161.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
State only for not-listed delta names: `scripts/test-health193.py` PRESENT 6092 B; `HEALTH193-AUDIT.md` PRESENT 26195 B; `scripts/test-push255.py` PRESENT 10320 B; `PUSH255-AUDIT.md` PRESENT 4037 B at audit-write probe; `scripts/test-devsess36.py` PRESENT 6879 B; `DEVSESS36-AUDIT.md` PRESENT 19731 B; `scripts/test-hangsynth147.py` PRESENT 19787 B; `HANGSYNTH147-AUDIT.md` ABSENT (root path); `scripts/test-release178.py` PRESENT 15545 B; `RELEASE178-AUDIT.md` PRESENT 29992 B; `scripts/test-release179.py` PRESENT 15526 B; `RELEASE179-AUDIT.md` PRESENT 30125 B; `scripts/test-assets202.py` PRESENT 10760 B; `ASSETS202-AUDIT.md` PRESENT 26807 B; `scripts/test-tmpimage208.py` PRESENT 4240 B; `TMPIMAGE208-AUDIT.md` PRESENT 20858 B; `scripts/test-tmpimage210.py` PRESENT 3976 B; `TMPIMAGE210-AUDIT.md` PRESENT 20199 B; `scripts/test-status161.py` PRESENT 14991 B; `STATUS161-AUDIT.md` PRESENT 47375 B; `scripts/test-photorec33.py` PRESENT 7642 B; `PHOTOREC33-AUDIT.md` PRESENT 12519 B; `scripts/test-shafix83.py` PRESENT 3339 B; `scripts/test-stocksess36.py` PRESENT 11705 B; `scripts/test-release176.py` PRESENT 16365 B (state-only at audit-write probe).
Substitute in HEALTH195: `scripts/test-shafix71.py` extra PASS rc0.
Substitute designated here: `scripts/test-shafix71.py` substitute extra
row PASS rc0 (triggered by 5 ABSENT at turn).

In-flight state changes since HEALTH195: HEAD `627871049c702d252f444767e810e6df7c1eb1ca` HEALTH196 headstart/prerun/turns/endprobe (stable through sweep; actual start governs), HEAD end `602e99cc7348bc19f929ecffda51e51e50c3ee0b` at audit write (moved after endprobe);
STATUS162 successor to STATUS161 ABSENT-SKIP HEALTH195 → PASS rc0 here (script PRESENT 14927 B, audit PRESENT 42825 B);
RELEASE180 successor to RELEASE178 PASS HEALTH195 → ABSENT-SKIP here (script ABSENT, audit PRESENT 29818 B at endprobe);
HANGSYNTH148 successor to HANGSYNTH147 PASS HEALTH195 → ABSENT-SKIP here (script ABSENT, audit ABSENT root);
ASSETS203 successor to ASSETS202 ABSENT-SKIP HEALTH195 → PASS rc0 here (script PRESENT 10780 B, audit PRESENT 27669 B);
TMPIMAGE211 successor to TMPIMAGE208 PASS HEALTH195 → ABSENT-SKIP here (script ABSENT, audit PRESENT 20311 B);
PHONEREADY36 in-flight per brief, not listed here (script PRESENT 10771 B at audit-write probe, audit PRESENT 11650 B at post-sweep probe);
SHAFIX84 PASS rc0 both sweeps; PHOTOREC34 newly listed PASS rc0 here;
PUSH256 ABSENT-SKIP both sweeps; PUSH257 newly listed ABSENT-SKIP here; PUSH255 not in run list here (script PRESENT 10320 B state-only here);
excluded obsolete exact4 unchanged, not run.
Quoted prior overalls (history only, not this sweep): hangsynth146 HEALTH195 `PASS hangsynth146: chain PASS-L5, PHOTOREC33 folded (DELTA-ROWS 1) closure words flash STOP unchanged, PHOTO-CURRENT, residuals/tree/obsolete confirmed`.
Quoted prior overall (history only): tmpimage208 HEALTH195 `PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 25 STALE_CANDIDATE_COUNT 0 1366644356`.
Quoted prior overall (history only): hangsynth143 HEALTH190 `PASS hangsynth143: chain PASS-L5, PHOTOREC32+PHONEREADY34 folded (DELTA-ROWS 2) closure words flash STOP unchanged, PHOTO-CURRENT, residuals/tree/obsolete confirmed`.

FAIL-STATE detail prior sweep (for delta, not this sweep): 0 FAIL-STATE HEALTH195; this sweep 0 FAIL-STATE.

## Harness

- `scripts/test-health196.py` (stdlib): asserts count tokens
  (`PASS: 7`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 5`, `TOTAL: 13`), HEAD SHAs
  (`627871049c702d252f444767e810e6df7c1eb1ca`,
  `602e99cc7348bc19f929ecffda51e51e50c3ee0b`,
  `f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2`,
  `8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4`,
  `8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e`,
  `9e44f179874847c369589714d11e4745a37d5726`,
  `21bbaf8a2caf9f324c745787262741a194301691`,
  `159c2d4fe1cc7454448015c3d9ad5a972ec7b77b`,
  `36925baae5644921d928475fb7de253ab37776fd`,
  `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4`,
  `43511cb63f493157bea60e95539d6c957073e8ad`),
  `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`, `FAIL harnesses (0): (none)`,
  `FAIL-STATE harnesses (0): (none)`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (5): scripts/test-push256.py, scripts/test-push257.py, scripts/test-hangsynth148.py, scripts/test-release180.py, scripts/test-tmpimage211.py`,
  `PASS7/ABSENT5-push255,push256,devsess36,assets202,status161`, `PASS7/ABSENT5-push256,push257,hangsynth148,release180,tmpimage211`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `HEALTH195 HEAD end 62787104; actual start governs`,
  `Verdict: TRANSIENT-RACE-STOP-no-edit`,
  `ok    live release174 PASS-live rc=0 RESULT PASS=True`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS`, `OVERALL PASS`, `RESULT passes=88 fails=0 scratch_absent=True`,
  `PASS live PHOTOREC33 PHOTO-CURRENT token`,
  `PASS hangsynth146: chain PASS-L5, PHOTOREC33 folded (DELTA-ROWS 1) closure words flash STOP unchanged, PHOTO-CURRENT, residuals/tree/obsolete confirmed`,
  `PASS hangsynth143: chain PASS-L5, PHOTOREC32+PHONEREADY34 folded (DELTA-ROWS 2) closure words flash STOP unchanged, PHOTO-CURRENT, residuals/tree/obsolete confirmed`,
  `PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 25 STALE_CANDIDATE_COUNT 0 1366644356`,
  `PHOTO-CURRENT`, `SPEC-CURRENT`,
  `Traceback count: 0`,
  `ABSENT-SKIP scripts/test-push256.py absent at turn`,
  `ABSENT-SKIP scripts/test-push257.py absent at turn`,
  `ABSENT-SKIP scripts/test-hangsynth148.py absent at turn`,
  `ABSENT-SKIP scripts/test-release180.py absent at turn`,
  `ABSENT-SKIP scripts/test-tmpimage211.py absent at turn`,
  `seed: flipped count PASS: 7->3 rejected`, `ok   seed: flipped count PASS: 7->3 rejected`, `ok   seed: flipped count PASS: 9->3 rejected`, `ok   seed: flipped count PASS: 6->3 rejected`, `ok   seed: flipped count PASS: 8->3 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`, `PASS`,
  `STATUS162/RELEASE180/HANGSYNTH148/ASSETS203/TMPIMAGE211/PHONEREADY36/PUSH256`,
  `EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status162.py`,
  `STATUS162-AUDIT.md`, `scripts/test-release180.py`, `RELEASE180-AUDIT.md`,
  `scripts/test-hangsynth148.py`, `HANGSYNTH148-AUDIT.md`,
  `scripts/test-assets203.py`, `ASSETS203-AUDIT.md`,
  `scripts/test-tmpimage211.py`, `TMPIMAGE211-AUDIT.md`,
  `scripts/test-phoneready36.py`, `PHONEREADY36-AUDIT.md`,
  `scripts/test-push256.py`, `PUSH256-AUDIT.md`,
  `scripts/test-push257.py`, `PUSH257-AUDIT.md`,
  `scripts/test-health195.py`, `HEALTH195-AUDIT.md`,
  `scripts/test-health194.py`, `HEALTH194-AUDIT.md`,
  `scripts/test-health193.py`, `HEALTH193-AUDIT.md`,
  `scripts/test-push255.py`, `PUSH255-AUDIT.md`,
  `scripts/test-shafix84.py`, `SHAFIX84-AUDIT.md`,
  `scripts/test-photorec34.py`, `PHOTOREC34-AUDIT.md`,
  `scripts/test-photorec33.py`, `PHOTOREC33-AUDIT.md`,
  `scripts/test-release179.py`, `RELEASE179-AUDIT.md`,
  `scripts/test-release178.py`, `RELEASE178-AUDIT.md`,
  `scripts/test-assets202.py`, `ASSETS202-AUDIT.md`,
  `scripts/test-tmpimage210.py`, `TMPIMAGE210-AUDIT.md`,
  `scripts/test-tmpimage208.py`, `TMPIMAGE208-AUDIT.md`,
  `scripts/test-status161.py`, `STATUS161-AUDIT.md`,
  `scripts/test-devsess36.py`, `DEVSESS36-AUDIT.md`,
  `scripts/test-hangsynth147.py`, `HANGSYNTH147-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health196/` with count token
  flipped (`PASS: 7` → `PASS: 3`) must FAIL rc1
  (`logs/phase-health196-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health196-test-health196.py.log`).

## Cleanup

Scratch `tmp/phase-health196/` removed at lane end, verified absent
(`logs/phase-health196-cleanup.log`).
Deliverables only: `HEALTH196-AUDIT.md`, `scripts/test-health196.py`,
`logs/phase-health196-*.log`.
