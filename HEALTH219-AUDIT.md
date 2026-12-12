# HEALTH219-AUDIT — harness health snapshot #219 (health218, health217, push276, push277, shafix89, stocksess42, hangsynth163, release202, assets227, tmpimage239, status180, safety1; 12 listed, 6 executed PASS listed, 1 executed FAIL listed, 5 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH219 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health219/`, removed at end).
Evidence: `logs/phase-health219-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) pre-existing 3673 B at prerun/endprobe, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push276 ABSENT-SKIP at turn,
push277 ABSENT-SKIP at turn, no push harness executed, no remote-eq-HEAD
line this sweep, no lag failure.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH219 in-flight state: brief states in-flight
STATUS180/RELEASE202/HANGSYNTH163/ASSETS227/TMPIMAGE239/STOCKSESS42/PUSH276
(HEALTH218 HEAD b87a07d649c86db12d5c660d68a6fdccafe02101 stable PASS8/ABSENT4; actual start governs).
HEAD start/prerun `b87a07d649c86db12d5c660d68a6fdccafe02101`, HEAD turns/endprobe `b87a07d649c86db12d5c660d68a6fdccafe02101` (stable; actual start governs `b87a07d649c86db12d5c660d68a6fdccafe02101`).

## HEAD (start/end)

- HEAD start (headstart): `b87a07d649c86db12d5c660d68a6fdccafe02101`
  (`logs/phase-health219-headstart.log`).
- HEAD prerun: `b87a07d649c86db12d5c660d68a6fdccafe02101`.
- HEAD turns: 12 listed + substitute at `b87a07d649c86db12d5c660d68a6fdccafe02101` (HEAD-at-turn in each log; stable through sweep turns).
- HEAD endprobe: `b87a07d649c86db12d5c660d68a6fdccafe02101` (stable through sweep turns).
- HEAD end: see `logs/phase-health219-seed.log`, `logs/phase-health219-cleanup.log`, `logs/phase-health219-test-health219.py.log` at audit write; actual end governs there. Endprobe HEAD quoted above `b87a07d649c86db12d5c660d68a6fdccafe02101`.
- HEALTH218 HEAD start `b87a07d649c86db12d5c660d68a6fdccafe02101` → end `b87a07d649c86db12d5c660d68a6fdccafe02101` (HEALTH218 PASS8/ABSENT4); brief HEALTH219 start `b87a07d649c86db12d5c660d68a6fdccafe02101` (actual start governs).
- ABSENT-SKIP: 5 at turn — `scripts/test-push276.py`, `scripts/test-push277.py`, `scripts/test-stocksess42.py`, `scripts/test-release202.py`, `scripts/test-tmpimage239.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health219-test-shafix71-substitute.log`).
  `scripts/test-health218.py` PRESENT 4224 B at prerun/turn/endprobe; `HEALTH218-AUDIT.md` PRESENT 20170 B at prerun/endprobe;
  `scripts/test-health217.py` PRESENT 4357 B at prerun/turn/endprobe; `HEALTH217-AUDIT.md` PRESENT 21193 B at prerun/endprobe;
  `scripts/test-push276.py` ABSENT at prerun/turn/endprobe; `PUSH276-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-push277.py` ABSENT at prerun/turn/endprobe; `PUSH277-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix89.py` PRESENT 5221 B at prerun/turn/endprobe; `SHAFIX89-AUDIT.md` PRESENT 7308 B at prerun/endprobe;
  `scripts/test-stocksess42.py` ABSENT at prerun/turn/endprobe; `STOCKSESS42-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-hangsynth163.py` PRESENT 14694 B at prerun/turn/endprobe; `HANGSYNTH163-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-release202.py` ABSENT at prerun/turn/endprobe; `RELEASE202-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-assets227.py` PRESENT 17090 B at prerun/turn/endprobe; `ASSETS227-AUDIT.md` PRESENT 32589 B at prerun/endprobe;
  `scripts/test-tmpimage239.py` ABSENT at prerun/turn/endprobe; `TMPIMAGE239-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-status180.py` PRESENT 18861 B at prerun/turn/endprobe; `STATUS180-AUDIT.md` PRESENT 55560 B at prerun/endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/turn/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe;
  `scripts/test-shafix71.py` PRESENT 2853 B at prerun/turn/endprobe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe.

## Results (13 table rows: 12 listed, 5 ABSENT-SKIP at turn, 1 substitute extra; 6 executed listed runs PASS + 1 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health218.py | 0 | (none) | logs/phase-health219-test-health218.py.log |
 | scripts/test-health217.py | 0 | (none) | logs/phase-health219-test-health217.py.log |
 | scripts/test-push276.py | ABSENT-SKIP | (none) | logs/phase-health219-test-push276.py.log |
 | scripts/test-push277.py | ABSENT-SKIP | (none) | logs/phase-health219-test-push277.py.log |
 | scripts/test-shafix89.py | 0 | (none) | logs/phase-health219-test-shafix89.py.log |
 | scripts/test-stocksess42.py | ABSENT-SKIP | (none) | logs/phase-health219-test-stocksess42.py.log |
 | scripts/test-hangsynth163.py | 1 | FAIL MISSING token: 7726 B; FAIL MISSING token: 11583 B | logs/phase-health219-test-hangsynth163.py.log |
 | scripts/test-release202.py | ABSENT-SKIP | (none) | logs/phase-health219-test-release202.py.log |
 | scripts/test-assets227.py | 0 | (none) | logs/phase-health219-test-assets227.py.log |
 | scripts/test-tmpimage239.py | ABSENT-SKIP | (none) | logs/phase-health219-test-tmpimage239.py.log |
 | scripts/test-status180.py | 0 | (none) | logs/phase-health219-test-status180.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health219-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health219-test-shafix71-substitute.log |

Per-log overall lines: health218 `PASS`;
health217 `PASS`;
push276 `ABSENT-SKIP scripts/test-push276.py absent at turn`;
push277 `ABSENT-SKIP scripts/test-push277.py absent at turn`;
shafix89 `PASS`;
stocksess42 `ABSENT-SKIP scripts/test-stocksess42.py absent at turn`;
hangsynth163 `RESULT FAIL: 2 checks failed`;
release202 `ABSENT-SKIP scripts/test-release202.py absent at turn`;
assets227 `RESULT PASS`;
tmpimage239 `ABSENT-SKIP scripts/test-tmpimage239.py absent at turn`;
status180 `RESULT PASS`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
No push harness executed this sweep (push276/push277 ABSENT-SKIP), so no remote-eq-HEAD line this sweep (TRANSIENT-RACE count 0).

FAIL classification:

- FAIL-STATE: 1 — `scripts/test-hangsynth163.py` rc1, fails verbatim `FAIL MISSING token: 7726 B`, `FAIL MISSING token: 11583 B`; `HANGSYNTH163-AUDIT.md` ABSENT at prerun/endprobe.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push276 ABSENT-SKIP, push277 ABSENT-SKIP).
- ENV: 0 (no rc 124/timeout), one executed run each, FAIL not retried.
- ABSENT: 5 — `scripts/test-push276.py`, `scripts/test-push277.py`, `scripts/test-stocksess42.py`, `scripts/test-release202.py`, `scripts/test-tmpimage239.py` absent at turn.
- `scripts/test-health218.py` — PASS rc0: script PRESENT 4224 B; `HEALTH218-AUDIT.md` PRESENT 20170 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 8->7 rejected`.
- `scripts/test-health217.py` — PASS rc0: script PRESENT 4357 B; `HEALTH217-AUDIT.md` PRESENT 21193 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 6->5 rejected`.
- `scripts/test-push276.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH276-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-push277.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH277-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix89.py` — PASS rc0: script PRESENT 5221 B; `SHAFIX89-AUDIT.md` PRESENT 7308 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live lines `ok    live release195 PASS-live rc=0 PASS=True`, `ok    live status174 PASS-live rc=0 PASS=True`; verdict verbatim `Verdict: TRANSIENT-RACE-STOP-no-edit`. HEALTH209 release195+status174 FAILs were TRANSIENT-RACE per SHAFIX89 both rc0 now; HEAD 45a46e7e0153881456d57857bda42b5ddef50dfe at HEALTH209 end / cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502 PUSH270, actual start governs.
- `scripts/test-stocksess42.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `STOCKSESS42-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-hangsynth163.py` — FAIL-STATE rc1: script PRESENT 14694 B at prerun/turn/endprobe; `HANGSYNTH163-AUDIT.md` ABSENT at prerun/endprobe; overall `RESULT FAIL: 2 checks failed`; fails verbatim `FAIL MISSING token: 7726 B`, `FAIL MISSING token: 11583 B`.
- `scripts/test-release202.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `RELEASE202-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-assets227.py` — PASS rc0: script PRESENT 17090 B at prerun/turn/endprobe; `ASSETS227-AUDIT.md` PRESENT 32589 B at prerun/endprobe; overall `RESULT PASS`.
- `scripts/test-tmpimage239.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `TMPIMAGE239-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-status180.py` — PASS rc0: script PRESENT 18861 B at prerun/turn/endprobe; `STATUS180-AUDIT.md` PRESENT 55560 B at prerun/endprobe; overall `RESULT PASS`.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; overall `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name pre-existing 3673 B at prerun/endprobe, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS180 — in flight per brief, listed here PRESENT PASS:
  `scripts/test-status180.py` PRESENT 18861 B at prerun/turn/endprobe; `STATUS180-AUDIT.md` PRESENT 55560 B at prerun/endprobe.
- RELEASE202 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-release202.py` ABSENT at prerun/turn/endprobe; `RELEASE202-AUDIT.md` ABSENT at prerun/endprobe.
- HANGSYNTH163 — in flight per brief, listed here PRESENT FAIL-STATE:
  `scripts/test-hangsynth163.py` PRESENT 14694 B at prerun/turn/endprobe; `HANGSYNTH163-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS227 — in flight per brief, listed here PRESENT PASS:
  `scripts/test-assets227.py` PRESENT 17090 B at prerun/turn/endprobe; `ASSETS227-AUDIT.md` PRESENT 32589 B at prerun/endprobe.
- TMPIMAGE239 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-tmpimage239.py` ABSENT at prerun/turn/endprobe; `TMPIMAGE239-AUDIT.md` ABSENT at prerun/endprobe.
- STOCKSESS42 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-stocksess42.py` ABSENT at prerun/turn/endprobe; `STOCKSESS42-AUDIT.md` ABSENT at prerun/endprobe.
- PUSH276 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push276.py` ABSENT at prerun/turn/endprobe; `PUSH276-AUDIT.md` ABSENT at prerun/endprobe.
  PUSH277 listed here ABSENT-SKIP, successor push slot: `scripts/test-push277.py` ABSENT at prerun/turn/endprobe; `PUSH277-AUDIT.md` ABSENT at prerun/endprobe.

In-flight set per brief: STATUS180/RELEASE202/HANGSYNTH163/ASSETS227/TMPIMAGE239/STOCKSESS42/PUSH276 — state above each (HEALTH218 HEAD b87a07d649c86db12d5c660d68a6fdccafe02101 stable PASS8/ABSENT4; actual start governs `b87a07d649c86db12d5c660d68a6fdccafe02101` headstart/prerun/turns/endprobe).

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
6 listed executed PASS runs + substitute, 1 FAIL-STATE among listed.
PASS 6 + FAIL-STATE 1 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 5 = 12 listed; TOTAL 13 incl. substitute extra PASS.

FAIL harnesses (1): scripts/test-hangsynth163.py
FAIL-STATE harnesses (1): scripts/test-hangsynth163.py
TRANSIENT-RACE harnesses (0): (none)
ABSENT harnesses (5): scripts/test-push276.py, scripts/test-push277.py, scripts/test-stocksess42.py, scripts/test-release202.py, scripts/test-tmpimage239.py

## Delta vs HEALTH218 (PASS8/ABSENT4)

HEALTH218 counts: PASS: 8, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 4, TOTAL: 13. HEALTH219 counts:
PASS: 6, FAIL-STATE: 1, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 5, TOTAL: 13. PASS count 8 → 6, FAIL-STATE 0 → 1,
ABSENT 4 → 5, TOTAL 13 → 13 (both incl. 1 substitute extra PASS; composition changed, see below).
Prior shorthand verbatim (brief): PASS8/ABSENT4
Full prior: PASS8/FAIL-STATE0/ABSENT4-push276,hangsynth163,assets227,status180
Full now: PASS6/FAIL-STATE1/ABSENT5-push276,push277,stocksess42,release202,tmpimage239
Compact: PASS8/FAIL-STATE0/ABSENT4-push276,hangsynth163,assets227,status180
Compact now: PASS6/FAIL-STATE1/ABSENT5-push276,push277,stocksess42,release202,tmpimage239

Overlap PASS→PASS both sweeps (exact scripts): `test-health217.py`, `test-shafix89.py`, `test-safety1.py`, `test-shafix71.py` substitute extra PASS both sweeps.
Newly listed PASS here: `test-health218.py` (predecessor harness).
ABSENT→PRESENT change: `test-assets227.py` ABSENT HEALTH218 → PASS here, `test-status180.py` ABSENT HEALTH218 → PASS here.
ABSENT→FAIL-STATE change: `test-hangsynth163.py` ABSENT HEALTH218 → FAIL-STATE rc1 here.
Dropped from list here (PASS HEALTH218, no claim here): `test-health216.py`, `test-push275.py`, `test-stockready44.py`, `test-release201.py`, `test-tmpimage238.py`.
Successor slot changes here: `test-release202.py` (successor of release201 PASS HEALTH218 → ABSENT-SKIP here), `test-tmpimage239.py` (successor of tmpimage238 PASS HEALTH218 → ABSENT-SKIP here), `test-stocksess42.py` (new slot replacing stockready44 PASS HEALTH218 → ABSENT-SKIP here), `test-push277.py` (new successor push slot → ABSENT-SKIP here), `test-hangsynth163.py` (same slot ABSENT HEALTH218 → FAIL-STATE here), `test-assets227.py` (same slot ABSENT HEALTH218 → PASS here), `test-status180.py` (same slot ABSENT HEALTH218 → PASS here), `test-push276.py` (same slot ABSENT HEALTH218 → ABSENT-SKIP here).
Not in this run list (in HEALTH218, no claim here): `test-health216.py`,
`test-push275.py`, `test-stockready44.py`,
`test-release201.py`, `test-tmpimage238.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
ABSENT→ABSENT both sweeps (exact scripts): `test-push276.py`.
Newly listed ABSENT here (successor/new slots): `test-push277.py` ABSENT-SKIP here (successor slot), `test-stocksess42.py` ABSENT-SKIP here (new slot), `test-release202.py` ABSENT-SKIP here (successor slot), `test-tmpimage239.py` ABSENT-SKIP here (successor slot).

In-flight state changes since HEALTH218: HEAD `b87a07d649c86db12d5c660d68a6fdccafe02101` HEALTH218 start/end → `b87a07d649c86db12d5c660d68a6fdccafe02101` HEALTH219 start/prerun/turns/endprobe (stable; actual start governs);
STATUS180 → PASS here (script PRESENT, audit PRESENT);
RELEASE202 successor slot → ABSENT-SKIP here (script ABSENT, audit ABSENT);
HANGSYNTH163 → FAIL-STATE here (script PRESENT, audit ABSENT);
ASSETS227 → PASS here (script PRESENT, audit PRESENT);
TMPIMAGE239 successor slot → ABSENT-SKIP here (script ABSENT, audit ABSENT);
STOCKSESS42 → ABSENT-SKIP here (script ABSENT, audit ABSENT);
PUSH276 → ABSENT-SKIP here; PUSH277 ABSENT-SKIP here;
SHAFIX89 PASS rc0 here; HEALTH217/HEALTH218 predecessor harnesses PASS here; SAFETY1 PASS here;
excluded obsolete exact4 unchanged, not run.

FAIL-STATE detail prior sweep (for delta, not this sweep): 0 FAIL-STATE HEALTH218; this sweep 1 FAIL-STATE (`scripts/test-hangsynth163.py` rc1).

## Harness

- `scripts/test-health219.py` (stdlib): asserts count tokens
  (`PASS: 6`, `FAIL-STATE: 1`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 5`, `TOTAL: 13`), HEAD SHA
  (`b87a07d649c86db12d5c660d68a6fdccafe02101`),
  `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (1): scripts/test-hangsynth163.py`,
  `FAIL-STATE harnesses (1): scripts/test-hangsynth163.py`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (5): scripts/test-push276.py, scripts/test-push277.py, scripts/test-stocksess42.py, scripts/test-release202.py, scripts/test-tmpimage239.py`,
  `PASS8/ABSENT4`, `PASS6/ABSENT5`, `PASS8/FAIL-STATE0/ABSENT4-push276,hangsynth163,assets227,status180`, `PASS6/FAIL-STATE1/ABSENT5-push276,push277,stocksess42,release202,tmpimage239`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `HEALTH209 release195+status174 FAILs were TRANSIENT-RACE per SHAFIX89 both rc0 now`,
  `Verdict: TRANSIENT-RACE-STOP-no-edit`,
  `ok    live release195 PASS-live rc=0 PASS=True`,
  `ok    live status174 PASS-live rc=0 PASS=True`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS`,
  `RESULT FAIL: 2 checks failed`,
  `FAIL MISSING token: 7726 B`,
  `FAIL MISSING token: 11583 B`,
  `PASS`,
  `Traceback count: 0`,
  `ABSENT-SKIP scripts/test-push276.py absent at turn`,
  `ABSENT-SKIP scripts/test-push277.py absent at turn`,
  `ABSENT-SKIP scripts/test-stocksess42.py absent at turn`,
  `ABSENT-SKIP scripts/test-release202.py absent at turn`,
  `ABSENT-SKIP scripts/test-tmpimage239.py absent at turn`,
  `ok   seed: flipped count PASS: 6->5 rejected`, `ok   seed: flipped count PASS: 8->7 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`,
  `STATUS180/RELEASE202/HANGSYNTH163/ASSETS227/TMPIMAGE239/STOCKSESS42/PUSH276`,
  `EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status180.py`,
  `STATUS180-AUDIT.md`, `scripts/test-release202.py`, `RELEASE202-AUDIT.md`,
  `scripts/test-hangsynth163.py`, `HANGSYNTH163-AUDIT.md`,
  `scripts/test-assets227.py`, `ASSETS227-AUDIT.md`,
  `scripts/test-tmpimage239.py`, `TMPIMAGE239-AUDIT.md`,
  `scripts/test-stocksess42.py`, `STOCKSESS42-AUDIT.md`,
  `scripts/test-push276.py`, `PUSH276-AUDIT.md`,
  `scripts/test-push277.py`, `PUSH277-AUDIT.md`,
  `scripts/test-health218.py`, `HEALTH218-AUDIT.md`,
  `scripts/test-health217.py`, `HEALTH217-AUDIT.md`,
  `scripts/test-shafix89.py`, `SHAFIX89-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health219/` with count token
  flipped (`PASS: 6` → `PASS: 5`) must FAIL rc1
  (`logs/phase-health219-seed.log`).
  Seed line in harness output: `ok   seed: flipped count PASS: 6->5 rejected`.
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health219-test-health219.py.log`).

## Cleanup

Scratch `tmp/phase-health219/` removed at lane end, verified absent
(`logs/phase-health219-cleanup.log`).
Deliverables only: `HEALTH219-AUDIT.md`, `scripts/test-health219.py`,
`logs/phase-health219-*.log`.
