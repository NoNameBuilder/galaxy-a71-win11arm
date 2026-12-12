# HEALTH248-AUDIT — harness health snapshot #248 (health247, health246, push295, push296, shafix97, photorec46, hangsynth183, release231, assets257, tmpimage269, status198, safety1; 12 listed, 7 executed PASS listed, 0 executed FAIL listed, 5 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH248 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health248/`, removed at end).
Evidence: `logs/phase-health248-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried (0 this sweep, no retry).

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push295 executed PASS rc0 with
`PASS remote-eq-HEAD remote=1c025a60d27608f4427fccb4072dd4f9fe483401 HEAD=1c025a60d27608f4427fccb4072dd4f9fe483401 COMMIT=1c025a60d27608f4427fccb4072dd4f9fe483401`,
push296 ABSENT-SKIP at turn
(`logs/phase-health248-test-test-push296.py.log`), no remote-eq-HEAD lag failure line executed.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH248 in-flight state: brief states in-flight
STATUS198/RELEASE231/HANGSYNTH183/ASSETS257/TMPIMAGE269/PHOTOREC46/PUSH295
(HEALTH247 HEAD 83b26d76eb5294a1666d985582b7bcd3c1f9f8b2 stable PASS8/ABSENT4; actual start governs).
Actual start HEAD `1c025a60d27608f4427fccb4072dd4f9fe483401` governs.
SHAFIX97 live-verdict tokens quoted: `Verdict: TRANSIENT-RACE-STOP-no-edit`; live lines `ok  live assets254 PASS-live rc=0 PASS=True`, `ok  live status194 PASS-live rc=0 PASS=True` (the latter quoted via health246/health247 harness lines).

## HEAD (start/end)

- HEAD start (headstart): `1c025a60d27608f4427fccb4072dd4f9fe483401`
  (`logs/phase-health248-headstart.log`).
- HEAD prerun: `1c025a60d27608f4427fccb4072dd4f9fe483401`.
- HEAD turns: 12 listed + substitute at `1c025a60d27608f4427fccb4072dd4f9fe483401` (HEAD-at-turn in each log; stable through sweep turns).
- HEAD endprobe: `1c025a60d27608f4427fccb4072dd4f9fe483401` (stable through sweep turns and endprobe, `logs/phase-health248-endprobe.log`, `logs/phase-health248-headend.log`).
- HEAD end: see `logs/phase-health248-seed.log`, `logs/phase-health248-cleanup.log`, `logs/phase-health248-test-test-health248.py.log` at audit write; actual end governs there. Endprobe HEAD quoted above `1c025a60d27608f4427fccb4072dd4f9fe483401`.
- HEALTH247 HEAD start `83b26d76eb5294a1666d985582b7bcd3c1f9f8b2` → endprobe `83b26d76eb5294a1666d985582b7bcd3c1f9f8b2` (HEALTH247 PASS8 FAIL0 ABSENT4); brief HEALTH248 context HEAD `83b26d76eb5294a1666d985582b7bcd3c1f9f8b2` (actual start governs `1c025a60d27608f4427fccb4072dd4f9fe483401`).
- HEALTH247 HEAD 83b26d76eb5294a1666d985582b7bcd3c1f9f8b2 stable PASS8/FAIL0/ABSENT4
- Delta vs HEALTH247 (PASS8 FAIL0 ABSENT4): now PASS7/FAIL0/ABSENT5 — PASS -1, FAIL 0, ABSENT +1. health247 new executed PASS; health246 carried PASS; push295 now executed PASS (ABSENT in HEALTH247); push296 still ABSENT-SKIP; shafix97 carried PASS; photorec46 new listed ABSENT-SKIP; hangsynth183 successor ABSENT-SKIP at turn (hangsynth182 PASS in HEALTH247); release231 successor executed PASS (release230 PASS in HEALTH247); assets257 successor ABSENT-SKIP at turn (assets256 PASS in HEALTH247); tmpimage269 now executed PASS (ABSENT in HEALTH247); status198 successor ABSENT-SKIP at turn (status197 PASS in HEALTH247); safety1 carried PASS. PASS8 FAIL0 ABSENT4 -> PASS7 FAIL0 ABSENT5.
- ABSENT-SKIP: 5 at turn — `scripts/test-push296.py`, `scripts/test-photorec46.py`, `scripts/test-hangsynth183.py`, `scripts/test-assets257.py`, `scripts/test-status198.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health248-test-shafix71-substitute.log`).
  `scripts/test-health247.py` PRESENT 4670 B at prerun/endprobe; `HEALTH247-AUDIT.md` PRESENT 15673 B at prerun/endprobe;
  `scripts/test-health246.py` PRESENT 5674 B at prerun/endprobe; `HEALTH246-AUDIT.md` PRESENT 16970 B at prerun/endprobe;
  `scripts/test-push295.py` ABSENT at prerun, PRESENT 10663 B at turn/endprobe; `PUSH295-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-push296.py` ABSENT at prerun/turn/endprobe; `PUSH296-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix97.py` PRESENT 3310 B at prerun/endprobe; `SHAFIX97-AUDIT.md` PRESENT 3264 B at prerun/endprobe;
  `scripts/test-photorec46.py` ABSENT at prerun/turn/endprobe; `PHOTOREC46-AUDIT.md` PRESENT 12891 B at endprobe (ABSENT at prerun);
  `scripts/test-hangsynth183.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH183-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-release231.py` PRESENT 14448 B at prerun/turn/endprobe; `RELEASE231-AUDIT.md` PRESENT 29629 B at prerun/endprobe;
  `scripts/test-assets257.py` ABSENT at prerun/turn, PRESENT 8865 B at endprobe; `ASSETS257-AUDIT.md` PRESENT 20112 B at endprobe (ABSENT at prerun);
  `scripts/test-tmpimage269.py` PRESENT 4050 B at prerun/turn/endprobe; `TMPIMAGE269-AUDIT.md` PRESENT 20488 B at prerun/endprobe;
  `scripts/test-status198.py` ABSENT at prerun/turn/endprobe; `STATUS198-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe;
  `scripts/test-shafix71.py` PRESENT 2853 B at prerun/endprobe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe.

## Results (13 table rows: 12 listed, 5 ABSENT-SKIP at turn, 1 substitute extra; 7 executed listed runs PASS + 0 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health247.py | 0 | (none) | logs/phase-health248-test-test-health247.py.log |
 | scripts/test-health246.py | 0 | (none) | logs/phase-health248-test-test-health246.py.log |
 | scripts/test-push295.py | 0 | (none) | logs/phase-health248-test-test-push295.py.log |
 | scripts/test-push296.py | ABSENT-SKIP | (none) | logs/phase-health248-test-test-push296.py.log |
 | scripts/test-shafix97.py | 0 | (none) | logs/phase-health248-test-test-shafix97.py.log |
 | scripts/test-photorec46.py | ABSENT-SKIP | (none) | logs/phase-health248-test-test-photorec46.py.log |
 | scripts/test-hangsynth183.py | ABSENT-SKIP | (none) | logs/phase-health248-test-test-hangsynth183.py.log |
 | scripts/test-release231.py | 0 | (none) | logs/phase-health248-test-test-release231.py.log |
 | scripts/test-assets257.py | ABSENT-SKIP | (none) | logs/phase-health248-test-test-assets257.py.log |
 | scripts/test-tmpimage269.py | 0 | (none) | logs/phase-health248-test-test-tmpimage269.py.log |
 | scripts/test-status198.py | ABSENT-SKIP | (none) | logs/phase-health248-test-test-status198.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health248-test-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health248-test-shafix71-substitute.log |

Per-log overall lines: health247 `PASS`;
health246 `PASS`;
push295 `OVERALL PASS (0 fail)`;
push296 `ABSENT-SKIP scripts/test-push296.py absent at turn`;
shafix97 `PASS`;
photorec46 `ABSENT-SKIP scripts/test-photorec46.py absent at turn`;
hangsynth183 `ABSENT-SKIP scripts/test-hangsynth183.py absent at turn`;
release231 `RESULT PASS`;
assets257 `ABSENT-SKIP scripts/test-assets257.py absent at turn`;
tmpimage269 `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`;
status198 `ABSENT-SKIP scripts/test-status198.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS` / `RESULT PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push295 executed PASS rc0 remote-eq-HEAD PASS (no lag), push296 ABSENT-SKIP at turn, no remote-eq-HEAD lag failure line executed (TRANSIENT-RACE count 0).

FAIL classification:

- FAIL-STATE: 0 — (none) this sweep.
- FAIL: 0 — (none) this sweep.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push295 PASS remote-eq-HEAD, push296 ABSENT-SKIP at turn).
- ENV: 0 (no rc 124/timeout), one logged executed run each, FAIL not retried (0 FAIL this sweep).
- ABSENT: 5 — `scripts/test-push296.py`, `scripts/test-photorec46.py`, `scripts/test-hangsynth183.py`, `scripts/test-assets257.py`, `scripts/test-status198.py` absent at turn.
- PASS: 7 — `scripts/test-health247.py`, `scripts/test-health246.py`, `scripts/test-push295.py`, `scripts/test-shafix97.py`, `scripts/test-release231.py`, `scripts/test-tmpimage269.py`, `scripts/test-safety1.py`.
- TOTAL: 13 — 12 listed + 1 substitute extra (`scripts/test-shafix71.py`).
- OBSOLETE-BY-DESIGN: 0 — excluded exact4 not executed, see below.
- FAIL harnesses (0): (none)
- FAIL-STATE harnesses (0): (none)
- TRANSIENT-RACE harnesses (0): (none)
- ABSENT harnesses (5): scripts/test-push296.py, scripts/test-photorec46.py, scripts/test-hangsynth183.py, scripts/test-assets257.py, scripts/test-status198.py
- PASS harnesses (7): scripts/test-health247.py, scripts/test-health246.py, scripts/test-push295.py, scripts/test-shafix97.py, scripts/test-release231.py, scripts/test-tmpimage269.py, scripts/test-safety1.py
- `scripts/test-health247.py` — PASS rc0: script PRESENT 4670 B; `HEALTH247-AUDIT.md` PRESENT 15673 B; `PASS`; seed line `ok   seed: flipped count PASS: 8->7 rejected`.
- `scripts/test-health246.py` — PASS rc0: script PRESENT 5674 B; `HEALTH246-AUDIT.md` PRESENT 16970 B; `PASS`; seed line `ok   seed: flipped count PASS: 7->6 rejected`.
- `scripts/test-push295.py` — PASS rc0: script ABSENT at prerun, PRESENT 10663 B at turn/endprobe; `PUSH295-AUDIT.md` ABSENT at prerun/endprobe; `OVERALL PASS (0 fail)`; remote-eq-HEAD PASS verbatim above.
- `scripts/test-push296.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH296-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix97.py` — PASS rc0: script PRESENT 3310 B; `SHAFIX97-AUDIT.md` PRESENT 3264 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live line `ok  live assets254 PASS-live rc=0 PASS=True`; overall tokens `RESULT PASS`, `Verdict: TRANSIENT-RACE-STOP-no-edit`. Prior HEALTH247/246/245 fail lines quoted by shafix97/health247/health246: `RESULT FAIL: 9 checks failed`; `FAIL MISSING token: b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a`; `FAIL MISSING token: out/Mu-a71-boot12-fd12.img`; `FAIL MISSING token: MemoryProtectionSupport.c(529)`; `FAIL MISSING token: Gcd.c(2791)`; `RESULT FAIL (3 fails)`; `FAIL audit token missing: 'RUNBOOK-CURRENT'`; `FAIL audit token missing: '64a3f6bb3488aabe17a65ede97dee20dfbb6fc82'`; `FAIL audit token missing: 'tmp/phase-push290'`; `FAIL audit token missing: 'scripts/test-phoneready45.py'`; `FAIL audit token missing: 'scripts/test-push287.py'`; `FAIL audit token missing: 'scripts/test-tmpimage258.py'`; assets254 prior fail verbatim `RESULT FAIL missing=['34848.464/40263.464/34862.464', '90108f5aabf8acbd276bb27956e3c9510a58f085', '90108f5a', '90108f5']` now TRANSIENT-RACE per SHAFIX97.
- `scripts/test-photorec46.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PHOTOREC46-AUDIT.md` PRESENT 12891 B at endprobe.
- `scripts/test-hangsynth183.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `HANGSYNTH183-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-release231.py` — PASS rc0: script PRESENT 14448 B at prerun/turn/endprobe; `RELEASE231-AUDIT.md` PRESENT 29629 B at prerun/endprobe; overall `RESULT PASS`.
- `scripts/test-assets257.py` — ABSENT-SKIP: script ABSENT at prerun/turn, PRESENT 8865 B at endprobe; `ASSETS257-AUDIT.md` PRESENT 20112 B at endprobe.
- `scripts/test-tmpimage269.py` — PASS rc0: script PRESENT 4050 B at prerun/turn/endprobe; `TMPIMAGE269-AUDIT.md` PRESENT 20488 B at prerun/endprobe; overall `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status198.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `STATUS198-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe; overall `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS198 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-status198.py` ABSENT at prerun/turn/endprobe; `STATUS198-AUDIT.md` ABSENT at prerun/endprobe.
- RELEASE231 — in flight per brief, executed PASS here:
  `scripts/test-release231.py` PRESENT 14448 B at prerun/turn/endprobe; `RELEASE231-AUDIT.md` PRESENT 29629 B at prerun/endprobe.
- HANGSYNTH183 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-hangsynth183.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH183-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS257 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-assets257.py` ABSENT at prerun/turn, PRESENT 8865 B at endprobe; `ASSETS257-AUDIT.md` PRESENT 20112 B at endprobe.
- TMPIMAGE269 — in flight per brief, executed PASS here:
  `scripts/test-tmpimage269.py` PRESENT 4050 B at prerun/turn/endprobe; `TMPIMAGE269-AUDIT.md` PRESENT 20488 B at prerun/endprobe.
- PHOTOREC46 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-photorec46.py` ABSENT at prerun/turn/endprobe; `PHOTOREC46-AUDIT.md` PRESENT 12891 B at endprobe.
- PUSH295 — in flight per brief, executed PASS here:
  `scripts/test-push295.py` PRESENT 10663 B at turn/endprobe (ABSENT at prerun); `PUSH295-AUDIT.md` ABSENT at prerun/endprobe; push296 listed here ABSENT-SKIP.

## Harness / seed / cleanup

- Harness: `scripts/test-health248.py` (stdlib only, token asserts on this audit; default validates `HEALTH248-AUDIT.md`, `<path>` validates that file instead).
- Seed: flipped count token in tmp copy must FAIL rc1; harness internal seed line `ok   seed: flipped count PASS: 7->6 rejected` (flips `PASS: 7` to `PASS: 6`, count token rejected). tmp audit FAIL rc1 expected via seed run (`logs/phase-health248-seed.log`).
- Post-cleanup PASS: `scripts/test-health248.py` PASS rc0 after tmp seed copy removed (`logs/phase-health248-test-test-health248.py.log`, `logs/phase-health248-cleanup.log`).
- Scratch `tmp/phase-health248/` removed at end; verify absent recorded in cleanup log.
- Delta vs HEALTH247: PASS8/FAIL0/ABSENT4 (HEALTH247) -> PASS7/FAIL0/ABSENT5 (HEALTH248); PASS8 FAIL0 ABSENT4; now PASS7 FAIL0 ABSENT5. Compact: PASS7/FAIL0/ABSENT5-push296,photorec46,hangsynth183,assets257,status198; prior compact PASS8/FAIL0/ABSENT4-push295,push296,devsess48,tmpimage269.
- Runner note: HEALTH248 harness seed flips `PASS: 7` -> `PASS: 6`; also quoted prior seed lines `ok   seed: flipped count PASS: 8->7 rejected`, `ok   seed: flipped count PASS: 7->6 rejected`, `ok   seed: flipped count PASS: 9->8 rejected`, `ok   seed: flipped count PASS: 6->5 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`, `ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected`, `ok   seed: flipped CP-PRESENT: NO token rejected`.
