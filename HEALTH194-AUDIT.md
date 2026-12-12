# HEALTH194-AUDIT — harness health snapshot #194 (health193, health192, push254, push255, shafix84, pitgate33, hangsynth146, release177, assets201, tmpimage208, status160, safety1; 12 listed, 9 executed PASS listed, 0 executed FAIL listed, 3 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH194 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health194/`, removed at end).
Evidence: `logs/phase-health194-*.log`, never staged by this lane.
Counts below are from the single sweep, one logged run each, no retry.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun (5225 B, 10706 B, 4930 B, sizes unchanged at endprobe);
forbidden-name file (short: outcome4) pre-existing 3673 B, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push254 ABSENT-SKIP at turn,
push255 ABSENT-SKIP at turn, no push harness executed, no
remote-eq-HEAD lag failure line this sweep.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH194 in-flight state: brief states in-flight
STATUS160/RELEASE177/HANGSYNTH146/ASSETS201/TMPIMAGE208/PITGATE33/PUSH254
(HEALTH193 HEAD end 8c4651fc; actual start governs).
HEAD start/prerun/turns/endprobe `8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4` (stable through sweep; actual start governs).

## HEAD (start/end)

- HEAD start (headstart): `8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4`
  (`logs/phase-health194-headstart.log`, `logs/phase-health194-prerun.log`).
- HEAD prerun: `8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4`.
- HEAD turns: all 12 listed + substitute at
  `8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4` (HEAD-at-turn in each log; stable through sweep turns).
- HEAD endprobe: `8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4`
  (`logs/phase-health194-endprobe.log`; stable through sweep).
- HEAD end: `f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2` at audit write (moved after endprobe; re-probed in
  `logs/phase-health194-seed.log`, `logs/phase-health194-cleanup.log`, `logs/phase-health194-test-health194.py.log`
  — actual end governs in those logs).
- HEALTH193 HEAD start/end `8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e` quoted for delta history.
- HEALTH193 HEAD end 8c4651fc quoted per brief (HEALTH193 HEAD end `8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4`; actual start here `8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4`).
- HEALTH192 HEAD start `9e44f179874847c369589714d11e4745a37d5726` / end `21bbaf8a2caf9f324c745787262741a194301691` quoted for delta history.
- HEALTH191 HEAD 9e44f179874847c369589714d11e4745a37d5726 stable quoted for delta history.
- HEALTH190 HEAD 159c2d4fe1cc7454448015c3d9ad5a972ec7b77b quoted for delta history.
- HEALTH189 HEAD start 159c2d4fe1cc7454448015c3d9ad5a972ec7b77b / end 36925baae5644921d928475fb7de253ab37776fd quoted for delta history.
- `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4` quoted for delta history.
- `43511cb63f493157bea60e95539d6c957073e8ad` quoted for delta history.
- ABSENT-SKIP: 3 at turn — `scripts/test-push254.py`,
  `scripts/test-push255.py`, `scripts/test-tmpimage208.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health194-test-shafix71-substitute.log`).
  `scripts/test-push254.py` ABSENT at prerun/turn/endprobe; `PUSH254-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-push255.py` ABSENT at prerun/turn/endprobe; `PUSH255-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix84.py` PRESENT 3653 B at prerun/turn/endprobe; `SHAFIX84-AUDIT.md` PRESENT 7583 B at prerun/endprobe;
  `scripts/test-pitgate33.py` ABSENT at prerun, PRESENT 7735 B at turn/endprobe (landed in-flight mid-sweep); `PITGATE33-AUDIT.md` ABSENT at prerun, PRESENT 8879 B at endprobe;
  `scripts/test-hangsynth146.py` PRESENT 16412 B at prerun/turn/endprobe; `HANGSYNTH146-AUDIT.md` ABSENT at prerun/endprobe (root path);
  `scripts/test-release177.py` PRESENT 15663 B at prerun/turn/endprobe; `RELEASE177-AUDIT.md` PRESENT 30256 B at prerun/endprobe;
  `scripts/test-assets201.py` PRESENT 10093 B at prerun/turn/endprobe; `ASSETS201-AUDIT.md` PRESENT 26163 B at prerun/endprobe;
  `scripts/test-tmpimage208.py` ABSENT at prerun/turn/endprobe; `TMPIMAGE208-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-status160.py` PRESENT 15652 B at prerun/turn/endprobe; `STATUS160-AUDIT.md` PRESENT 51728 B at prerun/endprobe;
  `scripts/test-health193.py` PRESENT 6092 B at prerun/turn/endprobe; `HEALTH193-AUDIT.md` PRESENT 26195 B at prerun/endprobe;
  `scripts/test-health192.py` PRESENT 5546 B at prerun/turn/endprobe; `HEALTH192-AUDIT.md` PRESENT 24728 B at prerun/endprobe.

## Results (13 table rows: 12 listed, 3 ABSENT-SKIP at turn, 1 substitute extra; 10 executed runs; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health193.py | 0 | (none) | logs/phase-health194-test-health193.py.log |
 | scripts/test-health192.py | 0 | (none) | logs/phase-health194-test-health192.py.log |
 | scripts/test-push254.py | ABSENT-SKIP | (none) | logs/phase-health194-test-push254.py.log |
 | scripts/test-push255.py | ABSENT-SKIP | (none) | logs/phase-health194-test-push255.py.log |
 | scripts/test-shafix84.py | 0 | (none) | logs/phase-health194-test-shafix84.py.log |
 | scripts/test-pitgate33.py | 0 | (none) | logs/phase-health194-test-pitgate33.py.log |
 | scripts/test-hangsynth146.py | 0 | (none) | logs/phase-health194-test-hangsynth146.py.log |
 | scripts/test-release177.py | 0 | (none) | logs/phase-health194-test-release177.py.log |
 | scripts/test-assets201.py | 0 | (none) | logs/phase-health194-test-assets201.py.log |
 | scripts/test-tmpimage208.py | ABSENT-SKIP | (none) | logs/phase-health194-test-tmpimage208.py.log |
 | scripts/test-status160.py | 0 | (none) | logs/phase-health194-test-status160.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health194-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health194-test-shafix71-substitute.log |

Per-log overall lines: health193 `PASS`;
health192 `PASS`;
push254 `ABSENT-SKIP scripts/test-push254.py absent at turn`;
push255 `ABSENT-SKIP scripts/test-push255.py absent at turn`;
shafix84 `PASS`;
pitgate33 `RESULT PASS: 0 failure(s), 53 checks`;
hangsynth146 `PASS hangsynth146: chain PASS-L5, PHOTOREC33 folded (DELTA-ROWS 1) closure words flash STOP unchanged, PHOTO-CURRENT, residuals/tree/obsolete confirmed`;
release177 `RESULT PASS`;
assets201 `RESULT PASS`;
tmpimage208 `ABSENT-SKIP scripts/test-tmpimage208.py absent at turn`;
status160 `RESULT PASS`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push remote-eq-HEAD line this sweep: (none — push254/push255 ABSENT-SKIP at turn, no push execution; class definition verbatim above).

FAIL classification:

- FAIL-STATE: 0 — none rc1 this sweep, one logged run each, no retry.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push254/push255 ABSENT-SKIP).
- ENV: 0 (no rc 124/timeout), one executed run each, no retry.
- ABSENT: 3 — `scripts/test-push254.py`, `scripts/test-push255.py`, `scripts/test-tmpimage208.py` absent at turn.
- `scripts/test-health193.py` — PASS rc0: script PRESENT 6092 B; `HEALTH193-AUDIT.md` PRESENT 26195 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 6->3 rejected`.
- `scripts/test-health192.py` — PASS rc0: script PRESENT 5546 B; `HEALTH192-AUDIT.md` PRESENT 24728 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 8->3 rejected`.
- `scripts/test-push254.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH254-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-push255.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH255-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix84.py` — PASS rc0: script PRESENT 3653 B; `SHAFIX84-AUDIT.md` PRESENT 7583 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live line `ok    live release174 PASS-live rc=0 RESULT PASS=True`; verdict verbatim `Verdict: TRANSIENT-RACE-STOP-no-edit`.
- `scripts/test-pitgate33.py` — PASS rc0: script ABSENT at prerun, PRESENT 7735 B at turn/endprobe; `PITGATE33-AUDIT.md` PRESENT 8879 B at endprobe; `RESULT PASS: 0 failure(s), 53 checks`.
- `scripts/test-hangsynth146.py` — PASS rc0: script PRESENT 16412 B at prerun/turn/endprobe; `HANGSYNTH146-AUDIT.md` ABSENT at prerun/endprobe (root path); overall `PASS hangsynth146: chain PASS-L5, PHOTOREC33 folded (DELTA-ROWS 1) closure words flash STOP unchanged, PHOTO-CURRENT, residuals/tree/obsolete confirmed`.
- `scripts/test-release177.py` — PASS rc0: script PRESENT 15663 B at prerun/turn/endprobe; `RELEASE177-AUDIT.md` PRESENT 30256 B at prerun/endprobe; overall `RESULT PASS`.
- `scripts/test-assets201.py` — PASS rc0: script PRESENT 10093 B at prerun/turn/endprobe; `ASSETS201-AUDIT.md` PRESENT 26163 B at prerun/endprobe; overall `RESULT PASS`.
- `scripts/test-tmpimage208.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `TMPIMAGE208-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-status160.py` — PASS rc0: script PRESENT 15652 B at prerun/turn/endprobe; `STATUS160-AUDIT.md` PRESENT 51728 B at prerun/endprobe; overall `RESULT PASS`.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun (5225 B, 10706 B, 4930 B); forbidden-name pre-existing 3673 B, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS160 — in flight per brief, listed here PASS rc0:
  `scripts/test-status160.py` PRESENT 15652 B at prerun/turn/endprobe; `STATUS160-AUDIT.md` PRESENT 51728 B at prerun/endprobe.
- RELEASE177 — in flight per brief, listed here PASS rc0:
  `scripts/test-release177.py` PRESENT 15663 B at prerun/turn/endprobe; `RELEASE177-AUDIT.md` PRESENT 30256 B at prerun/endprobe.
- HANGSYNTH146 — in flight per brief, listed here PASS rc0:
  `scripts/test-hangsynth146.py` PRESENT 16412 B at prerun/turn/endprobe; `HANGSYNTH146-AUDIT.md` ABSENT at prerun/endprobe (root path).
- ASSETS201 — in flight per brief, listed here PASS rc0:
  `scripts/test-assets201.py` PRESENT 10093 B at prerun/turn/endprobe; `ASSETS201-AUDIT.md` PRESENT 26163 B at prerun/endprobe.
- TMPIMAGE208 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-tmpimage208.py` ABSENT at prerun/turn/endprobe; `TMPIMAGE208-AUDIT.md` ABSENT at prerun/endprobe.
- PITGATE33 — in flight per brief, listed here PASS rc0 (landed mid-sweep):
  `scripts/test-pitgate33.py` ABSENT at prerun, PRESENT 7735 B at turn/endprobe; `PITGATE33-AUDIT.md` ABSENT at prerun, PRESENT 8879 B at endprobe.
- PUSH254 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push254.py` ABSENT at prerun/turn/endprobe; `PUSH254-AUDIT.md` ABSENT at prerun/endprobe.

In-flight set per brief: STATUS160/RELEASE177/HANGSYNTH146/ASSETS201/TMPIMAGE208/PITGATE33/PUSH254 — state above each (HEALTH193 HEAD end 8c4651fc; actual start governs `8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4` headstart/prerun/turns/endprobe).

## Summary counts

- PASS: 9
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 3
- TOTAL: 13

TOTAL 13 = 12 listed (9 present executed PASS, 0 present executed FAIL-STATE, 0 TRANSIENT-RACE, 3 ABSENT-SKIP at turn, 0 other)
+ 1 substitute extra row (`scripts/test-shafix71.py` PASS rc0);
10 executed runs, 0 FAIL-STATE among them.
PASS 9 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 3 = 12 listed; TOTAL 13 incl. substitute extra PASS.

FAIL harnesses (0): (none)

FAIL-STATE harnesses (0): (none)
TRANSIENT-RACE harnesses (0): (none)
ABSENT harnesses (3): scripts/test-push254.py, scripts/test-push255.py, scripts/test-tmpimage208.py

## Delta vs HEALTH193 (PASS6/ABSENT6-push253,push254,hangsynth146,assets201,tmpimage207,status160)

HEALTH193 counts: PASS: 6, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 6, TOTAL: 13. HEALTH194 counts:
PASS: 9, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 3, TOTAL: 13. PASS count 6 → 9, FAIL-STATE 0 → 0,
ABSENT 6 → 3, TOTAL 13 → 13 (both incl. 1 substitute extra PASS; composition changed, see below).
Prior shorthand verbatim (brief): PASS6/ABSENT6-push253,push254,hangsynth146,assets201,tmpimage207,status160
Full prior: PASS6/ABSENT6-push253,push254,hangsynth146,assets201,tmpimage207,status160
Full now: PASS9/ABSENT3-push254,push255,tmpimage208
Compact: PASS6/ABSENT6-push253,push254,hangsynth146,assets201,tmpimage207,status160
Compact now: PASS9/ABSENT3-push254,push255,tmpimage208

Overlap PASS→PASS both sweeps (listed slots): `test-health192.py`, `test-shafix84.py`, `test-safety1.py` PASS both sweeps; `test-health193.py` is new here (predecessor harness, PASS here, created HEALTH193, not a listed row HEALTH193).
ABSENT→PASS here: `test-hangsynth146.py` PASS rc0 here (ABSENT-SKIP HEALTH193); `test-assets201.py` PASS rc0 here (ABSENT-SKIP HEALTH193); `test-status160.py` PASS rc0 here (ABSENT-SKIP HEALTH193).
PASS successor slots here: `test-release177.py` PASS rc0 here (RELEASE176 `test-release176.py` PASS HEALTH193).
ABSENT→ABSENT successor slot here: `test-tmpimage208.py` ABSENT-SKIP here (TMPIMAGE207 `test-tmpimage207.py` ABSENT-SKIP HEALTH193; TMPIMAGE207 script PRESENT 4226 B state-only here now).
ABSENT both sweeps: `test-push254.py` ABSENT-SKIP both sweeps.
Newly listed PASS here: `test-health193.py` (predecessor harness), `test-pitgate33.py` (landed mid-sweep), `test-release177.py` (successor).
Newly listed ABSENT here: `test-push255.py`, `test-tmpimage208.py` (successor chain).
Not in this run list (in HEALTH193, no claim here): `test-health191.py`,
`test-push253.py`, `test-shafix83.py`, `test-release176.py`, `test-tmpimage207.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
State only for not-listed delta names: `scripts/test-health191.py` PRESENT 5217 B; `HEALTH191-AUDIT.md` PRESENT 23798 B; `scripts/test-push253.py` PRESENT 10119 B; `PUSH253-AUDIT.md` PRESENT 3822 B; `scripts/test-push252.py` PRESENT 10463 B; `scripts/test-shafix83.py` PRESENT 3339 B; `SHAFIX83-AUDIT.md` PRESENT 10870 B; `scripts/test-release176.py` PRESENT 16365 B; `RELEASE176-AUDIT.md` PRESENT 30402 B; `scripts/test-release175.py` PRESENT 16170 B; `scripts/test-tmpimage207.py` PRESENT 4226 B; `TMPIMAGE207-AUDIT.md` PRESENT 20724 B; `scripts/test-tmpimage206.py` PRESENT 5469 B; `scripts/test-status159.py` PRESENT 16205 B.
Substitute in HEALTH193: `scripts/test-shafix71.py` extra PASS rc0.
Substitute designated here: `scripts/test-shafix71.py` substitute extra
row PASS rc0 (triggered by 3 ABSENT at turn).

In-flight state changes since HEALTH193: HEAD `8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4` HEALTH194 headstart/prerun/turns/endprobe (stable through sweep; actual start governs), HEAD end `f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2` at audit write (moved after endprobe);
STATUS160 ABSENT HEALTH193 → PASS rc0 here (script PRESENT 15652 B, audit PRESENT 51728 B);
RELEASE177 successor to RELEASE176 PASS HEALTH193 → PASS rc0 here (script PRESENT 15663 B, audit PRESENT 30256 B);
HANGSYNTH146 ABSENT HEALTH193 → PASS rc0 here (script PRESENT 16412 B, audit ABSENT root);
ASSETS201 ABSENT HEALTH193 → PASS rc0 here (script PRESENT 10093 B, audit PRESENT 26163 B);
TMPIMAGE208 successor to TMPIMAGE207 ABSENT HEALTH193 → ABSENT-SKIP here (script ABSENT, audit ABSENT; TMPIMAGE207 script PRESENT 4226 B state-only);
PITGATE33 newly listed PASS rc0 here (ABSENT at prerun, PRESENT 7735 B at turn/endprobe, audit PRESENT 8879 B at endprobe);
SHAFIX84 PASS rc0 both sweeps;
PUSH254 ABSENT-SKIP both sweeps; PUSH255 newly listed ABSENT-SKIP here; PUSH253 not in run list here (PRESENT 10119 B state-only here, ABSENT at HEALTH193 turn);
excluded obsolete exact4 unchanged, not run.
Quoted prior overalls (history only, not this sweep): hangsynth143 HEALTH190 `PASS hangsynth143: chain PASS-L5, PHOTOREC32+PHONEREADY34 folded (DELTA-ROWS 2) closure words flash STOP unchanged, PHOTO-CURRENT, residuals/tree/obsolete confirmed`.

FAIL-STATE detail prior sweep (for delta, not this sweep): 0 FAIL-STATE HEALTH193; this sweep 0 FAIL-STATE.

## Harness

- `scripts/test-health194.py` (stdlib): asserts count tokens
  (`PASS: 9`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 3`, `TOTAL: 13`), HEAD SHAs
  (`8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4`,
  `f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2`,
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
  `ABSENT harnesses (3): scripts/test-push254.py, scripts/test-push255.py, scripts/test-tmpimage208.py`,
  `PASS6/ABSENT6-push253,push254,hangsynth146,assets201,tmpimage207,status160`, `PASS9/ABSENT3-push254,push255,tmpimage208`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `HEALTH193 HEAD end 8c4651fc; actual start governs`,
  `Verdict: TRANSIENT-RACE-STOP-no-edit`,
  `ok    live release174 PASS-live rc=0 RESULT PASS=True`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS: 0 failure(s), 53 checks`,
  `RESULT PASS`,
  `PASS hangsynth146: chain PASS-L5, PHOTOREC33 folded (DELTA-ROWS 1) closure words flash STOP unchanged, PHOTO-CURRENT, residuals/tree/obsolete confirmed`,
  `PASS hangsynth143: chain PASS-L5, PHOTOREC32+PHONEREADY34 folded (DELTA-ROWS 2) closure words flash STOP unchanged, PHOTO-CURRENT, residuals/tree/obsolete confirmed`,
  `PHOTO-CURRENT`, `SPEC-CURRENT`,
  `Traceback count: 0`,
  `ABSENT-SKIP scripts/test-push254.py absent at turn`,
  `ABSENT-SKIP scripts/test-push255.py absent at turn`,
  `ABSENT-SKIP scripts/test-tmpimage208.py absent at turn`,
  `seed: flipped count PASS: 9->3 rejected`, `ok   seed: flipped count PASS: 9->3 rejected`, `ok   seed: flipped count PASS: 6->3 rejected`, `ok   seed: flipped count PASS: 8->3 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`, `PASS`,
  `STATUS160/RELEASE177/HANGSYNTH146/ASSETS201/TMPIMAGE208/PITGATE33/PUSH254`,
  `EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status160.py`,
  `STATUS160-AUDIT.md`, `scripts/test-release177.py`, `RELEASE177-AUDIT.md`,
  `scripts/test-hangsynth146.py`, `HANGSYNTH146-AUDIT.md`,
  `scripts/test-assets201.py`, `ASSETS201-AUDIT.md`,
  `scripts/test-tmpimage208.py`, `TMPIMAGE208-AUDIT.md`,
  `scripts/test-pitgate33.py`, `PITGATE33-AUDIT.md`,
  `scripts/test-push254.py`, `PUSH254-AUDIT.md`,
  `scripts/test-push255.py`, `PUSH255-AUDIT.md`,
  `scripts/test-health193.py`, `HEALTH193-AUDIT.md`,
  `scripts/test-health192.py`, `HEALTH192-AUDIT.md`,
  `scripts/test-health191.py`, `HEALTH191-AUDIT.md`,
  `scripts/test-push253.py`, `PUSH253-AUDIT.md`,
  `scripts/test-push252.py`,
  `scripts/test-shafix84.py`, `SHAFIX84-AUDIT.md`,
  `scripts/test-shafix83.py`, `SHAFIX83-AUDIT.md`,
  `scripts/test-release176.py`, `RELEASE176-AUDIT.md`,
  `scripts/test-release175.py`,
  `scripts/test-tmpimage207.py`, `TMPIMAGE207-AUDIT.md`,
  `scripts/test-tmpimage206.py`,
  `scripts/test-status159.py`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health194/` with count token
  flipped (`PASS: 9` → `PASS: 3`) must FAIL rc1
  (`logs/phase-health194-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health194-test-health194.py.log`).

## Cleanup

Scratch `tmp/phase-health194/` removed at lane end, verified absent
(`logs/phase-health194-cleanup.log`).
Deliverables only: `HEALTH194-AUDIT.md`, `scripts/test-health194.py`,
`logs/phase-health194-*.log`.
