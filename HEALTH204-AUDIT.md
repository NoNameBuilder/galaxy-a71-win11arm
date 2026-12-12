# HEALTH204-AUDIT — harness health snapshot #204 (health203, health202, push263, push264, shafix86, devsess38, hangsynth154, release189, assets212, tmpimage221, status170, safety1; 12 listed, 9 executed PASS listed, 0 executed FAIL listed, 3 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH204 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health204/`, removed at end).
Evidence: `logs/phase-health204-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) pre-existing 3673 B at endprobe, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push263 ABSENT-SKIP at turn,
push264 ABSENT-SKIP at turn, no remote-eq-HEAD lag failure line this sweep.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH204 in-flight state: brief states in-flight
STATUS170/RELEASE189/HANGSYNTH154/ASSETS212/TMPIMAGE221/DEVSESS38/PUSH263
(HEALTH203 HEAD c2f0b33ff3276807a9fe69e0d1c612009b6a37a1 stable PASS6/ABSENT6; actual start governs).
HEAD start/prerun/turns/endprobe `c2f0b33ff3276807a9fe69e0d1c612009b6a37a1` (stable through sweep; actual start governs `c2f0b33ff3276807a9fe69e0d1c612009b6a37a1`).

## HEAD (start/end)

- HEAD start (headstart): `c2f0b33ff3276807a9fe69e0d1c612009b6a37a1`
  (`logs/phase-health204-headstart.log`, `logs/phase-health204-prerun.log`).
- HEAD prerun: `c2f0b33ff3276807a9fe69e0d1c612009b6a37a1`.
- HEAD turns: all 12 listed + substitute at
  `c2f0b33ff3276807a9fe69e0d1c612009b6a37a1` (HEAD-at-turn in each log; stable through sweep turns).
- HEAD endprobe: `c2f0b33ff3276807a9fe69e0d1c612009b6a37a1`
  (`logs/phase-health204-endprobe.log`, `logs/phase-health204-endprobe-stat.log`; stable through sweep).
- HEAD end: `c2f0b33ff3276807a9fe69e0d1c612009b6a37a1` at audit write (actual end governs in
  `logs/phase-health204-seed.log`, `logs/phase-health204-cleanup.log`, `logs/phase-health204-test-health204.py.log`).
- HEALTH203 HEAD start/end `c2f0b33ff3276807a9fe69e0d1c612009b6a37a1` quoted for delta history.
- ABSENT-SKIP: 3 at turn — `scripts/test-push263.py`, `scripts/test-push264.py`, `scripts/test-assets212.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health204-test-shafix71-substitute.log`).
  `scripts/test-health203.py` PRESENT 4409 B at prerun/turn/endprobe; `HEALTH203-AUDIT.md` PRESENT 20385 B at prerun/endprobe;
  `scripts/test-health202.py` PRESENT 4404 B at prerun/turn/endprobe; `HEALTH202-AUDIT.md` PRESENT 19881 B at prerun/endprobe;
  `scripts/test-push263.py` ABSENT at prerun/turn/endprobe; `PUSH263-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-push264.py` ABSENT at prerun/turn/endprobe; `PUSH264-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix86.py` PRESENT 3220 B at prerun/turn/endprobe; `SHAFIX86-AUDIT.md` PRESENT 3434 B at prerun/endprobe;
  `scripts/test-devsess38.py` PRESENT 7099 B at prerun/turn/endprobe; `DEVSESS38-AUDIT.md` PRESENT 20339 B at prerun/endprobe;
  `scripts/test-hangsynth154.py` PRESENT 11111 B at prerun/turn/endprobe; `HANGSYNTH154-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-release189.py` PRESENT 16023 B at prerun/turn/endprobe; `RELEASE189-AUDIT.md` PRESENT 30344 B at prerun/endprobe;
  `scripts/test-assets212.py` ABSENT at prerun/turn/endprobe; `ASSETS212-AUDIT.md` ABSENT at prerun, PRESENT 31551 B at endprobe;
  `scripts/test-tmpimage221.py` PRESENT 4059 B at prerun/turn/endprobe; `TMPIMAGE221-AUDIT.md` PRESENT 20505 B at prerun/endprobe;
  `scripts/test-status170.py` PRESENT 17245 B at prerun/turn/endprobe; `STATUS170-AUDIT.md` PRESENT 48231 B at prerun/endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/turn/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe;
  `scripts/test-shafix71.py` PRESENT 2853 B at prerun/turn/endprobe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe.
  `scripts/test-health201.py` PRESENT 4619 B at prerun; `scripts/test-release188.py` PRESENT 16031 B at prerun;
  `scripts/test-tmpimage220.py` PRESENT 3910 B at prerun; `scripts/test-assets211.py` PRESENT 16384 B at prerun;
  `scripts/test-push262.py` PRESENT 10478 B at prerun; `scripts/test-hangsynth153.py` PRESENT 9788 B at prerun;
  `scripts/test-release187.py` PRESENT 15927 B at prerun; `scripts/test-assets210.py` PRESENT 15869 B at prerun;
  `scripts/test-tmpimage219.py` PRESENT 4063 B at prerun; `scripts/test-status169.py` PRESENT 16589 B at prerun;
  `scripts/test-health200.py` PRESENT 4490 B at prerun; `scripts/test-push261.py` PRESENT 10577 B at prerun;
  `scripts/test-stockready40.py` PRESENT 9827 B at prerun; `scripts/test-stocksess38.py` PRESENT 11973 B at prerun.

## Results (13 table rows: 12 listed, 3 ABSENT-SKIP at turn, 1 substitute extra; 9 executed listed runs PASS + 0 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health203.py | 0 | (none) | logs/phase-health204-test-health203.py.log |
 | scripts/test-health202.py | 0 | (none) | logs/phase-health204-test-health202.py.log |
 | scripts/test-push263.py | ABSENT-SKIP | (none) | logs/phase-health204-test-push263.py.log |
 | scripts/test-push264.py | ABSENT-SKIP | (none) | logs/phase-health204-test-push264.py.log |
 | scripts/test-shafix86.py | 0 | (none) | logs/phase-health204-test-shafix86.py.log |
 | scripts/test-devsess38.py | 0 | (none) | logs/phase-health204-test-devsess38.py.log |
 | scripts/test-hangsynth154.py | 0 | (none) | logs/phase-health204-test-hangsynth154.py.log |
 | scripts/test-release189.py | 0 | (none) | logs/phase-health204-test-release189.py.log |
 | scripts/test-assets212.py | ABSENT-SKIP | (none) | logs/phase-health204-test-assets212.py.log |
 | scripts/test-tmpimage221.py | 0 | (none) | logs/phase-health204-test-tmpimage221.py.log |
 | scripts/test-status170.py | 0 | (none) | logs/phase-health204-test-status170.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health204-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health204-test-shafix71-substitute.log |

Per-log overall lines: health203 `PASS`;
health202 `PASS`;
push263 `ABSENT-SKIP scripts/test-push263.py absent at turn`;
push264 `ABSENT-SKIP scripts/test-push264.py absent at turn`;
shafix86 `PASS`;
devsess38 `RESULT PASS: 0 failure(s), 106 checks`;
hangsynth154 `RESULT PASS`;
release189 `RESULT PASS`;
assets212 `ABSENT-SKIP scripts/test-assets212.py absent at turn`;
tmpimage221 `PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`;
status170 `RESULT PASS`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push remote-eq-HEAD line this sweep: (none — push263 and push264 both ABSENT-SKIP at turn, no remote-eq-HEAD lag failure line; class definition verbatim above).

FAIL classification:

- FAIL-STATE: 0 — no executed FAIL this sweep, no retry.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push263 ABSENT-SKIP, push264 ABSENT-SKIP).
- ENV: 0 (no rc 124/timeout), one executed run each, FAIL not retried.
- ABSENT: 3 — `scripts/test-push263.py`, `scripts/test-push264.py`, `scripts/test-assets212.py` absent at turn.
- `scripts/test-health203.py` — PASS rc0: script PRESENT 4409 B; `HEALTH203-AUDIT.md` PRESENT 20385 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 6->3 rejected`.
- `scripts/test-health202.py` — PASS rc0: script PRESENT 4404 B; `HEALTH202-AUDIT.md` PRESENT 19881 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 11->3 rejected`.
- `scripts/test-push263.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH263-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-push264.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH264-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix86.py` — PASS rc0: script PRESENT 3220 B; `SHAFIX86-AUDIT.md` PRESENT 3434 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live line `ok    live status167 PASS-live rc=0 PASS=True`; verdict verbatim `Verdict: TRANSIENT-RACE-STOP-no-edit`. HEALTH201 status167 FAIL was TRANSIENT-RACE per SHAFIX86 rc0 now.
- `scripts/test-devsess38.py` — PASS rc0: script PRESENT 7099 B; `DEVSESS38-AUDIT.md` PRESENT 20339 B; overall `RESULT PASS: 0 failure(s), 106 checks`.
- `scripts/test-hangsynth154.py` — PASS rc0: script PRESENT 11111 B; `HANGSYNTH154-AUDIT.md` ABSENT at prerun/endprobe; overall `RESULT PASS`.
- `scripts/test-release189.py` — PASS rc0: script PRESENT 16023 B; `RELEASE189-AUDIT.md` PRESENT 30344 B; overall `RESULT PASS`.
- `scripts/test-assets212.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `ASSETS212-AUDIT.md` ABSENT at prerun, PRESENT 31551 B at endprobe.
- `scripts/test-tmpimage221.py` — PASS rc0: script PRESENT 4059 B; `TMPIMAGE221-AUDIT.md` PRESENT 20505 B; overall `PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status170.py` — PASS rc0: script PRESENT 17245 B; `STATUS170-AUDIT.md` PRESENT 48231 B; overall `RESULT PASS`.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; overall `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name pre-existing 3673 B at endprobe, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS170 — in flight per brief, listed here PASS rc0:
  `scripts/test-status170.py` PRESENT 17245 B at prerun/turn/endprobe; `STATUS170-AUDIT.md` PRESENT 48231 B at prerun/endprobe.
- RELEASE189 — in flight per brief, listed here PASS rc0:
  `scripts/test-release189.py` PRESENT 16023 B at prerun/turn/endprobe; `RELEASE189-AUDIT.md` PRESENT 30344 B at prerun/endprobe.
- HANGSYNTH154 — in flight per brief, listed here PASS rc0:
  `scripts/test-hangsynth154.py` PRESENT 11111 B at prerun/turn/endprobe; `HANGSYNTH154-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS212 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets212.py` ABSENT at prerun/turn/endprobe; `ASSETS212-AUDIT.md` ABSENT at prerun, PRESENT 31551 B at endprobe.
- TMPIMAGE221 — in flight per brief, listed here PASS rc0:
  `scripts/test-tmpimage221.py` PRESENT 4059 B at prerun/turn/endprobe; `TMPIMAGE221-AUDIT.md` PRESENT 20505 B at prerun/endprobe.
- DEVSESS38 — in flight per brief, listed here PASS rc0:
  `scripts/test-devsess38.py` PRESENT 7099 B at prerun/turn/endprobe; `DEVSESS38-AUDIT.md` PRESENT 20339 B at prerun/endprobe.
- PUSH263 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push263.py` ABSENT at prerun/turn/endprobe; `PUSH263-AUDIT.md` ABSENT at prerun/endprobe.
  PUSH264 newly listed here also ABSENT-SKIP (script and audit ABSENT at prerun/turn/endprobe).

In-flight set per brief: STATUS170/RELEASE189/HANGSYNTH154/ASSETS212/TMPIMAGE221/DEVSESS38/PUSH263 — state above each (HEALTH203 HEAD c2f0b33ff3276807a9fe69e0d1c612009b6a37a1 stable PASS6/ABSENT6; actual start governs `c2f0b33ff3276807a9fe69e0d1c612009b6a37a1` headstart/prerun/turns/endprobe).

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
9 listed executed PASS runs + substitute, 0 FAIL-STATE among listed.
PASS 9 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 3 = 12 listed; TOTAL 13 incl. substitute extra PASS.

FAIL harnesses (0): (none)

FAIL-STATE harnesses (0): (none)
TRANSIENT-RACE harnesses (0): (none)
ABSENT harnesses (3): scripts/test-push263.py, scripts/test-push264.py, scripts/test-assets212.py

## Delta vs HEALTH203 (PASS6/ABSENT6)

HEALTH203 counts: PASS: 6, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 6, TOTAL: 13. HEALTH204 counts:
PASS: 9, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 3, TOTAL: 13. PASS count 6 → 9, FAIL-STATE 0 → 0,
ABSENT 6 → 3, TOTAL 13 → 13 (both incl. 1 substitute extra PASS; composition changed, see below).
Prior shorthand verbatim (brief): PASS6/ABSENT6-push262,push263,devsess38,hangsynth154,assets211,status170
Full prior: PASS6/ABSENT6-push262,push263,devsess38,hangsynth154,assets211,status170
Full now: PASS9/ABSENT3-push263,push264,assets212
Compact: PASS6/ABSENT6-push262,push263,devsess38,hangsynth154,assets211,status170
Compact now: PASS9/ABSENT3-push263,push264,assets212

Overlap PASS→PASS both sweeps (listed slots): `test-health202.py`, `test-shafix86.py`, `test-safety1.py`, `test-shafix71.py` substitute extra PASS both sweeps.
ABSENT→PASS here: `test-devsess38.py`, `test-hangsynth154.py`, `test-status170.py` (ABSENT HEALTH203 → PASS here).
ABSENT→ABSENT: `test-push263.py` ABSENT both sweeps.
Successor slots ABSENT here: `test-assets212.py` (successor of assets211 ABSENT HEALTH203).
Newly listed ABSENT here: `test-push264.py`.
Newly listed PASS here: `test-health203.py` (predecessor harness).
Successor slots PASS here: `test-release189.py` (successor of release188 PASS), `test-tmpimage221.py` (successor of tmpimage220 PASS).
Newly listed FAIL-STATE here: (none).
Not in this run list (in HEALTH203, no claim here): `test-health201.py`,
`test-push262.py`, `test-release188.py`, `test-assets211.py`,
`test-tmpimage220.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
Probe only here: `scripts/test-health201.py` PRESENT 4619 B at prerun;
`scripts/test-release188.py` PRESENT 16031 B at prerun;
`scripts/test-tmpimage220.py` PRESENT 3910 B at prerun; `scripts/test-assets211.py` PRESENT 16384 B at prerun;
`scripts/test-push262.py` PRESENT 10478 B at prerun;
`scripts/test-hangsynth153.py` PRESENT 9788 B at prerun; `scripts/test-release187.py` PRESENT 15927 B at prerun;
`scripts/test-assets210.py` PRESENT 15869 B at prerun; `scripts/test-tmpimage219.py` PRESENT 4063 B at prerun;
`scripts/test-status169.py` PRESENT 16589 B at prerun;
`scripts/test-health200.py` PRESENT 4490 B at prerun; `scripts/test-push261.py` PRESENT 10577 B at prerun;
`scripts/test-stockready40.py` PRESENT 9827 B at prerun; `scripts/test-stocksess38.py` PRESENT 11973 B at prerun.

In-flight state changes since HEALTH203: HEAD `c2f0b33ff3276807a9fe69e0d1c612009b6a37a1` HEALTH204 headstart/prerun/turns/endprobe (stable through sweep; actual start governs), HEAD end `c2f0b33ff3276807a9fe69e0d1c612009b6a37a1` at audit write;
STATUS170 ABSENT-SKIP HEALTH203 → PASS rc0 here (script PRESENT 17245 B, audit PRESENT 48231 B);
RELEASE189 successor slot → PASS rc0 here (script PRESENT 16023 B, audit PRESENT 30344 B);
HANGSYNTH154 ABSENT-SKIP HEALTH203 → PASS rc0 here (script PRESENT 11111 B, audit ABSENT);
ASSETS212 successor slot → ABSENT-SKIP here (script ABSENT, audit ABSENT at prerun, PRESENT 31551 B at endprobe);
TMPIMAGE221 successor slot → PASS rc0 here (script PRESENT 4059 B, audit PRESENT 20505 B);
DEVSESS38 ABSENT-SKIP HEALTH203 → PASS rc0 here (script PRESENT 7099 B, audit PRESENT 20339 B);
PUSH263 ABSENT-SKIP HEALTH203 → ABSENT-SKIP here; PUSH264 newly listed → ABSENT-SKIP here;
SHAFIX86 PASS rc0 here (same slot PASS HEALTH203); HEALTH202/HEALTH203 predecessor harnesses PASS here; SAFETY1 PASS here;
excluded obsolete exact4 unchanged, not run.

FAIL-STATE detail prior sweep (for delta, not this sweep): 0 FAIL-STATE HEALTH203; this sweep 0 FAIL-STATE.

## Harness

- `scripts/test-health204.py` (stdlib): asserts count tokens
  (`PASS: 9`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 3`, `TOTAL: 13`), HEAD SHA
  (`c2f0b33ff3276807a9fe69e0d1c612009b6a37a1`),
  `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`, `FAIL harnesses (0): (none)`,
  `FAIL-STATE harnesses (0): (none)`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (3): scripts/test-push263.py, scripts/test-push264.py, scripts/test-assets212.py`,
  `PASS6/ABSENT6-push262,push263,devsess38,hangsynth154,assets211,status170`, `PASS9/ABSENT3-push263,push264,assets212`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `HEALTH201 status167 FAIL was TRANSIENT-RACE per SHAFIX86 rc0 now`,
  `Verdict: TRANSIENT-RACE-STOP-no-edit`,
  `ok    live status167 PASS-live rc=0 PASS=True`,
  `PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS: 0 failure(s), 106 checks`,
  `RESULT PASS`,
  `PASS`,
  `Traceback count: 0`,
  `ABSENT-SKIP scripts/test-push263.py absent at turn`,
  `ABSENT-SKIP scripts/test-push264.py absent at turn`,
  `ABSENT-SKIP scripts/test-assets212.py absent at turn`,
  `seed: flipped count PASS: 9->3 rejected`, `ok   seed: flipped count PASS: 9->3 rejected`, `ok   seed: flipped count PASS: 6->3 rejected`, `ok   seed: flipped count PASS: 11->3 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`,
  `STATUS170/RELEASE189/HANGSYNTH154/ASSETS212/TMPIMAGE221/DEVSESS38/PUSH263`,
  `EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status170.py`,
  `STATUS170-AUDIT.md`, `scripts/test-release189.py`, `RELEASE189-AUDIT.md`,
  `scripts/test-hangsynth154.py`, `HANGSYNTH154-AUDIT.md`,
  `scripts/test-assets212.py`, `ASSETS212-AUDIT.md`,
  `scripts/test-tmpimage221.py`, `TMPIMAGE221-AUDIT.md`,
  `scripts/test-devsess38.py`, `DEVSESS38-AUDIT.md`,
  `scripts/test-push263.py`, `PUSH263-AUDIT.md`,
  `scripts/test-push264.py`, `PUSH264-AUDIT.md`,
  `scripts/test-health203.py`, `HEALTH203-AUDIT.md`,
  `scripts/test-health202.py`, `HEALTH202-AUDIT.md`,
  `scripts/test-shafix86.py`, `SHAFIX86-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`,
  `scripts/test-health201.py`, `scripts/test-release188.py`,
  `scripts/test-tmpimage220.py`, `scripts/test-assets211.py`,
  `scripts/test-push262.py`, `scripts/test-hangsynth153.py`,
  `scripts/test-release187.py`, `scripts/test-assets210.py`,
  `scripts/test-tmpimage219.py`, `scripts/test-status169.py`,
  `scripts/test-health200.py`, `scripts/test-push261.py`,
  `scripts/test-stockready40.py`, `scripts/test-stocksess38.py`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health204/` with count token
  flipped (`PASS: 9` → `PASS: 3`) must FAIL rc1
  (`logs/phase-health204-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health204-test-health204.py.log`).

## Cleanup

Scratch `tmp/phase-health204/` removed at lane end, verified absent
(`logs/phase-health204-cleanup.log`).
Deliverables only: `HEALTH204-AUDIT.md`, `scripts/test-health204.py`,
`logs/phase-health204-*.log`.
