# HEALTH195-AUDIT — harness health snapshot #195 (health194, health193, push255, push256, shafix84, devsess36, hangsynth147, release178, assets202, tmpimage208, status161, safety1; 12 listed, 7 executed PASS listed, 0 executed FAIL listed, 5 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH195 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health195/`, removed at end).
Evidence: `logs/phase-health195-*.log`, never staged by this lane.
Counts below are from the single sweep, one logged run each, no retry.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun (5225 B, 10706 B, 4930 B, sizes unchanged at endprobe);
forbidden-name file (short: outcome4) pre-existing 3673 B, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push255 ABSENT-SKIP at turn,
push256 ABSENT-SKIP at turn, no push harness executed, no
remote-eq-HEAD lag failure line this sweep.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH195 in-flight state: brief states in-flight
STATUS161/RELEASE178/HANGSYNTH147/ASSETS202/TMPIMAGE208/DEVSESS36/PUSH255
(HEALTH194 HEAD end f5e76ef2; actual start governs).
HEAD start/prerun/turns/endprobe `f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2` (stable through sweep; actual start governs).

## HEAD (start/end)

- HEAD start (headstart): `f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2`
  (`logs/phase-health195-headstart.log`, `logs/phase-health195-prerun.log`).
- HEAD prerun: `f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2`.
- HEAD turns: all 12 listed + substitute at
  `f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2` (HEAD-at-turn in each log; stable through sweep turns).
- HEAD endprobe: `f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2`
  (`logs/phase-health195-endprobe.log`; stable through sweep).
- HEAD end: `627871049c702d252f444767e810e6df7c1eb1ca` at audit write (moved after endprobe; re-probed in
  `logs/phase-health195-seed.log`, `logs/phase-health195-cleanup.log`, `logs/phase-health195-test-health195.py.log`)
  — actual end governs in those logs.
- HEALTH194 HEAD start `8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4` / end `f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2` quoted for delta history.
- HEALTH194 HEAD end f5e76ef2 quoted per brief (HEALTH194 HEAD end `f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2`; actual start here `f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2`).
- HEALTH193 HEAD start/end `8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e` quoted for delta history.
- HEALTH192 HEAD start `9e44f179874847c369589714d11e4745a37d5726` / end `21bbaf8a2caf9f324c745787262741a194301691` quoted for delta history.
- HEALTH191 HEAD 9e44f179874847c369589714d11e4745a37d5726 stable quoted for delta history.
- HEALTH190 HEAD 159c2d4fe1cc7454448015c3d9ad5a972ec7b77b quoted for delta history.
- HEALTH189 HEAD start 159c2d4fe1cc7454448015c3d9ad5a972ec7b77b / end 36925baae5644921d928475fb7de253ab37776fd quoted for delta history.
- `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4` quoted for delta history.
- `43511cb63f493157bea60e95539d6c957073e8ad` quoted for delta history.
- ABSENT-SKIP: 5 at turn — `scripts/test-push255.py`,
  `scripts/test-push256.py`, `scripts/test-devsess36.py`, `scripts/test-assets202.py`, `scripts/test-status161.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health195-test-shafix71-substitute.log`).
  `scripts/test-push255.py` ABSENT at prerun/turn/endprobe; `PUSH255-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-push256.py` ABSENT at prerun/turn/endprobe; `PUSH256-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix84.py` PRESENT 3653 B at prerun/turn/endprobe; `SHAFIX84-AUDIT.md` PRESENT 7583 B at prerun/endprobe;
  `scripts/test-devsess36.py` ABSENT at prerun/turn, PRESENT 6879 B at endprobe (landed in-flight mid-sweep); `DEVSESS36-AUDIT.md` ABSENT at prerun, PRESENT 19731 B at endprobe;
  `scripts/test-hangsynth147.py` PRESENT 16412 B at prerun/turn, PRESENT 19787 B at endprobe; `HANGSYNTH147-AUDIT.md` ABSENT at prerun/endprobe (root path);
  `scripts/test-release178.py` PRESENT 15545 B at prerun/turn/endprobe; `RELEASE178-AUDIT.md` PRESENT 29992 B at prerun/endprobe;
  `scripts/test-assets202.py` ABSENT at prerun/turn, PRESENT 10760 B at endprobe (landed in-flight mid-sweep); `ASSETS202-AUDIT.md` ABSENT at prerun, PRESENT 26807 B at endprobe;
  `scripts/test-tmpimage208.py` PRESENT 4240 B at prerun/turn/endprobe; `TMPIMAGE208-AUDIT.md` PRESENT 20858 B at prerun/endprobe;
  `scripts/test-status161.py` ABSENT at prerun/turn, PRESENT 14991 B at endprobe (landed in-flight mid-sweep); `STATUS161-AUDIT.md` ABSENT at prerun, PRESENT 47375 B at endprobe;
  `scripts/test-health194.py` PRESENT 4913 B at prerun/turn/endprobe; `HEALTH194-AUDIT.md` PRESENT 21505 B at prerun/endprobe;
  `scripts/test-health193.py` PRESENT 6092 B at prerun/turn/endprobe; `HEALTH193-AUDIT.md` PRESENT 26195 B at prerun/endprobe.

## Results (13 table rows: 12 listed, 5 ABSENT-SKIP at turn, 1 substitute extra; 8 executed runs; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health194.py | 0 | (none) | logs/phase-health195-test-health194.py.log |
 | scripts/test-health193.py | 0 | (none) | logs/phase-health195-test-health193.py.log |
 | scripts/test-push255.py | ABSENT-SKIP | (none) | logs/phase-health195-test-push255.py.log |
 | scripts/test-push256.py | ABSENT-SKIP | (none) | logs/phase-health195-test-push256.py.log |
 | scripts/test-shafix84.py | 0 | (none) | logs/phase-health195-test-shafix84.py.log |
 | scripts/test-devsess36.py | ABSENT-SKIP | (none) | logs/phase-health195-test-devsess36.py.log |
 | scripts/test-hangsynth147.py | 0 | (none) | logs/phase-health195-test-hangsynth147.py.log |
 | scripts/test-release178.py | 0 | (none) | logs/phase-health195-test-release178.py.log |
 | scripts/test-assets202.py | ABSENT-SKIP | (none) | logs/phase-health195-test-assets202.py.log |
 | scripts/test-tmpimage208.py | 0 | (none) | logs/phase-health195-test-tmpimage208.py.log |
 | scripts/test-status161.py | ABSENT-SKIP | (none) | logs/phase-health195-test-status161.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health195-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health195-test-shafix71-substitute.log |

Per-log overall lines: health194 `PASS`;
health193 `PASS`;
push255 `ABSENT-SKIP scripts/test-push255.py absent at turn`;
push256 `ABSENT-SKIP scripts/test-push256.py absent at turn`;
shafix84 `PASS`;
devsess36 `ABSENT-SKIP scripts/test-devsess36.py absent at turn`;
hangsynth147 `PASS hangsynth146: chain PASS-L5, PHOTOREC33 folded (DELTA-ROWS 1) closure words flash STOP unchanged, PHOTO-CURRENT, residuals/tree/obsolete confirmed`;
release178 `RESULT PASS`;
assets202 `ABSENT-SKIP scripts/test-assets202.py absent at turn`;
tmpimage208 `PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 25 STALE_CANDIDATE_COUNT 0 1366644356`;
status161 `ABSENT-SKIP scripts/test-status161.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push remote-eq-HEAD line this sweep: (none — push255/push256 ABSENT-SKIP at turn, no push execution; class definition verbatim above).

FAIL classification:

- FAIL-STATE: 0 — none rc1 this sweep, one logged run each, no retry.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push255/push256 ABSENT-SKIP).
- ENV: 0 (no rc 124/timeout), one executed run each, no retry.
- ABSENT: 5 — `scripts/test-push255.py`, `scripts/test-push256.py`, `scripts/test-devsess36.py`, `scripts/test-assets202.py`, `scripts/test-status161.py` absent at turn.
- `scripts/test-health194.py` — PASS rc0: script PRESENT 4913 B; `HEALTH194-AUDIT.md` PRESENT 21505 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 9->3 rejected`.
- `scripts/test-health193.py` — PASS rc0: script PRESENT 6092 B; `HEALTH193-AUDIT.md` PRESENT 26195 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 6->3 rejected`.
- `scripts/test-push255.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH255-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-push256.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH256-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix84.py` — PASS rc0: script PRESENT 3653 B; `SHAFIX84-AUDIT.md` PRESENT 7583 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live line `ok    live release174 PASS-live rc=0 RESULT PASS=True`; verdict verbatim `Verdict: TRANSIENT-RACE-STOP-no-edit`.
- `scripts/test-devsess36.py` — ABSENT-SKIP: script ABSENT at prerun/turn, PRESENT 6879 B at endprobe; `DEVSESS36-AUDIT.md` ABSENT at prerun, PRESENT 19731 B at endprobe.
- `scripts/test-hangsynth147.py` — PASS rc0: script PRESENT 16412 B at prerun/turn, PRESENT 19787 B at endprobe; `HANGSYNTH147-AUDIT.md` ABSENT at prerun/endprobe (root path); overall `PASS hangsynth146: chain PASS-L5, PHOTOREC33 folded (DELTA-ROWS 1) closure words flash STOP unchanged, PHOTO-CURRENT, residuals/tree/obsolete confirmed`.
- `scripts/test-release178.py` — PASS rc0: script PRESENT 15545 B at prerun/turn/endprobe; `RELEASE178-AUDIT.md` PRESENT 29992 B at prerun/endprobe; overall `RESULT PASS`.
- `scripts/test-assets202.py` — ABSENT-SKIP: script ABSENT at prerun/turn, PRESENT 10760 B at endprobe; `ASSETS202-AUDIT.md` ABSENT at prerun, PRESENT 26807 B at endprobe.
- `scripts/test-tmpimage208.py` — PASS rc0: script PRESENT 4240 B at prerun/turn/endprobe; `TMPIMAGE208-AUDIT.md` PRESENT 20858 B at prerun/endprobe; overall `PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 25 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status161.py` — ABSENT-SKIP: script ABSENT at prerun/turn, PRESENT 14991 B at endprobe; `STATUS161-AUDIT.md` ABSENT at prerun, PRESENT 47375 B at endprobe.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun (5225 B, 10706 B, 4930 B); forbidden-name pre-existing 3673 B, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS161 — in flight per brief, listed here ABSENT-SKIP at turn (landed mid-sweep):
  `scripts/test-status161.py` ABSENT at prerun/turn, PRESENT 14991 B at endprobe; `STATUS161-AUDIT.md` ABSENT at prerun, PRESENT 47375 B at endprobe.
- RELEASE178 — in flight per brief, listed here PASS rc0:
  `scripts/test-release178.py` PRESENT 15545 B at prerun/turn/endprobe; `RELEASE178-AUDIT.md` PRESENT 29992 B at prerun/endprobe.
- HANGSYNTH147 — in flight per brief, listed here PASS rc0:
  `scripts/test-hangsynth147.py` PRESENT 16412 B at prerun/turn, PRESENT 19787 B at endprobe; `HANGSYNTH147-AUDIT.md` ABSENT at prerun/endprobe (root path).
- ASSETS202 — in flight per brief, listed here ABSENT-SKIP at turn (landed mid-sweep):
  `scripts/test-assets202.py` ABSENT at prerun/turn, PRESENT 10760 B at endprobe; `ASSETS202-AUDIT.md` ABSENT at prerun, PRESENT 26807 B at endprobe.
- TMPIMAGE208 — in flight per brief, listed here PASS rc0:
  `scripts/test-tmpimage208.py` PRESENT 4240 B at prerun/turn/endprobe; `TMPIMAGE208-AUDIT.md` PRESENT 20858 B at prerun/endprobe.
- DEVSESS36 — in flight per brief, listed here ABSENT-SKIP at turn (landed mid-sweep):
  `scripts/test-devsess36.py` ABSENT at prerun/turn, PRESENT 6879 B at endprobe; `DEVSESS36-AUDIT.md` ABSENT at prerun, PRESENT 19731 B at endprobe.
- PUSH255 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push255.py` ABSENT at prerun/turn/endprobe; `PUSH255-AUDIT.md` ABSENT at prerun/endprobe.

In-flight set per brief: STATUS161/RELEASE178/HANGSYNTH147/ASSETS202/TMPIMAGE208/DEVSESS36/PUSH255 — state above each (HEALTH194 HEAD end f5e76ef2; actual start governs `f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2` headstart/prerun/turns/endprobe).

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
ABSENT harnesses (5): scripts/test-push255.py, scripts/test-push256.py, scripts/test-devsess36.py, scripts/test-assets202.py, scripts/test-status161.py

## Delta vs HEALTH194 (PASS9/ABSENT3-push254,push255,tmpimage208)

HEALTH194 counts: PASS: 9, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 3, TOTAL: 13. HEALTH195 counts:
PASS: 7, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 5, TOTAL: 13. PASS count 9 → 7, FAIL-STATE 0 → 0,
ABSENT 3 → 5, TOTAL 13 → 13 (both incl. 1 substitute extra PASS; composition changed, see below).
Prior shorthand verbatim (brief): PASS9/ABSENT3-push254,push255,tmpimage208
Full prior: PASS9/ABSENT3-push254,push255,tmpimage208
Full now: PASS7/ABSENT5-push255,push256,devsess36,assets202,status161
Compact: PASS9/ABSENT3-push254,push255,tmpimage208
Compact now: PASS7/ABSENT5-push255,push256,devsess36,assets202,status161

Overlap PASS→PASS both sweeps (listed slots): `test-health193.py`, `test-shafix84.py`, `test-safety1.py` PASS both sweeps; `test-health194.py` is new here (predecessor harness, PASS here, created HEALTH194, not a listed row HEALTH194).
ABSENT→PASS here: `test-tmpimage208.py` PASS rc0 here (ABSENT-SKIP HEALTH194).
PASS successor slots here: `test-hangsynth147.py` PASS rc0 here (HANGSYNTH146 `test-hangsynth146.py` PASS HEALTH194); `test-release178.py` PASS rc0 here (RELEASE177 `test-release177.py` PASS HEALTH194).
ABSENT both sweeps: `test-push255.py` ABSENT-SKIP both sweeps.
Newly listed PASS here: `test-health194.py` (predecessor harness), `test-hangsynth147.py` (successor), `test-release178.py` (successor).
Newly listed ABSENT here: `test-push256.py`, `test-devsess36.py`, `test-assets202.py` (successor of ASSETS201 PASS HEALTH194), `test-status161.py` (successor of STATUS160 PASS HEALTH194).
Not in this run list (in HEALTH194, no claim here): `test-health192.py`,
`test-push254.py`, `test-pitgate33.py`, `test-hangsynth146.py`, `test-release177.py`, `test-assets201.py`, `test-status160.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
State only for not-listed delta names: `scripts/test-health192.py` PRESENT 5546 B; `HEALTH192-AUDIT.md` PRESENT 24728 B; `scripts/test-push254.py` PRESENT 9895 B; `PUSH254-AUDIT.md` PRESENT 3678 B; `scripts/test-pitgate33.py` PRESENT 7735 B; `PITGATE33-AUDIT.md` PRESENT 8879 B; `scripts/test-hangsynth146.py` PRESENT 16412 B; `HANGSYNTH146-AUDIT.md` ABSENT (root path); `scripts/test-release177.py` PRESENT 15663 B; `RELEASE177-AUDIT.md` PRESENT 30256 B; `scripts/test-assets201.py` PRESENT 10093 B; `ASSETS201-AUDIT.md` PRESENT 26163 B; `scripts/test-tmpimage207.py` PRESENT 4226 B; `TMPIMAGE207-AUDIT.md` PRESENT 20724 B; `scripts/test-status160.py` PRESENT 15652 B; `STATUS160-AUDIT.md` PRESENT 51728 B; `scripts/test-devsess35.py` PRESENT 6769 B; `DEVSESS35-AUDIT.md` PRESENT 19463 B; `scripts/test-stocksess36.py` PRESENT 11705 B; `scripts/test-shafix83.py` PRESENT 3339 B; `scripts/test-release176.py` PRESENT 16365 B.
Substitute in HEALTH194: `scripts/test-shafix71.py` extra PASS rc0.
Substitute designated here: `scripts/test-shafix71.py` substitute extra
row PASS rc0 (triggered by 5 ABSENT at turn).

In-flight state changes since HEALTH194: HEAD `f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2` HEALTH195 headstart/prerun/turns/endprobe (stable through sweep; actual start governs), HEAD end `627871049c702d252f444767e810e6df7c1eb1ca` at audit write (moved after endprobe);
STATUS161 successor to STATUS160 PASS HEALTH194 → ABSENT-SKIP at turn here, PRESENT 14991 B at endprobe (audit PRESENT 47375 B at endprobe);
RELEASE178 successor to RELEASE177 PASS HEALTH194 → PASS rc0 here (script PRESENT 15545 B, audit PRESENT 29992 B);
HANGSYNTH147 successor to HANGSYNTH146 PASS HEALTH194 → PASS rc0 here (script PRESENT 16412 B at turn, 19787 B at endprobe, audit ABSENT root);
ASSETS202 successor to ASSETS201 PASS HEALTH194 → ABSENT-SKIP at turn here, PRESENT 10760 B at endprobe (audit PRESENT 26807 B at endprobe);
TMPIMAGE208 ABSENT HEALTH194 → PASS rc0 here (script PRESENT 4240 B, audit PRESENT 20858 B);
DEVSESS36 newly listed ABSENT-SKIP at turn here (script PRESENT 6879 B at endprobe, audit PRESENT 19731 B at endprobe);
SHAFIX84 PASS rc0 both sweeps;
PUSH255 ABSENT-SKIP both sweeps; PUSH256 newly listed ABSENT-SKIP here; PUSH254 not in run list here (PRESENT 9895 B state-only here, ABSENT at HEALTH194 turn);
excluded obsolete exact4 unchanged, not run.
Quoted prior overalls (history only, not this sweep): hangsynth143 HEALTH190 `PASS hangsynth143: chain PASS-L5, PHOTOREC32+PHONEREADY34 folded (DELTA-ROWS 2) closure words flash STOP unchanged, PHOTO-CURRENT, residuals/tree/obsolete confirmed`.

FAIL-STATE detail prior sweep (for delta, not this sweep): 0 FAIL-STATE HEALTH194; this sweep 0 FAIL-STATE.

## Harness

- `scripts/test-health195.py` (stdlib): asserts count tokens
  (`PASS: 7`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 5`, `TOTAL: 13`), HEAD SHAs
  (`f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2`,
  `627871049c702d252f444767e810e6df7c1eb1ca`,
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
  `ABSENT harnesses (5): scripts/test-push255.py, scripts/test-push256.py, scripts/test-devsess36.py, scripts/test-assets202.py, scripts/test-status161.py`,
  `PASS9/ABSENT3-push254,push255,tmpimage208`, `PASS7/ABSENT5-push255,push256,devsess36,assets202,status161`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `HEALTH194 HEAD end f5e76ef2; actual start governs`,
  `Verdict: TRANSIENT-RACE-STOP-no-edit`,
  `ok    live release174 PASS-live rc=0 RESULT PASS=True`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS`,
  `PASS hangsynth146: chain PASS-L5, PHOTOREC33 folded (DELTA-ROWS 1) closure words flash STOP unchanged, PHOTO-CURRENT, residuals/tree/obsolete confirmed`,
  `PASS hangsynth143: chain PASS-L5, PHOTOREC32+PHONEREADY34 folded (DELTA-ROWS 2) closure words flash STOP unchanged, PHOTO-CURRENT, residuals/tree/obsolete confirmed`,
  `PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 25 STALE_CANDIDATE_COUNT 0 1366644356`,
  `PHOTO-CURRENT`, `SPEC-CURRENT`,
  `Traceback count: 0`,
  `ABSENT-SKIP scripts/test-push255.py absent at turn`,
  `ABSENT-SKIP scripts/test-push256.py absent at turn`,
  `ABSENT-SKIP scripts/test-devsess36.py absent at turn`,
  `ABSENT-SKIP scripts/test-assets202.py absent at turn`,
  `ABSENT-SKIP scripts/test-status161.py absent at turn`,
  `seed: flipped count PASS: 7->3 rejected`, `ok   seed: flipped count PASS: 7->3 rejected`, `ok   seed: flipped count PASS: 9->3 rejected`, `ok   seed: flipped count PASS: 6->3 rejected`, `ok   seed: flipped count PASS: 8->3 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`, `PASS`,
  `STATUS161/RELEASE178/HANGSYNTH147/ASSETS202/TMPIMAGE208/DEVSESS36/PUSH255`,
  `EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status161.py`,
  `STATUS161-AUDIT.md`, `scripts/test-release178.py`, `RELEASE178-AUDIT.md`,
  `scripts/test-hangsynth147.py`, `HANGSYNTH147-AUDIT.md`,
  `scripts/test-assets202.py`, `ASSETS202-AUDIT.md`,
  `scripts/test-tmpimage208.py`, `TMPIMAGE208-AUDIT.md`,
  `scripts/test-devsess36.py`, `DEVSESS36-AUDIT.md`,
  `scripts/test-push255.py`, `PUSH255-AUDIT.md`,
  `scripts/test-push256.py`, `PUSH256-AUDIT.md`,
  `scripts/test-health194.py`, `HEALTH194-AUDIT.md`,
  `scripts/test-health193.py`, `HEALTH193-AUDIT.md`,
  `scripts/test-health192.py`, `HEALTH192-AUDIT.md`,
  `scripts/test-push254.py`, `PUSH254-AUDIT.md`,
  `scripts/test-shafix84.py`, `SHAFIX84-AUDIT.md`,
  `scripts/test-release177.py`, `RELEASE177-AUDIT.md`,
  `scripts/test-assets201.py`, `ASSETS201-AUDIT.md`,
  `scripts/test-tmpimage207.py`, `TMPIMAGE207-AUDIT.md`,
  `scripts/test-status160.py`, `STATUS160-AUDIT.md`,
  `scripts/test-hangsynth146.py`, `HANGSYNTH146-AUDIT.md`,
  `scripts/test-pitgate33.py`, `PITGATE33-AUDIT.md`,
  `scripts/test-devsess35.py`, `DEVSESS35-AUDIT.md`,
  `scripts/test-stocksess36.py`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health195/` with count token
  flipped (`PASS: 7` → `PASS: 3`) must FAIL rc1
  (`logs/phase-health195-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health195-test-health195.py.log`).

## Cleanup

Scratch `tmp/phase-health195/` removed at lane end, verified absent
(`logs/phase-health195-cleanup.log`).
Deliverables only: `HEALTH195-AUDIT.md`, `scripts/test-health195.py`,
`logs/phase-health195-*.log`.
