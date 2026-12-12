# HEALTH207-AUDIT — harness health snapshot #207 (health206, health205, push265, push266, shafix87, pitgate36, hangsynth156, release192, assets216, tmpimage225, status173, safety1; 12 listed, 6 executed PASS listed, 0 executed FAIL listed, 6 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH207 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health207/`, removed at end).
Evidence: `logs/phase-health207-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) pre-existing 3673 B at endprobe, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push265 PASS rc0 with exact
remote-eq-HEAD equality, push266 ABSENT-SKIP at turn, no remote-eq-HEAD lag failure line this sweep.
TRANSIENT-RACE count 0 this sweep.
Actual this sweep: `PASS remote-eq-HEAD remote=feb60d108e2e7c20cf703b6fd4b6ed97dd92158b HEAD=feb60d108e2e7c20cf703b6fd4b6ed97dd92158b COMMIT=feb60d108e2e7c20cf703b6fd4b6ed97dd92158b` (push265 PASS rc0; remote=HEAD=COMMIT exact, no lag).

NOTE HEALTH207 in-flight state: brief states in-flight
STATUS173/RELEASE192/HANGSYNTH156/ASSETS216/TMPIMAGE225/PITGATE36/PUSH265
(HEALTH206 HEAD end feb60d108e2e7c20cf703b6fd4b6ed97dd92158b moved post-endprobe, likely PUSH265; actual start governs).
HEAD start/prerun/turns/endprobe `feb60d108e2e7c20cf703b6fd4b6ed97dd92158b` (stable through sweep; actual start governs `feb60d108e2e7c20cf703b6fd4b6ed97dd92158b`).

## HEAD (start/end)

- HEAD start (headstart): `feb60d108e2e7c20cf703b6fd4b6ed97dd92158b`
  (`logs/phase-health207-headstart.log`, `logs/phase-health207-prerun.log`).
- HEAD prerun: `feb60d108e2e7c20cf703b6fd4b6ed97dd92158b`.
- HEAD turns: all 12 listed + substitute at
  `feb60d108e2e7c20cf703b6fd4b6ed97dd92158b` (HEAD-at-turn in each log; stable through sweep turns).
- HEAD endprobe: `feb60d108e2e7c20cf703b6fd4b6ed97dd92158b`
  (`logs/phase-health207-endprobe.log`, `logs/phase-health207-endprobe-stat.log`; stable through sweep).
- HEAD end: see `logs/phase-health207-seed.log`, `logs/phase-health207-cleanup.log`, `logs/phase-health207-test-health207.py.log` at audit write; actual end governs there. Endprobe HEAD quoted above `feb60d108e2e7c20cf703b6fd4b6ed97dd92158b`.
- HEALTH206 HEAD start/end `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5` start, `feb60d108e2e7c20cf703b6fd4b6ed97dd92158b` end at its audit write; brief HEAD `feb60d108e2e7c20cf703b6fd4b6ed97dd92158b` (HEALTH206 HEAD end moved post-endprobe, likely PUSH265; actual start governs). Actual HEALTH207 start governs `feb60d108e2e7c20cf703b6fd4b6ed97dd92158b` quoted for delta history.
- ABSENT-SKIP: 6 at turn — `scripts/test-push266.py`, `scripts/test-hangsynth156.py`, `scripts/test-release192.py`, `scripts/test-assets216.py`, `scripts/test-tmpimage225.py`, `scripts/test-status173.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health207-test-shafix71-substitute.log`).
  `scripts/test-health206.py` PRESENT 4181 B at prerun/turn/endprobe; `HEALTH206-AUDIT.md` PRESENT 20285 B at prerun/endprobe;
  `scripts/test-health205.py` PRESENT 4206 B at prerun/turn/endprobe; `HEALTH205-AUDIT.md` PRESENT 20108 B at prerun/endprobe;
  `scripts/test-push265.py` PRESENT 10617 B at prerun/turn/endprobe; `PUSH265-AUDIT.md` ABSENT at prerun, PRESENT 4258 B at endprobe;
  `scripts/test-push266.py` ABSENT at prerun/turn/endprobe; `PUSH266-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix87.py` PRESENT 3338 B at prerun/turn/endprobe; `SHAFIX87-AUDIT.md` PRESENT 4188 B at prerun/endprobe;
  `scripts/test-pitgate36.py` PRESENT 7798 B at prerun/turn/endprobe; `PITGATE36-AUDIT.md` PRESENT 9156 B at prerun/endprobe;
  `scripts/test-hangsynth156.py` ABSENT at prerun/turn, PRESENT 12437 B at endprobe; `HANGSYNTH156-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-release192.py` ABSENT at prerun/turn, PRESENT 15737 B at endprobe; `RELEASE192-AUDIT.md` PRESENT 29569 B at prerun/endprobe;
  `scripts/test-assets216.py` ABSENT at prerun/turn/endprobe; `ASSETS216-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-tmpimage225.py` ABSENT at prerun/turn/endprobe; `TMPIMAGE225-AUDIT.md` ABSENT at prerun, PRESENT 21207 B at endprobe;
  `scripts/test-status173.py` ABSENT at prerun/turn/endprobe; `STATUS173-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/turn/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe;
  `scripts/test-shafix71.py` PRESENT 2853 B at prerun/turn/endprobe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe.
  `RELEASE191-AUDIT.md` PRESENT 30079 B at prerun/endprobe; `ASSETS215-AUDIT.md` PRESENT 31244 B at prerun/endprobe; `TMPIMAGE224-AUDIT.md` PRESENT 21027 B at prerun/endprobe; `STATUS172-AUDIT.md` PRESENT 48164 B at prerun/endprobe (prior-slot context).

## Results (13 table rows: 12 listed, 6 ABSENT-SKIP at turn, 1 substitute extra; 6 executed listed runs PASS + 0 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health206.py | 0 | (none) | logs/phase-health207-test-health206.py.log |
 | scripts/test-health205.py | 0 | (none) | logs/phase-health207-test-health205.py.log |
 | scripts/test-push265.py | 0 | (none) | logs/phase-health207-test-push265.py.log |
 | scripts/test-push266.py | ABSENT-SKIP | (none) | logs/phase-health207-test-push266.py.log |
 | scripts/test-shafix87.py | 0 | (none) | logs/phase-health207-test-shafix87.py.log |
 | scripts/test-pitgate36.py | 0 | (none) | logs/phase-health207-test-pitgate36.py.log |
 | scripts/test-hangsynth156.py | ABSENT-SKIP | (none) | logs/phase-health207-test-hangsynth156.py.log |
 | scripts/test-release192.py | ABSENT-SKIP | (none) | logs/phase-health207-test-release192.py.log |
 | scripts/test-assets216.py | ABSENT-SKIP | (none) | logs/phase-health207-test-assets216.py.log |
 | scripts/test-tmpimage225.py | ABSENT-SKIP | (none) | logs/phase-health207-test-tmpimage225.py.log |
 | scripts/test-status173.py | ABSENT-SKIP | (none) | logs/phase-health207-test-status173.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health207-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health207-test-shafix71-substitute.log |

Per-log overall lines: health206 `PASS`;
health205 `PASS`;
push265 `OVERALL PASS (0 fail)`;
push266 `ABSENT-SKIP scripts/test-push266.py absent at turn`;
shafix87 `PASS`;
pitgate36 `RESULT PASS: 0 failure(s), 55 checks`;
hangsynth156 `ABSENT-SKIP scripts/test-hangsynth156.py absent at turn`;
release192 `ABSENT-SKIP scripts/test-release192.py absent at turn`;
assets216 `ABSENT-SKIP scripts/test-assets216.py absent at turn`;
tmpimage225 `ABSENT-SKIP scripts/test-tmpimage225.py absent at turn`;
status173 `ABSENT-SKIP scripts/test-status173.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push remote-eq-HEAD line this sweep: `PASS remote-eq-HEAD remote=feb60d108e2e7c20cf703b6fd4b6ed97dd92158b HEAD=feb60d108e2e7c20cf703b6fd4b6ed97dd92158b COMMIT=feb60d108e2e7c20cf703b6fd4b6ed97dd92158b` (push265 PASS rc0 exact equality; class definition verbatim above; TRANSIENT-RACE count 0).

FAIL classification:

- FAIL-STATE: 0 — none.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push265 PASS exact remote=feb60d108e2e7c20cf703b6fd4b6ed97dd92158b HEAD=feb60d108e2e7c20cf703b6fd4b6ed97dd92158b).
- ENV: 0 (no rc 124/timeout), one executed run each, FAIL not retried.
- ABSENT: 6 — `scripts/test-push266.py`, `scripts/test-hangsynth156.py`, `scripts/test-release192.py`, `scripts/test-assets216.py`, `scripts/test-tmpimage225.py`, `scripts/test-status173.py` absent at turn.
- `scripts/test-health206.py` — PASS rc0: script PRESENT 4181 B; `HEALTH206-AUDIT.md` PRESENT 20285 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 7->3 rejected`.
- `scripts/test-health205.py` — PASS rc0: script PRESENT 4206 B; `HEALTH205-AUDIT.md` PRESENT 20108 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 7->3 rejected`.
- `scripts/test-push265.py` — PASS rc0: script PRESENT 10617 B at prerun/turn/endprobe; `PUSH265-AUDIT.md` ABSENT at prerun, PRESENT 4258 B at endprobe; overall `OVERALL PASS (0 fail)`; remote line `PASS remote-eq-HEAD remote=feb60d108e2e7c20cf703b6fd4b6ed97dd92158b`.
- `scripts/test-push266.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH266-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix87.py` — PASS rc0: script PRESENT 3338 B; `SHAFIX87-AUDIT.md` PRESENT 4188 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live line `ok    live release190 PASS-live rc=0 PASS=True`; verdict verbatim `Verdict: TRANSIENT-RACE-STOP-no-edit`. HEALTH205 release190 FAIL was TRANSIENT-RACE per SHAFIX87 rc0 now.
- `scripts/test-pitgate36.py` — PASS rc0: script PRESENT 7798 B at prerun/turn/endprobe; `PITGATE36-AUDIT.md` PRESENT 9156 B at prerun/endprobe; overall `RESULT PASS: 0 failure(s), 55 checks`.
- `scripts/test-hangsynth156.py` — ABSENT-SKIP: script ABSENT at prerun/turn, PRESENT 12437 B at endprobe; `HANGSYNTH156-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-release192.py` — ABSENT-SKIP: script ABSENT at prerun/turn, PRESENT 15737 B at endprobe; `RELEASE192-AUDIT.md` PRESENT 29569 B at prerun/endprobe.
- `scripts/test-assets216.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `ASSETS216-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-tmpimage225.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `TMPIMAGE225-AUDIT.md` ABSENT at prerun, PRESENT 21207 B at endprobe.
- `scripts/test-status173.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `STATUS173-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; overall `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name pre-existing 3673 B at endprobe, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS173 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status173.py` ABSENT at prerun/turn/endprobe; `STATUS173-AUDIT.md` ABSENT at prerun/endprobe.
- RELEASE192 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-release192.py` ABSENT at prerun/turn, PRESENT 15737 B at endprobe; `RELEASE192-AUDIT.md` PRESENT 29569 B at prerun/endprobe.
- HANGSYNTH156 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth156.py` ABSENT at prerun/turn, PRESENT 12437 B at endprobe; `HANGSYNTH156-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS216 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets216.py` ABSENT at prerun/turn/endprobe; `ASSETS216-AUDIT.md` ABSENT at prerun/endprobe.
- TMPIMAGE225 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-tmpimage225.py` ABSENT at prerun/turn/endprobe; `TMPIMAGE225-AUDIT.md` ABSENT at prerun, PRESENT 21207 B at endprobe.
- PITGATE36 — in flight per brief, listed here PASS rc0:
  `scripts/test-pitgate36.py` PRESENT 7798 B at prerun/turn/endprobe; `PITGATE36-AUDIT.md` PRESENT 9156 B at prerun/endprobe.
- PUSH265 — in flight per brief, listed here PASS rc0:
  `scripts/test-push265.py` PRESENT 10617 B at prerun/turn/endprobe; `PUSH265-AUDIT.md` ABSENT at prerun, PRESENT 4258 B at endprobe.
  PUSH266 newly listed here also ABSENT-SKIP (script and audit ABSENT at prerun/turn/endprobe), continuing HEALTH206 slot.

In-flight set per brief: STATUS173/RELEASE192/HANGSYNTH156/ASSETS216/TMPIMAGE225/PITGATE36/PUSH265 — state above each (HEALTH206 HEAD end feb60d108e2e7c20cf703b6fd4b6ed97dd92158b moved post-endprobe, likely PUSH265; actual start governs `feb60d108e2e7c20cf703b6fd4b6ed97dd92158b` headstart/prerun/turns/endprobe).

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
ABSENT harnesses (6): scripts/test-push266.py, scripts/test-hangsynth156.py, scripts/test-release192.py, scripts/test-assets216.py, scripts/test-tmpimage225.py, scripts/test-status173.py

## Delta vs HEALTH206 (PASS7/ABSENT5-push265,push266,hangsynth156,assets215,status172)

HEALTH206 counts: PASS: 7, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 5, TOTAL: 13. HEALTH207 counts:
PASS: 6, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 6, TOTAL: 13. PASS count 7 → 6, FAIL-STATE 0 → 0,
ABSENT 5 → 6, TOTAL 13 → 13 (both incl. 1 substitute extra PASS; composition changed, see below).
Prior shorthand verbatim (brief): PASS7/ABSENT5-push265,push266,hangsynth156,assets215,status172
Full prior: PASS7/ABSENT5-push265,push266,hangsynth156,assets215,status172
Full now: PASS6/ABSENT6-push266,hangsynth156,release192,assets216,tmpimage225,status173
Compact: PASS7/ABSENT5-push265,push266,hangsynth156,assets215,status172
Compact now: PASS6/ABSENT6-push266,hangsynth156,release192,assets216,tmpimage225,status173

Overlap PASS→PASS both sweeps (listed slots): `test-health205.py`, `test-shafix87.py`, `test-safety1.py`, `test-shafix71.py` substitute extra PASS both sweeps.
ABSENT→PASS successor: `test-push265.py` (ABSENT HEALTH206 → PASS rc0 here, successor slot; remote-eq-HEAD exact feb60d108e2e7c20cf703b6fd4b6ed97dd92158b).
ABSENT→ABSENT successor slots: `test-hangsynth156.py` (ABSENT both, script PRESENT at endprobe here), `test-push266.py` (ABSENT both).
Successor slots ABSENT here: `test-release192.py` (successor of release191 PASS HEALTH206), `test-assets216.py` (successor of assets215 ABSENT HEALTH206), `test-tmpimage225.py` (successor of tmpimage224 PASS HEALTH206), `test-status173.py` (successor of status172 ABSENT HEALTH206).
Newly listed PASS here: `test-health206.py` (predecessor harness), `test-pitgate36.py`.
Not in this run list (in HEALTH206, no claim here): `test-health204.py`,
`test-stocksess39.py`, `test-release191.py`, `test-assets215.py`,
`test-tmpimage224.py`, `test-status172.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).

In-flight state changes since HEALTH206: HEAD `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5` HEALTH206 start → `feb60d108e2e7c20cf703b6fd4b6ed97dd92158b` HEALTH207 start/prerun/turns/endprobe (stable through HEALTH207 sweep; actual start governs);
STATUS173 successor slot → ABSENT-SKIP here (script ABSENT, audit ABSENT);
RELEASE192 successor slot → ABSENT-SKIP here (script ABSENT at turn, PRESENT 15737 B at endprobe, audit PRESENT 29569 B);
HANGSYNTH156 slot → ABSENT-SKIP here (script ABSENT at turn, PRESENT 12437 B at endprobe, audit ABSENT);
ASSETS216 successor slot → ABSENT-SKIP here (script ABSENT, audit ABSENT);
TMPIMAGE225 successor slot → ABSENT-SKIP here (script ABSENT, audit PRESENT 21207 B at endprobe);
PITGATE36 newly listed → PASS rc0 here (script PRESENT 7798 B, audit PRESENT 9156 B);
PUSH265 slot → PASS rc0 here; PUSH266 ABSENT-SKIP here (both sweeps);
SHAFIX87 PASS rc0 here (same slot PASS HEALTH206); HEALTH205/HEALTH206 predecessor harnesses PASS here; SAFETY1 PASS here;
excluded obsolete exact4 unchanged, not run.

FAIL-STATE detail prior sweep (for delta, not this sweep): 0 FAIL-STATE HEALTH206; this sweep 0 FAIL-STATE.

## Harness

- `scripts/test-health207.py` (stdlib): asserts count tokens
  (`PASS: 6`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 6`, `TOTAL: 13`), HEAD SHA
  (`feb60d108e2e7c20cf703b6fd4b6ed97dd92158b`),
  `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `FAIL-STATE harnesses (0): (none)`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (6): scripts/test-push266.py, scripts/test-hangsynth156.py, scripts/test-release192.py, scripts/test-assets216.py, scripts/test-tmpimage225.py, scripts/test-status173.py`,
  `PASS7/ABSENT5-push265,push266,hangsynth156,assets215,status172`, `PASS6/ABSENT6-push266,hangsynth156,release192,assets216,tmpimage225,status173`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `HEALTH206 HEAD end feb60d108e2e7c20cf703b6fd4b6ed97dd92158b moved post-endprobe, likely PUSH265; actual start governs`,
  `Verdict: TRANSIENT-RACE-STOP-no-edit`,
  `ok    live release190 PASS-live rc=0 PASS=True`,
  `RESULT PASS: 0 failure(s), 55 checks`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS`,
  `OVERALL PASS (0 fail)`,
  `PASS remote-eq-HEAD remote=feb60d108e2e7c20cf703b6fd4b6ed97dd92158b HEAD=feb60d108e2e7c20cf703b6fd4b6ed97dd92158b COMMIT=feb60d108e2e7c20cf703b6fd4b6ed97dd92158b`,
  `FAIL  token 'RELEASE187' present`,
  `PASS`,
  `Traceback count: 0`,
  `ABSENT-SKIP scripts/test-push266.py absent at turn`,
  `ABSENT-SKIP scripts/test-hangsynth156.py absent at turn`,
  `ABSENT-SKIP scripts/test-release192.py absent at turn`,
  `ABSENT-SKIP scripts/test-assets216.py absent at turn`,
  `ABSENT-SKIP scripts/test-tmpimage225.py absent at turn`,
  `ABSENT-SKIP scripts/test-status173.py absent at turn`,
  `seed: flipped count PASS: 6->3 rejected`, `ok   seed: flipped count PASS: 7->3 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`,
  `STATUS173/RELEASE192/HANGSYNTH156/ASSETS216/TMPIMAGE225/PITGATE36/PUSH265`,
  `EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status173.py`,
  `STATUS173-AUDIT.md`, `scripts/test-release192.py`, `RELEASE192-AUDIT.md`,
  `scripts/test-hangsynth156.py`, `HANGSYNTH156-AUDIT.md`,
  `scripts/test-assets216.py`, `ASSETS216-AUDIT.md`,
  `scripts/test-tmpimage225.py`, `TMPIMAGE225-AUDIT.md`,
  `scripts/test-pitgate36.py`, `PITGATE36-AUDIT.md`,
  `scripts/test-push265.py`, `PUSH265-AUDIT.md`,
  `scripts/test-push266.py`, `PUSH266-AUDIT.md`,
  `scripts/test-health206.py`, `HEALTH206-AUDIT.md`,
  `scripts/test-health205.py`, `HEALTH205-AUDIT.md`,
  `scripts/test-shafix87.py`, `SHAFIX87-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health207/` with count token
  flipped (`PASS: 6` → `PASS: 3`) must FAIL rc1
  (`logs/phase-health207-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health207-test-health207.py.log`).

## Cleanup

Scratch `tmp/phase-health207/` removed at lane end, verified absent
(`logs/phase-health207-cleanup.log`).
Deliverables only: `HEALTH207-AUDIT.md`, `scripts/test-health207.py`,
`logs/phase-health207-*.log`.
