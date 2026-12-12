# HEALTH211-AUDIT — harness health snapshot #211 (health210, health209, push271, push272, shafix89, devsess40, hangsynth160, release196, assets219, tmpimage232, status177, safety1; 12 listed, 8 executed PASS listed, 0 executed FAIL listed, 4 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH211 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health211/`, removed at end).
Evidence: `logs/phase-health211-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) pre-existing 3673 B at prerun/endprobe, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push271 executed PASS rc0 with
remote-eq-HEAD equal at turn, push272 ABSENT-SKIP at turn, no remote-eq-HEAD
lag failure line this sweep.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH211 in-flight state: brief states in-flight
STATUS177/RELEASE196/HANGSYNTH160/ASSETS219/TMPIMAGE232/DEVSESS40/PUSH271
(HEALTH210 HEAD cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502 stable PASS5/ABSENT7; actual start governs).
HEAD start/prerun `046a34b9228f93cce79e75a876f78657bfd7aa2c`, HEAD turns/endprobe `046a34b9228f93cce79e75a876f78657bfd7aa2c` (stable; actual start governs `046a34b9228f93cce79e75a876f78657bfd7aa2c`).

## HEAD (start/end)

- HEAD start (headstart): `046a34b9228f93cce79e75a876f78657bfd7aa2c`
  (`logs/phase-health211-headstart.log`, `logs/phase-health211-prerun.log`).
- HEAD prerun: `046a34b9228f93cce79e75a876f78657bfd7aa2c`.
- HEAD turns: 12 listed + substitute at `046a34b9228f93cce79e75a876f78657bfd7aa2c` (HEAD-at-turn in each log; stable through sweep turns).
- HEAD endprobe: `046a34b9228f93cce79e75a876f78657bfd7aa2c`
  (`logs/phase-health211-endprobe.log`; stable through sweep turns).
- HEAD end: see `logs/phase-health211-seed.log`, `logs/phase-health211-cleanup.log`, `logs/phase-health211-test-health211.py.log` at audit write; actual end governs there. Endprobe HEAD quoted above `046a34b9228f93cce79e75a876f78657bfd7aa2c`.
- HEALTH210 HEAD start/turns/endprobe `cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502` (HEALTH210 PASS5/ABSENT7); brief HEAD `cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502` at HEALTH210 stable (actual start governs). Actual HEALTH211 start governs `046a34b9228f93cce79e75a876f78657bfd7aa2c` quoted for delta history.
- ABSENT-SKIP: 4 at turn — `scripts/test-push272.py`, `scripts/test-hangsynth160.py`, `scripts/test-tmpimage232.py`, `scripts/test-status177.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health211-test-shafix71-substitute.log`).
  `scripts/test-health210.py` PRESENT 4415 B at prerun/turn/endprobe; `HEALTH210-AUDIT.md` PRESENT 21281 B at prerun/endprobe;
  `scripts/test-health209.py` PRESENT 5557 B at prerun/turn/endprobe; `HEALTH209-AUDIT.md` PRESENT 23457 B at prerun/endprobe;
  `scripts/test-push271.py` PRESENT 10439 B at prerun/turn/endprobe; `PUSH271-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-push272.py` ABSENT at prerun/turn/endprobe; `PUSH272-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix89.py` PRESENT 5221 B at prerun/turn/endprobe; `SHAFIX89-AUDIT.md` PRESENT 7308 B at prerun/endprobe;
  `scripts/test-devsess40.py` PRESENT 6940 B at prerun/turn/endprobe; `DEVSESS40-AUDIT.md` PRESENT 19975 B at prerun/endprobe;
  `scripts/test-hangsynth160.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH160-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-release196.py` PRESENT 15730 B at prerun/turn/endprobe; `RELEASE196-AUDIT.md` PRESENT 29762 B at prerun/endprobe;
  `scripts/test-assets219.py` PRESENT 15018 B at prerun/turn/endprobe; `ASSETS219-AUDIT.md` PRESENT 30564 B at prerun/endprobe;
  `scripts/test-tmpimage232.py` ABSENT at prerun/turn/endprobe; `TMPIMAGE232-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-status177.py` ABSENT at prerun/turn/endprobe; `STATUS177-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/turn/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe;
  `scripts/test-shafix71.py` PRESENT 2853 B at prerun/turn/endprobe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe.
  `scripts/test-release195.py` PRESENT 16620 B at prerun/endprobe; `RELEASE195-AUDIT.md` PRESENT 31919 B at prerun/endprobe; `scripts/test-tmpimage231.py` PRESENT 4019 B at prerun/endprobe; `TMPIMAGE231-AUDIT.md` PRESENT 21016 B at prerun/endprobe; `scripts/test-status176.py` PRESENT 16528 B at prerun/endprobe; `STATUS176-AUDIT.md` PRESENT 49823 B at prerun/endprobe (prior-slot context).

## Results (13 table rows: 12 listed, 4 ABSENT-SKIP at turn, 1 substitute extra; 8 executed listed runs PASS + 0 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health210.py | 0 | (none) | logs/phase-health211-test-health210.py.log |
 | scripts/test-health209.py | 0 | (none) | logs/phase-health211-test-health209.py.log |
 | scripts/test-push271.py | 0 | (none) | logs/phase-health211-test-push271.py.log |
 | scripts/test-push272.py | ABSENT-SKIP | (none) | logs/phase-health211-test-push272.py.log |
 | scripts/test-shafix89.py | 0 | (none) | logs/phase-health211-test-shafix89.py.log |
 | scripts/test-devsess40.py | 0 | (none) | logs/phase-health211-test-devsess40.py.log |
 | scripts/test-hangsynth160.py | ABSENT-SKIP | (none) | logs/phase-health211-test-hangsynth160.py.log |
 | scripts/test-release196.py | 0 | (none) | logs/phase-health211-test-release196.py.log |
 | scripts/test-assets219.py | 0 | (none) | logs/phase-health211-test-assets219.py.log |
 | scripts/test-tmpimage232.py | ABSENT-SKIP | (none) | logs/phase-health211-test-tmpimage232.py.log |
 | scripts/test-status177.py | ABSENT-SKIP | (none) | logs/phase-health211-test-status177.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health211-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health211-test-shafix71-substitute.log |

Per-log overall lines: health210 `PASS`;
health209 `PASS`;
push271 `OVERALL PASS (0 fail)`;
push272 `ABSENT-SKIP scripts/test-push272.py absent at turn`;
shafix89 `PASS`;
devsess40 `RESULT PASS: 0 failure(s), 101 checks`;
hangsynth160 `ABSENT-SKIP scripts/test-hangsynth160.py absent at turn`;
release196 `RESULT PASS`;
assets219 `RESULT PASS`;
tmpimage232 `ABSENT-SKIP scripts/test-tmpimage232.py absent at turn`;
status177 `ABSENT-SKIP scripts/test-status177.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push remote-eq-HEAD line this sweep: `PASS remote-eq-HEAD remote=046a34b9228f93cce79e75a876f78657bfd7aa2c HEAD=046a34b9228f93cce79e75a876f78657bfd7aa2c COMMIT=046a34b9228f93cce79e75a876f78657bfd7aa2c` (push271 executed PASS rc0 at turn HEAD `046a34b9228f93cce79e75a876f78657bfd7aa2c`; push272 ABSENT-SKIP at turn; TRANSIENT-RACE count 0).

FAIL classification:

- FAIL-STATE: 0 — none.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push271 PASS remote-eq-HEAD equal; push272 ABSENT-SKIP).
- ENV: 0 (no rc 124/timeout), one executed run each, FAIL not retried.
- ABSENT: 4 — `scripts/test-push272.py`, `scripts/test-hangsynth160.py`, `scripts/test-tmpimage232.py`, `scripts/test-status177.py` absent at turn.
- `scripts/test-health210.py` — PASS rc0: script PRESENT 4415 B; `HEALTH210-AUDIT.md` PRESENT 21281 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 5->3 rejected`.
- `scripts/test-health209.py` — PASS rc0: script PRESENT 5557 B; `HEALTH209-AUDIT.md` PRESENT 23457 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 6->3 rejected`.
- `scripts/test-push271.py` — PASS rc0: script PRESENT 10439 B; `PUSH271-AUDIT.md` ABSENT at prerun/endprobe; overall `OVERALL PASS (0 fail)`; remote line verbatim above.
- `scripts/test-push272.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH272-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix89.py` — PASS rc0: script PRESENT 5221 B; `SHAFIX89-AUDIT.md` PRESENT 7308 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live lines `ok    live release195 PASS-live rc=0 PASS=True`, `ok    live status174 PASS-live rc=0 PASS=True`; verdict verbatim `Verdict: TRANSIENT-RACE-STOP-no-edit`. HEALTH209 release195+status174 FAILs were TRANSIENT-RACE per SHAFIX89 both rc0 now; HEAD 45a46e7e0153881456d57857bda42b5ddef50dfe at HEALTH209 end / cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502 PUSH270, actual start governs.
- `scripts/test-devsess40.py` — PASS rc0: script PRESENT 6940 B; `DEVSESS40-AUDIT.md` PRESENT 19975 B; overall `RESULT PASS: 0 failure(s), 101 checks`.
- `scripts/test-hangsynth160.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `HANGSYNTH160-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-release196.py` — PASS rc0: script PRESENT 15730 B; `RELEASE196-AUDIT.md` PRESENT 29762 B; overall `RESULT PASS`.
- `scripts/test-assets219.py` — PASS rc0: script PRESENT 15018 B; `ASSETS219-AUDIT.md` PRESENT 30564 B; overall `RESULT PASS`.
- `scripts/test-tmpimage232.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `TMPIMAGE232-AUDIT.md` ABSENT at prerun/endprobe.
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
- RELEASE196 — in flight per brief, listed here PASS rc0:
  `scripts/test-release196.py` PRESENT 15730 B at prerun/turn/endprobe; `RELEASE196-AUDIT.md` PRESENT 29762 B at prerun/endprobe.
- HANGSYNTH160 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth160.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH160-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS219 — in flight per brief, listed here PASS rc0:
  `scripts/test-assets219.py` PRESENT 15018 B at prerun/turn/endprobe; `ASSETS219-AUDIT.md` PRESENT 30564 B at prerun/endprobe.
- TMPIMAGE232 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-tmpimage232.py` ABSENT at prerun/turn/endprobe; `TMPIMAGE232-AUDIT.md` ABSENT at prerun/endprobe.
- DEVSESS40 — in flight per brief, listed here PASS rc0:
  `scripts/test-devsess40.py` PRESENT 6940 B at prerun/turn/endprobe; `DEVSESS40-AUDIT.md` PRESENT 19975 B at prerun/endprobe.
- PUSH271 — in flight per brief, listed here PASS rc0:
  `scripts/test-push271.py` PRESENT 10439 B at prerun/turn/endprobe; `PUSH271-AUDIT.md` ABSENT at prerun/endprobe.
  PUSH272 listed here ABSENT-SKIP, successor push slot.

In-flight set per brief: STATUS177/RELEASE196/HANGSYNTH160/ASSETS219/TMPIMAGE232/DEVSESS40/PUSH271 — state above each (HEALTH210 HEAD cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502 stable PASS5/ABSENT7; actual start governs `046a34b9228f93cce79e75a876f78657bfd7aa2c` headstart/prerun/turns/endprobe).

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
8 listed executed PASS runs + substitute, 0 FAIL-STATE among listed.
PASS 8 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 4 = 12 listed; TOTAL 13 incl. substitute extra PASS.

FAIL harnesses (0): (none)
FAIL-STATE harnesses (0): (none)
TRANSIENT-RACE harnesses (0): (none)
ABSENT harnesses (4): scripts/test-push272.py, scripts/test-hangsynth160.py, scripts/test-tmpimage232.py, scripts/test-status177.py

## Delta vs HEALTH210 (PASS5/ABSENT7)

HEALTH210 counts: PASS: 5, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 7, TOTAL: 13. HEALTH211 counts:
PASS: 8, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 4, TOTAL: 13. PASS count 5 → 8, FAIL-STATE 0 → 0,
ABSENT 7 → 4, TOTAL 13 → 13 (both incl. 1 substitute extra PASS; composition changed, see below).
Prior shorthand verbatim (brief): PASS5/ABSENT7
Full prior: PASS5/FAIL-STATE0/ABSENT7-push271,devsess40,hangsynth160,release196,assets219,tmpimage231,status176
Full now: PASS8/FAIL-STATE0/ABSENT4-push272,hangsynth160,tmpimage232,status177
Compact: PASS5/FAIL-STATE0/ABSENT7-push271,devsess40,hangsynth160,release196,assets219,tmpimage231,status176
Compact now: PASS8/FAIL-STATE0/ABSENT4-push272,hangsynth160,tmpimage232,status177

Overlap PASS→PASS both sweeps (exact scripts): `test-health209.py`, `test-shafix89.py`, `test-safety1.py`, `test-shafix71.py` substitute extra PASS both sweeps.
Newly listed PASS here: `test-health210.py` (predecessor harness).
ABSENT→PASS here: `test-push271.py`, `test-devsess40.py`, `test-release196.py`, `test-assets219.py`.
ABSENT→ABSENT successor slots: `test-hangsynth160.py` (ABSENT both), `test-tmpimage232.py` (successor of tmpimage231 ABSENT HEALTH210 → ABSENT-SKIP here), `test-status177.py` (successor of status176 ABSENT HEALTH210 → ABSENT-SKIP here).
Newly listed ABSENT here: `test-push272.py` (successor slot of push271 PASS here).
Successor slot changes here: `test-push272.py` (successor of push271 ABSENT HEALTH210 → PASS rc0 here), `test-tmpimage232.py` (successor of tmpimage231), `test-status177.py` (successor of status176).
Not in this run list (in HEALTH210, no claim here): `test-health208.py`,
`test-push270.py`, `test-tmpimage231.py`, `test-status176.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).

In-flight state changes since HEALTH210: HEAD `cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502` HEALTH210 start/prerun/turns/endprobe (stable PASS5/ABSENT7) → `046a34b9228f93cce79e75a876f78657bfd7aa2c` HEALTH211 start/prerun/turns/endprobe (stable; actual start governs);
STATUS177 successor slot → ABSENT-SKIP here (script ABSENT, audit ABSENT); STATUS176 prior slot PRESENT 16528 B at prerun/endprobe here;
RELEASE196 → PASS rc0 here (script PRESENT, audit PRESENT);
HANGSYNTH160 → ABSENT-SKIP here (script ABSENT, audit ABSENT);
ASSETS219 → PASS rc0 here (script PRESENT, audit PRESENT);
TMPIMAGE232 successor slot → ABSENT-SKIP here (script ABSENT, audit ABSENT); TMPIMAGE231 prior slot PRESENT 4019 B here;
DEVSESS40 → PASS rc0 here (script PRESENT, audit PRESENT);
PUSH271 → PASS rc0 here (script PRESENT, audit ABSENT); PUSH272 ABSENT-SKIP here;
SHAFIX89 PASS rc0 here; HEALTH209/HEALTH210 predecessor harnesses PASS here; SAFETY1 PASS here;
excluded obsolete exact4 unchanged, not run.

FAIL-STATE detail prior sweep (for delta, not this sweep): 0 FAIL-STATE HEALTH210; this sweep 0 FAIL-STATE.

## Harness

- `scripts/test-health211.py` (stdlib): asserts count tokens
  (`PASS: 8`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 4`, `TOTAL: 13`), HEAD SHAs
  (`046a34b9228f93cce79e75a876f78657bfd7aa2c`, `cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502`, `45a46e7e0153881456d57857bda42b5ddef50dfe`),
  `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `FAIL-STATE harnesses (0): (none)`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (4): scripts/test-push272.py, scripts/test-hangsynth160.py, scripts/test-tmpimage232.py, scripts/test-status177.py`,
  `PASS5/ABSENT7`, `PASS5/FAIL-STATE0/ABSENT7-push271,devsess40,hangsynth160,release196,assets219,tmpimage231,status176`, `PASS8/FAIL-STATE0/ABSENT4-push272,hangsynth160,tmpimage232,status177`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `HEALTH209 release195+status174 FAILs were TRANSIENT-RACE per SHAFIX89 both rc0 now`,
  `Verdict: TRANSIENT-RACE-STOP-no-edit`,
  `ok    live release195 PASS-live rc=0 PASS=True`,
  `ok    live status174 PASS-live rc=0 PASS=True`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS: 0 failure(s), 101 checks`,
  `OVERALL PASS (0 fail)`,
  `RESULT PASS`,
  `PASS remote-eq-HEAD remote=046a34b9228f93cce79e75a876f78657bfd7aa2c HEAD=046a34b9228f93cce79e75a876f78657bfd7aa2c COMMIT=046a34b9228f93cce79e75a876f78657bfd7aa2c`,
  `PASS`,
  `Traceback count: 0`,
  `ABSENT-SKIP scripts/test-push272.py absent at turn`,
  `ABSENT-SKIP scripts/test-hangsynth160.py absent at turn`,
  `ABSENT-SKIP scripts/test-tmpimage232.py absent at turn`,
  `ABSENT-SKIP scripts/test-status177.py absent at turn`,
  `seed: flipped count PASS: 8->3 rejected`, `ok   seed: flipped count PASS: 8->3 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`,
  `STATUS177/RELEASE196/HANGSYNTH160/ASSETS219/TMPIMAGE232/DEVSESS40/PUSH271`,
  `EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status177.py`,
  `STATUS177-AUDIT.md`, `scripts/test-release196.py`, `RELEASE196-AUDIT.md`,
  `scripts/test-hangsynth160.py`, `HANGSYNTH160-AUDIT.md`,
  `scripts/test-assets219.py`, `ASSETS219-AUDIT.md`,
  `scripts/test-tmpimage232.py`, `TMPIMAGE232-AUDIT.md`,
  `scripts/test-devsess40.py`, `DEVSESS40-AUDIT.md`,
  `scripts/test-push271.py`, `PUSH271-AUDIT.md`,
  `scripts/test-push272.py`, `PUSH272-AUDIT.md`,
  `scripts/test-health210.py`, `HEALTH210-AUDIT.md`,
  `scripts/test-health209.py`, `HEALTH209-AUDIT.md`,
  `scripts/test-shafix89.py`, `SHAFIX89-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health211/` with count token
  flipped (`PASS: 8` → `PASS: 3`) must FAIL rc1
  (`logs/phase-health211-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health211-test-health211.py.log`).

## Cleanup

Scratch `tmp/phase-health211/` removed at lane end, verified absent
(`logs/phase-health211-cleanup.log`).
Deliverables only: `HEALTH211-AUDIT.md`, `scripts/test-health211.py`,
`logs/phase-health211-*.log`.
