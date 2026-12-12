# HEALTH245-AUDIT — harness health snapshot #245 (health244, health243, push293, push294, shafix96, phoneready47, hangsynth180, release228, assets254, tmpimage265, status196, safety1; 12 listed, 9 executed PASS listed, 1 executed FAIL listed, 2 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH245 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health245/`, removed at end).
Evidence: `logs/phase-health245-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried (1 this sweep, no retry).

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push293 executed PASS rc0
(`PASS remote-eq-HEAD remote=052739acc5e0033be362b0cd9f55ceedf240a307 HEAD=052739acc5e0033be362b0cd9f55ceedf240a307 COMMIT=052739acc5e0033be362b0cd9f55ceedf240a307`, `OVERALL PASS (0 fail)`),
push294 ABSENT-SKIP at turn
(`logs/phase-health245-test-test-push294.py.log`), no remote-eq-HEAD lag failure line executed.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH245 in-flight state: brief states in-flight
STATUS196/RELEASE228/HANGSYNTH180/ASSETS254/TMPIMAGE265/PHONEREADY47/PUSH293
(HEALTH244 HEAD 2651c077c5e64a976ab8f81b47167e13b2d0c94b stable PASS6/ABSENT6; actual start governs).
Actual start HEAD `052739acc5e0033be362b0cd9f55ceedf240a307` governs over brief context.
SHAFIX96 live-verdict tokens quoted: `Verdict: TRANSIENT-RACE-STOP-no-edit`; live lines `ok  live status194 PASS-live rc=0 PASS=True`, `ok  live hangsynth178 PASS-live rc=0 PASS=True`.

## HEAD (start/end)

- HEAD start (headstart): `052739acc5e0033be362b0cd9f55ceedf240a307`
  (`logs/phase-health245-headstart.log`).
- HEAD prerun: `052739acc5e0033be362b0cd9f55ceedf240a307`.
- HEAD turns: 12 listed + substitute at `052739acc5e0033be362b0cd9f55ceedf240a307` (HEAD-at-turn in each log; stable through sweep turns).
- HEAD endprobe: `052739acc5e0033be362b0cd9f55ceedf240a307` (stable through sweep turns and endprobe).
- HEAD end: see `logs/phase-health245-seed.log`, `logs/phase-health245-cleanup.log`, `logs/phase-health245-test-test-health245.py.log` at audit write; actual end governs there. Endprobe HEAD quoted above `052739acc5e0033be362b0cd9f55ceedf240a307`.
- HEALTH244 HEAD start `2651c077c5e64a976ab8f81b47167e13b2d0c94b` → endprobe `2651c077c5e64a976ab8f81b47167e13b2d0c94b` (HEALTH244 PASS6 FAIL0 ABSENT6); brief HEALTH245 context HEAD `2651c077c5e64a976ab8f81b47167e13b2d0c94b` (actual start governs `052739acc5e0033be362b0cd9f55ceedf240a307`).
- HEALTH244 HEAD 2651c077c5e64a976ab8f81b47167e13b2d0c94b→052739acc5e0033be362b0cd9f55ceedf240a307 PASS6/FAIL0/ABSENT6
- HEALTH244 HEAD 2651c077c5e64a976ab8f81b47167e13b2d0c94b stable PASS6/FAIL0/ABSENT6
- Delta vs HEALTH244 (PASS6 FAIL0 ABSENT6): now PASS9/FAIL1/ABSENT2 — PASS +3, FAIL +1, ABSENT -4. health244 new executed PASS (health242 dropped from list); health243 carried PASS; push293 now executed PASS (ABSENT in HEALTH244); push294 carried ABSENT-SKIP; shafix96 carried PASS; phoneready47 new executed PASS replaces photorec45 slot; hangsynth180 now executed PASS (ABSENT in HEALTH244); release228 successor executed PASS (release226 PASS in HEALTH244); assets254 successor now executed FAIL (assets253 ABSENT in HEALTH244); tmpimage265 successor now executed PASS (tmpimage264 ABSENT in HEALTH244); status196 successor carried ABSENT-SKIP at turn (status195 ABSENT in HEALTH244); safety1 carried PASS.
- ABSENT-SKIP: 2 at turn — `scripts/test-push294.py`, `scripts/test-status196.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health245-test-shafix71-substitute.log`).
  `scripts/test-health244.py` PRESENT 5211 B at prerun/turn/endprobe; `HEALTH244-AUDIT.md` PRESENT 15860 B at prerun/endprobe;
  `scripts/test-health243.py` PRESENT 5049 B at prerun/turn/endprobe; `HEALTH243-AUDIT.md` PRESENT 15837 B at prerun/endprobe;
  `scripts/test-push293.py` ABSENT at prerun, PRESENT 10866 B at turn/endprobe; `PUSH293-AUDIT.md` ABSENT at prerun, PRESENT 4786 B at endprobe;
  `scripts/test-push294.py` ABSENT at prerun/turn/endprobe; `PUSH294-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix96.py` PRESENT 3296 B at prerun/turn/endprobe; `SHAFIX96-AUDIT.md` PRESENT 3082 B at prerun/endprobe;
  `scripts/test-phoneready47.py` PRESENT 11503 B at prerun/turn/endprobe; `PHONEREADY47-AUDIT.md` PRESENT 11938 B at prerun/endprobe;
  `scripts/test-hangsynth180.py` PRESENT 17795 B at prerun/turn/endprobe; `HANGSYNTH180-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-release228.py` PRESENT 14420 B at prerun, PRESENT 14411 B at turn/endprobe; `RELEASE228-AUDIT.md` ABSENT at prerun, PRESENT 29523 B at endprobe;
  `scripts/test-assets254.py` ABSENT at prerun, PRESENT 7669 B at turn/endprobe; `ASSETS254-AUDIT.md` ABSENT at prerun, PRESENT 18272 B at endprobe;
  `scripts/test-tmpimage265.py` PRESENT 4100 B at prerun/turn/endprobe; `TMPIMAGE265-AUDIT.md` PRESENT 20860 B at prerun/endprobe;
  `scripts/test-status196.py` ABSENT at prerun/turn/endprobe; `STATUS196-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/turn/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe;
  `scripts/test-shafix71.py` PRESENT 2853 B at prerun/turn/endprobe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe.

## Results (13 table rows: 12 listed, 2 ABSENT-SKIP at turn, 1 substitute extra; 9 executed listed runs PASS + 1 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health244.py | 0 | (none) | logs/phase-health245-test-test-health244.py.log |
 | scripts/test-health243.py | 0 | (none) | logs/phase-health245-test-test-health243.py.log |
 | scripts/test-push293.py | 0 | (none) | logs/phase-health245-test-test-push293.py.log |
 | scripts/test-push294.py | ABSENT-SKIP | (none) | logs/phase-health245-test-test-push294.py.log |
 | scripts/test-shafix96.py | 0 | (none) | logs/phase-health245-test-test-shafix96.py.log |
 | scripts/test-phoneready47.py | 0 | (none) | logs/phase-health245-test-test-phoneready47.py.log |
 | scripts/test-hangsynth180.py | 0 | (none) | logs/phase-health245-test-test-hangsynth180.py.log |
 | scripts/test-release228.py | 0 | (none) | logs/phase-health245-test-test-release228.py.log |
 | scripts/test-assets254.py | 1 | RESULT FAIL missing=['34848.464/40263.464/34862.464', '90108f5aabf8acbd276bb27956e3c9510a58f085', '90108f5a', '90108f5'] | logs/phase-health245-test-test-assets254.py.log |
 | scripts/test-tmpimage265.py | 0 | (none) | logs/phase-health245-test-test-tmpimage265.py.log |
 | scripts/test-status196.py | ABSENT-SKIP | (none) | logs/phase-health245-test-test-status196.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health245-test-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health245-test-shafix71-substitute.log |

Per-log overall lines: health244 `PASS`;
health243 `PASS`;
push293 `OVERALL PASS (0 fail)` / `PASS remote-eq-HEAD remote=052739acc5e0033be362b0cd9f55ceedf240a307 HEAD=052739acc5e0033be362b0cd9f55ceedf240a307 COMMIT=052739acc5e0033be362b0cd9f55ceedf240a307`;
push294 `ABSENT-SKIP scripts/test-push294.py absent at turn`;
shafix96 `PASS`;
phoneready47 `RESULT passes=186 fails=0 scratch_absent=True` / `OVERALL PASS`;
hangsynth180 `RESULT PASS`;
release228 `RESULT PASS`;
assets254 `RESULT FAIL missing=['34848.464/40263.464/34862.464', '90108f5aabf8acbd276bb27956e3c9510a58f085', '90108f5a', '90108f5']`;
tmpimage265 `PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`;
status196 `ABSENT-SKIP scripts/test-status196.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push293 executed PASS remote-eq-HEAD (no lag); push294 ABSENT-SKIP at turn, no remote-eq-HEAD lag failure line executed (TRANSIENT-RACE count 0).

FAIL classification:

- FAIL-STATE: 1 — `scripts/test-assets254.py` rc1, 1 fail verbatim above.
- FAIL: 1 — same single executed FAIL (assets254 rc1).
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push293 PASS remote-eq-HEAD, push294 ABSENT-SKIP at turn).
- ENV: 0 (no rc 124/timeout), one logged executed run each, FAIL not retried (assets254 not retried).
- ABSENT: 2 — `scripts/test-push294.py`, `scripts/test-status196.py` absent at turn.
- PASS: 9 — `scripts/test-health244.py`, `scripts/test-health243.py`, `scripts/test-push293.py`, `scripts/test-shafix96.py`, `scripts/test-phoneready47.py`, `scripts/test-hangsynth180.py`, `scripts/test-release228.py`, `scripts/test-tmpimage265.py`, `scripts/test-safety1.py`.
- TOTAL: 13 — 12 listed + 1 substitute extra (`scripts/test-shafix71.py`).
- FAIL harnesses (1): scripts/test-assets254.py
- FAIL-STATE harnesses (1): scripts/test-assets254.py
- TRANSIENT-RACE harnesses (0): (none)
- ABSENT harnesses (2): scripts/test-push294.py, scripts/test-status196.py
- PASS harnesses (9): scripts/test-health244.py, scripts/test-health243.py, scripts/test-push293.py, scripts/test-shafix96.py, scripts/test-phoneready47.py, scripts/test-hangsynth180.py, scripts/test-release228.py, scripts/test-tmpimage265.py, scripts/test-safety1.py
- `scripts/test-health244.py` — PASS rc0: script PRESENT 5211 B; `HEALTH244-AUDIT.md` PRESENT 15860 B; `PASS`; seed line `ok   seed: flipped count PASS: 6->5 rejected`.
- `scripts/test-health243.py` — PASS rc0: script PRESENT 5049 B; `HEALTH243-AUDIT.md` PRESENT 15837 B; `PASS`; seed line `ok   seed: flipped count PASS: 7->6 rejected`.
- `scripts/test-push293.py` — PASS rc0: script ABSENT at prerun, PRESENT 10866 B at turn/endprobe; `PUSH293-AUDIT.md` ABSENT at prerun, PRESENT 4786 B at endprobe; overall `OVERALL PASS (0 fail)`; remote line `PASS remote-eq-HEAD remote=052739acc5e0033be362b0cd9f55ceedf240a307 HEAD=052739acc5e0033be362b0cd9f55ceedf240a307 COMMIT=052739acc5e0033be362b0cd9f55ceedf240a307` (no TRANSIENT-RACE lag).
- `scripts/test-push294.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH294-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix96.py` — PASS rc0: script PRESENT 3296 B; `SHAFIX96-AUDIT.md` PRESENT 3082 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live line `ok  live status194 PASS-live rc=0 PASS=True`; overall tokens `RESULT PASS`, `Verdict: TRANSIENT-RACE-STOP-no-edit`. Prior HEALTH245/244 fail lines quoted by shafix96/health244/health243: `RESULT FAIL: 9 checks failed`; `FAIL MISSING token: b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a`; `FAIL MISSING token: out/Mu-a71-boot12-fd12.img`; `FAIL MISSING token: MemoryProtectionSupport.c(529)`; `FAIL MISSING token: Gcd.c(2791)`; `RESULT FAIL (3 fails)`; `FAIL audit token missing: 'RUNBOOK-CURRENT'`; `FAIL audit token missing: '64a3f6bb3488aabe17a65ede97dee20dfbb6fc82'`; `FAIL audit token missing: 'tmp/phase-push290'`; `FAIL audit token missing: 'scripts/test-phoneready45.py'`; `FAIL audit token missing: 'scripts/test-push287.py'`; `FAIL audit token missing: 'scripts/test-tmpimage258.py'`.
- `scripts/test-phoneready47.py` — PASS rc0: script PRESENT 11503 B at prerun/turn/endprobe; `PHONEREADY47-AUDIT.md` PRESENT 11938 B at prerun/endprobe; overall `RESULT passes=186 fails=0 scratch_absent=True` / `OVERALL PASS`.
- `scripts/test-hangsynth180.py` — PASS rc0: script PRESENT 17795 B at prerun/turn/endprobe; `HANGSYNTH180-AUDIT.md` ABSENT at prerun/endprobe; overall `RESULT PASS`.
- `scripts/test-release228.py` — PASS rc0: script PRESENT 14420 B at prerun, PRESENT 14411 B at turn/endprobe; `RELEASE228-AUDIT.md` ABSENT at prerun, PRESENT 29523 B at endprobe; overall `RESULT PASS`.
- `scripts/test-assets254.py` — FAIL rc1 FAIL-STATE: script ABSENT at prerun, PRESENT 7669 B at turn/endprobe; `ASSETS254-AUDIT.md` ABSENT at prerun, PRESENT 18272 B at endprobe; fail verbatim `RESULT FAIL missing=['34848.464/40263.464/34862.464', '90108f5aabf8acbd276bb27956e3c9510a58f085', '90108f5a', '90108f5']`; not retried.
- `scripts/test-tmpimage265.py` — PASS rc0: script PRESENT 4100 B at prerun/turn/endprobe; `TMPIMAGE265-AUDIT.md` PRESENT 20860 B at prerun/endprobe; overall `PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status196.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `STATUS196-AUDIT.md` ABSENT at prerun/endprobe; not executed this sweep (absent at turn governs).
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe; overall `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS196 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-status196.py` ABSENT at prerun/turn/endprobe; `STATUS196-AUDIT.md` ABSENT at prerun/endprobe.
- RELEASE228 — in flight per brief, executed PASS here:
  `scripts/test-release228.py` PRESENT 14420 B at prerun, PRESENT 14411 B at turn/endprobe; `RELEASE228-AUDIT.md` ABSENT at prerun, PRESENT 29523 B at endprobe.
- HANGSYNTH180 — in flight per brief, executed PASS here:
  `scripts/test-hangsynth180.py` PRESENT 17795 B at prerun/turn/endprobe; `HANGSYNTH180-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS254 — in flight per brief, executed FAIL here:
  `scripts/test-assets254.py` ABSENT at prerun, PRESENT 7669 B at turn/endprobe; `ASSETS254-AUDIT.md` ABSENT at prerun, PRESENT 18272 B at endprobe.
- TMPIMAGE265 — in flight per brief, executed PASS here:
  `scripts/test-tmpimage265.py` PRESENT 4100 B at prerun/turn/endprobe; `TMPIMAGE265-AUDIT.md` PRESENT 20860 B at prerun/endprobe.
- PHONEREADY47 — in flight per brief, executed PASS here:
  `scripts/test-phoneready47.py` PRESENT 11503 B at prerun/turn/endprobe; `PHONEREADY47-AUDIT.md` PRESENT 11938 B at prerun/endprobe.
- PUSH293 — in flight per brief, executed PASS here:
  `scripts/test-push293.py` ABSENT at prerun, PRESENT 10866 B at turn/endprobe; `PUSH293-AUDIT.md` ABSENT at prerun, PRESENT 4786 B at endprobe; push294 listed here ABSENT-SKIP.

## Harness / seed / cleanup

- Harness: `scripts/test-health245.py` (stdlib only, token asserts on this audit; default validates `HEALTH245-AUDIT.md`, `<path>` validates that file instead).
- Seed: flipped count token in tmp copy must FAIL rc1; harness internal seed line `ok   seed: flipped count PASS: 9->8 rejected` (flips `PASS: 9` to `PASS: 8`, count token rejected). tmp audit FAIL rc1 expected via seed run (`logs/phase-health245-seed.log`).
- Post-cleanup PASS: `scripts/test-health245.py` PASS rc0 after tmp seed copy removed (`logs/phase-health245-test-test-health245.py.log`, `logs/phase-health245-cleanup.log`).
- Scratch `tmp/phase-health245/` removed at end; verify absent recorded in cleanup log.
- Delta vs HEALTH244: PASS6/FAIL0/ABSENT6 (HEALTH244) -> PASS9/FAIL1/ABSENT2 (HEALTH245); PASS6 FAIL0 ABSENT6; now PASS9 FAIL1 ABSENT2. Compact: PASS9/FAIL1/ABSENT2-push294,status196; prior compact PASS6/FAIL0/ABSENT6-push293,push294,hangsynth180,assets253,tmpimage264,status195.
- Runner note: HEALTH245 harness seed flips `PASS: 9` -> `PASS: 8`; also quoted prior seed lines `ok   seed: flipped count PASS: 6->5 rejected`, `ok   seed: flipped count PASS: 7->6 rejected`, `ok   seed: flipped count PASS: 8->7 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`, `ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected`, `ok   seed: flipped CP-PRESENT: NO token rejected`.
