# HEALTH246-AUDIT — harness health snapshot #246 (health245, health244, push294, push295, shafix97, pitgate45, hangsynth182, release230, assets256, tmpimage268, status197, safety1; 12 listed, 7 executed PASS listed, 0 executed FAIL listed, 5 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH246 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health246/`, removed at end).
Evidence: `logs/phase-health246-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried (0 this sweep, no retry).

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push294 executed PASS rc0
(`PASS remote-eq-HEAD remote=83b26d76eb5294a1666d985582b7bcd3c1f9f8b2 HEAD=83b26d76eb5294a1666d985582b7bcd3c1f9f8b2 COMMIT=83b26d76eb5294a1666d985582b7bcd3c1f9f8b2`, `OVERALL PASS (0 fail)`),
push295 ABSENT-SKIP at turn
(`logs/phase-health246-test-test-push295.py.log`), no remote-eq-HEAD lag failure line executed.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH246 in-flight state: brief states in-flight
STATUS197/RELEASE230/HANGSYNTH182/ASSETS256/TMPIMAGE268/PITGATE45/PUSH294
(HEALTH245 assets254 FAIL TRANSIENT-RACE per SHAFIX97 rc0 now; brief context HEAD 052739acc5e0033be362b0cd9f55ceedf240a307; actual start governs).
Actual start HEAD `83b26d76eb5294a1666d985582b7bcd3c1f9f8b2` governs over brief context.
SHAFIX97 live-verdict tokens quoted: `Verdict: TRANSIENT-RACE-STOP-no-edit`; live lines `ok  live assets254 PASS-live rc=0 PASS=True`, `ok  live status194 PASS-live rc=0 PASS=True`.
HEALTH245 assets254 FAIL now TRANSIENT-RACE-STOP-no-edit per SHAFIX97 (live assets254 PASS rc0, seed flipped token rejected).

## HEAD (start/end)

- HEAD start (headstart): `83b26d76eb5294a1666d985582b7bcd3c1f9f8b2`
  (`logs/phase-health246-headstart.log`).
- HEAD prerun: `83b26d76eb5294a1666d985582b7bcd3c1f9f8b2`.
- HEAD turns: 12 listed + substitute at `83b26d76eb5294a1666d985582b7bcd3c1f9f8b2` (HEAD-at-turn in each log; stable through sweep turns).
- HEAD endprobe: `83b26d76eb5294a1666d985582b7bcd3c1f9f8b2` (stable through sweep turns and endprobe).
- HEAD end: see `logs/phase-health246-seed.log`, `logs/phase-health246-cleanup.log`, `logs/phase-health246-test-test-health246.py.log` at audit write; actual end governs there. Endprobe HEAD quoted above `83b26d76eb5294a1666d985582b7bcd3c1f9f8b2`.
- HEALTH245 HEAD start `052739acc5e0033be362b0cd9f55ceedf240a307` → endprobe `052739acc5e0033be362b0cd9f55ceedf240a307` (HEALTH245 PASS9 FAIL1 ABSENT2); brief HEALTH246 context HEAD `052739acc5e0033be362b0cd9f55ceedf240a307` (actual start governs `83b26d76eb5294a1666d985582b7bcd3c1f9f8b2`).
- HEALTH245 HEAD 052739acc5e0033be362b0cd9f55ceedf240a307→83b26d76eb5294a1666d985582b7bcd3c1f9f8b2 PASS9/FAIL1/ABSENT2
- HEALTH245 HEAD 052739acc5e0033be362b0cd9f55ceedf240a307 stable PASS9/FAIL1/ABSENT2
- Delta vs HEALTH245 (PASS9 FAIL1 ABSENT2): now PASS7/FAIL0/ABSENT5 — PASS -2, FAIL -1, ABSENT +3. health245 new executed PASS; health244 carried PASS; push294 now executed PASS (ABSENT in HEALTH245); push295 listed ABSENT-SKIP; shafix97 successor carried PASS (shafix96 PASS in HEALTH245); pitgate45 new executed PASS replaces phoneready47 slot; hangsynth182 successor ABSENT-SKIP at turn (hangsynth180 PASS in HEALTH245); release230 successor ABSENT-SKIP at turn (release228 PASS in HEALTH245); assets256 successor ABSENT-SKIP at turn (assets254 FAIL in HEALTH245, now TRANSIENT-RACE per SHAFIX97); tmpimage268 successor now executed PASS (tmpimage265 PASS in HEALTH245); status197 successor ABSENT-SKIP at turn (status196 ABSENT in HEALTH245); safety1 carried PASS.
- ABSENT-SKIP: 5 at turn — `scripts/test-push295.py`, `scripts/test-hangsynth182.py`, `scripts/test-release230.py`, `scripts/test-assets256.py`, `scripts/test-status197.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health246-test-shafix71-substitute.log`).
  `scripts/test-health245.py` PRESENT 5365 B at prerun/turn/endprobe; `HEALTH245-AUDIT.md` PRESENT 16984 B at prerun/endprobe;
  `scripts/test-health244.py` PRESENT 5211 B at prerun/turn/endprobe; `HEALTH244-AUDIT.md` PRESENT 15860 B at prerun/endprobe;
  `scripts/test-push294.py` PRESENT 10933 B at prerun/turn/endprobe; `PUSH294-AUDIT.md` ABSENT at prerun, PRESENT 4780 B at endprobe;
  `scripts/test-push295.py` ABSENT at prerun/turn/endprobe; `PUSH295-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix97.py` PRESENT 3310 B at prerun/turn/endprobe; `SHAFIX97-AUDIT.md` PRESENT 3264 B at prerun/endprobe;
  `scripts/test-pitgate45.py` PRESENT 8260 B at prerun/turn/endprobe; `PITGATE45-AUDIT.md` PRESENT 9941 B at prerun/endprobe;
  `scripts/test-hangsynth182.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH182-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-release230.py` ABSENT at prerun/turn/endprobe; `RELEASE230-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-assets256.py` ABSENT at prerun/turn/endprobe; `ASSETS256-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-tmpimage268.py` ABSENT at prerun, PRESENT 4032 B at turn/endprobe; `TMPIMAGE268-AUDIT.md` PRESENT 20352 B at prerun/endprobe;
  `scripts/test-status197.py` ABSENT at prerun/turn/endprobe; `STATUS197-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/turn/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe;
  `scripts/test-shafix71.py` PRESENT 2853 B at prerun/turn/endprobe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe.

## Results (13 table rows: 12 listed, 5 ABSENT-SKIP at turn, 1 substitute extra; 7 executed listed runs PASS + 0 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health245.py | 0 | (none) | logs/phase-health246-test-test-health245.py.log |
 | scripts/test-health244.py | 0 | (none) | logs/phase-health246-test-test-health244.py.log |
 | scripts/test-push294.py | 0 | (none) | logs/phase-health246-test-test-push294.py.log |
 | scripts/test-push295.py | ABSENT-SKIP | (none) | logs/phase-health246-test-test-push295.py.log |
 | scripts/test-shafix97.py | 0 | (none) | logs/phase-health246-test-test-shafix97.py.log |
 | scripts/test-pitgate45.py | 0 | (none) | logs/phase-health246-test-test-pitgate45.py.log |
 | scripts/test-hangsynth182.py | ABSENT-SKIP | (none) | logs/phase-health246-test-test-hangsynth182.py.log |
 | scripts/test-release230.py | ABSENT-SKIP | (none) | logs/phase-health246-test-test-release230.py.log |
 | scripts/test-assets256.py | ABSENT-SKIP | (none) | logs/phase-health246-test-test-assets256.py.log |
 | scripts/test-tmpimage268.py | 0 | (none) | logs/phase-health246-test-test-tmpimage268.py.log |
 | scripts/test-status197.py | ABSENT-SKIP | (none) | logs/phase-health246-test-test-status197.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health246-test-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health246-test-shafix71-substitute.log |

Per-log overall lines: health245 `PASS`;
health244 `PASS`;
push294 `OVERALL PASS (0 fail)` / `PASS remote-eq-HEAD remote=83b26d76eb5294a1666d985582b7bcd3c1f9f8b2 HEAD=83b26d76eb5294a1666d985582b7bcd3c1f9f8b2 COMMIT=83b26d76eb5294a1666d985582b7bcd3c1f9f8b2`;
push295 `ABSENT-SKIP scripts/test-push295.py absent at turn`;
shafix97 `PASS`;
pitgate45 `RESULT PASS: 0 failure(s), 68 checks`;
hangsynth182 `ABSENT-SKIP scripts/test-hangsynth182.py absent at turn`;
release230 `ABSENT-SKIP scripts/test-release230.py absent at turn`;
assets256 `ABSENT-SKIP scripts/test-assets256.py absent at turn`;
tmpimage268 `PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`;
status197 `ABSENT-SKIP scripts/test-status197.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS` / `RESULT PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push294 executed PASS remote-eq-HEAD (no lag); push295 ABSENT-SKIP at turn, no remote-eq-HEAD lag failure line executed (TRANSIENT-RACE count 0).

FAIL classification:

- FAIL-STATE: 0 — (none) this sweep.
- FAIL: 0 — (none) this sweep.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push294 PASS remote-eq-HEAD, push295 ABSENT-SKIP at turn); HEALTH245 assets254 FAIL reclassified TRANSIENT-RACE-STOP-no-edit per SHAFIX97 live PASS, quoted above, not a HEALTH246 executed FAIL.
- ENV: 0 (no rc 124/timeout), one logged executed run each, FAIL not retried (0 FAIL this sweep).
- ABSENT: 5 — `scripts/test-push295.py`, `scripts/test-hangsynth182.py`, `scripts/test-release230.py`, `scripts/test-assets256.py`, `scripts/test-status197.py` absent at turn.
- PASS: 7 — `scripts/test-health245.py`, `scripts/test-health244.py`, `scripts/test-push294.py`, `scripts/test-shafix97.py`, `scripts/test-pitgate45.py`, `scripts/test-tmpimage268.py`, `scripts/test-safety1.py`.
- TOTAL: 13 — 12 listed + 1 substitute extra (`scripts/test-shafix71.py`).
- FAIL harnesses (0): (none)
- FAIL-STATE harnesses (0): (none)
- TRANSIENT-RACE harnesses (0): (none)
- ABSENT harnesses (5): scripts/test-push295.py, scripts/test-hangsynth182.py, scripts/test-release230.py, scripts/test-assets256.py, scripts/test-status197.py
- PASS harnesses (7): scripts/test-health245.py, scripts/test-health244.py, scripts/test-push294.py, scripts/test-shafix97.py, scripts/test-pitgate45.py, scripts/test-tmpimage268.py, scripts/test-safety1.py
- `scripts/test-health245.py` — PASS rc0: script PRESENT 5365 B; `HEALTH245-AUDIT.md` PRESENT 16984 B; `PASS`; seed line `ok   seed: flipped count PASS: 9->8 rejected`.
- `scripts/test-health244.py` — PASS rc0: script PRESENT 5211 B; `HEALTH244-AUDIT.md` PRESENT 15860 B; `PASS`; seed line `ok   seed: flipped count PASS: 6->5 rejected`.
- `scripts/test-push294.py` — PASS rc0: script PRESENT 10933 B at prerun/turn/endprobe; `PUSH294-AUDIT.md` ABSENT at prerun, PRESENT 4780 B at endprobe; overall `OVERALL PASS (0 fail)`; remote line `PASS remote-eq-HEAD remote=83b26d76eb5294a1666d985582b7bcd3c1f9f8b2 HEAD=83b26d76eb5294a1666d985582b7bcd3c1f9f8b2 COMMIT=83b26d76eb5294a1666d985582b7bcd3c1f9f8b2` (no TRANSIENT-RACE lag).
- `scripts/test-push295.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH295-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix97.py` — PASS rc0: script PRESENT 3310 B; `SHAFIX97-AUDIT.md` PRESENT 3264 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live line `ok  live assets254 PASS-live rc=0 PASS=True`; overall tokens `RESULT PASS`, `Verdict: TRANSIENT-RACE-STOP-no-edit`. Prior HEALTH246/245/244 fail lines quoted by shafix97/health245/health244: `RESULT FAIL: 9 checks failed`; `FAIL MISSING token: b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a`; `FAIL MISSING token: out/Mu-a71-boot12-fd12.img`; `FAIL MISSING token: MemoryProtectionSupport.c(529)`; `FAIL MISSING token: Gcd.c(2791)`; `RESULT FAIL (3 fails)`; `FAIL audit token missing: 'RUNBOOK-CURRENT'`; `FAIL audit token missing: '64a3f6bb3488aabe17a65ede97dee20dfbb6fc82'`; `FAIL audit token missing: 'tmp/phase-push290'`; `FAIL audit token missing: 'scripts/test-phoneready45.py'`; `FAIL audit token missing: 'scripts/test-push287.py'`; `FAIL audit token missing: 'scripts/test-tmpimage258.py'`; assets254 prior fail verbatim `RESULT FAIL missing=['34848.464/40263.464/34862.464', '90108f5aabf8acbd276bb27956e3c9510a58f085', '90108f5a', '90108f5']` now TRANSIENT-RACE per SHAFIX97.
- `scripts/test-pitgate45.py` — PASS rc0: script PRESENT 8260 B at prerun/turn/endprobe; `PITGATE45-AUDIT.md` PRESENT 9941 B at prerun/endprobe; overall `RESULT PASS: 0 failure(s), 68 checks`.
- `scripts/test-hangsynth182.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `HANGSYNTH182-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-release230.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `RELEASE230-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-assets256.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `ASSETS256-AUDIT.md` ABSENT at prerun/endprobe; not executed this sweep (absent at turn governs).
- `scripts/test-tmpimage268.py` — PASS rc0: script ABSENT at prerun, PRESENT 4032 B at turn/endprobe; `TMPIMAGE268-AUDIT.md` PRESENT 20352 B at prerun/endprobe; overall `PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status197.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `STATUS197-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe; overall `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS197 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-status197.py` ABSENT at prerun/turn/endprobe; `STATUS197-AUDIT.md` ABSENT at prerun/endprobe.
- RELEASE230 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-release230.py` ABSENT at prerun/turn/endprobe; `RELEASE230-AUDIT.md` ABSENT at prerun/endprobe.
- HANGSYNTH182 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-hangsynth182.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH182-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS256 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-assets256.py` ABSENT at prerun/turn/endprobe; `ASSETS256-AUDIT.md` ABSENT at prerun/endprobe.
- TMPIMAGE268 — in flight per brief, executed PASS here:
  `scripts/test-tmpimage268.py` ABSENT at prerun, PRESENT 4032 B at turn/endprobe; `TMPIMAGE268-AUDIT.md` PRESENT 20352 B at prerun/endprobe.
- PITGATE45 — in flight per brief, executed PASS here:
  `scripts/test-pitgate45.py` PRESENT 8260 B at prerun/turn/endprobe; `PITGATE45-AUDIT.md` PRESENT 9941 B at prerun/endprobe.
- PUSH294 — in flight per brief, executed PASS here:
  `scripts/test-push294.py` PRESENT 10933 B at prerun/turn/endprobe; `PUSH294-AUDIT.md` ABSENT at prerun, PRESENT 4780 B at endprobe; push295 listed here ABSENT-SKIP.

## Harness / seed / cleanup

- Harness: `scripts/test-health246.py` (stdlib only, token asserts on this audit; default validates `HEALTH246-AUDIT.md`, `<path>` validates that file instead).
- Seed: flipped count token in tmp copy must FAIL rc1; harness internal seed line `ok   seed: flipped count PASS: 7->6 rejected` (flips `PASS: 7` to `PASS: 6`, count token rejected). tmp audit FAIL rc1 expected via seed run (`logs/phase-health246-seed.log`).
- Post-cleanup PASS: `scripts/test-health246.py` PASS rc0 after tmp seed copy removed (`logs/phase-health246-test-test-health246.py.log`, `logs/phase-health246-cleanup.log`).
- Scratch `tmp/phase-health246/` removed at end; verify absent recorded in cleanup log.
- Delta vs HEALTH245: PASS9/FAIL1/ABSENT2 (HEALTH245) -> PASS7/FAIL0/ABSENT5 (HEALTH246); PASS9 FAIL1 ABSENT2; now PASS7 FAIL0 ABSENT5. Compact: PASS7/FAIL0/ABSENT5-push295,hangsynth182,release230,assets256,status197; prior compact PASS9/FAIL1/ABSENT2-push294,status196.
- Runner note: HEALTH246 harness seed flips `PASS: 7` -> `PASS: 6`; also quoted prior seed lines `ok   seed: flipped count PASS: 9->8 rejected`, `ok   seed: flipped count PASS: 6->5 rejected`, `ok   seed: flipped count PASS: 8->7 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`, `ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected`, `ok   seed: flipped CP-PRESENT: NO token rejected`.
