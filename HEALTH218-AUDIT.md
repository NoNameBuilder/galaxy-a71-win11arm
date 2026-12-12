# HEALTH218-AUDIT — harness health snapshot #218 (health217, health216, push275, push276, shafix89, stockready44, hangsynth163, release201, assets227, tmpimage238, status180, safety1; 12 listed, 8 executed PASS listed, 0 executed FAIL listed, 4 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH218 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health218/`, removed at end).
Evidence: `logs/phase-health218-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) pre-existing 3673 B at prerun/endprobe, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push275 executed PASS with
remote-eq-HEAD PASS line below, push276 ABSENT-SKIP at turn, no lag failure.
TRANSIENT-RACE count 0 this sweep.
Push remote-eq-HEAD line this sweep: `PASS remote-eq-HEAD remote=b87a07d649c86db12d5c660d68a6fdccafe02101 HEAD=b87a07d649c86db12d5c660d68a6fdccafe02101 COMMIT=b87a07d649c86db12d5c660d68a6fdccafe02101`.

NOTE HEALTH218 in-flight state: brief states in-flight
STATUS180/RELEASE201/HANGSYNTH163/ASSETS227/TMPIMAGE238/STOCKREADY44/PUSH275
(HEALTH217 HEAD 303e82028936ecff8c1f0aa0588822cfece1d4ce→b87a07d649c86db12d5c660d68a6fdccafe02101 PASS6/ABSENT6; actual start governs).
HEAD start/prerun `b87a07d649c86db12d5c660d68a6fdccafe02101`, HEAD turns/endprobe `b87a07d649c86db12d5c660d68a6fdccafe02101` (stable; actual start governs `b87a07d649c86db12d5c660d68a6fdccafe02101`).

## HEAD (start/end)

- HEAD start (headstart): `b87a07d649c86db12d5c660d68a6fdccafe02101`
  (`logs/phase-health218-headstart.log`).
- HEAD prerun: `b87a07d649c86db12d5c660d68a6fdccafe02101`.
- HEAD turns: 12 listed + substitute at `b87a07d649c86db12d5c660d68a6fdccafe02101` (HEAD-at-turn in each log; stable through sweep turns).
- HEAD endprobe: `b87a07d649c86db12d5c660d68a6fdccafe02101` (stable through sweep turns).
- HEAD end: see `logs/phase-health218-seed.log`, `logs/phase-health218-cleanup.log`, `logs/phase-health218-test-health218.py.log` at audit write; actual end governs there. Endprobe HEAD quoted above `b87a07d649c86db12d5c660d68a6fdccafe02101`.
- HEALTH217 HEAD start `303e82028936ecff8c1f0aa0588822cfece1d4ce` → end `b87a07d649c86db12d5c660d68a6fdccafe02101` (HEALTH217 PASS6/ABSENT6); brief HEALTH218 start `b87a07d649c86db12d5c660d68a6fdccafe02101` (actual start governs).
- ABSENT-SKIP: 4 at turn — `scripts/test-push276.py`, `scripts/test-hangsynth163.py`, `scripts/test-assets227.py`, `scripts/test-status180.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health218-test-shafix71-substitute.log`).
  `scripts/test-health217.py` PRESENT 4357 B at prerun/turn/endprobe; `HEALTH217-AUDIT.md` PRESENT 21193 B at prerun/endprobe;
  `scripts/test-health216.py` PRESENT 4347 B at prerun/turn/endprobe; `HEALTH216-AUDIT.md` PRESENT 20683 B at prerun/endprobe;
  `scripts/test-push275.py` PRESENT 10546 B at prerun/turn/endprobe; `PUSH275-AUDIT.md` PRESENT 4433 B at prerun/endprobe;
  `scripts/test-push276.py` ABSENT at prerun/turn/endprobe; `PUSH276-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix89.py` PRESENT 5221 B at prerun/turn/endprobe; `SHAFIX89-AUDIT.md` PRESENT 7308 B at prerun/endprobe;
  `scripts/test-stockready44.py` PRESENT 9426 B at prerun/turn/endprobe; `STOCKREADY44-AUDIT.md` PRESENT 9243 B at prerun/endprobe;
  `scripts/test-hangsynth163.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH163-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-release201.py` PRESENT 15240 B at prerun/turn/endprobe; `RELEASE201-AUDIT.md` PRESENT 30041 B at prerun/endprobe;
  `scripts/test-assets227.py` ABSENT at prerun/turn/endprobe; `ASSETS227-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-tmpimage238.py` PRESENT 4273 B at prerun/turn/endprobe; `TMPIMAGE238-AUDIT.md` PRESENT 21433 B at prerun/endprobe;
  `scripts/test-status180.py` ABSENT at prerun/turn/endprobe; `STATUS180-AUDIT.md` PRESENT 55411 B at prerun/endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/turn/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe;
  `scripts/test-shafix71.py` PRESENT 2853 B at prerun/turn/endprobe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe.

## Results (13 table rows: 12 listed, 4 ABSENT-SKIP at turn, 1 substitute extra; 8 executed listed runs PASS + 0 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health217.py | 0 | (none) | logs/phase-health218-test-health217.py.log |
 | scripts/test-health216.py | 0 | (none) | logs/phase-health218-test-health216.py.log |
 | scripts/test-push275.py | 0 | (none) | logs/phase-health218-test-push275.py.log |
 | scripts/test-push276.py | ABSENT-SKIP | (none) | logs/phase-health218-test-push276.py.log |
 | scripts/test-shafix89.py | 0 | (none) | logs/phase-health218-test-shafix89.py.log |
 | scripts/test-stockready44.py | 0 | (none) | logs/phase-health218-test-stockready44.py.log |
 | scripts/test-hangsynth163.py | ABSENT-SKIP | (none) | logs/phase-health218-test-hangsynth163.py.log |
 | scripts/test-release201.py | 0 | (none) | logs/phase-health218-test-release201.py.log |
 | scripts/test-assets227.py | ABSENT-SKIP | (none) | logs/phase-health218-test-assets227.py.log |
 | scripts/test-tmpimage238.py | 0 | (none) | logs/phase-health218-test-tmpimage238.py.log |
 | scripts/test-status180.py | ABSENT-SKIP | (none) | logs/phase-health218-test-status180.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health218-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health218-test-shafix71-substitute.log |

Per-log overall lines: health217 `PASS`;
health216 `PASS`;
push275 `OVERALL PASS (0 fail)`;
push276 `ABSENT-SKIP scripts/test-push276.py absent at turn`;
shafix89 `PASS`;
stockready44 `PASS`;
hangsynth163 `ABSENT-SKIP scripts/test-hangsynth163.py absent at turn`;
release201 `RESULT PASS`;
assets227 `ABSENT-SKIP scripts/test-assets227.py absent at turn`;
tmpimage238 `PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 8 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`;
status180 `ABSENT-SKIP scripts/test-status180.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push remote-eq-HEAD line this sweep: `PASS remote-eq-HEAD remote=b87a07d649c86db12d5c660d68a6fdccafe02101 HEAD=b87a07d649c86db12d5c660d68a6fdccafe02101 COMMIT=b87a07d649c86db12d5c660d68a6fdccafe02101` (push275 PASS; TRANSIENT-RACE count 0).

FAIL classification:

- FAIL-STATE: 0 — none.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push275 PASS remote-eq-HEAD, push276 ABSENT-SKIP).
- ENV: 0 (no rc 124/timeout), one executed run each, FAIL not retried.
- ABSENT: 4 — `scripts/test-push276.py`, `scripts/test-hangsynth163.py`, `scripts/test-assets227.py`, `scripts/test-status180.py` absent at turn.
- `scripts/test-health217.py` — PASS rc0: script PRESENT 4357 B; `HEALTH217-AUDIT.md` PRESENT 21193 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 6->5 rejected`.
- `scripts/test-health216.py` — PASS rc0: script PRESENT 4347 B; `HEALTH216-AUDIT.md` PRESENT 20683 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 6->5 rejected`.
- `scripts/test-push275.py` — PASS rc0: script PRESENT 10546 B; `PUSH275-AUDIT.md` PRESENT 4433 B; overall `OVERALL PASS (0 fail)`; remote-eq-HEAD PASS line above.
- `scripts/test-push276.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH276-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix89.py` — PASS rc0: script PRESENT 5221 B; `SHAFIX89-AUDIT.md` PRESENT 7308 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live lines `ok    live release195 PASS-live rc=0 PASS=True`, `ok    live status174 PASS-live rc=0 PASS=True`; verdict verbatim `Verdict: TRANSIENT-RACE-STOP-no-edit`. HEALTH209 release195+status174 FAILs were TRANSIENT-RACE per SHAFIX89 both rc0 now; HEAD 45a46e7e0153881456d57857bda42b5ddef50dfe at HEALTH209 end / cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502 PUSH270, actual start governs.
- `scripts/test-stockready44.py` — PASS rc0: script PRESENT 9426 B; `STOCKREADY44-AUDIT.md` PRESENT 9243 B; `PASS`; seed line `ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected`.
- `scripts/test-hangsynth163.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `HANGSYNTH163-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-release201.py` — PASS rc0: script PRESENT 15240 B; `RELEASE201-AUDIT.md` PRESENT 30041 B; overall `RESULT PASS`.
- `scripts/test-assets227.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `ASSETS227-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-tmpimage238.py` — PASS rc0: script PRESENT 4273 B at prerun/turn/endprobe; `TMPIMAGE238-AUDIT.md` PRESENT 21433 B at prerun/endprobe; overall `PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 8 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status180.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `STATUS180-AUDIT.md` PRESENT 55411 B at prerun/endprobe.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; overall `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name pre-existing 3673 B at prerun/endprobe, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS180 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status180.py` ABSENT at prerun/turn/endprobe; `STATUS180-AUDIT.md` PRESENT 55411 B at prerun/endprobe.
- RELEASE201 — in flight per brief, listed here PRESENT PASS:
  `scripts/test-release201.py` PRESENT 15240 B at prerun/turn/endprobe; `RELEASE201-AUDIT.md` PRESENT 30041 B at prerun/endprobe.
- HANGSYNTH163 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth163.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH163-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS227 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets227.py` ABSENT at prerun/turn/endprobe; `ASSETS227-AUDIT.md` ABSENT at prerun/endprobe.
- TMPIMAGE238 — in flight per brief, listed here PRESENT PASS:
  `scripts/test-tmpimage238.py` PRESENT 4273 B at prerun/turn/endprobe; `TMPIMAGE238-AUDIT.md` PRESENT 21433 B at prerun/endprobe.
- STOCKREADY44 — in flight per brief, listed here PRESENT PASS:
  `scripts/test-stockready44.py` PRESENT 9426 B at prerun/turn/endprobe; `STOCKREADY44-AUDIT.md` PRESENT 9243 B at prerun/endprobe.
- PUSH275 — in flight per brief, listed here PRESENT PASS:
  `scripts/test-push275.py` PRESENT 10546 B at prerun/turn/endprobe; `PUSH275-AUDIT.md` PRESENT 4433 B at prerun/endprobe.
  PUSH276 listed here ABSENT-SKIP, successor push slot: `scripts/test-push276.py` ABSENT at prerun/turn/endprobe; `PUSH276-AUDIT.md` ABSENT at prerun/endprobe.

In-flight set per brief: STATUS180/RELEASE201/HANGSYNTH163/ASSETS227/TMPIMAGE238/STOCKREADY44/PUSH275 — state above each (HEALTH217 HEAD 303e82028936ecff8c1f0aa0588822cfece1d4ce→b87a07d649c86db12d5c660d68a6fdccafe02101 PASS6/ABSENT6; actual start governs `b87a07d649c86db12d5c660d68a6fdccafe02101` headstart/prerun/turns/endprobe).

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
ABSENT harnesses (4): scripts/test-push276.py, scripts/test-hangsynth163.py, scripts/test-assets227.py, scripts/test-status180.py

## Delta vs HEALTH217 (PASS6/ABSENT6)

HEALTH217 counts: PASS: 6, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 6, TOTAL: 13. HEALTH218 counts:
PASS: 8, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 4, TOTAL: 13. PASS count 6 → 8, FAIL-STATE 0 → 0,
ABSENT 6 → 4, TOTAL 13 → 13 (both incl. 1 substitute extra PASS; composition changed, see below).
Prior shorthand verbatim (brief): PASS6/ABSENT6
Full prior: PASS6/FAIL-STATE0/ABSENT6-push275,push276,phoneready41,release201,assets226,status180
Full now: PASS8/FAIL-STATE0/ABSENT4-push276,hangsynth163,assets227,status180
Compact: PASS6/FAIL-STATE0/ABSENT6-push275,push276,phoneready41,release201,assets226,status180
Compact now: PASS8/FAIL-STATE0/ABSENT4-push276,hangsynth163,assets227,status180

Overlap PASS→PASS both sweeps (exact scripts): `test-health216.py`, `test-shafix89.py`, `test-safety1.py`, `test-shafix71.py` substitute extra PASS both sweeps.
Newly listed PASS here: `test-health217.py` (predecessor harness).
ABSENT→PRESENT change: `test-push275.py` ABSENT HEALTH217 → PASS here, `test-release201.py` ABSENT HEALTH217 → PASS here.
Dropped from list here (PASS HEALTH217, no claim here): `test-health215.py`, `test-hangsynth162.py`, `test-tmpimage237.py`.
Successor slot changes here: `test-hangsynth163.py` (successor of hangsynth162 PASS HEALTH217 → ABSENT-SKIP here), `test-assets227.py` (successor of assets226 ABSENT HEALTH217 → ABSENT-SKIP here), `test-tmpimage238.py` (successor of tmpimage237 PASS HEALTH217 → PASS here), `test-stockready44.py` (new slot replacing phoneready41 ABSENT HEALTH217 → PASS here), `test-status180.py` (same slot ABSENT HEALTH217 → ABSENT-SKIP here), `test-push276.py` (same slot ABSENT HEALTH217 → ABSENT-SKIP here).
Not in this run list (in HEALTH217, no claim here): `test-health215.py`,
`test-phoneready41.py`, `test-hangsynth162.py`,
`test-assets226.py`, `test-tmpimage237.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
ABSENT→ABSENT both sweeps (exact scripts): `test-push276.py`, `test-status180.py`.
Newly listed ABSENT here (successor slots): `test-hangsynth163.py` ABSENT-SKIP here (successor slot), `test-assets227.py` ABSENT-SKIP here (successor slot).

In-flight state changes since HEALTH217: HEAD `303e82028936ecff8c1f0aa0588822cfece1d4ce` HEALTH217 start → `b87a07d649c86db12d5c660d68a6fdccafe02101` HEALTH217 end / HEALTH218 start/prerun/turns/endprobe (stable; actual start governs);
STATUS180 → ABSENT-SKIP here (script ABSENT, audit PRESENT);
RELEASE201 → PASS here (script PRESENT, audit PRESENT);
HANGSYNTH163 successor slot → ABSENT-SKIP here (script ABSENT, audit ABSENT);
ASSETS227 successor slot → ABSENT-SKIP here (script ABSENT, audit ABSENT);
TMPIMAGE238 successor slot → PASS here (script PRESENT, audit PRESENT);
STOCKREADY44 → PASS here (script PRESENT, audit PRESENT);
PUSH275 → PASS here; PUSH276 ABSENT-SKIP here;
SHAFIX89 PASS rc0 here; HEALTH216/HEALTH217 predecessor harnesses PASS here; SAFETY1 PASS here;
excluded obsolete exact4 unchanged, not run.

FAIL-STATE detail prior sweep (for delta, not this sweep): 0 FAIL-STATE HEALTH217; this sweep 0 FAIL-STATE.

## Harness

- `scripts/test-health218.py` (stdlib): asserts count tokens
  (`PASS: 8`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 4`, `TOTAL: 13`), HEAD SHA
  (`b87a07d649c86db12d5c660d68a6fdccafe02101`),
  `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `FAIL-STATE harnesses (0): (none)`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (4): scripts/test-push276.py, scripts/test-hangsynth163.py, scripts/test-assets227.py, scripts/test-status180.py`,
  `PASS6/ABSENT6`, `PASS8/ABSENT4`, `PASS6/FAIL-STATE0/ABSENT6-push275,push276,phoneready41,release201,assets226,status180`, `PASS8/FAIL-STATE0/ABSENT4-push276,hangsynth163,assets227,status180`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `PASS remote-eq-HEAD remote=b87a07d649c86db12d5c660d68a6fdccafe02101 HEAD=b87a07d649c86db12d5c660d68a6fdccafe02101 COMMIT=b87a07d649c86db12d5c660d68a6fdccafe02101`,
  `HEALTH209 release195+status174 FAILs were TRANSIENT-RACE per SHAFIX89 both rc0 now`,
  `Verdict: TRANSIENT-RACE-STOP-no-edit`,
  `ok    live release195 PASS-live rc=0 PASS=True`,
  `ok    live status174 PASS-live rc=0 PASS=True`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS`,
  `OVERALL PASS (0 fail)`,
  `PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 8 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`,
  `PASS`,
  `Traceback count: 0`,
  `ABSENT-SKIP scripts/test-push276.py absent at turn`,
  `ABSENT-SKIP scripts/test-hangsynth163.py absent at turn`,
  `ABSENT-SKIP scripts/test-assets227.py absent at turn`,
  `ABSENT-SKIP scripts/test-status180.py absent at turn`,
  `ok   seed: flipped count PASS: 6->5 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`, `ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected`, `ok   seed: flipped count PASS: 8->7 rejected`,
  `STATUS180/RELEASE201/HANGSYNTH163/ASSETS227/TMPIMAGE238/STOCKREADY44/PUSH275`,
  `EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status180.py`,
  `STATUS180-AUDIT.md`, `scripts/test-release201.py`, `RELEASE201-AUDIT.md`,
  `scripts/test-hangsynth163.py`, `HANGSYNTH163-AUDIT.md`,
  `scripts/test-assets227.py`, `ASSETS227-AUDIT.md`,
  `scripts/test-tmpimage238.py`, `TMPIMAGE238-AUDIT.md`,
  `scripts/test-stockready44.py`, `STOCKREADY44-AUDIT.md`,
  `scripts/test-push275.py`, `PUSH275-AUDIT.md`,
  `scripts/test-push276.py`, `PUSH276-AUDIT.md`,
  `scripts/test-health217.py`, `HEALTH217-AUDIT.md`,
  `scripts/test-health216.py`, `HEALTH216-AUDIT.md`,
  `scripts/test-shafix89.py`, `SHAFIX89-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health218/` with count token
  flipped (`PASS: 8` → `PASS: 7`) must FAIL rc1
  (`logs/phase-health218-seed.log`).
  Seed line in harness output: `ok   seed: flipped count PASS: 8->7 rejected`.
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health218-test-health218.py.log`).

## Cleanup

Scratch `tmp/phase-health218/` removed at lane end, verified absent
(`logs/phase-health218-cleanup.log`).
Deliverables only: `HEALTH218-AUDIT.md`, `scripts/test-health218.py`,
`logs/phase-health218-*.log`.
