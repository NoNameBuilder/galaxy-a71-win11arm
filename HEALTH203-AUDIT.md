# HEALTH203-AUDIT — harness health snapshot #203 (health202, health201, push262, push263, shafix86, devsess38, hangsynth154, release188, assets211, tmpimage220, status170, safety1; 12 listed, 6 executed PASS listed, 0 executed FAIL listed, 6 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH203 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health203/`, removed at end).
Evidence: `logs/phase-health203-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) pre-existing 3673 B, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push262 ABSENT-SKIP at turn,
push263 ABSENT-SKIP at turn, no remote-eq-HEAD lag failure line this sweep.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH203 in-flight state: brief states in-flight
STATUS170/RELEASE188/HANGSYNTH154/ASSETS211/TMPIMAGE220/DEVSESS38/PUSH262
(HEALTH202 HEAD 0a1a50d0490fe816f3232a587f84af70e4927d56 stable PASS11/ABSENT1-push262; actual start governs).
HEAD start/prerun/turns/endprobe `c2f0b33ff3276807a9fe69e0d1c612009b6a37a1` (stable through sweep; actual start governs `c2f0b33ff3276807a9fe69e0d1c612009b6a37a1`).

## HEAD (start/end)

- HEAD start (headstart): `c2f0b33ff3276807a9fe69e0d1c612009b6a37a1`
  (`logs/phase-health203-headstart.log`, `logs/phase-health203-prerun.log`).
- HEAD prerun: `c2f0b33ff3276807a9fe69e0d1c612009b6a37a1`.
- HEAD turns: all 12 listed + substitute at
  `c2f0b33ff3276807a9fe69e0d1c612009b6a37a1` (HEAD-at-turn in each log; stable through sweep turns).
- HEAD endprobe: `c2f0b33ff3276807a9fe69e0d1c612009b6a37a1`
  (`logs/phase-health203-endprobe.log`, `logs/phase-health203-endprobe-stat.log`; stable through sweep).
- HEAD end: `c2f0b33ff3276807a9fe69e0d1c612009b6a37a1` at audit write (actual end governs in
  `logs/phase-health203-seed.log`, `logs/phase-health203-cleanup.log`, `logs/phase-health203-test-health203.py.log`).
- HEALTH202 HEAD start/end `0a1a50d0490fe816f3232a587f84af70e4927d56` quoted for delta history.
- ABSENT-SKIP: 6 at turn — `scripts/test-push262.py`, `scripts/test-push263.py`, `scripts/test-devsess38.py`, `scripts/test-hangsynth154.py`, `scripts/test-assets211.py`, `scripts/test-status170.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health203-test-shafix71-substitute.log`).
  `scripts/test-health202.py` PRESENT 4404 B at prerun/turn/endprobe; `HEALTH202-AUDIT.md` PRESENT 19881 B at prerun/endprobe;
  `scripts/test-health201.py` PRESENT 4619 B at prerun/turn/endprobe; `HEALTH201-AUDIT.md` PRESENT 22095 B at prerun/endprobe;
  `scripts/test-push262.py` ABSENT at prerun/turn/endprobe; `PUSH262-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-push263.py` ABSENT at prerun/turn/endprobe; `PUSH263-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix86.py` PRESENT 3220 B at prerun/turn/endprobe; `SHAFIX86-AUDIT.md` PRESENT 3434 B at prerun/endprobe;
  `scripts/test-devsess38.py` ABSENT at prerun/turn/endprobe; `DEVSESS38-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-hangsynth154.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH154-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-release188.py` PRESENT 16031 B at prerun/turn/endprobe; `RELEASE188-AUDIT.md` PRESENT 30592 B at prerun/endprobe;
  `scripts/test-assets211.py` ABSENT at prerun/turn/endprobe; `ASSETS211-AUDIT.md` PRESENT 36280 B at prerun/endprobe;
  `scripts/test-tmpimage220.py` PRESENT 3910 B at prerun/turn/endprobe; `TMPIMAGE220-AUDIT.md` PRESENT 20349 B at prerun/endprobe;
  `scripts/test-status170.py` ABSENT at prerun/turn/endprobe; `STATUS170-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/turn/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe;
  `scripts/test-shafix71.py` PRESENT 2853 B at prerun/turn/endprobe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe.
  `scripts/test-health200.py` PRESENT 4490 B at prerun; `scripts/test-push261.py` PRESENT 10577 B at prerun;
  `scripts/test-stockready40.py` PRESENT 9827 B at prerun; `scripts/test-stocksess38.py` PRESENT 11973 B at prerun;
  `scripts/test-hangsynth153.py` PRESENT 9788 B at prerun; `scripts/test-release187.py` PRESENT 15927 B at prerun;
  `scripts/test-assets210.py` PRESENT 15869 B at prerun; `scripts/test-tmpimage219.py` PRESENT 4063 B at prerun;
  `scripts/test-status169.py` PRESENT 16589 B at prerun (not in run list).

## Results (13 table rows: 12 listed, 6 ABSENT-SKIP at turn, 1 substitute extra; 6 executed listed runs PASS + 0 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health202.py | 0 | (none) | logs/phase-health203-test-health202.py.log |
 | scripts/test-health201.py | 0 | (none) | logs/phase-health203-test-health201.py.log |
 | scripts/test-push262.py | ABSENT-SKIP | (none) | logs/phase-health203-test-push262.py.log |
 | scripts/test-push263.py | ABSENT-SKIP | (none) | logs/phase-health203-test-push263.py.log |
 | scripts/test-shafix86.py | 0 | (none) | logs/phase-health203-test-shafix86.py.log |
 | scripts/test-devsess38.py | ABSENT-SKIP | (none) | logs/phase-health203-test-devsess38.py.log |
 | scripts/test-hangsynth154.py | ABSENT-SKIP | (none) | logs/phase-health203-test-hangsynth154.py.log |
 | scripts/test-release188.py | 0 | (none) | logs/phase-health203-test-release188.py.log |
 | scripts/test-assets211.py | ABSENT-SKIP | (none) | logs/phase-health203-test-assets211.py.log |
 | scripts/test-tmpimage220.py | 0 | (none) | logs/phase-health203-test-tmpimage220.py.log |
 | scripts/test-status170.py | ABSENT-SKIP | (none) | logs/phase-health203-test-status170.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health203-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health203-test-shafix71-substitute.log |

Per-log overall lines: health202 `PASS`;
health201 `PASS`;
push262 `ABSENT-SKIP scripts/test-push262.py absent at turn`;
push263 `ABSENT-SKIP scripts/test-push263.py absent at turn`;
shafix86 `PASS`;
devsess38 `ABSENT-SKIP scripts/test-devsess38.py absent at turn`;
hangsynth154 `ABSENT-SKIP scripts/test-hangsynth154.py absent at turn`;
release188 `RESULT PASS`;
assets211 `ABSENT-SKIP scripts/test-assets211.py absent at turn`;
tmpimage220 `PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 4 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`;
status170 `ABSENT-SKIP scripts/test-status170.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push remote-eq-HEAD line this sweep: (none — push262 and push263 both ABSENT-SKIP at turn, no remote-eq-HEAD line; class definition verbatim above).

FAIL classification:

- FAIL-STATE: 0 — no executed FAIL this sweep, no retry.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push262 ABSENT-SKIP, push263 ABSENT-SKIP).
- ENV: 0 (no rc 124/timeout), one executed run each, FAIL not retried.
- ABSENT: 6 — `scripts/test-push262.py`, `scripts/test-push263.py`, `scripts/test-devsess38.py`, `scripts/test-hangsynth154.py`, `scripts/test-assets211.py`, `scripts/test-status170.py` absent at turn.
- `scripts/test-health202.py` — PASS rc0: script PRESENT 4404 B; `HEALTH202-AUDIT.md` PRESENT 19881 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 11->3 rejected`.
- `scripts/test-health201.py` — PASS rc0: script PRESENT 4619 B; `HEALTH201-AUDIT.md` PRESENT 22095 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 8->3 rejected`.
- `scripts/test-push262.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH262-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-push263.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH263-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix86.py` — PASS rc0: script PRESENT 3220 B; `SHAFIX86-AUDIT.md` PRESENT 3434 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live line `ok    live status167 PASS-live rc=0 PASS=True`; verdict verbatim `Verdict: TRANSIENT-RACE-STOP-no-edit`. HEALTH201 status167 FAIL was TRANSIENT-RACE per SHAFIX86 rc0 now.
- `scripts/test-devsess38.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `DEVSESS38-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-hangsynth154.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `HANGSYNTH154-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-release188.py` — PASS rc0: script PRESENT 16031 B; `RELEASE188-AUDIT.md` PRESENT 30592 B; overall `RESULT PASS`.
- `scripts/test-assets211.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `ASSETS211-AUDIT.md` PRESENT 36280 B at prerun/endprobe.
- `scripts/test-tmpimage220.py` — PASS rc0: script PRESENT 3910 B; `TMPIMAGE220-AUDIT.md` PRESENT 20349 B; overall `PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 4 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status170.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `STATUS170-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; overall `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name pre-existing 3673 B, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS170 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status170.py` ABSENT at prerun/turn/endprobe; `STATUS170-AUDIT.md` ABSENT at prerun/endprobe.
- RELEASE188 — in flight per brief, listed here PASS rc0:
  `scripts/test-release188.py` PRESENT 16031 B at prerun/turn/endprobe; `RELEASE188-AUDIT.md` PRESENT 30592 B at prerun/endprobe.
- HANGSYNTH154 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth154.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH154-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS211 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets211.py` ABSENT at prerun/turn/endprobe; `ASSETS211-AUDIT.md` PRESENT 36280 B at prerun/endprobe.
- TMPIMAGE220 — in flight per brief, listed here PASS rc0:
  `scripts/test-tmpimage220.py` PRESENT 3910 B at prerun/turn/endprobe; `TMPIMAGE220-AUDIT.md` PRESENT 20349 B at prerun/endprobe.
- DEVSESS38 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-devsess38.py` ABSENT at prerun/turn/endprobe; `DEVSESS38-AUDIT.md` ABSENT at prerun/endprobe.
- PUSH262 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push262.py` ABSENT at prerun/turn/endprobe; `PUSH262-AUDIT.md` ABSENT at prerun/endprobe.
  PUSH263 newly listed here also ABSENT-SKIP (script and audit ABSENT at prerun/turn/endprobe).

In-flight set per brief: STATUS170/RELEASE188/HANGSYNTH154/ASSETS211/TMPIMAGE220/DEVSESS38/PUSH262 — state above each (HEALTH202 HEAD 0a1a50d0490fe816f3232a587f84af70e4927d56 stable PASS11/ABSENT1-push262; actual start governs `c2f0b33ff3276807a9fe69e0d1c612009b6a37a1` headstart/prerun/turns/endprobe).

## Summary counts

- PASS: 6
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 6
- TOTAL: 13

TOTAL 13 = 12 listed (6 present executed PASS, 0 present executed FAIL-STATE, 0 TRANSIENT-RACE, 6 ABSENT-SKIP at turn, 0 other)
+ 1 substitute extra row (`scripts/test-shafix71.py` PASS rc0);
6 listed executed PASS runs + substitute, 0 FAIL-STATE among listed.
PASS 6 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 6 = 12 listed; TOTAL 13 incl. substitute extra PASS.

FAIL harnesses (0): (none)

FAIL-STATE harnesses (0): (none)
TRANSIENT-RACE harnesses (0): (none)
ABSENT harnesses (6): scripts/test-push262.py, scripts/test-push263.py, scripts/test-devsess38.py, scripts/test-hangsynth154.py, scripts/test-assets211.py, scripts/test-status170.py

## Delta vs HEALTH202 (PASS11/ABSENT1-push262)

HEALTH202 counts: PASS: 11, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 1, TOTAL: 13. HEALTH203 counts:
PASS: 6, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 6, TOTAL: 13. PASS count 11 → 6, FAIL-STATE 0 → 0,
ABSENT 1 → 6, TOTAL 13 → 13 (both incl. 1 substitute extra PASS; composition changed, see below).
Prior shorthand verbatim (brief): PASS11/ABSENT1-push262
Full prior: PASS11/ABSENT1-push262
Full now: PASS6/ABSENT6-push262,push263,devsess38,hangsynth154,assets211,status170
Compact: PASS11/ABSENT1-push262
Compact now: PASS6/ABSENT6-push262,push263,devsess38,hangsynth154,assets211,status170

Overlap PASS→PASS both sweeps (listed slots): `test-health201.py`, `test-shafix86.py`, `test-shafix71.py` substitute extra PASS both sweeps.
PASS→ABSENT successor slots here (PASS HEALTH202 → ABSENT here): `test-hangsynth154.py` (successor of hangsynth153 PASS), `test-assets211.py` (successor of assets210 PASS), `test-status170.py` (successor of status169 PASS).
ABSENT→ABSENT: `test-push262.py` ABSENT both sweeps.
Newly listed ABSENT here: `test-push263.py`, `test-devsess38.py`.
Newly listed PASS here: `test-health202.py` (predecessor harness), `test-safety1.py`.
Successor slots PASS here: `test-release188.py` (successor of release187 PASS), `test-tmpimage220.py` (successor of tmpimage219 PASS).
Newly listed FAIL-STATE here: (none).
Not in this run list (in HEALTH202, no claim here): `test-health200.py`,
`test-push261.py`, `test-stockready40.py`, `test-stocksess38.py`,
`test-hangsynth153.py`, `test-release187.py`, `test-assets210.py`,
`test-tmpimage219.py`, `test-status169.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed; `test-safety1.py` was probe-only in HEALTH202, listed PASS here).
Probe only here: `scripts/test-health200.py` PRESENT 4490 B at prerun;
`scripts/test-push261.py` PRESENT 10577 B at prerun;
`scripts/test-stockready40.py` PRESENT 9827 B at prerun; `scripts/test-stocksess38.py` PRESENT 11973 B at prerun;
`scripts/test-hangsynth153.py` PRESENT 9788 B at prerun; `scripts/test-release187.py` PRESENT 15927 B at prerun;
`scripts/test-assets210.py` PRESENT 15869 B at prerun; `scripts/test-tmpimage219.py` PRESENT 4063 B at prerun;
`scripts/test-status169.py` PRESENT 16589 B at prerun.

In-flight state changes since HEALTH202: HEAD `c2f0b33ff3276807a9fe69e0d1c612009b6a37a1` HEALTH203 headstart/prerun/turns/endprobe (stable through sweep; actual start governs), HEAD end `c2f0b33ff3276807a9fe69e0d1c612009b6a37a1` at audit write;
STATUS170 successor slot of STATUS169 PASS HEALTH202 → ABSENT-SKIP here (script and audit ABSENT);
RELEASE188 successor slot → PASS rc0 here (script PRESENT 16031 B, audit PRESENT 30592 B);
HANGSYNTH154 successor slot → ABSENT-SKIP here (script and audit ABSENT);
ASSETS211 successor slot → ABSENT-SKIP here (script ABSENT, audit PRESENT 36280 B);
TMPIMAGE220 successor slot → PASS rc0 here (script PRESENT 3910 B, audit PRESENT 20349 B);
DEVSESS38 newly listed in-flight → ABSENT-SKIP here (script and audit ABSENT);
PUSH262 ABSENT-SKIP HEALTH202 → ABSENT-SKIP here; PUSH263 newly listed → ABSENT-SKIP here;
SHAFIX86 PASS rc0 here (same slot PASS HEALTH202); HEALTH201/HEALTH202 predecessor harnesses PASS here; SAFETY1 listed PASS here;
excluded obsolete exact4 unchanged, not run.

FAIL-STATE detail prior sweep (for delta, not this sweep): 0 FAIL-STATE HEALTH202; this sweep 0 FAIL-STATE.

## Harness

- `scripts/test-health203.py` (stdlib): asserts count tokens
  (`PASS: 6`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 6`, `TOTAL: 13`), HEAD SHAs
  (`c2f0b33ff3276807a9fe69e0d1c612009b6a37a1`,
  `0a1a50d0490fe816f3232a587f84af70e4927d56`),
  `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`, `FAIL harnesses (0): (none)`,
  `FAIL-STATE harnesses (0): (none)`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (6): scripts/test-push262.py, scripts/test-push263.py, scripts/test-devsess38.py, scripts/test-hangsynth154.py, scripts/test-assets211.py, scripts/test-status170.py`,
  `PASS11/ABSENT1-push262`, `PASS6/ABSENT6-push262,push263,devsess38,hangsynth154,assets211,status170`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `HEALTH201 status167 FAIL was TRANSIENT-RACE per SHAFIX86 rc0 now`,
  `Verdict: TRANSIENT-RACE-STOP-no-edit`,
  `ok    live status167 PASS-live rc=0 PASS=True`,
  `PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 4 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS`,
  `PASS`,
  `Traceback count: 0`,
  `ABSENT-SKIP scripts/test-push262.py absent at turn`,
  `ABSENT-SKIP scripts/test-push263.py absent at turn`,
  `ABSENT-SKIP scripts/test-devsess38.py absent at turn`,
  `ABSENT-SKIP scripts/test-hangsynth154.py absent at turn`,
  `ABSENT-SKIP scripts/test-assets211.py absent at turn`,
  `ABSENT-SKIP scripts/test-status170.py absent at turn`,
  `seed: flipped count PASS: 6->3 rejected`, `ok   seed: flipped count PASS: 6->3 rejected`, `ok   seed: flipped count PASS: 11->3 rejected`, `ok   seed: flipped count PASS: 8->3 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`,
  `STATUS170/RELEASE188/HANGSYNTH154/ASSETS211/TMPIMAGE220/DEVSESS38/PUSH262`,
  `EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status170.py`,
  `STATUS170-AUDIT.md`, `scripts/test-release188.py`, `RELEASE188-AUDIT.md`,
  `scripts/test-hangsynth154.py`, `HANGSYNTH154-AUDIT.md`,
  `scripts/test-assets211.py`, `ASSETS211-AUDIT.md`,
  `scripts/test-tmpimage220.py`, `TMPIMAGE220-AUDIT.md`,
  `scripts/test-devsess38.py`, `DEVSESS38-AUDIT.md`,
  `scripts/test-push262.py`, `PUSH262-AUDIT.md`,
  `scripts/test-push263.py`, `PUSH263-AUDIT.md`,
  `scripts/test-health202.py`, `HEALTH202-AUDIT.md`,
  `scripts/test-health201.py`, `HEALTH201-AUDIT.md`,
  `scripts/test-shafix86.py`, `SHAFIX86-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`,
  `scripts/test-health200.py`, `scripts/test-push261.py`,
  `scripts/test-stockready40.py`, `scripts/test-stocksess38.py`,
  `scripts/test-hangsynth153.py`, `scripts/test-release187.py`,
  `scripts/test-assets210.py`, `scripts/test-tmpimage219.py`,
  `scripts/test-status169.py`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health203/` with count token
  flipped (`PASS: 6` → `PASS: 3`) must FAIL rc1
  (`logs/phase-health203-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health203-test-health203.py.log`).

## Cleanup

Scratch `tmp/phase-health203/` removed at lane end, verified absent
(`logs/phase-health203-cleanup.log`).
Deliverables only: `HEALTH203-AUDIT.md`, `scripts/test-health203.py`,
`logs/phase-health203-*.log`.
