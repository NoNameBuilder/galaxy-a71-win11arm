# HEALTH213-AUDIT — harness health snapshot #213 (health212, health211, push272, push273, shafix89, phoneready40, hangsynth161, release198, assets221, tmpimage233, status178, safety1; 12 listed, 7 executed PASS listed, 0 executed FAIL listed, 5 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH213 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health213/`, removed at end).
Evidence: `logs/phase-health213-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) pre-existing 3673 B at prerun/endprobe, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push272 executed PASS with
`PASS remote-eq-HEAD remote=665422da681519d4ce2d3dd39496efdf21e08213 HEAD=665422da681519d4ce2d3dd39496efdf21e08213 COMMIT=665422da681519d4ce2d3dd39496efdf21e08213`,
push273 ABSENT-SKIP at turn, no remote-eq-HEAD lag failure line this sweep.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH213 in-flight state: brief states in-flight
STATUS178/RELEASE198/HANGSYNTH161/ASSETS221/TMPIMAGE233/PHONEREADY40/PUSH272
(HEALTH212 HEAD 046a34b9228f93cce79e75a876f78657bfd7aa2c→665422da681519d4ce2d3dd39496efdf21e08213 PASS7/ABSENT5; actual start governs).
HEAD start/prerun `665422da681519d4ce2d3dd39496efdf21e08213`, HEAD turns/endprobe `665422da681519d4ce2d3dd39496efdf21e08213` (stable; actual start governs `665422da681519d4ce2d3dd39496efdf21e08213`).

## HEAD (start/end)

- HEAD start (headstart): `665422da681519d4ce2d3dd39496efdf21e08213`
  (`logs/phase-health213-headstart.log`, `logs/phase-health213-prerun.log`).
- HEAD prerun: `665422da681519d4ce2d3dd39496efdf21e08213`.
- HEAD turns: 12 listed + substitute at `665422da681519d4ce2d3dd39496efdf21e08213` (HEAD-at-turn in each log; stable through sweep turns).
- HEAD endprobe: `665422da681519d4ce2d3dd39496efdf21e08213`
  (`logs/phase-health213-endprobe.log`; stable through sweep turns).
- HEAD end: see `logs/phase-health213-seed.log`, `logs/phase-health213-cleanup.log`, `logs/phase-health213-test-health213.py.log` at audit write; actual end governs there. Endprobe HEAD quoted above `665422da681519d4ce2d3dd39496efdf21e08213`.
- HEALTH212 HEAD start/prerun/turns/endprobe `046a34b9228f93cce79e75a876f78657bfd7aa2c` (HEALTH212 PASS7/ABSENT5); brief HEAD range `046a34b9228f93cce79e75a876f78657bfd7aa2c→665422da681519d4ce2d3dd39496efdf21e08213` (actual start governs). Actual HEALTH213 start governs `665422da681519d4ce2d3dd39496efdf21e08213` quoted for delta history.
- ABSENT-SKIP: 5 at turn — `scripts/test-push273.py`, `scripts/test-hangsynth161.py`, `scripts/test-release198.py`, `scripts/test-assets221.py`, `scripts/test-status178.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health213-test-shafix71-substitute.log`).
  `scripts/test-health212.py` PRESENT 4443 B at prerun/turn/endprobe; `HEALTH212-AUDIT.md` PRESENT 20294 B at prerun/endprobe;
  `scripts/test-health211.py` PRESENT 4169 B at prerun/turn/endprobe; `HEALTH211-AUDIT.md` PRESENT 19813 B at prerun/endprobe;
  `scripts/test-push272.py` PRESENT 10636 B at prerun/turn/endprobe; `PUSH272-AUDIT.md` PRESENT 4492 B at prerun/endprobe;
  `scripts/test-push273.py` ABSENT at prerun/turn/endprobe; `PUSH273-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix89.py` PRESENT 5221 B at prerun/turn/endprobe; `SHAFIX89-AUDIT.md` PRESENT 7308 B at prerun/endprobe;
  `scripts/test-phoneready40.py` PRESENT 10804 B at prerun/turn/endprobe; `PHONEREADY40-AUDIT.md` PRESENT 11562 B at prerun/endprobe;
  `scripts/test-hangsynth161.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH161-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-release198.py` ABSENT at prerun/turn/endprobe; `RELEASE198-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-assets221.py` ABSENT at prerun/turn, PRESENT 16118 B at endprobe (landed after its turn, not rerun); `ASSETS221-AUDIT.md` ABSENT at prerun, PRESENT 31046 B at endprobe;
  `scripts/test-tmpimage233.py` PRESENT 4067 B at prerun/turn/endprobe; `TMPIMAGE233-AUDIT.md` PRESENT 21385 B at prerun/endprobe;
  `scripts/test-status178.py` ABSENT at prerun/turn/endprobe; `STATUS178-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/turn/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe;
  `scripts/test-shafix71.py` PRESENT 2853 B at prerun/turn/endprobe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe.
  `scripts/test-photorec38.py` PRESENT 7869 B at prerun/endprobe; `PHOTOREC38-AUDIT.md` PRESENT 13363 B at prerun/endprobe; `scripts/test-hangsynth160.py` PRESENT 12335 B at prerun/endprobe; `HANGSYNTH160-AUDIT.md` ABSENT at prerun/endprobe; `scripts/test-release197.py` PRESENT 15662 B at prerun/endprobe; `RELEASE197-AUDIT.md` PRESENT 29105 B at prerun/endprobe; `scripts/test-assets220.py` PRESENT 15273 B at prerun/endprobe; `ASSETS220-AUDIT.md` PRESENT 29987 B at prerun/endprobe; `scripts/test-tmpimage232.py` PRESENT 3931 B at prerun/endprobe; `TMPIMAGE232-AUDIT.md` PRESENT 20639 B at prerun/endprobe; `scripts/test-status177.py` PRESENT 16732 B at prerun/endprobe; `STATUS177-AUDIT.md` PRESENT 50440 B at prerun/endprobe; `scripts/test-push271.py` PRESENT 10439 B at prerun/endprobe; `PUSH271-AUDIT.md` PRESENT 4310 B at prerun/endprobe; `scripts/test-release196.py` PRESENT 15730 B at prerun/endprobe; `RELEASE196-AUDIT.md` PRESENT 29762 B at prerun/endprobe; `scripts/test-assets219.py` PRESENT 15018 B at prerun/endprobe; `ASSETS219-AUDIT.md` PRESENT 30564 B at prerun/endprobe (prior-slot context).

## Results (13 table rows: 12 listed, 5 ABSENT-SKIP at turn, 1 substitute extra; 7 executed listed runs PASS + 0 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health212.py | 0 | (none) | logs/phase-health213-test-health212.py.log |
 | scripts/test-health211.py | 0 | (none) | logs/phase-health213-test-health211.py.log |
 | scripts/test-push272.py | 0 | (none) | logs/phase-health213-test-push272.py.log |
 | scripts/test-push273.py | ABSENT-SKIP | (none) | logs/phase-health213-test-push273.py.log |
 | scripts/test-shafix89.py | 0 | (none) | logs/phase-health213-test-shafix89.py.log |
 | scripts/test-phoneready40.py | 0 | (none) | logs/phase-health213-test-phoneready40.py.log |
 | scripts/test-hangsynth161.py | ABSENT-SKIP | (none) | logs/phase-health213-test-hangsynth161.py.log |
 | scripts/test-release198.py | ABSENT-SKIP | (none) | logs/phase-health213-test-release198.py.log |
 | scripts/test-assets221.py | ABSENT-SKIP | (none) | logs/phase-health213-test-assets221.py.log |
 | scripts/test-tmpimage233.py | 0 | (none) | logs/phase-health213-test-tmpimage233.py.log |
 | scripts/test-status178.py | ABSENT-SKIP | (none) | logs/phase-health213-test-status178.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health213-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health213-test-shafix71-substitute.log |

Per-log overall lines: health212 `PASS`;
health211 `PASS`;
push272 `OVERALL PASS (0 fail)`;
push273 `ABSENT-SKIP scripts/test-push273.py absent at turn`;
shafix89 `PASS`;
phoneready40 `OVERALL PASS`;
hangsynth161 `ABSENT-SKIP scripts/test-hangsynth161.py absent at turn`;
release198 `ABSENT-SKIP scripts/test-release198.py absent at turn`;
assets221 `ABSENT-SKIP scripts/test-assets221.py absent at turn`;
tmpimage233 `PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 25 STALE_CANDIDATE_COUNT 0 1366644356`;
status178 `ABSENT-SKIP scripts/test-status178.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push remote-eq-HEAD line this sweep: `PASS remote-eq-HEAD remote=665422da681519d4ce2d3dd39496efdf21e08213 HEAD=665422da681519d4ce2d3dd39496efdf21e08213 COMMIT=665422da681519d4ce2d3dd39496efdf21e08213` (push272 PASS, TRANSIENT-RACE count 0). Historical token from HEALTH211/HEALTH212: `PASS remote-eq-HEAD remote=046a34b9228f93cce79e75a876f78657bfd7aa2c HEAD=046a34b9228f93cce79e75a876f78657bfd7aa2c COMMIT=046a34b9228f93cce79e75a876f78657bfd7aa2c`.

FAIL classification:

- FAIL-STATE: 0 — none.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push272 PASS remote-eq-HEAD at 665422da681519d4ce2d3dd39496efdf21e08213, push273 ABSENT-SKIP).
- ENV: 0 (no rc 124/timeout), one executed run each, FAIL not retried.
- ABSENT: 5 — `scripts/test-push273.py`, `scripts/test-hangsynth161.py`, `scripts/test-release198.py`, `scripts/test-assets221.py`, `scripts/test-status178.py` absent at turn.
- `scripts/test-health212.py` — PASS rc0: script PRESENT 4443 B; `HEALTH212-AUDIT.md` PRESENT 20294 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 7->3 rejected`.
- `scripts/test-health211.py` — PASS rc0: script PRESENT 4169 B; `HEALTH211-AUDIT.md` PRESENT 19813 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 8->3 rejected`.
- `scripts/test-push272.py` — PASS rc0: script PRESENT 10636 B; `PUSH272-AUDIT.md` PRESENT 4492 B; overall `OVERALL PASS (0 fail)`; remote-eq line `PASS remote-eq-HEAD remote=665422da681519d4ce2d3dd39496efdf21e08213 HEAD=665422da681519d4ce2d3dd39496efdf21e08213 COMMIT=665422da681519d4ce2d3dd39496efdf21e08213` (no lag, not TRANSIENT-RACE).
- `scripts/test-push273.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH273-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix89.py` — PASS rc0: script PRESENT 5221 B; `SHAFIX89-AUDIT.md` PRESENT 7308 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live lines `ok    live release195 PASS-live rc=0 PASS=True`, `ok    live status174 PASS-live rc=0 PASS=True`; verdict verbatim `Verdict: TRANSIENT-RACE-STOP-no-edit`. HEALTH209 release195+status174 FAILs were TRANSIENT-RACE per SHAFIX89 both rc0 now; HEAD 45a46e7e0153881456d57857bda42b5ddef50dfe at HEALTH209 end / cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502 PUSH270, actual start governs.
- `scripts/test-phoneready40.py` — PASS rc0: script PRESENT 10804 B; `PHONEREADY40-AUDIT.md` PRESENT 11562 B; overall `OVERALL PASS`; `RESULT passes=167 fails=0 scratch_absent=True`.
- `scripts/test-hangsynth161.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `HANGSYNTH161-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-release198.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `RELEASE198-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-assets221.py` — ABSENT-SKIP at turn: script ABSENT at prerun/turn, PRESENT 16118 B at endprobe (landed after turn, not rerun, no retry); `ASSETS221-AUDIT.md` ABSENT at prerun, PRESENT 31046 B at endprobe.
- `scripts/test-tmpimage233.py` — PASS rc0: script PRESENT 4067 B; `TMPIMAGE233-AUDIT.md` PRESENT 21385 B; overall `PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 25 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status178.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `STATUS178-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; overall `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name pre-existing 3673 B at prerun/endprobe, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS178 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status178.py` ABSENT at prerun/turn/endprobe; `STATUS178-AUDIT.md` ABSENT at prerun/endprobe.
- RELEASE198 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-release198.py` ABSENT at prerun/turn/endprobe; `RELEASE198-AUDIT.md` ABSENT at prerun/endprobe.
- HANGSYNTH161 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth161.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH161-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS221 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-assets221.py` ABSENT at prerun/turn, PRESENT 16118 B at endprobe; `ASSETS221-AUDIT.md` ABSENT at prerun, PRESENT 31046 B at endprobe.
- TMPIMAGE233 — in flight per brief, listed here PASS rc0:
  `scripts/test-tmpimage233.py` PRESENT 4067 B at prerun/turn/endprobe; `TMPIMAGE233-AUDIT.md` PRESENT 21385 B at prerun/endprobe.
- PHONEREADY40 — in flight per brief, listed here PASS rc0:
  `scripts/test-phoneready40.py` PRESENT 10804 B at prerun/turn/endprobe; `PHONEREADY40-AUDIT.md` PRESENT 11562 B at prerun/endprobe.
- PUSH272 — in flight per brief, listed here PASS rc0:
  `scripts/test-push272.py` PRESENT 10636 B at prerun/turn/endprobe; `PUSH272-AUDIT.md` PRESENT 4492 B at prerun/endprobe.
  PUSH273 listed here ABSENT-SKIP, successor push slot.

In-flight set per brief: STATUS178/RELEASE198/HANGSYNTH161/ASSETS221/TMPIMAGE233/PHONEREADY40/PUSH272 — state above each (HEALTH212 HEAD 046a34b9228f93cce79e75a876f78657bfd7aa2c→665422da681519d4ce2d3dd39496efdf21e08213 PASS7/ABSENT5; actual start governs `665422da681519d4ce2d3dd39496efdf21e08213` headstart/prerun/turns/endprobe).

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
7 listed executed PASS runs + substitute, 0 FAIL-STATE among listed.
PASS 7 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 5 = 12 listed; TOTAL 13 incl. substitute extra PASS.

FAIL harnesses (0): (none)
FAIL-STATE harnesses (0): (none)
TRANSIENT-RACE harnesses (0): (none)
ABSENT harnesses (5): scripts/test-push273.py, scripts/test-hangsynth161.py, scripts/test-release198.py, scripts/test-assets221.py, scripts/test-status178.py

## Delta vs HEALTH212 (PASS7/ABSENT5)

HEALTH212 counts: PASS: 7, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 5, TOTAL: 13. HEALTH213 counts:
PASS: 7, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 5, TOTAL: 13. PASS count 7 → 7, FAIL-STATE 0 → 0,
ABSENT 5 → 5, TOTAL 13 → 13 (both incl. 1 substitute extra PASS; composition changed, see below).
Prior shorthand verbatim (brief): PASS7/ABSENT5
Full prior: PASS7/FAIL-STATE0/ABSENT5-push272,push273,release197,assets220,status177
Full now: PASS7/FAIL-STATE0/ABSENT5-push273,hangsynth161,release198,assets221,status178
Compact: PASS7/FAIL-STATE0/ABSENT5-push272,push273,release197,assets220,status177
Compact now: PASS7/FAIL-STATE0/ABSENT5-push273,hangsynth161,release198,assets221,status178

Overlap PASS→PASS both sweeps (exact scripts): `test-health211.py`, `test-shafix89.py`, `test-safety1.py`, `test-shafix71.py` substitute extra PASS both sweeps.
Newly listed PASS here: `test-health212.py` (predecessor harness), `test-phoneready40.py`.
ABSENT→PASS here: `test-push272.py`.
ABSENT→ABSENT successor slots: `test-push273.py` (ABSENT both), `test-status178.py` successor of status177 ABSENT HEALTH212, `test-release198.py` successor of release197 ABSENT HEALTH212, `test-assets221.py` successor of assets220 ABSENT HEALTH212 (ABSENT at turn here, PRESENT endprobe, not rerun).
Successor slot changes here: `test-hangsynth161.py` (successor of hangsynth160 PASS HEALTH212 → ABSENT-SKIP here), `test-tmpimage233.py` (successor of tmpimage232 PASS HEALTH212 → PASS here), `test-release198.py` (successor of release197 ABSENT HEALTH212 → ABSENT-SKIP here), `test-assets221.py` (successor of assets220 ABSENT HEALTH212 → ABSENT-SKIP at turn here), `test-status178.py` (successor of status177 ABSENT HEALTH212 → ABSENT-SKIP here).
Not in this run list (in HEALTH212, no claim here): `test-health210.py`,
`test-photorec38.py`, `test-hangsynth160.py`, `test-release197.py`, `test-assets220.py`, `test-tmpimage232.py`, `test-status177.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).

In-flight state changes since HEALTH212: HEAD `046a34b9228f93cce79e75a876f78657bfd7aa2c` HEALTH212 start/prerun/turns/endprobe (stable PASS7/ABSENT5) → `665422da681519d4ce2d3dd39496efdf21e08213` HEALTH213 start/prerun/turns/endprobe (stable; actual start governs);
STATUS178 successor slot → ABSENT-SKIP here (script ABSENT, audit ABSENT); STATUS177 prior slot PRESENT 16732 B here;
RELEASE198 successor slot → ABSENT-SKIP here (script ABSENT, audit ABSENT); RELEASE197 prior slot PRESENT 15662 B here;
HANGSYNTH161 successor slot → ABSENT-SKIP here (script ABSENT, audit ABSENT); HANGSYNTH160 prior slot PRESENT 12335 B here;
ASSETS221 successor slot → ABSENT-SKIP at turn here (script PRESENT 16118 B endprobe, audit PRESENT 31046 B endprobe); ASSETS220 prior slot PRESENT 15273 B here;
TMPIMAGE233 successor slot → PASS rc0 here (script PRESENT, audit PRESENT); TMPIMAGE232 prior slot PRESENT 3931 B here;
PHONEREADY40 → PASS rc0 here (script PRESENT, audit PRESENT); PHOTOREC38 prior slot PRESENT 7869 B here;
PUSH272 → PASS rc0 here (script PRESENT, audit PRESENT); PUSH273 ABSENT-SKIP here;
SHAFIX89 PASS rc0 here; HEALTH211/HEALTH212 predecessor harnesses PASS here; SAFETY1 PASS here;
excluded obsolete exact4 unchanged, not run.

FAIL-STATE detail prior sweep (for delta, not this sweep): 0 FAIL-STATE HEALTH212; this sweep 0 FAIL-STATE.

## Harness

- `scripts/test-health213.py` (stdlib): asserts count tokens
  (`PASS: 7`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 5`, `TOTAL: 13`), HEAD SHAs
  (`665422da681519d4ce2d3dd39496efdf21e08213`, `046a34b9228f93cce79e75a876f78657bfd7aa2c`, `cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502`, `45a46e7e0153881456d57857bda42b5ddef50dfe`),
  `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `FAIL-STATE harnesses (0): (none)`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (5): scripts/test-push273.py, scripts/test-hangsynth161.py, scripts/test-release198.py, scripts/test-assets221.py, scripts/test-status178.py`,
  `PASS7/ABSENT5`, `PASS7/FAIL-STATE0/ABSENT5-push272,push273,release197,assets220,status177`, `PASS7/FAIL-STATE0/ABSENT5-push273,hangsynth161,release198,assets221,status178`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `PASS remote-eq-HEAD remote=665422da681519d4ce2d3dd39496efdf21e08213 HEAD=665422da681519d4ce2d3dd39496efdf21e08213 COMMIT=665422da681519d4ce2d3dd39496efdf21e08213`,
  `PASS remote-eq-HEAD remote=046a34b9228f93cce79e75a876f78657bfd7aa2c HEAD=046a34b9228f93cce79e75a876f78657bfd7aa2c COMMIT=046a34b9228f93cce79e75a876f78657bfd7aa2c`,
  `HEALTH209 release195+status174 FAILs were TRANSIENT-RACE per SHAFIX89 both rc0 now`,
  `Verdict: TRANSIENT-RACE-STOP-no-edit`,
  `ok    live release195 PASS-live rc=0 PASS=True`,
  `ok    live status174 PASS-live rc=0 PASS=True`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `OVERALL PASS`,
  `OVERALL PASS (0 fail)`,
  `RESULT passes=167 fails=0 scratch_absent=True`,
  `PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 25 STALE_CANDIDATE_COUNT 0 1366644356`,
  `RESULT PASS`,
  `PASS`,
  `Traceback count: 0`,
  `ABSENT-SKIP scripts/test-push273.py absent at turn`,
  `ABSENT-SKIP scripts/test-hangsynth161.py absent at turn`,
  `ABSENT-SKIP scripts/test-release198.py absent at turn`,
  `ABSENT-SKIP scripts/test-assets221.py absent at turn`,
  `ABSENT-SKIP scripts/test-status178.py absent at turn`,
  `seed: flipped count PASS: 7->3 rejected`, `ok   seed: flipped count PASS: 7->3 rejected`, `ok   seed: flipped count PASS: 8->3 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`,
  `STATUS178/RELEASE198/HANGSYNTH161/ASSETS221/TMPIMAGE233/PHONEREADY40/PUSH272`,
  `EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status178.py`,
  `STATUS178-AUDIT.md`, `scripts/test-release198.py`, `RELEASE198-AUDIT.md`,
  `scripts/test-hangsynth161.py`, `HANGSYNTH161-AUDIT.md`,
  `scripts/test-assets221.py`, `ASSETS221-AUDIT.md`,
  `scripts/test-tmpimage233.py`, `TMPIMAGE233-AUDIT.md`,
  `scripts/test-phoneready40.py`, `PHONEREADY40-AUDIT.md`,
  `scripts/test-push272.py`, `PUSH272-AUDIT.md`,
  `scripts/test-push273.py`, `PUSH273-AUDIT.md`,
  `scripts/test-health212.py`, `HEALTH212-AUDIT.md`,
  `scripts/test-health211.py`, `HEALTH211-AUDIT.md`,
  `scripts/test-shafix89.py`, `SHAFIX89-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health213/` with count token
  flipped (`PASS: 7` → `PASS: 3`) must FAIL rc1
  (`logs/phase-health213-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health213-test-health213.py.log`).

## Cleanup

Scratch `tmp/phase-health213/` removed at lane end, verified absent
(`logs/phase-health213-cleanup.log`).
Deliverables only: `HEALTH213-AUDIT.md`, `scripts/test-health213.py`,
`logs/phase-health213-*.log`.
