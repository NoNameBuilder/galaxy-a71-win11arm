# HEALTH209-AUDIT — harness health snapshot #209 (health208, health207, push269, push270, shafix88, stocksess40, hangsynth158, release195, assets218, tmpimage229, status174, safety1; 12 listed, 6 executed PASS listed, 2 executed FAIL listed, 4 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH209 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health209/`, removed at end).
Evidence: `logs/phase-health209-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) pre-existing 3673 B at prerun/endprobe, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push269 ABSENT-SKIP at turn,
push270 ABSENT-SKIP at turn, no remote-eq-HEAD lag failure line this sweep
(no push harness executed this sweep).
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH209 in-flight state: brief states in-flight
STATUS174/RELEASE195/HANGSYNTH158/ASSETS218/TMPIMAGE229/STOCKSESS40/PUSH269
(HEALTH208 release193 FAIL was TRANSIENT-RACE per SHAFIX88 rc0 now, harness corrected after HEALTH208 turn; HEAD 5f90a4accbfacb0f80ce26c36d89a0763f912228 at SHAFIX88 repro, actual start governs).
HEAD start/prerun `264f7b626ea32d810e3d61b95503499060a5b7e9`, HEAD turns/endprobe `264f7b626ea32d810e3d61b95503499060a5b7e9` (stable; actual start governs `264f7b626ea32d810e3d61b95503499060a5b7e9`).

## HEAD (start/end)

- HEAD start (headstart): `264f7b626ea32d810e3d61b95503499060a5b7e9`
  (`logs/phase-health209-headstart.log`, `logs/phase-health209-prerun.log`).
- HEAD prerun: `264f7b626ea32d810e3d61b95503499060a5b7e9`.
- HEAD turns: 12 listed + substitute at `264f7b626ea32d810e3d61b95503499060a5b7e9` (HEAD-at-turn in each log; stable through sweep turns).
- HEAD endprobe: `264f7b626ea32d810e3d61b95503499060a5b7e9`
  (`logs/phase-health209-endprobe.log`; stable through sweep turns).
- HEAD end: see `logs/phase-health209-seed.log`, `logs/phase-health209-cleanup.log`, `logs/phase-health209-test-health209.py.log` at audit write; actual end governs there. Endprobe HEAD quoted above `264f7b626ea32d810e3d61b95503499060a5b7e9`.
- HEALTH208 HEAD start `feb60d108e2e7c20cf703b6fd4b6ed97dd92158b`, turns/endprobe `8aa079a3f3e44afeeba4351f2322b1c39e68e6ea` (HEALTH208 PASS6/FAIL-STATE1/ABSENT5); brief HEAD `5f90a4accbfacb0f80ce26c36d89a0763f912228` at SHAFIX88 repro (actual start governs). Actual HEALTH209 start governs `264f7b626ea32d810e3d61b95503499060a5b7e9` quoted for delta history.
- ABSENT-SKIP: 4 at turn — `scripts/test-push269.py`, `scripts/test-push270.py`, `scripts/test-assets218.py`, `scripts/test-tmpimage229.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health209-test-shafix71-substitute.log`).
  `scripts/test-health208.py` PRESENT 4401 B at prerun/turn/endprobe; `HEALTH208-AUDIT.md` PRESENT 21447 B at prerun/endprobe;
  `scripts/test-health207.py` PRESENT 4342 B at prerun/turn/endprobe; `HEALTH207-AUDIT.md` PRESENT 20657 B at prerun/endprobe;
  `scripts/test-push269.py` ABSENT at prerun/turn/endprobe; `PUSH269-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-push270.py` ABSENT at prerun/turn/endprobe; `PUSH270-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix88.py` PRESENT 3495 B at prerun/turn/endprobe; `SHAFIX88-AUDIT.md` PRESENT 4661 B at prerun/endprobe;
  `scripts/test-stocksess40.py` PRESENT 10689 B at prerun/turn/endprobe; `STOCKSESS40-AUDIT.md` PRESENT 13964 B at prerun/endprobe;
  `scripts/test-hangsynth158.py` PRESENT 15376 B at prerun/turn/endprobe; `HANGSYNTH158-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-release195.py` PRESENT 16620 B at prerun/turn/endprobe; `RELEASE195-AUDIT.md` PRESENT 30265 B at prerun/endprobe;
  `scripts/test-assets218.py` ABSENT at prerun/turn/endprobe; `ASSETS218-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-tmpimage229.py` ABSENT at prerun/turn/endprobe; `TMPIMAGE229-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-status174.py` PRESENT 18850 B at prerun/turn/endprobe; `STATUS174-AUDIT.md` PRESENT 52059 B at prerun/endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/turn/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe;
  `scripts/test-shafix71.py` PRESENT 2853 B at prerun/turn/endprobe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe.
  `scripts/test-release193.py` PRESENT 15829 B at prerun/endprobe; `RELEASE193-AUDIT.md` PRESENT 29914 B at prerun/endprobe; `scripts/test-health206.py` PRESENT 4181 B at prerun/endprobe; `HEALTH206-AUDIT.md` PRESENT 20285 B at prerun/endprobe (prior-slot context).

## Results (13 table rows: 12 listed, 4 ABSENT-SKIP at turn, 1 substitute extra; 6 executed listed runs PASS + 2 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health208.py | 0 | (none) | logs/phase-health209-test-health208.py.log |
 | scripts/test-health207.py | 0 | (none) | logs/phase-health209-test-health207.py.log |
 | scripts/test-push269.py | ABSENT-SKIP | (none) | logs/phase-health209-test-push269.py.log |
 | scripts/test-push270.py | ABSENT-SKIP | (none) | logs/phase-health209-test-push270.py.log |
 | scripts/test-shafix88.py | 0 | (none) | logs/phase-health209-test-shafix88.py.log |
 | scripts/test-stocksess40.py | 0 | (none) | logs/phase-health209-test-stocksess40.py.log |
 | scripts/test-hangsynth158.py | 0 | (none) | logs/phase-health209-test-hangsynth158.py.log |
 | scripts/test-release195.py | 1 | FAIL  token '5f90a4accbfacb0f80ce26c36d89a0763f912228' present; FAIL  token '5f90a4a' present; FAIL  token '30265 B 163 lines' present; FAIL  token '11744 B 143 lines' present; FAIL  token '51137 B 471 lines' present; FAIL  token 'PHONEREADY39-AUDIT.md' present; FAIL  token 'HEALTH208' present; FAIL  token 'SHAFIX88' present; FAIL  token 'test-release193.py' present; FAIL  token 'FAIL-STATE' present; FAIL  token 'TRANSIENT-RACE' present; FAIL  token 'PHONEREADY39' present | logs/phase-health209-test-release195.py.log |
 | scripts/test-assets218.py | ABSENT-SKIP | (none) | logs/phase-health209-test-assets218.py.log |
 | scripts/test-tmpimage229.py | ABSENT-SKIP | (none) | logs/phase-health209-test-tmpimage229.py.log |
 | scripts/test-status174.py | 1 | FAIL audit token missing: 'scripts/test-release190.py'; FAIL audit token missing: 'scripts/test-hangsynth155.py'; FAIL audit token missing: 'scripts/test-hangsynth154.py'; FAIL audit token missing: 'scripts/test-hangsynth151.py'; FAIL audit token missing: 'scripts/test-stockready40.py'; FAIL audit token missing: 'scripts/test-push264.py'; FAIL audit token missing: '55272'; FAIL audit token missing: '30370'; FAIL audit token missing: '16023'; FAIL audit token missing: '52336'; FAIL audit token missing: '11111'; FAIL audit token missing: '115591'; FAIL audit token missing: '37231'; FAIL audit token missing: '10266'; FAIL audit token missing: '9827'; FAIL audit token missing: '144' | logs/phase-health209-test-status174.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health209-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health209-test-shafix71-substitute.log |

Per-log overall lines: health208 `PASS`;
health207 `PASS`;
push269 `ABSENT-SKIP scripts/test-push269.py absent at turn`;
push270 `ABSENT-SKIP scripts/test-push270.py absent at turn`;
shafix88 `PASS`;
stocksess40 `PASS`;
hangsynth158 `RESULT PASS`;
release195 `RESULT FAIL: 12 checks failed`;
assets218 `ABSENT-SKIP scripts/test-assets218.py absent at turn`;
tmpimage229 `ABSENT-SKIP scripts/test-tmpimage229.py absent at turn`;
status174 `RESULT FAIL (16 fails)`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
release195 fail asserts verbatim: `FAIL  token '5f90a4accbfacb0f80ce26c36d89a0763f912228' present`, `FAIL  token '5f90a4a' present`, `FAIL  token '30265 B 163 lines' present`, `FAIL  token '11744 B 143 lines' present`, `FAIL  token '51137 B 471 lines' present`, `FAIL  token 'PHONEREADY39-AUDIT.md' present`, `FAIL  token 'HEALTH208' present`, `FAIL  token 'SHAFIX88' present`, `FAIL  token 'test-release193.py' present`, `FAIL  token 'FAIL-STATE' present`, `FAIL  token 'TRANSIENT-RACE' present`, `FAIL  token 'PHONEREADY39' present`.
status174 fail asserts verbatim: `FAIL audit token missing: 'scripts/test-release190.py'`, `FAIL audit token missing: 'scripts/test-hangsynth155.py'`, `FAIL audit token missing: 'scripts/test-hangsynth154.py'`, `FAIL audit token missing: 'scripts/test-hangsynth151.py'`, `FAIL audit token missing: 'scripts/test-stockready40.py'`, `FAIL audit token missing: 'scripts/test-push264.py'`, `FAIL audit token missing: '55272'`, `FAIL audit token missing: '30370'`, `FAIL audit token missing: '16023'`, `FAIL audit token missing: '52336'`, `FAIL audit token missing: '11111'`, `FAIL audit token missing: '115591'`, `FAIL audit token missing: '37231'`, `FAIL audit token missing: '10266'`, `FAIL audit token missing: '9827'`, `FAIL audit token missing: '144'`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push remote-eq-HEAD line this sweep: (none executed — push269/push270 ABSENT-SKIP at turn; class definition verbatim above; TRANSIENT-RACE count 0). Token quoted by predecessor harnesses only: `PASS remote-eq-HEAD remote=feb60d108e2e7c20cf703b6fd4b6ed97dd92158b HEAD=feb60d108e2e7c20cf703b6fd4b6ed97dd92158b COMMIT=feb60d108e2e7c20cf703b6fd4b6ed97dd92158b` (not a this-sweep push run).

FAIL classification:

- FAIL-STATE: 2 — `scripts/test-release195.py` rc1, `scripts/test-status174.py` rc1.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (no push harness executed; push269/push270 ABSENT-SKIP).
- ENV: 0 (no rc 124/timeout), one executed run each, FAIL not retried.
- ABSENT: 4 — `scripts/test-push269.py`, `scripts/test-push270.py`, `scripts/test-assets218.py`, `scripts/test-tmpimage229.py` absent at turn.
- `scripts/test-health208.py` — PASS rc0: script PRESENT 4401 B; `HEALTH208-AUDIT.md` PRESENT 21447 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 6->3 rejected`.
- `scripts/test-health207.py` — PASS rc0: script PRESENT 4342 B; `HEALTH207-AUDIT.md` PRESENT 20657 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 6->3 rejected`.
- `scripts/test-push269.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH269-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-push270.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH270-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix88.py` — PASS rc0: script PRESENT 3495 B; `SHAFIX88-AUDIT.md` PRESENT 4661 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live line `ok    live release193 PASS-live rc=0 PASS=True`; verdict verbatim `Verdict: TRANSIENT-RACE-STOP-no-edit`. HEALTH208 release193 FAIL was TRANSIENT-RACE per SHAFIX88 rc0 now, harness corrected after HEALTH208 turn; HEAD 5f90a4accbfacb0f80ce26c36d89a0763f912228 at SHAFIX88 repro, actual start governs.
- `scripts/test-stocksess40.py` — PASS rc0: script PRESENT 10689 B at prerun/turn/endprobe; `STOCKSESS40-AUDIT.md` PRESENT 13964 B at prerun/endprobe; overall `PASS`.
- `scripts/test-hangsynth158.py` — PASS rc0: script PRESENT 15376 B at prerun/turn/endprobe; `HANGSYNTH158-AUDIT.md` ABSENT at prerun/endprobe; overall `RESULT PASS`.
- `scripts/test-release195.py` — FAIL-STATE rc1: script PRESENT 16620 B at prerun/turn/endprobe; `RELEASE195-AUDIT.md` PRESENT 30265 B at prerun/endprobe; overall `RESULT FAIL: 12 checks failed`; fail asserts verbatim above (12 token fails incl. `5f90a4accbfacb0f80ce26c36d89a0763f912228`/`5f90a4a`). Not retried.
- `scripts/test-assets218.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `ASSETS218-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-tmpimage229.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `TMPIMAGE229-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-status174.py` — FAIL-STATE rc1: script PRESENT 18850 B at prerun/turn/endprobe; `STATUS174-AUDIT.md` PRESENT 52059 B at prerun/endprobe; overall `RESULT FAIL (16 fails)`; fail asserts verbatim above (16 audit-token-missing fails). Not retried.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; overall `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name pre-existing 3673 B at prerun/endprobe, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS174 — in flight per brief, listed here FAIL-STATE rc1:
  `scripts/test-status174.py` PRESENT 18850 B at prerun/turn/endprobe; `STATUS174-AUDIT.md` PRESENT 52059 B at prerun/endprobe.
- RELEASE195 — in flight per brief, listed here FAIL-STATE rc1:
  `scripts/test-release195.py` PRESENT 16620 B at prerun/turn/endprobe; `RELEASE195-AUDIT.md` PRESENT 30265 B at prerun/endprobe.
- HANGSYNTH158 — in flight per brief, listed here PASS rc0:
  `scripts/test-hangsynth158.py` PRESENT 15376 B at prerun/turn/endprobe; `HANGSYNTH158-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS218 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets218.py` ABSENT at prerun/turn/endprobe; `ASSETS218-AUDIT.md` ABSENT at prerun/endprobe.
- TMPIMAGE229 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-tmpimage229.py` ABSENT at prerun/turn/endprobe; `TMPIMAGE229-AUDIT.md` ABSENT at prerun/endprobe.
- STOCKSESS40 — in flight per brief, listed here PASS rc0:
  `scripts/test-stocksess40.py` PRESENT 10689 B at prerun/turn/endprobe; `STOCKSESS40-AUDIT.md` PRESENT 13964 B at prerun/endprobe.
- PUSH269 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push269.py` ABSENT at prerun/turn/endprobe; `PUSH269-AUDIT.md` ABSENT at prerun/endprobe.
  PUSH270 newly listed here also ABSENT-SKIP (script and audit ABSENT at prerun/turn/endprobe), continuing push slot.

In-flight set per brief: STATUS174/RELEASE195/HANGSYNTH158/ASSETS218/TMPIMAGE229/STOCKSESS40/PUSH269 — state above each (HEALTH208 release193 FAIL was TRANSIENT-RACE per SHAFIX88 rc0 now, harness corrected after HEALTH208 turn; HEAD 5f90a4accbfacb0f80ce26c36d89a0763f912228 at SHAFIX88 repro, actual start governs `264f7b626ea32d810e3d61b95503499060a5b7e9` headstart/prerun/turns/endprobe).

## Summary counts

- PASS: 6
- FAIL-STATE: 2
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 4
- TOTAL: 13

TOTAL 13 = 12 listed (6 present executed PASS, 2 present executed FAIL-STATE, 0 TRANSIENT-RACE, 4 ABSENT-SKIP at turn, 0 other)
+ 1 substitute extra row (`scripts/test-shafix71.py` PASS rc0);
6 listed executed PASS runs + substitute, 2 FAIL-STATE among listed.
PASS 6 + FAIL-STATE 2 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 4 = 12 listed; TOTAL 13 incl. substitute extra PASS.

FAIL harnesses (2): scripts/test-release195.py, scripts/test-status174.py
FAIL-STATE harnesses (2): scripts/test-release195.py, scripts/test-status174.py
TRANSIENT-RACE harnesses (0): (none)
ABSENT harnesses (4): scripts/test-push269.py, scripts/test-push270.py, scripts/test-assets218.py, scripts/test-tmpimage229.py

## Delta vs HEALTH208 (PASS6 FAIL-STATE1 release193 ABSENT5)

HEALTH208 counts: PASS: 6, FAIL-STATE: 1, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 5, TOTAL: 13. HEALTH209 counts:
PASS: 6, FAIL-STATE: 2, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 4, TOTAL: 13. PASS count 6 → 6, FAIL-STATE 1 → 2,
ABSENT 5 → 4, TOTAL 13 → 13 (both incl. 1 substitute extra PASS; composition changed, see below).
Prior shorthand verbatim (brief): PASS6 FAIL-STATE1 release193 ABSENT5
Full prior: PASS6/FAIL-STATE1/ABSENT5-push266,push267,assets216,tmpimage226,status173
Full now: PASS6/FAIL-STATE2/ABSENT4-push269,push270,assets218,tmpimage229
Compact: PASS6/FAIL-STATE1/ABSENT5-push266,push267,assets216,tmpimage226,status173
Compact now: PASS6/FAIL-STATE2/ABSENT4-push269,push270,assets218,tmpimage229

Overlap PASS→PASS both sweeps (exact scripts): `test-health207.py`, `test-safety1.py`, `test-shafix71.py` substitute extra PASS both sweeps.
Newly listed PASS here: `test-health208.py` (predecessor harness), `test-shafix88.py`, `test-stocksess40.py`, `test-hangsynth158.py` (successor slots).
ABSENT→ABSENT successor slots: `test-assets218.py` (successor of assets216 ABSENT both), `test-tmpimage229.py` (successor of tmpimage226 ABSENT both at turn), `test-push269.py` (successor of push266/push267 ABSENT both).
Newly listed ABSENT here: `test-push270.py`.
Successor slot FAIL here: `test-release195.py` (successor of release193 FAIL-STATE HEALTH208 → FAIL-STATE rc1 here, 12 token fails; HEALTH208 release193 FAIL was TRANSIENT-RACE per SHAFIX88 rc0 now, harness corrected after HEALTH208 turn), `test-status174.py` (successor of status173 ABSENT HEALTH208 → FAIL-STATE rc1 here, 16 fails).
Not in this run list (in HEALTH208, no claim here): `test-health206.py`,
`test-push266.py`, `test-push267.py`, `test-shafix87.py`, `test-devsess39.py`,
`test-hangsynth156.py`, `test-release193.py`, `test-assets216.py`,
`test-tmpimage226.py`, `test-status173.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).

In-flight state changes since HEALTH208: HEAD `feb60d108e2e7c20cf703b6fd4b6ed97dd92158b` HEALTH208 start, `8aa079a3f3e44afeeba4351f2322b1c39e68e6ea` HEALTH208 turns/endprobe → `264f7b626ea32d810e3d61b95503499060a5b7e9` HEALTH209 start/prerun/turns/endprobe (stable; actual start governs);
STATUS174 successor slot → FAIL-STATE rc1 here (script PRESENT 18850 B, audit PRESENT 52059 B);
RELEASE195 successor slot → FAIL-STATE rc1 here (script PRESENT 16620 B, audit PRESENT 30265 B);
HANGSYNTH158 successor slot → PASS rc0 here (script PRESENT 15376 B, audit ABSENT);
ASSETS218 successor slot → ABSENT-SKIP here (script ABSENT, audit ABSENT);
TMPIMAGE229 successor slot → ABSENT-SKIP here (script ABSENT, audit ABSENT);
STOCKSESS40 newly listed → PASS rc0 here (script PRESENT 10689 B, audit PRESENT 13964 B);
PUSH269 successor slot → ABSENT-SKIP here; PUSH270 ABSENT-SKIP here;
SHAFIX88 PASS rc0 here; HEALTH207/HEALTH208 predecessor harnesses PASS here; SAFETY1 PASS here;
excluded obsolete exact4 unchanged, not run.

FAIL-STATE detail prior sweep (for delta, not this sweep): 1 FAIL-STATE HEALTH208 (`scripts/test-release193.py`, later classified TRANSIENT-RACE per SHAFIX88); this sweep 2 FAIL-STATE (`scripts/test-release195.py`, `scripts/test-status174.py`).

## Harness

- `scripts/test-health209.py` (stdlib): asserts count tokens
  (`PASS: 6`, `FAIL-STATE: 2`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 4`, `TOTAL: 13`), HEAD SHAs
  (`264f7b626ea32d810e3d61b95503499060a5b7e9`, `5f90a4accbfacb0f80ce26c36d89a0763f912228`, `feb60d108e2e7c20cf703b6fd4b6ed97dd92158b`, `8aa079a3f3e44afeeba4351f2322b1c39e68e6ea`),
  `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (2): scripts/test-release195.py, scripts/test-status174.py`,
  `FAIL-STATE harnesses (2): scripts/test-release195.py, scripts/test-status174.py`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (4): scripts/test-push269.py, scripts/test-push270.py, scripts/test-assets218.py, scripts/test-tmpimage229.py`,
  `PASS6 FAIL-STATE1 release193 ABSENT5`, `PASS6/FAIL-STATE1/ABSENT5-push266,push267,assets216,tmpimage226,status173`, `PASS6/FAIL-STATE2/ABSENT4-push269,push270,assets218,tmpimage229`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `HEALTH208 release193 FAIL was TRANSIENT-RACE per SHAFIX88 rc0 now`,
  `Verdict: TRANSIENT-RACE-STOP-no-edit`,
  `ok    live release193 PASS-live rc=0 PASS=True`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT FAIL: 12 checks failed`,
  `RESULT FAIL (16 fails)`,
  `FAIL  token '5f90a4accbfacb0f80ce26c36d89a0763f912228' present`,
  `FAIL  token '5f90a4a' present`,
  `FAIL audit token missing: 'scripts/test-release190.py'`,
  `FAIL audit token missing: '144'`,
  `RESULT PASS`,
  `PASS remote-eq-HEAD remote=feb60d108e2e7c20cf703b6fd4b6ed97dd92158b HEAD=feb60d108e2e7c20cf703b6fd4b6ed97dd92158b COMMIT=feb60d108e2e7c20cf703b6fd4b6ed97dd92158b`,
  `PASS`,
  `Traceback count: 0`,
  `ABSENT-SKIP scripts/test-push269.py absent at turn`,
  `ABSENT-SKIP scripts/test-push270.py absent at turn`,
  `ABSENT-SKIP scripts/test-assets218.py absent at turn`,
  `ABSENT-SKIP scripts/test-tmpimage229.py absent at turn`,
  `seed: flipped count PASS: 6->3 rejected`, `ok   seed: flipped count PASS: 6->3 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`,
  `STATUS174/RELEASE195/HANGSYNTH158/ASSETS218/TMPIMAGE229/STOCKSESS40/PUSH269`,
  `EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status174.py`,
  `STATUS174-AUDIT.md`, `scripts/test-release195.py`, `RELEASE195-AUDIT.md`,
  `scripts/test-hangsynth158.py`, `HANGSYNTH158-AUDIT.md`,
  `scripts/test-assets218.py`, `ASSETS218-AUDIT.md`,
  `scripts/test-tmpimage229.py`, `TMPIMAGE229-AUDIT.md`,
  `scripts/test-stocksess40.py`, `STOCKSESS40-AUDIT.md`,
  `scripts/test-push269.py`, `PUSH269-AUDIT.md`,
  `scripts/test-push270.py`, `PUSH270-AUDIT.md`,
  `scripts/test-health208.py`, `HEALTH208-AUDIT.md`,
  `scripts/test-health207.py`, `HEALTH207-AUDIT.md`,
  `scripts/test-shafix88.py`, `SHAFIX88-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health209/` with count token
  flipped (`PASS: 6` → `PASS: 3`) must FAIL rc1
  (`logs/phase-health209-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health209-test-health209.py.log`).

## Cleanup

Scratch `tmp/phase-health209/` removed at lane end, verified absent
(`logs/phase-health209-cleanup.log`).
Deliverables only: `HEALTH209-AUDIT.md`, `scripts/test-health209.py`,
`logs/phase-health209-*.log`.
