# HEALTH243-AUDIT — harness health snapshot #243 (health242, health241, push292, push293, shafix95, pitgate44, hangsynth180, release225, assets252, tmpimage264, status194, safety1; 12 listed, 7 executed PASS listed, 1 executed FAIL listed, 4 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH243 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health243/`, removed at end).
Evidence: `logs/phase-health243-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried (1 this sweep, no retry).

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) pre-existing 3673 B at endprobe, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push292 ABSENT-SKIP at turn
(`logs/phase-health243-test-test-push292.py.log`), push293 ABSENT-SKIP at turn
(`logs/phase-health243-test-test-push293.py.log`), no remote-eq-HEAD lag failure line executed.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH243 in-flight state: brief states in-flight
STATUS194/RELEASE225/HANGSYNTH180/ASSETS252/TMPIMAGE264/PITGATE44/PUSH292
(HEALTH242 HEAD 1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5 stable PASS7/ABSENT5; actual start governs).
SHAFIX95 live verdict quoted: `Verdict: TRANSIENT-RACE-STOP-no-edit`; live lines `ok  live hangsynth178 PASS-live rc=0 PASS=True`, `ok  live status192 PASS-live rc=0 PASS=True`.

## HEAD (start/end)

- HEAD start (headstart): `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5`
  (`logs/phase-health243-headstart.log`).
- HEAD prerun: `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5`.
- HEAD turns: 12 listed + substitute at `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` (HEAD-at-turn in each log; stable through sweep turns).
- HEAD endprobe: `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` (stable through sweep turns and endprobe).
- HEAD end: see `logs/phase-health243-seed.log`, `logs/phase-health243-cleanup.log`, `logs/phase-health243-test-test-health243.py.log` at audit write; actual end governs there. Endprobe HEAD quoted above `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5`. External HEAD move observed during seed/cleanup: `2651c077c5e64a976ab8f81b47167e13b2d0c94b` (other lane commit landing, sweep turns/endprobe were at start HEAD above).
- HEALTH242 HEAD start `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` → endprobe `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` (HEALTH242 PASS7 FAIL0 ABSENT5); brief HEALTH243 context HEAD `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` (actual start governs `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5`).
- HEALTH242 HEAD 1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5→1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5 PASS7/FAIL0/ABSENT5
- Delta vs HEALTH242 (PASS7 FAIL0 ABSENT5): now PASS7/FAIL1/ABSENT4 — PASS 0, FAIL +1, ABSENT -1. health242 new executed PASS (health240 dropped from list); pitgate44 new executed PASS replaces stocksess48 slot; release225 successor executed PASS (release224 PASS in HEALTH242); assets252 successor executed PASS (assets251 PASS in HEALTH242); status194 now executed FAIL rc1 (ABSENT-SKIP in HEALTH242); tmpimage264 ABSENT-SKIP successor (tmpimage263 ABSENT-SKIP slot); push292/push293/hangsynth180 still ABSENT-SKIP.
- ABSENT-SKIP: 4 at turn — `scripts/test-push292.py`, `scripts/test-push293.py`, `scripts/test-hangsynth180.py`, `scripts/test-tmpimage264.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health243-test-shafix71-substitute.log`).
  `scripts/test-health242.py` PRESENT 4889 B at prerun/turn/endprobe; `HEALTH242-AUDIT.md` PRESENT 14994 B at prerun/endprobe;
  `scripts/test-health241.py` PRESENT 4818 B at prerun/turn/endprobe; `HEALTH241-AUDIT.md` PRESENT 15189 B at prerun/endprobe;
  `scripts/test-push292.py` ABSENT at prerun/turn/endprobe; `PUSH292-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-push293.py` ABSENT at prerun/turn/endprobe; `PUSH293-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix95.py` PRESENT 4150 B at prerun/turn/endprobe; `SHAFIX95-AUDIT.md` PRESENT 3887 B at prerun/endprobe;
  `scripts/test-pitgate44.py` PRESENT 8061 B at prerun/turn/endprobe; `PITGATE44-AUDIT.md` PRESENT 9480 B at prerun/endprobe;
  `scripts/test-hangsynth180.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH180-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-release225.py` PRESENT 14473 B at prerun/turn/endprobe; `RELEASE225-AUDIT.md` PRESENT 31120 B at prerun/endprobe;
  `scripts/test-assets252.py` PRESENT 6978 B at prerun/turn/endprobe; `ASSETS252-AUDIT.md` PRESENT 17509 B at prerun/endprobe;
  `scripts/test-tmpimage264.py` ABSENT at prerun/turn/endprobe; `TMPIMAGE264-AUDIT.md` ABSENT at prerun, PRESENT 20600 B at endprobe;
  `scripts/test-status194.py` PRESENT 17858 B at prerun/turn/endprobe; `STATUS194-AUDIT.md` PRESENT 60934 B at prerun/endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/turn/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe;
  `scripts/test-shafix71.py` PRESENT 2853 B at prerun/turn/endprobe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe.

## Results (13 table rows: 12 listed, 4 ABSENT-SKIP at turn, 1 substitute extra; 7 executed listed runs PASS + 1 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health242.py | 0 | (none) | logs/phase-health243-test-test-health242.py.log |
 | scripts/test-health241.py | 0 | (none) | logs/phase-health243-test-test-health241.py.log |
 | scripts/test-push292.py | ABSENT-SKIP | (none) | logs/phase-health243-test-test-push292.py.log |
 | scripts/test-push293.py | ABSENT-SKIP | (none) | logs/phase-health243-test-test-push293.py.log |
 | scripts/test-shafix95.py | 0 | (none) | logs/phase-health243-test-test-shafix95.py.log |
 | scripts/test-pitgate44.py | 0 | (none) | logs/phase-health243-test-test-pitgate44.py.log |
 | scripts/test-hangsynth180.py | ABSENT-SKIP | (none) | logs/phase-health243-test-test-hangsynth180.py.log |
 | scripts/test-release225.py | 0 | (none) | logs/phase-health243-test-test-release225.py.log |
 | scripts/test-assets252.py | 0 | (none) | logs/phase-health243-test-test-assets252.py.log |
 | scripts/test-tmpimage264.py | ABSENT-SKIP | (none) | logs/phase-health243-test-test-tmpimage264.py.log |
 | scripts/test-status194.py | 1 | FAIL audit token missing: 'RUNBOOK-CURRENT'; FAIL audit token missing: '64a3f6bb3488aabe17a65ede97dee20dfbb6fc82'; FAIL audit token missing: 'tmp/phase-push290'; RESULT FAIL (3 fails) | logs/phase-health243-test-test-status194.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health243-test-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health243-test-shafix71-substitute.log |

Per-log overall lines: health242 `PASS`;
health241 `PASS`;
push292 `ABSENT-SKIP scripts/test-push292.py absent at turn`;
push293 `ABSENT-SKIP scripts/test-push293.py absent at turn`;
shafix95 `PASS`;
pitgate44 `RESULT PASS: 0 failure(s), 62 checks`;
hangsynth180 `ABSENT-SKIP scripts/test-hangsynth180.py absent at turn`;
release225 `RESULT PASS`;
assets252 `RESULT PASS`;
tmpimage264 `ABSENT-SKIP scripts/test-tmpimage264.py absent at turn`;
status194 `RESULT FAIL (3 fails)`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push292/push293 ABSENT-SKIP at turn, no remote-eq-HEAD lag failure line executed (TRANSIENT-RACE count 0).

FAIL classification:

- FAIL-STATE: 1 — `scripts/test-status194.py` rc1, 3 fails verbatim above.
- FAIL: 1 — same single executed FAIL (status194 rc1).
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push292/push293 ABSENT-SKIP at turn).
- ENV: 0 (no rc 124/timeout), one logged executed run each, FAIL not retried (status194 rc1 not retried).
- ABSENT: 4 — `scripts/test-push292.py`, `scripts/test-push293.py`, `scripts/test-hangsynth180.py`, `scripts/test-tmpimage264.py` absent at turn.
- PASS: 7 — `scripts/test-health242.py`, `scripts/test-health241.py`, `scripts/test-shafix95.py`, `scripts/test-pitgate44.py`, `scripts/test-release225.py`, `scripts/test-assets252.py`, `scripts/test-safety1.py`.
- TOTAL: 13 — 12 listed + 1 substitute extra (`scripts/test-shafix71.py`).
- FAIL harnesses (1): scripts/test-status194.py
- FAIL-STATE harnesses (1): scripts/test-status194.py
- TRANSIENT-RACE harnesses (0): (none)
- ABSENT harnesses (4): scripts/test-push292.py, scripts/test-push293.py, scripts/test-hangsynth180.py, scripts/test-tmpimage264.py
- PASS harnesses (7): scripts/test-health242.py, scripts/test-health241.py, scripts/test-shafix95.py, scripts/test-pitgate44.py, scripts/test-release225.py, scripts/test-assets252.py, scripts/test-safety1.py
- `scripts/test-health242.py` — PASS rc0: script PRESENT 4889 B; `HEALTH242-AUDIT.md` PRESENT 14994 B; `PASS`; seed line `ok   seed: flipped count PASS: 7->6 rejected`.
- `scripts/test-health241.py` — PASS rc0: script PRESENT 4818 B; `HEALTH241-AUDIT.md` PRESENT 15189 B; `PASS`; seed line `ok   seed: flipped count PASS: 8->7 rejected`.
- `scripts/test-push292.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH292-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-push293.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH293-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix95.py` — PASS rc0: script PRESENT 4150 B; `SHAFIX95-AUDIT.md` PRESENT 3887 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live lines `ok  live hangsynth178 PASS-live rc=0 PASS=True`, `ok  live status192 PASS-live rc=0 PASS=True`; overall tokens `RESULT PASS`, `Verdict: TRANSIENT-RACE-STOP-no-edit`. Prior HEALTH240 fail lines quoted by shafix95/health240/health241/health242: `RESULT FAIL: 9 checks failed`; `FAIL MISSING token: b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a`; `FAIL MISSING token: out/Mu-a71-boot12-fd12.img`; `FAIL MISSING token: MemoryProtectionSupport.c(529)`; `FAIL MISSING token: Gcd.c(2791)`; `RESULT FAIL (3 fails)`; `FAIL audit token missing: 'scripts/test-phoneready45.py'`; `FAIL audit token missing: 'scripts/test-push287.py'`; `FAIL audit token missing: 'scripts/test-tmpimage258.py'`.
- `scripts/test-pitgate44.py` — PASS rc0: script PRESENT 8061 B at prerun/turn/endprobe; `PITGATE44-AUDIT.md` PRESENT 9480 B at prerun/endprobe; overall `RESULT PASS: 0 failure(s), 62 checks`; live parser line `live parser rc=2 stdout='BOOT-SIZE-NOT-FOUND\n' stderr='BOOT-SIZE-NOT-FOUND\n'`.
- `scripts/test-hangsynth180.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `HANGSYNTH180-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-release225.py` — PASS rc0: script PRESENT 14473 B at prerun/turn/endprobe; `RELEASE225-AUDIT.md` PRESENT 31120 B at prerun/endprobe; overall `RESULT PASS`.
- `scripts/test-assets252.py` — PASS rc0: script PRESENT 6978 B at prerun/turn/endprobe; `ASSETS252-AUDIT.md` PRESENT 17509 B at prerun/endprobe; overall `RESULT PASS`.
- `scripts/test-tmpimage264.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `TMPIMAGE264-AUDIT.md` ABSENT at prerun, PRESENT 20600 B at endprobe.
- `scripts/test-status194.py` — FAIL rc1 FAIL-STATE: script PRESENT 17858 B at prerun/turn/endprobe; `STATUS194-AUDIT.md` PRESENT 60934 B at prerun/endprobe; fails verbatim `FAIL audit token missing: 'RUNBOOK-CURRENT'`; `FAIL audit token missing: '64a3f6bb3488aabe17a65ede97dee20dfbb6fc82'`; `FAIL audit token missing: 'tmp/phase-push290'`; overall `RESULT FAIL (3 fails)`; not retried.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe; overall `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name pre-existing 3673 B at endprobe, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS194 — in flight per brief, executed FAIL here:
  `scripts/test-status194.py` PRESENT 17858 B at prerun/turn/endprobe; `STATUS194-AUDIT.md` PRESENT 60934 B at prerun/endprobe; FAIL rc1 verbatim above.
- RELEASE225 — in flight per brief, executed PASS here:
  `scripts/test-release225.py` PRESENT 14473 B at prerun/turn/endprobe; `RELEASE225-AUDIT.md` PRESENT 31120 B at prerun/endprobe.
- HANGSYNTH180 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth180.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH180-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS252 — in flight per brief, executed PASS here:
  `scripts/test-assets252.py` PRESENT 6978 B at prerun/turn/endprobe; `ASSETS252-AUDIT.md` PRESENT 17509 B at prerun/endprobe.
- TMPIMAGE264 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-tmpimage264.py` ABSENT at prerun/turn/endprobe; `TMPIMAGE264-AUDIT.md` ABSENT at prerun, PRESENT 20600 B at endprobe.
- PITGATE44 — in flight per brief, executed PASS here:
  `scripts/test-pitgate44.py` PRESENT 8061 B at prerun/turn/endprobe; `PITGATE44-AUDIT.md` PRESENT 9480 B at prerun/endprobe.
- PUSH292 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push292.py` ABSENT at prerun/turn/endprobe; `PUSH292-AUDIT.md` ABSENT at prerun/endprobe; push293 also listed here ABSENT-SKIP (see above).

## Harness / seed / cleanup

- Harness: `scripts/test-health243.py` (stdlib only, token asserts on this audit; default validates `HEALTH243-AUDIT.md`, `<path>` validates that file instead).
- Seed: flipped count token in tmp copy must FAIL rc1; harness internal seed line `ok   seed: flipped count PASS: 7->6 rejected` (flips `PASS: 7` to `PASS: 6`, count token rejected). tmp audit FAIL rc1 expected via seed run (`logs/phase-health243-seed.log`).
- Post-cleanup PASS: `scripts/test-health243.py` PASS rc0 after tmp seed copy removed (`logs/phase-health243-test-test-health243.py.log`, `logs/phase-health243-cleanup.log`).
- Scratch `tmp/phase-health243/` removed at end; verify absent recorded in cleanup log.
- Delta vs HEALTH242: PASS7/FAIL0/ABSENT5 (HEALTH242) -> PASS7/FAIL1/ABSENT4 (HEALTH243); PASS7 FAIL0 ABSENT5; now PASS7 FAIL1 ABSENT4. Compact: PASS7/FAIL1/ABSENT4-push292,push293,hangsynth180,tmpimage264; prior compact PASS7/FAIL0/ABSENT5-push292,push293,hangsynth180,tmpimage263,status194.
- Runner note: HEALTH243 harness seed flips `PASS: 7` -> `PASS: 6`; also quoted prior seed lines `ok   seed: flipped count PASS: 7->6 rejected`, `ok   seed: flipped count PASS: 8->7 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`, `ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected`, `ok   seed: flipped CP-PRESENT: NO token rejected`.
