# HEALTH242-AUDIT — harness health snapshot #242 (health241, health240, push292, push293, shafix95, stocksess48, hangsynth180, release224, assets251, tmpimage263, status194, safety1; 12 listed, 7 executed PASS listed, 0 executed FAIL listed, 5 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH242 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health242/`, removed at end).
Evidence: `logs/phase-health242-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried (0 this sweep, no retry).

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) pre-existing 3673 B at endprobe, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push292 ABSENT-SKIP at turn
(`logs/phase-health242-test-test-push292.py.log`), push293 ABSENT-SKIP at turn
(`logs/phase-health242-test-test-push293.py.log`), no remote-eq-HEAD lag failure line executed.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH242 in-flight state: brief states in-flight
STATUS194/RELEASE224/HANGSYNTH180/ASSETS251/TMPIMAGE263/STOCKSESS48/PUSH291
(HEALTH241 HEAD 1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5 stable PASS8/ABSENT4; actual start governs).
SHAFIX95 live verdict quoted: `Verdict: TRANSIENT-RACE-STOP-no-edit`; live lines `ok  live hangsynth178 PASS-live rc=0 PASS=True`, `ok  live status192 PASS-live rc=0 PASS=True`.

## HEAD (start/end)

- HEAD start (headstart): `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5`
  (`logs/phase-health242-headstart.log`).
- HEAD prerun: `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5`.
- HEAD turns: 12 listed + substitute at `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` (HEAD-at-turn in each log; stable through sweep turns).
- HEAD endprobe: `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` (stable through sweep turns and endprobe).
- HEAD end: see `logs/phase-health242-seed.log`, `logs/phase-health242-cleanup.log`, `logs/phase-health242-test-test-health242.py.log` at audit write; actual end governs there. Endprobe HEAD quoted above `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5`.
- HEALTH241 HEAD start `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` → endprobe `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` (HEALTH241 PASS8 FAIL0 ABSENT4); brief HEALTH242 context HEAD `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` (actual start governs `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5`).
- HEALTH241 HEAD 1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5→1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5 PASS8/FAIL0/ABSENT4
- Delta vs HEALTH241 (PASS8 FAIL0 ABSENT4): now PASS7/FAIL0/ABSENT5 — PASS -1, FAIL 0, ABSENT +1. health241 new executed PASS (health239 dropped from list); stocksess48 executed PASS replaces stockready49 slot; hangsynth180 ABSENT-SKIP (hangsynth179 PASS in HEALTH241); status194 ABSENT-SKIP (status193 PASS in HEALTH241); assets251 now executed PASS (ABSENT-SKIP in HEALTH241); tmpimage263 ABSENT-SKIP (tmpimage262 ABSENT-SKIP slot); push293 new ABSENT-SKIP slot; push292 still ABSENT-SKIP; release224 successor executed PASS (release223 PASS).
- ABSENT-SKIP: 5 at turn — `scripts/test-push292.py`, `scripts/test-push293.py`, `scripts/test-hangsynth180.py`, `scripts/test-tmpimage263.py`, `scripts/test-status194.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health242-test-shafix71-substitute.log`).
  `scripts/test-health241.py` PRESENT 4818 B at prerun/turn/endprobe; `HEALTH241-AUDIT.md` PRESENT 15189 B at prerun/endprobe;
  `scripts/test-health240.py` PRESENT 5079 B at prerun/turn/endprobe; `HEALTH240-AUDIT.md` PRESENT 15994 B at prerun/endprobe;
  `scripts/test-push292.py` ABSENT at prerun/turn/endprobe; `PUSH292-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-push293.py` ABSENT at prerun/turn/endprobe; `PUSH293-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix95.py` PRESENT 4150 B at prerun/turn/endprobe; `SHAFIX95-AUDIT.md` PRESENT 3887 B at prerun/endprobe;
  `scripts/test-stocksess48.py` PRESENT 11961 B at prerun/turn/endprobe; `STOCKSESS48-AUDIT.md` PRESENT 15033 B at prerun/endprobe;
  `scripts/test-hangsynth180.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH180-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-release224.py` PRESENT 14375 B at prerun/turn/endprobe; `RELEASE224-AUDIT.md` PRESENT 29609 B at prerun/endprobe;
  `scripts/test-assets251.py` PRESENT 6706 B at prerun/turn/endprobe; `ASSETS251-AUDIT.md` PRESENT 17092 B at prerun/endprobe;
  `scripts/test-tmpimage263.py` ABSENT at prerun/turn/endprobe; `TMPIMAGE263-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-status194.py` ABSENT at prerun/turn/endprobe; `STATUS194-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/turn/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe;
  `scripts/test-shafix71.py` PRESENT 2853 B at prerun/turn/endprobe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe.

## Results (13 table rows: 12 listed, 5 ABSENT-SKIP at turn, 1 substitute extra; 7 executed listed runs PASS + 0 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health241.py | 0 | (none) | logs/phase-health242-test-test-health241.py.log |
 | scripts/test-health240.py | 0 | (none) | logs/phase-health242-test-test-health240.py.log |
 | scripts/test-push292.py | ABSENT-SKIP | (none) | logs/phase-health242-test-test-push292.py.log |
 | scripts/test-push293.py | ABSENT-SKIP | (none) | logs/phase-health242-test-test-push293.py.log |
 | scripts/test-shafix95.py | 0 | (none) | logs/phase-health242-test-test-shafix95.py.log |
 | scripts/test-stocksess48.py | 0 | (none) | logs/phase-health242-test-test-stocksess48.py.log |
 | scripts/test-hangsynth180.py | ABSENT-SKIP | (none) | logs/phase-health242-test-test-hangsynth180.py.log |
 | scripts/test-release224.py | 0 | (none) | logs/phase-health242-test-test-release224.py.log |
 | scripts/test-assets251.py | 0 | (none) | logs/phase-health242-test-test-assets251.py.log |
 | scripts/test-tmpimage263.py | ABSENT-SKIP | (none) | logs/phase-health242-test-test-tmpimage263.py.log |
 | scripts/test-status194.py | ABSENT-SKIP | (none) | logs/phase-health242-test-test-status194.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health242-test-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health242-test-shafix71-substitute.log |

Per-log overall lines: health241 `PASS`;
health240 `PASS`;
push292 `ABSENT-SKIP scripts/test-push292.py absent at turn`;
push293 `ABSENT-SKIP scripts/test-push293.py absent at turn`;
shafix95 `PASS`;
stocksess48 `PASS`;
hangsynth180 `ABSENT-SKIP scripts/test-hangsynth180.py absent at turn`;
release224 `RESULT PASS`;
assets251 `RESULT PASS`;
tmpimage263 `ABSENT-SKIP scripts/test-tmpimage263.py absent at turn`;
status194 `ABSENT-SKIP scripts/test-status194.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push292/push293 ABSENT-SKIP at turn, no remote-eq-HEAD lag failure line executed (TRANSIENT-RACE count 0).

FAIL classification:

- FAIL-STATE: 0 — none executed FAIL this sweep.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push292/push293 ABSENT-SKIP at turn).
- ENV: 0 (no rc 124/timeout), one logged executed run each, FAIL not retried (0).
- ABSENT: 5 — `scripts/test-push292.py`, `scripts/test-push293.py`, `scripts/test-hangsynth180.py`, `scripts/test-tmpimage263.py`, `scripts/test-status194.py` absent at turn.
- PASS: 7 — `scripts/test-health241.py`, `scripts/test-health240.py`, `scripts/test-shafix95.py`, `scripts/test-stocksess48.py`, `scripts/test-release224.py`, `scripts/test-assets251.py`, `scripts/test-safety1.py`.
- TOTAL: 13 — 12 listed + 1 substitute extra (`scripts/test-shafix71.py`).
- FAIL harnesses (0): (none)
- FAIL-STATE harnesses (0): (none)
- TRANSIENT-RACE harnesses (0): (none)
- ABSENT harnesses (5): scripts/test-push292.py, scripts/test-push293.py, scripts/test-hangsynth180.py, scripts/test-tmpimage263.py, scripts/test-status194.py
- PASS harnesses (7): scripts/test-health241.py, scripts/test-health240.py, scripts/test-shafix95.py, scripts/test-stocksess48.py, scripts/test-release224.py, scripts/test-assets251.py, scripts/test-safety1.py
- `scripts/test-health241.py` — PASS rc0: script PRESENT 4818 B; `HEALTH241-AUDIT.md` PRESENT 15189 B; `PASS`; seed line `ok   seed: flipped count PASS: 8->7 rejected`.
- `scripts/test-health240.py` — PASS rc0: script PRESENT 5079 B; `HEALTH240-AUDIT.md` PRESENT 15994 B; `PASS`; seed line `ok   seed: flipped count PASS: 5->4 rejected`.
- `scripts/test-push292.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH292-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-push293.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH293-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix95.py` — PASS rc0: script PRESENT 4150 B; `SHAFIX95-AUDIT.md` PRESENT 3887 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live lines `ok  live hangsynth178 PASS-live rc=0 PASS=True`, `ok  live status192 PASS-live rc=0 PASS=True`; overall tokens `RESULT PASS`, `Verdict: TRANSIENT-RACE-STOP-no-edit`. Prior HEALTH240 fail lines quoted by shafix95/health240/health241: `RESULT FAIL: 9 checks failed`; `FAIL MISSING token: b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a`; `FAIL MISSING token: out/Mu-a71-boot12-fd12.img`; `FAIL MISSING token: MemoryProtectionSupport.c(529)`; `FAIL MISSING token: Gcd.c(2791)`; `RESULT FAIL (3 fails)`; `FAIL audit token missing: 'scripts/test-phoneready45.py'`; `FAIL audit token missing: 'scripts/test-push287.py'`; `FAIL audit token missing: 'scripts/test-tmpimage258.py'`.
- `scripts/test-stocksess48.py` — PASS rc0: script PRESENT 11961 B; `STOCKSESS48-AUDIT.md` PRESENT 15033 B; overall `PASS`; seed lines `ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected`, `ok   seed: flipped CP-PRESENT: NO token rejected`.
- `scripts/test-hangsynth180.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `HANGSYNTH180-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-release224.py` — PASS rc0: script PRESENT 14375 B at prerun/turn/endprobe; `RELEASE224-AUDIT.md` PRESENT 29609 B at prerun/endprobe; overall `RESULT PASS`.
- `scripts/test-assets251.py` — PASS rc0: script PRESENT 6706 B at prerun/turn/endprobe; `ASSETS251-AUDIT.md` PRESENT 17092 B at prerun/endprobe; overall `RESULT PASS`.
- `scripts/test-tmpimage263.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `TMPIMAGE263-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-status194.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `STATUS194-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe; overall `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name pre-existing 3673 B at endprobe, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS194 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status194.py` ABSENT at prerun/turn/endprobe; `STATUS194-AUDIT.md` ABSENT at prerun/endprobe.
- RELEASE224 — in flight per brief, executed PASS here:
  `scripts/test-release224.py` PRESENT 14375 B at prerun/turn/endprobe; `RELEASE224-AUDIT.md` PRESENT 29609 B at prerun/endprobe.
- HANGSYNTH180 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth180.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH180-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS251 — in flight per brief, executed PASS here:
  `scripts/test-assets251.py` PRESENT 6706 B at prerun/turn/endprobe; `ASSETS251-AUDIT.md` PRESENT 17092 B at prerun/endprobe.
- TMPIMAGE263 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-tmpimage263.py` ABSENT at prerun/turn/endprobe; `TMPIMAGE263-AUDIT.md` ABSENT at prerun/endprobe.
- STOCKSESS48 — in flight per brief, executed PASS here:
  `scripts/test-stocksess48.py` PRESENT 11961 B at prerun/turn/endprobe; `STOCKSESS48-AUDIT.md` PRESENT 15033 B at prerun/endprobe.
- PUSH291 — in flight per brief, not in listed 12 here, not run:
  stated in-flight only; push292/push293 listed here ABSENT-SKIP (see above).

## Harness / seed / cleanup

- Harness: `scripts/test-health242.py` (stdlib only, token asserts on this audit; default validates `HEALTH242-AUDIT.md`, `<path>` validates that file instead).
- Seed: flipped count token in tmp copy must FAIL rc1; harness internal seed line `ok   seed: flipped count PASS: 7->6 rejected` (flips `PASS: 7` to `PASS: 6`, count token rejected). tmp audit FAIL rc1 expected via seed run (`logs/phase-health242-seed.log`).
- Post-cleanup PASS: `scripts/test-health242.py` PASS rc0 after tmp seed copy removed (`logs/phase-health242-test-test-health242.py.log`, `logs/phase-health242-cleanup.log`).
- Scratch `tmp/phase-health242/` removed at end; verify absent recorded in cleanup log.
- Delta vs HEALTH241: PASS8/FAIL0/ABSENT4 (HEALTH241) -> PASS7/FAIL0/ABSENT5 (HEALTH242); PASS8 FAIL0 ABSENT4; now PASS7 FAIL0 ABSENT5. Compact: PASS7/FAIL0/ABSENT5-push292,push293,hangsynth180,tmpimage263,status194; prior compact PASS8/FAIL0/ABSENT4-push291,push292,assets251,tmpimage262.
- Runner note: HEALTH242 harness seed flips `PASS: 7` -> `PASS: 6`; also quoted prior seed lines `ok   seed: flipped count PASS: 8->7 rejected`, `ok   seed: flipped count PASS: 5->4 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`, `ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected`, `ok   seed: flipped CP-PRESENT: NO token rejected`.
