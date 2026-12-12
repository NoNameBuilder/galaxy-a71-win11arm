# HEALTH206-AUDIT — harness health snapshot #206 (health205, health204, push265, push266, shafix87, stocksess39, hangsynth156, release191, assets215, tmpimage224, status172, safety1; 12 listed, 7 executed PASS listed, 0 executed FAIL listed, 5 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH206 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health206/`, removed at end).
Evidence: `logs/phase-health206-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) pre-existing 3673 B at endprobe, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push265 ABSENT-SKIP at turn,
push266 ABSENT-SKIP at turn, no remote-eq-HEAD lag failure line this sweep.
TRANSIENT-RACE count 0 this sweep.
Historical token from HEALTH205 sweep: `PASS remote-eq-HEAD remote=9e99e450a89a692f4df4c74cdd0f9071b978b7bf HEAD=9e99e450a89a692f4df4c74cdd0f9071b978b7bf COMMIT=9e99e450a89a692f4df4c74cdd0f9071b978b7bf` (push263 PASS then; no push harness executed here).

NOTE HEALTH206 in-flight state: brief states in-flight
STATUS172/RELEASE191/HANGSYNTH156/ASSETS215/TMPIMAGE224/STOCKSESS39/PUSH265
(HEALTH205 release190 FAIL was TRANSIENT-RACE per SHAFIX87 rc0 now; HEAD f84f38cf356fcb10d8dc0ec121b129b1e02f12b5 PUSH264; actual start governs).
HEAD start/prerun/turns/endprobe `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5` (stable through sweep; actual start governs `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5`).

## HEAD (start/end)

- HEAD start (headstart): `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5`
  (`logs/phase-health206-headstart.log`, `logs/phase-health206-prerun.log`).
- HEAD prerun: `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5`.
- HEAD turns: all 12 listed + substitute at
  `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5` (HEAD-at-turn in each log; stable through sweep turns).
- HEAD endprobe: `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5`
  (`logs/phase-health206-endprobe.log`, `logs/phase-health206-endprobe-stat.log`; stable through sweep).
- HEAD end: `feb60d108e2e7c20cf703b6fd4b6ed97dd92158b` at audit write (moved post-endprobe, likely PUSH264 commit landing; actual end governs in
  `logs/phase-health206-seed.log`, `logs/phase-health206-cleanup.log`, `logs/phase-health206-test-health206.py.log`).
- HEALTH205 HEAD start/end `9e99e450a89a692f4df4c74cdd0f9071b978b7bf` in its audit; brief HEAD `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5` PUSH264. Actual HEALTH206 start governs `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5` quoted for delta history.
- ABSENT-SKIP: 5 at turn — `scripts/test-push265.py`, `scripts/test-push266.py`, `scripts/test-hangsynth156.py`, `scripts/test-assets215.py`, `scripts/test-status172.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health206-test-shafix71-substitute.log`).
  `scripts/test-health205.py` PRESENT 4206 B at prerun/turn/endprobe; `HEALTH205-AUDIT.md` PRESENT 20108 B at prerun/endprobe;
  `scripts/test-health204.py` PRESENT 4322 B at prerun/turn/endprobe; `HEALTH204-AUDIT.md` PRESENT 20510 B at prerun/endprobe;
  `scripts/test-push265.py` ABSENT at prerun/turn/endprobe; `PUSH265-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-push266.py` ABSENT at prerun/turn/endprobe; `PUSH266-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix87.py` PRESENT 3338 B at prerun/turn/endprobe; `SHAFIX87-AUDIT.md` PRESENT 4188 B at prerun/endprobe;
  `scripts/test-stocksess39.py` PRESENT 10401 B at prerun/turn/endprobe (ABSENT at first probe, PRESENT by prerun); `STOCKSESS39-AUDIT.md` PRESENT 13232 B at prerun/endprobe;
  `scripts/test-hangsynth156.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH156-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-release191.py` PRESENT 15818 B at prerun/turn/endprobe; `RELEASE191-AUDIT.md` PRESENT 30079 B at prerun/endprobe;
  `scripts/test-assets215.py` ABSENT at prerun/turn/endprobe; `ASSETS215-AUDIT.md` ABSENT at prerun, PRESENT 31244 B at endprobe;
  `scripts/test-tmpimage224.py` ABSENT at prerun, PRESENT 4259 B at turn/endprobe; `TMPIMAGE224-AUDIT.md` PRESENT 21027 B at prerun/endprobe;
  `scripts/test-status172.py` ABSENT at prerun/turn/endprobe; `STATUS172-AUDIT.md` PRESENT 48123 B at prerun/endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/turn/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe;
  `scripts/test-shafix71.py` PRESENT 2853 B at prerun/turn/endprobe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe.
  `PUSH264-AUDIT.md` PRESENT 4155 B at prerun/endprobe (HEAD PUSH264 context).

## Results (13 table rows: 12 listed, 5 ABSENT-SKIP at turn, 1 substitute extra; 7 executed listed runs PASS + 0 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health205.py | 0 | (none) | logs/phase-health206-test-health205.py.log |
 | scripts/test-health204.py | 0 | (none) | logs/phase-health206-test-health204.py.log |
 | scripts/test-push265.py | ABSENT-SKIP | (none) | logs/phase-health206-test-push265.py.log |
 | scripts/test-push266.py | ABSENT-SKIP | (none) | logs/phase-health206-test-push266.py.log |
 | scripts/test-shafix87.py | 0 | (none) | logs/phase-health206-test-shafix87.py.log |
 | scripts/test-stocksess39.py | 0 | (none) | logs/phase-health206-test-stocksess39.py.log |
 | scripts/test-hangsynth156.py | ABSENT-SKIP | (none) | logs/phase-health206-test-hangsynth156.py.log |
 | scripts/test-release191.py | 0 | (none) | logs/phase-health206-test-release191.py.log |
 | scripts/test-assets215.py | ABSENT-SKIP | (none) | logs/phase-health206-test-assets215.py.log |
 | scripts/test-tmpimage224.py | 0 | (none) | logs/phase-health206-test-tmpimage224.py.log |
 | scripts/test-status172.py | ABSENT-SKIP | (none) | logs/phase-health206-test-status172.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health206-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health206-test-shafix71-substitute.log |

Per-log overall lines: health205 `PASS`;
health204 `PASS`;
push265 `ABSENT-SKIP scripts/test-push265.py absent at turn`;
push266 `ABSENT-SKIP scripts/test-push266.py absent at turn`;
shafix87 `PASS`;
stocksess39 `PASS`;
hangsynth156 `ABSENT-SKIP scripts/test-hangsynth156.py absent at turn`;
release191 `RESULT PASS`;
assets215 `ABSENT-SKIP scripts/test-assets215.py absent at turn`;
tmpimage224 `PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`;
status172 `ABSENT-SKIP scripts/test-status172.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push remote-eq-HEAD line this sweep: (none executed — push265/push266 ABSENT-SKIP; class definition verbatim above; historical HEALTH205 token `PASS remote-eq-HEAD remote=9e99e450a89a692f4df4c74cdd0f9071b978b7bf` quoted above).

FAIL classification:

- FAIL-STATE: 0 — none.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push265/push266 ABSENT-SKIP).
- ENV: 0 (no rc 124/timeout), one executed run each, FAIL not retried.
- ABSENT: 5 — `scripts/test-push265.py`, `scripts/test-push266.py`, `scripts/test-hangsynth156.py`, `scripts/test-assets215.py`, `scripts/test-status172.py` absent at turn.
- `scripts/test-health205.py` — PASS rc0: script PRESENT 4206 B; `HEALTH205-AUDIT.md` PRESENT 20108 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 7->3 rejected`.
- `scripts/test-health204.py` — PASS rc0: script PRESENT 4322 B; `HEALTH204-AUDIT.md` PRESENT 20510 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 9->3 rejected`.
- `scripts/test-push265.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH265-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-push266.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH266-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix87.py` — PASS rc0: script PRESENT 3338 B; `SHAFIX87-AUDIT.md` PRESENT 4188 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live line `ok    live release190 PASS-live rc=0 PASS=True`; verdict verbatim `Verdict: TRANSIENT-RACE-STOP-no-edit`. HEALTH205 release190 FAIL was TRANSIENT-RACE per SHAFIX87 rc0 now.
- `scripts/test-stocksess39.py` — PASS rc0: script PRESENT 10401 B at prerun/turn/endprobe; `STOCKSESS39-AUDIT.md` PRESENT 13232 B at prerun/endprobe; overall `PASS`.
- `scripts/test-hangsynth156.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `HANGSYNTH156-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-release191.py` — PASS rc0: script PRESENT 15818 B; `RELEASE191-AUDIT.md` PRESENT 30079 B; overall `RESULT PASS`. Successor of release190 FAIL-STATE HEALTH205.
- `scripts/test-assets215.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `ASSETS215-AUDIT.md` ABSENT at prerun, PRESENT 31244 B at endprobe.
- `scripts/test-tmpimage224.py` — PASS rc0: script ABSENT at prerun, PRESENT 4259 B at turn/endprobe; `TMPIMAGE224-AUDIT.md` PRESENT 21027 B at prerun/endprobe; overall `PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status172.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `STATUS172-AUDIT.md` PRESENT 48123 B at prerun/endprobe.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; overall `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name pre-existing 3673 B at endprobe, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS172 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status172.py` ABSENT at prerun/turn/endprobe; `STATUS172-AUDIT.md` PRESENT 48123 B at prerun/endprobe.
- RELEASE191 — in flight per brief, listed here PASS rc0:
  `scripts/test-release191.py` PRESENT 15818 B at prerun/turn/endprobe; `RELEASE191-AUDIT.md` PRESENT 30079 B at prerun/endprobe.
- HANGSYNTH156 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth156.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH156-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS215 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets215.py` ABSENT at prerun/turn/endprobe; `ASSETS215-AUDIT.md` ABSENT at prerun, PRESENT 31244 B at endprobe.
- TMPIMAGE224 — in flight per brief, listed here PASS rc0:
  `scripts/test-tmpimage224.py` ABSENT at prerun, PRESENT 4259 B at turn/endprobe; `TMPIMAGE224-AUDIT.md` PRESENT 21027 B at prerun/endprobe.
- STOCKSESS39 — in flight per brief, listed here PASS rc0:
  `scripts/test-stocksess39.py` PRESENT 10401 B at prerun/turn/endprobe; `STOCKSESS39-AUDIT.md` PRESENT 13232 B at prerun/endprobe.
- PUSH265 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push265.py` ABSENT at prerun/turn/endprobe; `PUSH265-AUDIT.md` ABSENT at prerun/endprobe.
  PUSH266 newly listed here also ABSENT-SKIP (script and audit ABSENT at prerun/turn/endprobe).

In-flight set per brief: STATUS172/RELEASE191/HANGSYNTH156/ASSETS215/TMPIMAGE224/STOCKSESS39/PUSH265 — state above each (HEALTH205 release190 FAIL was TRANSIENT-RACE per SHAFIX87 rc0 now; HEAD f84f38cf356fcb10d8dc0ec121b129b1e02f12b5 PUSH264; actual start governs `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5` headstart/prerun/turns/endprobe).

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
ABSENT harnesses (5): scripts/test-push265.py, scripts/test-push266.py, scripts/test-hangsynth156.py, scripts/test-assets215.py, scripts/test-status172.py

## Delta vs HEALTH205 (PASS7 FAIL-STATE1 release190 ABSENT4)

HEALTH205 counts: PASS: 7, FAIL-STATE: 1, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 4, TOTAL: 13. HEALTH206 counts:
PASS: 7, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 5, TOTAL: 13. PASS count 7 → 7, FAIL-STATE 1 → 0,
ABSENT 4 → 5, TOTAL 13 → 13 (both incl. 1 substitute extra PASS; composition changed, see below).
Prior shorthand verbatim (brief): PASS7 FAIL-STATE1 release190 ABSENT4
Full prior: PASS7/ABSENT4-push264,hangsynth155,assets213,status171
Full now: PASS7/ABSENT5-push265,push266,hangsynth156,assets215,status172
Compact: PASS7/ABSENT4-push264,hangsynth155,assets213,status171
Compact now: PASS7/ABSENT5-push265,push266,hangsynth156,assets215,status172

Overlap PASS→PASS both sweeps (listed slots): `test-health204.py`, `test-safety1.py`, `test-shafix71.py` substitute extra PASS both sweeps.
FAIL→PASS successor: `test-release191.py` (successor of release190 FAIL-STATE HEALTH204/HEALTH205-slot → PASS rc0 here; release190 itself PASS-live per SHAFIX87).
ABSENT→ABSENT successor slots: `test-hangsynth156.py` (successor of hangsynth155 ABSENT), `test-assets215.py` (successor of assets213 ABSENT), `test-status172.py` (successor of status171 ABSENT).
Successor slots PASS here: `test-shafix87.py` (successor of shafix86 PASS), `test-tmpimage224.py` (successor of tmpimage222 PASS).
Newly listed PASS here: `test-health205.py` (predecessor harness), `test-stocksess39.py`.
Newly listed ABSENT here: `test-push265.py`, `test-push266.py` (push264 ABSENT HEALTH205 → push265 ABSENT here).
Not in this run list (in HEALTH205, no claim here): `test-health203.py`,
`test-push263.py`, `test-push264.py`, `test-shafix86.py`, `test-photorec36.py`,
`test-hangsynth155.py`, `test-release190.py`, `test-assets213.py`,
`test-tmpimage222.py`, `test-status171.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).

In-flight state changes since HEALTH205: HEAD `9e99e450a89a692f4df4c74cdd0f9071b978b7bf` HEALTH205 headstart/prerun/turns/endprobe → HEALTH206 start/end `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5` (moved post-sweep PUSH264, stable through HEALTH206 sweep; actual start governs), HEAD end `feb60d108e2e7c20cf703b6fd4b6ed97dd92158b` at audit write (moved post-endprobe from `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5`);
STATUS172 successor slot → ABSENT-SKIP here (script ABSENT, audit PRESENT 48123 B);
RELEASE191 successor slot → PASS rc0 here (script PRESENT 15818 B, audit PRESENT 30079 B);
HANGSYNTH156 successor slot → ABSENT-SKIP here (script ABSENT, audit ABSENT);
ASSETS215 successor slot → ABSENT-SKIP here (script ABSENT, audit PRESENT 31244 B at endprobe);
TMPIMAGE224 successor slot → PASS rc0 here (script PRESENT 4259 B at turn/endprobe, audit PRESENT 21027 B);
STOCKSESS39 newly listed → PASS rc0 here (script PRESENT 10401 B, audit PRESENT 13232 B);
PUSH265 successor slot → ABSENT-SKIP here; PUSH266 ABSENT-SKIP here;
SHAFIX87 PASS rc0 here (successor slot PASS HEALTH205); HEALTH204/HEALTH205 predecessor harnesses PASS here; SAFETY1 PASS here;
excluded obsolete exact4 unchanged, not run.

FAIL-STATE detail prior sweep (for delta, not this sweep): 1 FAIL-STATE HEALTH205 (`scripts/test-release190.py` rc1, `FAIL  token 'RELEASE187' present`); this sweep 0 FAIL-STATE.

## Harness

- `scripts/test-health206.py` (stdlib): asserts count tokens
  (`PASS: 7`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 5`, `TOTAL: 13`), HEAD SHA
  (`f84f38cf356fcb10d8dc0ec121b129b1e02f12b5`),
  `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `FAIL-STATE harnesses (0): (none)`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (5): scripts/test-push265.py, scripts/test-push266.py, scripts/test-hangsynth156.py, scripts/test-assets215.py, scripts/test-status172.py`,
  `PASS7/ABSENT4-push264,hangsynth155,assets213,status171`, `PASS7/ABSENT5-push265,push266,hangsynth156,assets215,status172`,
  `PASS7 FAIL-STATE1 release190 ABSENT4`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `HEALTH205 release190 FAIL was TRANSIENT-RACE per SHAFIX87 rc0 now`,
  `Verdict: TRANSIENT-RACE-STOP-no-edit`,
  `ok    live release190 PASS-live rc=0 PASS=True`,
  `PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS`,
  `OVERALL PASS (0 fail)`,
  `PASS remote-eq-HEAD remote=9e99e450a89a692f4df4c74cdd0f9071b978b7bf`,
  `FAIL  token 'RELEASE187' present`,
  `PASS`,
  `Traceback count: 0`,
  `ABSENT-SKIP scripts/test-push265.py absent at turn`,
  `ABSENT-SKIP scripts/test-push266.py absent at turn`,
  `ABSENT-SKIP scripts/test-hangsynth156.py absent at turn`,
  `ABSENT-SKIP scripts/test-assets215.py absent at turn`,
  `ABSENT-SKIP scripts/test-status172.py absent at turn`,
  `seed: flipped count PASS: 7->3 rejected`, `ok   seed: flipped count PASS: 7->3 rejected`, `ok   seed: flipped count PASS: 9->3 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`,
  `STATUS172/RELEASE191/HANGSYNTH156/ASSETS215/TMPIMAGE224/STOCKSESS39/PUSH265`,
  `EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status172.py`,
  `STATUS172-AUDIT.md`, `scripts/test-release191.py`, `RELEASE191-AUDIT.md`,
  `scripts/test-hangsynth156.py`, `HANGSYNTH156-AUDIT.md`,
  `scripts/test-assets215.py`, `ASSETS215-AUDIT.md`,
  `scripts/test-tmpimage224.py`, `TMPIMAGE224-AUDIT.md`,
  `scripts/test-stocksess39.py`, `STOCKSESS39-AUDIT.md`,
  `scripts/test-push265.py`, `PUSH265-AUDIT.md`,
  `scripts/test-push266.py`, `PUSH266-AUDIT.md`,
  `scripts/test-health205.py`, `HEALTH205-AUDIT.md`,
  `scripts/test-health204.py`, `HEALTH204-AUDIT.md`,
  `scripts/test-shafix87.py`, `SHAFIX87-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health206/` with count token
  flipped (`PASS: 7` → `PASS: 3`) must FAIL rc1
  (`logs/phase-health206-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health206-test-health206.py.log`).

## Cleanup

Scratch `tmp/phase-health206/` removed at lane end, verified absent
(`logs/phase-health206-cleanup.log`).
Deliverables only: `HEALTH206-AUDIT.md`, `scripts/test-health206.py`,
`logs/phase-health206-*.log`.
