# HEALTH205-AUDIT — harness health snapshot #205 (health204, health203, push263, push264, shafix86, photorec36, hangsynth155, release190, assets213, tmpimage222, status171, safety1; 12 listed, 7 executed PASS listed, 1 executed FAIL listed, 4 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH205 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health205/`, removed at end).
Evidence: `logs/phase-health205-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) pre-existing 3673 B at endprobe, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push263 PASS rc0 with
`PASS remote-eq-HEAD remote=9e99e450a89a692f4df4c74cdd0f9071b978b7bf HEAD=9e99e450a89a692f4df4c74cdd0f9071b978b7bf COMMIT=9e99e450a89a692f4df4c74cdd0f9071b978b7bf`,
push264 ABSENT-SKIP at turn, no remote-eq-HEAD lag failure line this sweep.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH205 in-flight state: brief states in-flight
STATUS171/RELEASE190/HANGSYNTH155/ASSETS213/TMPIMAGE222/PHOTOREC36/PUSH263
(HEALTH204 HEAD end 9e99e450a89a692f4df4c74cdd0f9071b978b7bf moved post-sweep, likely PUSH263; actual start governs).
HEAD start/prerun/turns/endprobe `9e99e450a89a692f4df4c74cdd0f9071b978b7bf` (stable through sweep; actual start governs `9e99e450a89a692f4df4c74cdd0f9071b978b7bf`).

## HEAD (start/end)

- HEAD start (headstart): `9e99e450a89a692f4df4c74cdd0f9071b978b7bf`
  (`logs/phase-health205-headstart.log`, `logs/phase-health205-prerun.log`).
- HEAD prerun: `9e99e450a89a692f4df4c74cdd0f9071b978b7bf`.
- HEAD turns: all 12 listed + substitute at
  `9e99e450a89a692f4df4c74cdd0f9071b978b7bf` (HEAD-at-turn in each log; stable through sweep turns).
- HEAD endprobe: `9e99e450a89a692f4df4c74cdd0f9071b978b7bf`
  (`logs/phase-health205-endprobe.log`, `logs/phase-health205-endprobe-stat.log`; stable through sweep).
- HEAD end: `9e99e450a89a692f4df4c74cdd0f9071b978b7bf` at audit write (actual end governs in
  `logs/phase-health205-seed.log`, `logs/phase-health205-cleanup.log`, `logs/phase-health205-test-health205.py.log`).
- HEALTH204 HEAD start/end `c2f0b33ff3276807a9fe69e0d1c612009b6a37a1` in its audit; brief HEALTH204 HEAD end `9e99e450a89a692f4df4c74cdd0f9071b978b7bf` moved post-sweep, likely PUSH263. Actual HEALTH205 start governs `9e99e450a89a692f4df4c74cdd0f9071b978b7bf` quoted for delta history.
- ABSENT-SKIP: 4 at turn — `scripts/test-push264.py`, `scripts/test-hangsynth155.py`, `scripts/test-assets213.py`, `scripts/test-status171.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health205-test-shafix71-substitute.log`).
  `scripts/test-health204.py` PRESENT 4322 B at prerun/turn/endprobe; `HEALTH204-AUDIT.md` PRESENT 20510 B at prerun/endprobe;
  `scripts/test-health203.py` PRESENT 4409 B at prerun/turn/endprobe; `HEALTH203-AUDIT.md` PRESENT 20385 B at prerun/endprobe;
  `scripts/test-push263.py` PRESENT 10514 B at prerun/turn/endprobe; `PUSH263-AUDIT.md` PRESENT 4163 B at prerun/endprobe;
  `scripts/test-push264.py` ABSENT at prerun/turn/endprobe; `PUSH264-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix86.py` PRESENT 3220 B at prerun/turn/endprobe; `SHAFIX86-AUDIT.md` PRESENT 3434 B at prerun/endprobe;
  `scripts/test-photorec36.py` PRESENT 7600 B at prerun/turn/endprobe; `PHOTOREC36-AUDIT.md` PRESENT 12692 B at prerun/endprobe;
  `scripts/test-hangsynth155.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH155-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-release190.py` PRESENT 16023 B at prerun/turn/endprobe; `RELEASE190-AUDIT.md` PRESENT 30344 B at prerun/endprobe;
  `scripts/test-assets213.py` ABSENT at prerun/turn, PRESENT 13414 B at endprobe; `ASSETS213-AUDIT.md` ABSENT at prerun, PRESENT 28624 B at endprobe;
  `scripts/test-tmpimage222.py` PRESENT 4098 B at prerun/turn/endprobe; `TMPIMAGE222-AUDIT.md` PRESENT 20450 B at prerun/endprobe;
  `scripts/test-status171.py` ABSENT at prerun/turn/endprobe; `STATUS171-AUDIT.md` ABSENT at prerun, PRESENT 49212 B at endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/turn/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe;
  `scripts/test-shafix71.py` PRESENT 2853 B at prerun/turn/endprobe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe.

## Results (13 table rows: 12 listed, 4 ABSENT-SKIP at turn, 1 substitute extra; 7 executed listed runs PASS + 1 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health204.py | 0 | (none) | logs/phase-health205-test-health204.py.log |
 | scripts/test-health203.py | 0 | (none) | logs/phase-health205-test-health203.py.log |
 | scripts/test-push263.py | 0 | (none) | logs/phase-health205-test-push263.py.log |
 | scripts/test-push264.py | ABSENT-SKIP | (none) | logs/phase-health205-test-push264.py.log |
 | scripts/test-shafix86.py | 0 | (none) | logs/phase-health205-test-shafix86.py.log |
 | scripts/test-photorec36.py | 0 | (none) | logs/phase-health205-test-photorec36.py.log |
 | scripts/test-hangsynth155.py | ABSENT-SKIP | (none) | logs/phase-health205-test-hangsynth155.py.log |
 | scripts/test-release190.py | 1 | FAIL  token 'RELEASE187' present | logs/phase-health205-test-release190.py.log |
 | scripts/test-assets213.py | ABSENT-SKIP | (none) | logs/phase-health205-test-assets213.py.log |
 | scripts/test-tmpimage222.py | 0 | (none) | logs/phase-health205-test-tmpimage222.py.log |
 | scripts/test-status171.py | ABSENT-SKIP | (none) | logs/phase-health205-test-status171.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health205-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health205-test-shafix71-substitute.log |

Per-log overall lines: health204 `PASS`;
health203 `PASS`;
push263 `OVERALL PASS (0 fail)`;
push264 `ABSENT-SKIP scripts/test-push264.py absent at turn`;
shafix86 `PASS`;
photorec36 `OVERALL PASS`;
hangsynth155 `ABSENT-SKIP scripts/test-hangsynth155.py absent at turn`;
release190 `RESULT FAIL: 1 checks failed`;
assets213 `ABSENT-SKIP scripts/test-assets213.py absent at turn`;
tmpimage222 `PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 4 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`;
status171 `ABSENT-SKIP scripts/test-status171.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push remote-eq-HEAD line this sweep: `PASS remote-eq-HEAD remote=9e99e450a89a692f4df4c74cdd0f9071b978b7bf HEAD=9e99e450a89a692f4df4c74cdd0f9071b978b7bf COMMIT=9e99e450a89a692f4df4c74cdd0f9071b978b7bf` (push264 ABSENT-SKIP; class definition verbatim above).

FAIL classification:

- FAIL-STATE: 1 — `scripts/test-release190.py` rc1 one run, no retry.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push263 PASS remote-eq-HEAD, push264 ABSENT-SKIP).
- ENV: 0 (no rc 124/timeout), one executed run each, FAIL not retried.
- ABSENT: 4 — `scripts/test-push264.py`, `scripts/test-hangsynth155.py`, `scripts/test-assets213.py`, `scripts/test-status171.py` absent at turn.
- `scripts/test-health204.py` — PASS rc0: script PRESENT 4322 B; `HEALTH204-AUDIT.md` PRESENT 20510 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 9->3 rejected`.
- `scripts/test-health203.py` — PASS rc0: script PRESENT 4409 B; `HEALTH203-AUDIT.md` PRESENT 20385 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 6->3 rejected`.
- `scripts/test-push263.py` — PASS rc0: script PRESENT 10514 B; `PUSH263-AUDIT.md` PRESENT 4163 B; overall `OVERALL PASS (0 fail)`; remote line `PASS remote-eq-HEAD remote=9e99e450a89a692f4df4c74cdd0f9071b978b7bf`.
- `scripts/test-push264.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH264-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix86.py` — PASS rc0: script PRESENT 3220 B; `SHAFIX86-AUDIT.md` PRESENT 3434 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live line `ok    live status167 PASS-live rc=0 PASS=True`; verdict verbatim `Verdict: TRANSIENT-RACE-STOP-no-edit`. HEALTH201 status167 FAIL was TRANSIENT-RACE per SHAFIX86 rc0 now.
- `scripts/test-photorec36.py` — PASS rc0: script PRESENT 7600 B; `PHOTOREC36-AUDIT.md` PRESENT 12692 B; overall `RESULT passes=92 fails=0 scratch_absent=True` + `OVERALL PASS`.
- `scripts/test-hangsynth155.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `HANGSYNTH155-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-release190.py` — FAIL-STATE rc1: script PRESENT 16023 B; `RELEASE190-AUDIT.md` PRESENT 30344 B; fail verbatim `FAIL  token 'RELEASE187' present`; overall `RESULT FAIL: 1 checks failed`. No retry.
- `scripts/test-assets213.py` — ABSENT-SKIP: script ABSENT at prerun/turn, PRESENT 13414 B at endprobe; `ASSETS213-AUDIT.md` ABSENT at prerun, PRESENT 28624 B at endprobe.
- `scripts/test-tmpimage222.py` — PASS rc0: script PRESENT 4098 B; `TMPIMAGE222-AUDIT.md` PRESENT 20450 B; overall `PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 4 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status171.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `STATUS171-AUDIT.md` ABSENT at prerun, PRESENT 49212 B at endprobe.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; overall `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name pre-existing 3673 B at endprobe, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS171 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status171.py` ABSENT at prerun/turn/endprobe; `STATUS171-AUDIT.md` ABSENT at prerun, PRESENT 49212 B at endprobe.
- RELEASE190 — in flight per brief, listed here FAIL-STATE rc1:
  `scripts/test-release190.py` PRESENT 16023 B at prerun/turn/endprobe; `RELEASE190-AUDIT.md` PRESENT 30344 B at prerun/endprobe; fail `FAIL  token 'RELEASE187' present`.
- HANGSYNTH155 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth155.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH155-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS213 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets213.py` ABSENT at prerun/turn, PRESENT 13414 B at endprobe; `ASSETS213-AUDIT.md` ABSENT at prerun, PRESENT 28624 B at endprobe.
- TMPIMAGE222 — in flight per brief, listed here PASS rc0:
  `scripts/test-tmpimage222.py` PRESENT 4098 B at prerun/turn/endprobe; `TMPIMAGE222-AUDIT.md` PRESENT 20450 B at prerun/endprobe.
- PHOTOREC36 — in flight per brief, listed here PASS rc0:
  `scripts/test-photorec36.py` PRESENT 7600 B at prerun/turn/endprobe; `PHOTOREC36-AUDIT.md` PRESENT 12692 B at prerun/endprobe.
- PUSH263 — in flight per brief, listed here PASS rc0:
  `scripts/test-push263.py` PRESENT 10514 B at prerun/turn/endprobe; `PUSH263-AUDIT.md` PRESENT 4163 B at prerun/endprobe.
  PUSH264 newly listed here also ABSENT-SKIP (script and audit ABSENT at prerun/turn/endprobe).

In-flight set per brief: STATUS171/RELEASE190/HANGSYNTH155/ASSETS213/TMPIMAGE222/PHOTOREC36/PUSH263 — state above each (HEALTH204 HEAD end 9e99e450a89a692f4df4c74cdd0f9071b978b7bf moved post-sweep, likely PUSH263; actual start governs `9e99e450a89a692f4df4c74cdd0f9071b978b7bf` headstart/prerun/turns/endprobe).

## Summary counts

- PASS: 7
- FAIL-STATE: 1
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 4
- TOTAL: 13

TOTAL 13 = 12 listed (7 present executed PASS, 1 present executed FAIL-STATE, 0 TRANSIENT-RACE, 4 ABSENT-SKIP at turn, 0 other)
+ 1 substitute extra row (`scripts/test-shafix71.py` PASS rc0);
7 listed executed PASS runs + substitute, 1 FAIL-STATE among listed.
PASS 7 + FAIL-STATE 1 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 4 = 12 listed; TOTAL 13 incl. substitute extra PASS.

FAIL harnesses (1): scripts/test-release190.py
FAIL-STATE harnesses (1): scripts/test-release190.py
TRANSIENT-RACE harnesses (0): (none)
ABSENT harnesses (4): scripts/test-push264.py, scripts/test-hangsynth155.py, scripts/test-assets213.py, scripts/test-status171.py

## Delta vs HEALTH204 (PASS9/ABSENT3)

HEALTH204 counts: PASS: 9, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 3, TOTAL: 13. HEALTH205 counts:
PASS: 7, FAIL-STATE: 1, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 4, TOTAL: 13. PASS count 9 → 7, FAIL-STATE 0 → 1,
ABSENT 3 → 4, TOTAL 13 → 13 (both incl. 1 substitute extra PASS; composition changed, see below).
Prior shorthand verbatim (brief): PASS9/ABSENT3
Full prior: PASS9/ABSENT3-push263,push264,assets212
Full now: PASS7/ABSENT4-push264,hangsynth155,assets213,status171
Compact: PASS9/ABSENT3-push263,push264,assets212
Compact now: PASS7/ABSENT4-push264,hangsynth155,assets213,status171

Overlap PASS→PASS both sweeps (listed slots): `test-health203.py`, `test-shafix86.py`, `test-safety1.py`, `test-shafix71.py` substitute extra PASS both sweeps.
ABSENT→PASS here: `test-push263.py` (ABSENT HEALTH204 → PASS rc0 here).
ABSENT→ABSENT: `test-push264.py` ABSENT both sweeps.
Successor slots ABSENT here: `test-assets213.py` (successor of assets212 ABSENT HEALTH204), `test-status171.py` (successor of status170 PASS HEALTH204), `test-hangsynth155.py` (successor of hangsynth154 PASS HEALTH204).
Newly listed PASS here: `test-health204.py` (predecessor harness), `test-photorec36.py`.
Successor slots PASS here: `test-tmpimage222.py` (successor of tmpimage221 PASS).
Successor FAIL here: `test-release190.py` (successor of release189 PASS HEALTH204 → FAIL-STATE rc1 here, `FAIL  token 'RELEASE187' present`).
Newly listed FAIL-STATE here: `test-release190.py`.
Not in this run list (in HEALTH204, no claim here): `test-health202.py`,
`test-devsess38.py`, `test-hangsynth154.py`, `test-release189.py`, `test-assets212.py`,
`test-tmpimage221.py`, `test-status170.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).

In-flight state changes since HEALTH204: HEAD `c2f0b33ff3276807a9fe69e0d1c612009b6a37a1` HEALTH204 headstart/prerun/turns/endprobe → HEALTH205 start/end `9e99e450a89a692f4df4c74cdd0f9071b978b7bf` (moved post-sweep likely PUSH263, stable through HEALTH205 sweep; actual start governs), HEAD end `9e99e450a89a692f4df4c74cdd0f9071b978b7bf` at audit write;
STATUS171 successor slot → ABSENT-SKIP here (script ABSENT, audit PRESENT 49212 B at endprobe);
RELEASE190 successor slot → FAIL-STATE rc1 here (script PRESENT 16023 B, audit PRESENT 30344 B);
HANGSYNTH155 successor slot → ABSENT-SKIP here (script ABSENT, audit ABSENT);
ASSETS213 successor slot → ABSENT-SKIP here (script PRESENT 13414 B at endprobe, audit PRESENT 28624 B at endprobe);
TMPIMAGE222 successor slot → PASS rc0 here (script PRESENT 4098 B, audit PRESENT 20450 B);
PHOTOREC36 newly listed → PASS rc0 here (script PRESENT 7600 B, audit PRESENT 12692 B);
PUSH263 ABSENT-SKIP HEALTH204 → PASS rc0 here; PUSH264 ABSENT-SKIP both sweeps;
SHAFIX86 PASS rc0 here (same slot PASS HEALTH204); HEALTH203/HEALTH204 predecessor harnesses PASS here; SAFETY1 PASS here;
excluded obsolete exact4 unchanged, not run.

FAIL-STATE detail prior sweep (for delta, not this sweep): 0 FAIL-STATE HEALTH204; this sweep 1 FAIL-STATE (`scripts/test-release190.py` rc1, `FAIL  token 'RELEASE187' present`, `RESULT FAIL: 1 checks failed`).

## Harness

- `scripts/test-health205.py` (stdlib): asserts count tokens
  (`PASS: 7`, `FAIL-STATE: 1`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 4`, `TOTAL: 13`), HEAD SHA
  (`9e99e450a89a692f4df4c74cdd0f9071b978b7bf`),
  `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (1): scripts/test-release190.py`,
  `FAIL-STATE harnesses (1): scripts/test-release190.py`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (4): scripts/test-push264.py, scripts/test-hangsynth155.py, scripts/test-assets213.py, scripts/test-status171.py`,
  `PASS9/ABSENT3-push263,push264,assets212`, `PASS7/ABSENT4-push264,hangsynth155,assets213,status171`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `HEALTH201 status167 FAIL was TRANSIENT-RACE per SHAFIX86 rc0 now`,
  `Verdict: TRANSIENT-RACE-STOP-no-edit`,
  `ok    live status167 PASS-live rc=0 PASS=True`,
  `PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 4 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT passes=92 fails=0 scratch_absent=True`,
  `OVERALL PASS (0 fail)`,
  `RESULT FAIL: 1 checks failed`,
  `FAIL  token 'RELEASE187' present`,
  `RESULT PASS`,
  `PASS`,
  `Traceback count: 0`,
  `ABSENT-SKIP scripts/test-push264.py absent at turn`,
  `ABSENT-SKIP scripts/test-hangsynth155.py absent at turn`,
  `ABSENT-SKIP scripts/test-assets213.py absent at turn`,
  `ABSENT-SKIP scripts/test-status171.py absent at turn`,
  `seed: flipped count PASS: 7->3 rejected`, `ok   seed: flipped count PASS: 7->3 rejected`, `ok   seed: flipped count PASS: 9->3 rejected`, `ok   seed: flipped count PASS: 6->3 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`,
  `STATUS171/RELEASE190/HANGSYNTH155/ASSETS213/TMPIMAGE222/PHOTOREC36/PUSH263`,
  `EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status171.py`,
  `STATUS171-AUDIT.md`, `scripts/test-release190.py`, `RELEASE190-AUDIT.md`,
  `scripts/test-hangsynth155.py`, `HANGSYNTH155-AUDIT.md`,
  `scripts/test-assets213.py`, `ASSETS213-AUDIT.md`,
  `scripts/test-tmpimage222.py`, `TMPIMAGE222-AUDIT.md`,
  `scripts/test-photorec36.py`, `PHOTOREC36-AUDIT.md`,
  `scripts/test-push263.py`, `PUSH263-AUDIT.md`,
  `scripts/test-push264.py`, `PUSH264-AUDIT.md`,
  `scripts/test-health204.py`, `HEALTH204-AUDIT.md`,
  `scripts/test-health203.py`, `HEALTH203-AUDIT.md`,
  `scripts/test-shafix86.py`, `SHAFIX86-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health205/` with count token
  flipped (`PASS: 7` → `PASS: 3`) must FAIL rc1
  (`logs/phase-health205-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health205-test-health205.py.log`).

## Cleanup

Scratch `tmp/phase-health205/` removed at lane end, verified absent
(`logs/phase-health205-cleanup.log`).
Deliverables only: `HEALTH205-AUDIT.md`, `scripts/test-health205.py`,
`logs/phase-health205-*.log`.
