# HEALTH247-AUDIT — harness health snapshot #247 (health246, health245, push295, push296, shafix97, devsess48, hangsynth182, release230, assets256, tmpimage269, status197, safety1; 12 listed, 8 executed PASS listed, 0 executed FAIL listed, 4 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH247 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health247/`, removed at end).
Evidence: `logs/phase-health247-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried (0 this sweep, no retry).

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push295 ABSENT-SKIP at turn
(`logs/phase-health247-test-test-push295.py.log`), push296 ABSENT-SKIP at turn
(`logs/phase-health247-test-test-push296.py.log`), no remote-eq-HEAD lag failure line executed.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH247 in-flight state: brief states in-flight
STATUS197/RELEASE230/HANGSYNTH182/ASSETS256/TMPIMAGE269/DEVSESS48/PUSH295
(HEALTH246 HEAD 83b26d76eb5294a1666d985582b7bcd3c1f9f8b2 stable PASS7/ABSENT5; actual start governs).
Actual start HEAD `83b26d76eb5294a1666d985582b7bcd3c1f9f8b2` governs.
SHAFIX97 live-verdict tokens quoted: `Verdict: TRANSIENT-RACE-STOP-no-edit`; live lines `ok  live assets254 PASS-live rc=0 PASS=True`, `ok  live status194 PASS-live rc=0 PASS=True` (the latter quoted via health246/health245 harness lines).

## HEAD (start/end)

- HEAD start (headstart): `83b26d76eb5294a1666d985582b7bcd3c1f9f8b2`
  (`logs/phase-health247-headstart.log`).
- HEAD prerun: `83b26d76eb5294a1666d985582b7bcd3c1f9f8b2`.
- HEAD turns: 12 listed + substitute at `83b26d76eb5294a1666d985582b7bcd3c1f9f8b2` (HEAD-at-turn in each log; stable through sweep turns).
- HEAD endprobe: `83b26d76eb5294a1666d985582b7bcd3c1f9f8b2` (stable through sweep turns and endprobe, `logs/phase-health247-endprobe.log`, `logs/phase-health247-headend.log`).
- HEAD end: see `logs/phase-health247-seed.log`, `logs/phase-health247-cleanup.log`, `logs/phase-health247-test-test-health247.py.log` at audit write; actual end governs there. Endprobe HEAD quoted above `83b26d76eb5294a1666d985582b7bcd3c1f9f8b2`.
- HEALTH246 HEAD start `83b26d76eb5294a1666d985582b7bcd3c1f9f8b2` → endprobe `83b26d76eb5294a1666d985582b7bcd3c1f9f8b2` (HEALTH246 PASS7 FAIL0 ABSENT5); brief HEALTH247 context HEAD `83b26d76eb5294a1666d985582b7bcd3c1f9f8b2` (actual start governs `83b26d76eb5294a1666d985582b7bcd3c1f9f8b2`).
- HEALTH246 HEAD 83b26d76eb5294a1666d985582b7bcd3c1f9f8b2 stable PASS7/FAIL0/ABSENT5
- Delta vs HEALTH246 (PASS7 FAIL0 ABSENT5): now PASS8/FAIL0/ABSENT4 — PASS +1, FAIL 0, ABSENT -1. health246 new executed PASS; health245 carried PASS; push295 still ABSENT-SKIP; push296 new listed ABSENT-SKIP; shafix97 carried PASS; devsess48 new listed ABSENT-SKIP; hangsynth182 now executed PASS (ABSENT in HEALTH246); release230 now executed PASS (ABSENT in HEALTH246); assets256 now executed PASS (ABSENT in HEALTH246); tmpimage269 successor ABSENT-SKIP at turn (tmpimage268 PASS in HEALTH246); status197 now executed PASS (ABSENT in HEALTH246); safety1 carried PASS. PASS7 FAIL0 ABSENT5 -> PASS8 FAIL0 ABSENT4.
- ABSENT-SKIP: 4 at turn — `scripts/test-push295.py`, `scripts/test-push296.py`, `scripts/test-devsess48.py`, `scripts/test-tmpimage269.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health247-test-shafix71-substitute.log`).
  `scripts/test-health246.py` PRESENT 5674 B at prerun/endprobe; `HEALTH246-AUDIT.md` PRESENT 16970 B at prerun/endprobe;
  `scripts/test-health245.py` PRESENT 5365 B at prerun/endprobe; `HEALTH245-AUDIT.md` PRESENT 16984 B at prerun/endprobe;
  `scripts/test-push295.py` ABSENT at prerun/turn/endprobe; `PUSH295-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-push296.py` ABSENT at prerun/turn/endprobe; `PUSH296-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix97.py` PRESENT 3310 B at prerun/endprobe; `SHAFIX97-AUDIT.md` PRESENT 3264 B at prerun/endprobe;
  `scripts/test-devsess48.py` ABSENT at prerun/turn/endprobe; `DEVSESS48-AUDIT.md` PRESENT 19986 B at prerun/endprobe;
  `scripts/test-hangsynth182.py` PRESENT 14211 B at prerun/turn/endprobe; `HANGSYNTH182-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-release230.py` PRESENT 14416 B at prerun/turn/endprobe; `RELEASE230-AUDIT.md` PRESENT 29305 B at prerun/endprobe;
  `scripts/test-assets256.py` PRESENT 8686 B at prerun/turn/endprobe; `ASSETS256-AUDIT.md` PRESENT 19660 B at prerun/endprobe;
  `scripts/test-tmpimage269.py` ABSENT at prerun/turn/endprobe; `TMPIMAGE269-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-status197.py` PRESENT 18377 B at prerun/turn/endprobe; `STATUS197-AUDIT.md` PRESENT 60298 B at prerun/endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/turn/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe;
  `scripts/test-shafix71.py` PRESENT 2853 B at prerun/turn/endprobe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe.

## Results (13 table rows: 12 listed, 4 ABSENT-SKIP at turn, 1 substitute extra; 8 executed listed runs PASS + 0 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health246.py | 0 | (none) | logs/phase-health247-test-test-health246.py.log |
 | scripts/test-health245.py | 0 | (none) | logs/phase-health247-test-test-health245.py.log |
 | scripts/test-push295.py | ABSENT-SKIP | (none) | logs/phase-health247-test-test-push295.py.log |
 | scripts/test-push296.py | ABSENT-SKIP | (none) | logs/phase-health247-test-test-push296.py.log |
 | scripts/test-shafix97.py | 0 | (none) | logs/phase-health247-test-test-shafix97.py.log |
 | scripts/test-devsess48.py | ABSENT-SKIP | (none) | logs/phase-health247-test-test-devsess48.py.log |
 | scripts/test-hangsynth182.py | 0 | (none) | logs/phase-health247-test-test-hangsynth182.py.log |
 | scripts/test-release230.py | 0 | (none) | logs/phase-health247-test-test-release230.py.log |
 | scripts/test-assets256.py | 0 | (none) | logs/phase-health247-test-test-assets256.py.log |
 | scripts/test-tmpimage269.py | ABSENT-SKIP | (none) | logs/phase-health247-test-test-tmpimage269.py.log |
 | scripts/test-status197.py | 0 | (none) | logs/phase-health247-test-test-status197.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health247-test-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health247-test-shafix71-substitute.log |

Per-log overall lines: health246 `PASS`;
health245 `PASS`;
push295 `ABSENT-SKIP scripts/test-push295.py absent at turn`;
push296 `ABSENT-SKIP scripts/test-push296.py absent at turn`;
shafix97 `PASS`;
devsess48 `ABSENT-SKIP scripts/test-devsess48.py absent at turn`;
hangsynth182 `RESULT PASS`;
release230 `RESULT PASS`;
assets256 `RESULT PASS`;
tmpimage269 `ABSENT-SKIP scripts/test-tmpimage269.py absent at turn`;
status197 `RESULT PASS`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS` / `RESULT PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push295/push296 ABSENT-SKIP at turn, no remote-eq-HEAD lag failure line executed (TRANSIENT-RACE count 0).

FAIL classification:

- FAIL-STATE: 0 — (none) this sweep.
- FAIL: 0 — (none) this sweep.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push295 ABSENT-SKIP at turn, push296 ABSENT-SKIP at turn).
- ENV: 0 (no rc 124/timeout), one logged executed run each, FAIL not retried (0 FAIL this sweep).
- ABSENT: 4 — `scripts/test-push295.py`, `scripts/test-push296.py`, `scripts/test-devsess48.py`, `scripts/test-tmpimage269.py` absent at turn.
- PASS: 8 — `scripts/test-health246.py`, `scripts/test-health245.py`, `scripts/test-shafix97.py`, `scripts/test-hangsynth182.py`, `scripts/test-release230.py`, `scripts/test-assets256.py`, `scripts/test-status197.py`, `scripts/test-safety1.py`.
- TOTAL: 13 — 12 listed + 1 substitute extra (`scripts/test-shafix71.py`).
- OBSOLETE-BY-DESIGN: 0 — excluded exact4 not executed, see below.
- FAIL harnesses (0): (none)
- FAIL-STATE harnesses (0): (none)
- TRANSIENT-RACE harnesses (0): (none)
- ABSENT harnesses (4): scripts/test-push295.py, scripts/test-push296.py, scripts/test-devsess48.py, scripts/test-tmpimage269.py
- PASS harnesses (8): scripts/test-health246.py, scripts/test-health245.py, scripts/test-shafix97.py, scripts/test-hangsynth182.py, scripts/test-release230.py, scripts/test-assets256.py, scripts/test-status197.py, scripts/test-safety1.py
- `scripts/test-health246.py` — PASS rc0: script PRESENT 5674 B; `HEALTH246-AUDIT.md` PRESENT 16970 B; `PASS`; seed line `ok   seed: flipped count PASS: 7->6 rejected`.
- `scripts/test-health245.py` — PASS rc0: script PRESENT 5365 B; `HEALTH245-AUDIT.md` PRESENT 16984 B; `PASS`; seed line `ok   seed: flipped count PASS: 9->8 rejected`.
- `scripts/test-push295.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH295-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-push296.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH296-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix97.py` — PASS rc0: script PRESENT 3310 B; `SHAFIX97-AUDIT.md` PRESENT 3264 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live line `ok  live assets254 PASS-live rc=0 PASS=True`; overall tokens `RESULT PASS`, `Verdict: TRANSIENT-RACE-STOP-no-edit`. Prior HEALTH246/245/244 fail lines quoted by shafix97/health245/health246: `RESULT FAIL: 9 checks failed`; `FAIL MISSING token: b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a`; `FAIL MISSING token: out/Mu-a71-boot12-fd12.img`; `FAIL MISSING token: MemoryProtectionSupport.c(529)`; `FAIL MISSING token: Gcd.c(2791)`; `RESULT FAIL (3 fails)`; `FAIL audit token missing: 'RUNBOOK-CURRENT'`; `FAIL audit token missing: '64a3f6bb3488aabe17a65ede97dee20dfbb6fc82'`; `FAIL audit token missing: 'tmp/phase-push290'`; `FAIL audit token missing: 'scripts/test-phoneready45.py'`; `FAIL audit token missing: 'scripts/test-push287.py'`; `FAIL audit token missing: 'scripts/test-tmpimage258.py'`; assets254 prior fail verbatim `RESULT FAIL missing=['34848.464/40263.464/34862.464', '90108f5aabf8acbd276bb27956e3c9510a58f085', '90108f5a', '90108f5']` now TRANSIENT-RACE per SHAFIX97.
- `scripts/test-devsess48.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `DEVSESS48-AUDIT.md` PRESENT 19986 B at prerun/endprobe.
- `scripts/test-hangsynth182.py` — PASS rc0: script PRESENT 14211 B at prerun/turn/endprobe; `HANGSYNTH182-AUDIT.md` ABSENT at prerun/endprobe; overall `RESULT PASS`.
- `scripts/test-release230.py` — PASS rc0: script PRESENT 14416 B at prerun/turn/endprobe; `RELEASE230-AUDIT.md` PRESENT 29305 B at prerun/endprobe; overall `RESULT PASS`.
- `scripts/test-assets256.py` — PASS rc0: script PRESENT 8686 B at prerun/turn/endprobe; `ASSETS256-AUDIT.md` PRESENT 19660 B at prerun/endprobe; overall `RESULT PASS`.
- `scripts/test-tmpimage269.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `TMPIMAGE269-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-status197.py` — PASS rc0: script PRESENT 18377 B at prerun/turn/endprobe; `STATUS197-AUDIT.md` PRESENT 60298 B at prerun/endprobe; overall `RESULT PASS`.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe; overall `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS197 — in flight per brief, executed PASS here:
  `scripts/test-status197.py` PRESENT 18377 B at prerun/turn/endprobe; `STATUS197-AUDIT.md` PRESENT 60298 B at prerun/endprobe.
- RELEASE230 — in flight per brief, executed PASS here:
  `scripts/test-release230.py` PRESENT 14416 B at prerun/turn/endprobe; `RELEASE230-AUDIT.md` PRESENT 29305 B at prerun/endprobe.
- HANGSYNTH182 — in flight per brief, executed PASS here:
  `scripts/test-hangsynth182.py` PRESENT 14211 B at prerun/turn/endprobe; `HANGSYNTH182-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS256 — in flight per brief, executed PASS here:
  `scripts/test-assets256.py` PRESENT 8686 B at prerun/turn/endprobe; `ASSETS256-AUDIT.md` PRESENT 19660 B at prerun/endprobe.
- TMPIMAGE269 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-tmpimage269.py` ABSENT at prerun/turn/endprobe; `TMPIMAGE269-AUDIT.md` ABSENT at prerun/endprobe.
- DEVSESS48 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-devsess48.py` ABSENT at prerun/turn/endprobe; `DEVSESS48-AUDIT.md` PRESENT 19986 B at prerun/endprobe.
- PUSH295 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-push295.py` ABSENT at prerun/turn/endprobe; `PUSH295-AUDIT.md` ABSENT at prerun/endprobe; push296 listed here ABSENT-SKIP.

## Harness / seed / cleanup

- Harness: `scripts/test-health247.py` (stdlib only, token asserts on this audit; default validates `HEALTH247-AUDIT.md`, `<path>` validates that file instead).
- Seed: flipped count token in tmp copy must FAIL rc1; harness internal seed line `ok   seed: flipped count PASS: 8->7 rejected` (flips `PASS: 8` to `PASS: 7`, count token rejected). tmp audit FAIL rc1 expected via seed run (`logs/phase-health247-seed.log`).
- Post-cleanup PASS: `scripts/test-health247.py` PASS rc0 after tmp seed copy removed (`logs/phase-health247-test-test-health247.py.log`, `logs/phase-health247-cleanup.log`).
- Scratch `tmp/phase-health247/` removed at end; verify absent recorded in cleanup log.
- Delta vs HEALTH246: PASS7/FAIL0/ABSENT5 (HEALTH246) -> PASS8/FAIL0/ABSENT4 (HEALTH247); PASS7 FAIL0 ABSENT5; now PASS8 FAIL0 ABSENT4. Compact: PASS8/FAIL0/ABSENT4-push295,push296,devsess48,tmpimage269; prior compact PASS7/FAIL0/ABSENT5-push295,hangsynth182,release230,assets256,status197.
- Runner note: HEALTH247 harness seed flips `PASS: 8` -> `PASS: 7`; also quoted prior seed lines `ok   seed: flipped count PASS: 7->6 rejected`, `ok   seed: flipped count PASS: 9->8 rejected`, `ok   seed: flipped count PASS: 6->5 rejected`, `ok   seed: flipped count PASS: 8->7 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`, `ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected`, `ok   seed: flipped CP-PRESENT: NO token rejected`.
