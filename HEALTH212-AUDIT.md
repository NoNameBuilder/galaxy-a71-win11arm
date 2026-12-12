# HEALTH212-AUDIT — harness health snapshot #212 (health211, health210, push272, push273, shafix89, photorec38, hangsynth160, release197, assets220, tmpimage232, status177, safety1; 12 listed, 7 executed PASS listed, 0 executed FAIL listed, 5 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH212 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health212/`, removed at end).
Evidence: `logs/phase-health212-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) pre-existing 3673 B at prerun/endprobe, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push272 ABSENT-SKIP at turn,
push273 ABSENT-SKIP at turn, no push harness executed, no remote-eq-HEAD
lag failure line this sweep.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH212 in-flight state: brief states in-flight
STATUS177/RELEASE197/HANGSYNTH160/ASSETS220/TMPIMAGE232/PHOTOREC38/PUSH272
(HEALTH211 HEAD 046a34b9228f93cce79e75a876f78657bfd7aa2c stable PASS8/ABSENT4; actual start governs).
HEAD start/prerun `046a34b9228f93cce79e75a876f78657bfd7aa2c`, HEAD turns/endprobe `046a34b9228f93cce79e75a876f78657bfd7aa2c` (stable; actual start governs `046a34b9228f93cce79e75a876f78657bfd7aa2c`).

## HEAD (start/end)

- HEAD start (headstart): `046a34b9228f93cce79e75a876f78657bfd7aa2c`
  (`logs/phase-health212-headstart.log`, `logs/phase-health212-prerun.log`).
- HEAD prerun: `046a34b9228f93cce79e75a876f78657bfd7aa2c`.
- HEAD turns: 12 listed + substitute at `046a34b9228f93cce79e75a876f78657bfd7aa2c` (HEAD-at-turn in each log; stable through sweep turns).
- HEAD endprobe: `046a34b9228f93cce79e75a876f78657bfd7aa2c`
  (`logs/phase-health212-endprobe.log`; stable through sweep turns).
- HEAD end: see `logs/phase-health212-seed.log`, `logs/phase-health212-cleanup.log`, `logs/phase-health212-test-health212.py.log` at audit write; actual end governs there. Endprobe HEAD quoted above `046a34b9228f93cce79e75a876f78657bfd7aa2c`.
- HEALTH211 HEAD start/turns/endprobe `046a34b9228f93cce79e75a876f78657bfd7aa2c` (HEALTH211 PASS8/ABSENT4); brief HEAD `046a34b9228f93cce79e75a876f78657bfd7aa2c` at HEALTH211 stable (actual start governs). Actual HEALTH212 start governs `046a34b9228f93cce79e75a876f78657bfd7aa2c` quoted for delta history.
- ABSENT-SKIP: 5 at turn — `scripts/test-push272.py`, `scripts/test-push273.py`, `scripts/test-release197.py`, `scripts/test-assets220.py`, `scripts/test-status177.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health212-test-shafix71-substitute.log`).
  `scripts/test-health211.py` PRESENT 4169 B at prerun/turn/endprobe; `HEALTH211-AUDIT.md` PRESENT 19813 B at prerun/endprobe;
  `scripts/test-health210.py` PRESENT 4415 B at prerun/turn/endprobe; `HEALTH210-AUDIT.md` PRESENT 21281 B at prerun/endprobe;
  `scripts/test-push272.py` ABSENT at prerun/turn/endprobe; `PUSH272-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-push273.py` ABSENT at prerun/turn/endprobe; `PUSH273-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix89.py` PRESENT 5221 B at prerun/turn/endprobe; `SHAFIX89-AUDIT.md` PRESENT 7308 B at prerun/endprobe;
  `scripts/test-photorec38.py` PRESENT 7869 B at prerun/turn/endprobe; `PHOTOREC38-AUDIT.md` PRESENT 13363 B at prerun/endprobe;
  `scripts/test-hangsynth160.py` PRESENT 12164 B at prerun/turn/endprobe; `HANGSYNTH160-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-release197.py` ABSENT at prerun/turn/endprobe; `RELEASE197-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-assets220.py` ABSENT at prerun/turn/endprobe; `ASSETS220-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-tmpimage232.py` PRESENT 3931 B at prerun/turn/endprobe; `TMPIMAGE232-AUDIT.md` PRESENT 20639 B at prerun/endprobe;
  `scripts/test-status177.py` ABSENT at prerun/turn/endprobe; `STATUS177-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/turn/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe;
  `scripts/test-shafix71.py` PRESENT 2853 B at prerun/turn/endprobe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe.
  `scripts/test-push271.py` PRESENT 10439 B at prerun/endprobe; `PUSH271-AUDIT.md` PRESENT 4310 B at prerun/endprobe; `scripts/test-release196.py` PRESENT 15730 B at prerun/endprobe; `RELEASE196-AUDIT.md` PRESENT 29762 B at prerun/endprobe; `scripts/test-assets219.py` PRESENT 15018 B at prerun/endprobe; `ASSETS219-AUDIT.md` PRESENT 30564 B at prerun/endprobe; `scripts/test-devsess40.py` PRESENT 6940 B at prerun/endprobe; `DEVSESS40-AUDIT.md` PRESENT 19975 B at prerun/endprobe (prior-slot context).

## Results (13 table rows: 12 listed, 5 ABSENT-SKIP at turn, 1 substitute extra; 7 executed listed runs PASS + 0 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health211.py | 0 | (none) | logs/phase-health212-test-health211.py.log |
 | scripts/test-health210.py | 0 | (none) | logs/phase-health212-test-health210.py.log |
 | scripts/test-push272.py | ABSENT-SKIP | (none) | logs/phase-health212-test-push272.py.log |
 | scripts/test-push273.py | ABSENT-SKIP | (none) | logs/phase-health212-test-push273.py.log |
 | scripts/test-shafix89.py | 0 | (none) | logs/phase-health212-test-shafix89.py.log |
 | scripts/test-photorec38.py | 0 | (none) | logs/phase-health212-test-photorec38.py.log |
 | scripts/test-hangsynth160.py | 0 | (none) | logs/phase-health212-test-hangsynth160.py.log |
 | scripts/test-release197.py | ABSENT-SKIP | (none) | logs/phase-health212-test-release197.py.log |
 | scripts/test-assets220.py | ABSENT-SKIP | (none) | logs/phase-health212-test-assets220.py.log |
 | scripts/test-tmpimage232.py | 0 | (none) | logs/phase-health212-test-tmpimage232.py.log |
 | scripts/test-status177.py | ABSENT-SKIP | (none) | logs/phase-health212-test-status177.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health212-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health212-test-shafix71-substitute.log |

Per-log overall lines: health211 `PASS`;
health210 `PASS`;
push272 `ABSENT-SKIP scripts/test-push272.py absent at turn`;
push273 `ABSENT-SKIP scripts/test-push273.py absent at turn`;
shafix89 `PASS`;
photorec38 `OVERALL PASS`;
hangsynth160 `RESULT PASS`;
release197 `ABSENT-SKIP scripts/test-release197.py absent at turn`;
assets220 `ABSENT-SKIP scripts/test-assets220.py absent at turn`;
tmpimage232 `PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 4 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`;
status177 `ABSENT-SKIP scripts/test-status177.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push remote-eq-HEAD line this sweep: none executed (push272 ABSENT-SKIP, push273 ABSENT-SKIP, TRANSIENT-RACE count 0). Historical token from HEALTH211 push271 PASS: `PASS remote-eq-HEAD remote=046a34b9228f93cce79e75a876f78657bfd7aa2c HEAD=046a34b9228f93cce79e75a876f78657bfd7aa2c COMMIT=046a34b9228f93cce79e75a876f78657bfd7aa2c`.

FAIL classification:

- FAIL-STATE: 0 — none.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push272 ABSENT-SKIP, push273 ABSENT-SKIP).
- ENV: 0 (no rc 124/timeout), one executed run each, FAIL not retried.
- ABSENT: 5 — `scripts/test-push272.py`, `scripts/test-push273.py`, `scripts/test-release197.py`, `scripts/test-assets220.py`, `scripts/test-status177.py` absent at turn.
- `scripts/test-health211.py` — PASS rc0: script PRESENT 4169 B; `HEALTH211-AUDIT.md` PRESENT 19813 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 8->3 rejected`.
- `scripts/test-health210.py` — PASS rc0: script PRESENT 4415 B; `HEALTH210-AUDIT.md` PRESENT 21281 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 5->3 rejected`.
- `scripts/test-push272.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH272-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-push273.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH273-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix89.py` — PASS rc0: script PRESENT 5221 B; `SHAFIX89-AUDIT.md` PRESENT 7308 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live lines `ok    live release195 PASS-live rc=0 PASS=True`, `ok    live status174 PASS-live rc=0 PASS=True`; verdict verbatim `Verdict: TRANSIENT-RACE-STOP-no-edit`. HEALTH209 release195+status174 FAILs were TRANSIENT-RACE per SHAFIX89 both rc0 now; HEAD 45a46e7e0153881456d57857bda42b5ddef50dfe at HEALTH209 end / cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502 PUSH270, actual start governs.
- `scripts/test-photorec38.py` — PASS rc0: script PRESENT 7869 B; `PHOTOREC38-AUDIT.md` PRESENT 13363 B; overall `OVERALL PASS`; `RESULT passes=101 fails=0 scratch_absent=True`.
- `scripts/test-hangsynth160.py` — PASS rc0: script PRESENT 12164 B; `HANGSYNTH160-AUDIT.md` ABSENT at prerun/endprobe; overall `RESULT PASS`.
- `scripts/test-release197.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `RELEASE197-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-assets220.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `ASSETS220-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-tmpimage232.py` — PASS rc0: script PRESENT 3931 B; `TMPIMAGE232-AUDIT.md` PRESENT 20639 B; overall `PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 4 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status177.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `STATUS177-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; overall `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name pre-existing 3673 B at prerun/endprobe, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS177 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status177.py` ABSENT at prerun/turn/endprobe; `STATUS177-AUDIT.md` ABSENT at prerun/endprobe.
- RELEASE197 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-release197.py` ABSENT at prerun/turn/endprobe; `RELEASE197-AUDIT.md` ABSENT at prerun/endprobe.
- HANGSYNTH160 — in flight per brief, listed here PASS rc0:
  `scripts/test-hangsynth160.py` PRESENT 12164 B at prerun/turn/endprobe; `HANGSYNTH160-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS220 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets220.py` ABSENT at prerun/turn/endprobe; `ASSETS220-AUDIT.md` ABSENT at prerun/endprobe.
- TMPIMAGE232 — in flight per brief, listed here PASS rc0:
  `scripts/test-tmpimage232.py` PRESENT 3931 B at prerun/turn/endprobe; `TMPIMAGE232-AUDIT.md` PRESENT 20639 B at prerun/endprobe.
- PHOTOREC38 — in flight per brief, listed here PASS rc0:
  `scripts/test-photorec38.py` PRESENT 7869 B at prerun/turn/endprobe; `PHOTOREC38-AUDIT.md` PRESENT 13363 B at prerun/endprobe.
- PUSH272 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push272.py` ABSENT at prerun/turn/endprobe; `PUSH272-AUDIT.md` ABSENT at prerun/endprobe.
  PUSH273 listed here ABSENT-SKIP, successor push slot.

In-flight set per brief: STATUS177/RELEASE197/HANGSYNTH160/ASSETS220/TMPIMAGE232/PHOTOREC38/PUSH272 — state above each (HEALTH211 HEAD 046a34b9228f93cce79e75a876f78657bfd7aa2c stable PASS8/ABSENT4; actual start governs `046a34b9228f93cce79e75a876f78657bfd7aa2c` headstart/prerun/turns/endprobe).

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
ABSENT harnesses (5): scripts/test-push272.py, scripts/test-push273.py, scripts/test-release197.py, scripts/test-assets220.py, scripts/test-status177.py

## Delta vs HEALTH211 (PASS8/ABSENT4)

HEALTH211 counts: PASS: 8, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 4, TOTAL: 13. HEALTH212 counts:
PASS: 7, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 5, TOTAL: 13. PASS count 8 → 7, FAIL-STATE 0 → 0,
ABSENT 4 → 5, TOTAL 13 → 13 (both incl. 1 substitute extra PASS; composition changed, see below).
Prior shorthand verbatim (brief): PASS8/ABSENT4
Full prior: PASS8/FAIL-STATE0/ABSENT4-push272,hangsynth160,tmpimage232,status177
Full now: PASS7/FAIL-STATE0/ABSENT5-push272,push273,release197,assets220,status177
Compact: PASS8/FAIL-STATE0/ABSENT4-push272,hangsynth160,tmpimage232,status177
Compact now: PASS7/FAIL-STATE0/ABSENT5-push272,push273,release197,assets220,status177

Overlap PASS→PASS both sweeps (exact scripts): `test-health210.py`, `test-shafix89.py`, `test-safety1.py`, `test-shafix71.py` substitute extra PASS both sweeps.
Newly listed PASS here: `test-health211.py` (predecessor harness), `test-photorec38.py`.
ABSENT→PASS here: `test-hangsynth160.py`, `test-tmpimage232.py`.
ABSENT→ABSENT successor slots: `test-push272.py` (ABSENT both), `test-status177.py` (ABSENT both).
Newly listed ABSENT here: `test-push273.py`, `test-release197.py`, `test-assets220.py`.
Successor slot changes here: `test-push273.py` (successor of push272 ABSENT HEALTH211 → ABSENT-SKIP here, push272 also ABSENT here), `test-release197.py` (successor of release196 PASS HEALTH211, not listed here), `test-assets220.py` (successor of assets219 PASS HEALTH211, not listed here).
Not in this run list (in HEALTH211, no claim here): `test-health209.py`,
`test-push271.py`, `test-devsess40.py`, `test-release196.py`, `test-assets219.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).

In-flight state changes since HEALTH211: HEAD `046a34b9228f93cce79e75a876f78657bfd7aa2c` HEALTH211 start/prerun/turns/endprobe (stable PASS8/ABSENT4) → `046a34b9228f93cce79e75a876f78657bfd7aa2c` HEALTH212 start/prerun/turns/endprobe (stable; actual start governs);
STATUS177 → ABSENT-SKIP here (script ABSENT, audit ABSENT);
RELEASE197 successor slot → ABSENT-SKIP here (script ABSENT, audit ABSENT); RELEASE196 prior slot PRESENT 15730 B here;
HANGSYNTH160 → PASS rc0 here (script PRESENT, audit ABSENT);
ASSETS220 successor slot → ABSENT-SKIP here (script ABSENT, audit ABSENT); ASSETS219 prior slot PRESENT 15018 B here;
TMPIMAGE232 → PASS rc0 here (script PRESENT, audit PRESENT);
PHOTOREC38 → PASS rc0 here (script PRESENT, audit PRESENT);
PUSH272 → ABSENT-SKIP here (script ABSENT, audit ABSENT); PUSH273 ABSENT-SKIP here;
SHAFIX89 PASS rc0 here; HEALTH210/HEALTH211 predecessor harnesses PASS here; SAFETY1 PASS here;
excluded obsolete exact4 unchanged, not run.

FAIL-STATE detail prior sweep (for delta, not this sweep): 0 FAIL-STATE HEALTH211; this sweep 0 FAIL-STATE.

## Harness

- `scripts/test-health212.py` (stdlib): asserts count tokens
  (`PASS: 7`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 5`, `TOTAL: 13`), HEAD SHAs
  (`046a34b9228f93cce79e75a876f78657bfd7aa2c`, `cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502`, `45a46e7e0153881456d57857bda42b5ddef50dfe`),
  `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `FAIL-STATE harnesses (0): (none)`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (5): scripts/test-push272.py, scripts/test-push273.py, scripts/test-release197.py, scripts/test-assets220.py, scripts/test-status177.py`,
  `PASS8/ABSENT4`, `PASS8/FAIL-STATE0/ABSENT4-push272,hangsynth160,tmpimage232,status177`, `PASS7/FAIL-STATE0/ABSENT5-push272,push273,release197,assets220,status177`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `PASS remote-eq-HEAD remote=046a34b9228f93cce79e75a876f78657bfd7aa2c HEAD=046a34b9228f93cce79e75a876f78657bfd7aa2c COMMIT=046a34b9228f93cce79e75a876f78657bfd7aa2c`,
  `HEALTH209 release195+status174 FAILs were TRANSIENT-RACE per SHAFIX89 both rc0 now`,
  `Verdict: TRANSIENT-RACE-STOP-no-edit`,
  `ok    live release195 PASS-live rc=0 PASS=True`,
  `ok    live status174 PASS-live rc=0 PASS=True`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `OVERALL PASS`,
  `RESULT passes=101 fails=0 scratch_absent=True`,
  `PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 4 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`,
  `RESULT PASS`,
  `PASS`,
  `Traceback count: 0`,
  `ABSENT-SKIP scripts/test-push272.py absent at turn`,
  `ABSENT-SKIP scripts/test-push273.py absent at turn`,
  `ABSENT-SKIP scripts/test-release197.py absent at turn`,
  `ABSENT-SKIP scripts/test-assets220.py absent at turn`,
  `ABSENT-SKIP scripts/test-status177.py absent at turn`,
  `seed: flipped count PASS: 7->3 rejected`, `ok   seed: flipped count PASS: 7->3 rejected`, `ok   seed: flipped count PASS: 8->3 rejected`, `ok   seed: flipped count PASS: 5->3 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`,
  `STATUS177/RELEASE197/HANGSYNTH160/ASSETS220/TMPIMAGE232/PHOTOREC38/PUSH272`,
  `EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status177.py`,
  `STATUS177-AUDIT.md`, `scripts/test-release197.py`, `RELEASE197-AUDIT.md`,
  `scripts/test-hangsynth160.py`, `HANGSYNTH160-AUDIT.md`,
  `scripts/test-assets220.py`, `ASSETS220-AUDIT.md`,
  `scripts/test-tmpimage232.py`, `TMPIMAGE232-AUDIT.md`,
  `scripts/test-photorec38.py`, `PHOTOREC38-AUDIT.md`,
  `scripts/test-push272.py`, `PUSH272-AUDIT.md`,
  `scripts/test-push273.py`, `PUSH273-AUDIT.md`,
  `scripts/test-health211.py`, `HEALTH211-AUDIT.md`,
  `scripts/test-health210.py`, `HEALTH210-AUDIT.md`,
  `scripts/test-shafix89.py`, `SHAFIX89-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health212/` with count token
  flipped (`PASS: 7` → `PASS: 3`) must FAIL rc1
  (`logs/phase-health212-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health212-test-health212.py.log`).

## Cleanup

Scratch `tmp/phase-health212/` removed at lane end, verified absent
(`logs/phase-health212-cleanup.log`).
Deliverables only: `HEALTH212-AUDIT.md`, `scripts/test-health212.py`,
`logs/phase-health212-*.log`.
