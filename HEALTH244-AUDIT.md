# HEALTH244-AUDIT — harness health snapshot #244 (health243, health242, push293, push294, shafix96, photorec45, hangsynth180, release226, assets253, tmpimage264, status195, safety1; 12 listed, 6 executed PASS listed, 0 executed FAIL listed, 6 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH244 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health244/`, removed at end).
Evidence: `logs/phase-health244-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried (0 this sweep, no retry).

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) pre-existing at endprobe, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push293 ABSENT-SKIP at turn
(`logs/phase-health244-test-test-push293.py.log`), push294 ABSENT-SKIP at turn
(`logs/phase-health244-test-test-push294.py.log`), no remote-eq-HEAD lag failure line executed.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH244 in-flight state: brief states in-flight
STATUS195/RELEASE226/HANGSYNTH180/ASSETS253/TMPIMAGE264/PHOTOREC45/PUSH292
(HEALTH243 status194 FAIL TRANSIENT-RACE per SHAFIX96 rc0 now; HEAD 2651c077c5e64a976ab8f81b47167e13b2d0c94b; actual start governs).
SHAFIX96 live verdict quoted: `Verdict: TRANSIENT-RACE-STOP-no-edit`; live lines `ok  live status194 PASS-live rc=0 PASS=True`, `ok  live hangsynth178 PASS-live rc=0 PASS=True`.

## HEAD (start/end)

- HEAD start (headstart): `2651c077c5e64a976ab8f81b47167e13b2d0c94b`
  (`logs/phase-health244-headstart.log`).
- HEAD prerun: `2651c077c5e64a976ab8f81b47167e13b2d0c94b`.
- HEAD turns: 12 listed + substitute at `2651c077c5e64a976ab8f81b47167e13b2d0c94b` (HEAD-at-turn in each log; stable through sweep turns).
- HEAD endprobe: `2651c077c5e64a976ab8f81b47167e13b2d0c94b` (stable through sweep turns and endprobe).
- HEAD end: see `logs/phase-health244-seed.log`, `logs/phase-health244-cleanup.log`, `logs/phase-health244-test-test-health244.py.log` at audit write; actual end governs there. Endprobe HEAD quoted above `2651c077c5e64a976ab8f81b47167e13b2d0c94b`.
- HEALTH243 HEAD start `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` → endprobe `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` (HEALTH243 PASS7 FAIL1 ABSENT4); brief HEALTH244 context HEAD `2651c077c5e64a976ab8f81b47167e13b2d0c94b` (actual start governs `2651c077c5e64a976ab8f81b47167e13b2d0c94b`).
- HEALTH243 HEAD 1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5→2651c077c5e64a976ab8f81b47167e13b2d0c94b PASS7/FAIL1/ABSENT4
- HEALTH243 HEAD 1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5 stable PASS7/FAIL1/ABSENT4
- Delta vs HEALTH243 (PASS7 FAIL1 ABSENT4): now PASS6/FAIL0/ABSENT6 — PASS -1, FAIL -1, ABSENT +2. health243 new executed PASS (health241 dropped from list); health242 carried PASS; push294 new ABSENT-SKIP successor to push292 slot (push292 ABSENT in HEALTH243); shafix96 successor executed PASS (shafix95 PASS in HEALTH243); photorec45 new executed PASS replaces pitgate44 slot; hangsynth180 still ABSENT-SKIP; release226 successor executed PASS (release225 PASS in HEALTH243); assets253 successor now ABSENT-SKIP (assets252 PASS in HEALTH243); tmpimage264 still ABSENT-SKIP at turn; status195 successor now ABSENT-SKIP at turn (status194 FAIL in HEALTH243); safety1 carried PASS.
- ABSENT-SKIP: 6 at turn — `scripts/test-push293.py`, `scripts/test-push294.py`, `scripts/test-hangsynth180.py`, `scripts/test-assets253.py`, `scripts/test-tmpimage264.py`, `scripts/test-status195.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health244-test-shafix71-substitute.log`).
  `scripts/test-health243.py` PRESENT 5049 B at prerun/turn/endprobe; `HEALTH243-AUDIT.md` PRESENT 15837 B at prerun/endprobe;
  `scripts/test-health242.py` PRESENT 4889 B at prerun/turn/endprobe; `HEALTH242-AUDIT.md` PRESENT 14994 B at prerun/endprobe;
  `scripts/test-push293.py` ABSENT at prerun/turn/endprobe; `PUSH293-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-push294.py` ABSENT at prerun/turn/endprobe; `PUSH294-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix96.py` PRESENT 3296 B at prerun/turn/endprobe; `SHAFIX96-AUDIT.md` PRESENT 3082 B at prerun/endprobe;
  `scripts/test-photorec45.py` ABSENT at prerun, PRESENT 7494 B at turn/endprobe; `PHOTOREC45-AUDIT.md` PRESENT 12482 B at prerun/endprobe;
  `scripts/test-hangsynth180.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH180-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-release226.py` PRESENT 14420 B at prerun/turn/endprobe; `RELEASE226-AUDIT.md` PRESENT 29679 B at prerun/endprobe;
  `scripts/test-assets253.py` ABSENT at prerun/turn/endprobe; `ASSETS253-AUDIT.md` ABSENT at prerun, PRESENT 17767 B at endprobe;
  `scripts/test-tmpimage264.py` ABSENT at prerun/turn, PRESENT 4068 B at endprobe; `TMPIMAGE264-AUDIT.md` PRESENT 20600 B at prerun/endprobe;
  `scripts/test-status195.py` ABSENT at prerun/turn, PRESENT 17078 B at endprobe; `STATUS195-AUDIT.md` ABSENT at prerun, PRESENT 60003 B at endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/turn/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe;
  `scripts/test-shafix71.py` PRESENT 2853 B at prerun/turn/endprobe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe.

## Results (13 table rows: 12 listed, 6 ABSENT-SKIP at turn, 1 substitute extra; 6 executed listed runs PASS + 0 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health243.py | 0 | (none) | logs/phase-health244-test-test-health243.py.log |
 | scripts/test-health242.py | 0 | (none) | logs/phase-health244-test-test-health242.py.log |
 | scripts/test-push293.py | ABSENT-SKIP | (none) | logs/phase-health244-test-test-push293.py.log |
 | scripts/test-push294.py | ABSENT-SKIP | (none) | logs/phase-health244-test-test-push294.py.log |
 | scripts/test-shafix96.py | 0 | (none) | logs/phase-health244-test-test-shafix96.py.log |
 | scripts/test-photorec45.py | 0 | (none) | logs/phase-health244-test-test-photorec45.py.log |
 | scripts/test-hangsynth180.py | ABSENT-SKIP | (none) | logs/phase-health244-test-test-hangsynth180.py.log |
 | scripts/test-release226.py | 0 | (none) | logs/phase-health244-test-test-release226.py.log |
 | scripts/test-assets253.py | ABSENT-SKIP | (none) | logs/phase-health244-test-test-assets253.py.log |
 | scripts/test-tmpimage264.py | ABSENT-SKIP | (none) | logs/phase-health244-test-test-tmpimage264.py.log |
 | scripts/test-status195.py | ABSENT-SKIP | (none) | logs/phase-health244-test-test-status195.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health244-test-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health244-test-shafix71-substitute.log |

Per-log overall lines: health243 `PASS`;
health242 `PASS`;
push293 `ABSENT-SKIP scripts/test-push293.py absent at turn`;
push294 `ABSENT-SKIP scripts/test-push294.py absent at turn`;
shafix96 `PASS`;
photorec45 `RESULT passes=86 fails=0 scratch_absent=True` / `OVERALL PASS`;
hangsynth180 `ABSENT-SKIP scripts/test-hangsynth180.py absent at turn`;
release226 `RESULT PASS`;
assets253 `ABSENT-SKIP scripts/test-assets253.py absent at turn`;
tmpimage264 `ABSENT-SKIP scripts/test-tmpimage264.py absent at turn`;
status195 `ABSENT-SKIP scripts/test-status195.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push293/push294 ABSENT-SKIP at turn, no remote-eq-HEAD lag failure line executed (TRANSIENT-RACE count 0).

FAIL classification:

- FAIL-STATE: 0 — no executed FAIL this sweep.
- FAIL: 0 — no executed FAIL this sweep.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push293/push294 ABSENT-SKIP at turn).
- ENV: 0 (no rc 124/timeout), one logged executed run each, FAIL not retried (none this sweep).
- ABSENT: 6 — `scripts/test-push293.py`, `scripts/test-push294.py`, `scripts/test-hangsynth180.py`, `scripts/test-assets253.py`, `scripts/test-tmpimage264.py`, `scripts/test-status195.py` absent at turn.
- PASS: 6 — `scripts/test-health243.py`, `scripts/test-health242.py`, `scripts/test-shafix96.py`, `scripts/test-photorec45.py`, `scripts/test-release226.py`, `scripts/test-safety1.py`.
- TOTAL: 13 — 12 listed + 1 substitute extra (`scripts/test-shafix71.py`).
- FAIL harnesses (0): (none)
- FAIL-STATE harnesses (0): (none)
- TRANSIENT-RACE harnesses (0): (none)
- ABSENT harnesses (6): scripts/test-push293.py, scripts/test-push294.py, scripts/test-hangsynth180.py, scripts/test-assets253.py, scripts/test-tmpimage264.py, scripts/test-status195.py
- PASS harnesses (6): scripts/test-health243.py, scripts/test-health242.py, scripts/test-shafix96.py, scripts/test-photorec45.py, scripts/test-release226.py, scripts/test-safety1.py
- `scripts/test-health243.py` — PASS rc0: script PRESENT 5049 B; `HEALTH243-AUDIT.md` PRESENT 15837 B; `PASS`; seed line `ok   seed: flipped count PASS: 7->6 rejected`.
- `scripts/test-health242.py` — PASS rc0: script PRESENT 4889 B; `HEALTH242-AUDIT.md` PRESENT 14994 B; `PASS`; seed line `ok   seed: flipped count PASS: 7->6 rejected`.
- `scripts/test-push293.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH293-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-push294.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH294-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix96.py` — PASS rc0: script PRESENT 3296 B; `SHAFIX96-AUDIT.md` PRESENT 3082 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live line `ok  live status194 PASS-live rc=0 PASS=True`; overall tokens `RESULT PASS`, `Verdict: TRANSIENT-RACE-STOP-no-edit`. Prior HEALTH243 fail lines quoted by shafix96/health243: `RESULT FAIL: 9 checks failed`; `FAIL MISSING token: b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a`; `FAIL MISSING token: out/Mu-a71-boot12-fd12.img`; `FAIL MISSING token: MemoryProtectionSupport.c(529)`; `FAIL MISSING token: Gcd.c(2791)`; `RESULT FAIL (3 fails)`; `FAIL audit token missing: 'RUNBOOK-CURRENT'`; `FAIL audit token missing: '64a3f6bb3488aabe17a65ede97dee20dfbb6fc82'`; `FAIL audit token missing: 'tmp/phase-push290'`; `FAIL audit token missing: 'scripts/test-phoneready45.py'`; `FAIL audit token missing: 'scripts/test-push287.py'`; `FAIL audit token missing: 'scripts/test-tmpimage258.py'`.
- `scripts/test-photorec45.py` — PASS rc0: script ABSENT at prerun, PRESENT 7494 B at turn/endprobe; `PHOTOREC45-AUDIT.md` PRESENT 12482 B at prerun/endprobe; overall `RESULT passes=86 fails=0 scratch_absent=True` / `OVERALL PASS`.
- `scripts/test-hangsynth180.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `HANGSYNTH180-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-release226.py` — PASS rc0: script PRESENT 14420 B at prerun/turn/endprobe; `RELEASE226-AUDIT.md` PRESENT 29679 B at prerun/endprobe; overall `RESULT PASS`.
- `scripts/test-assets253.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `ASSETS253-AUDIT.md` ABSENT at prerun, PRESENT 17767 B at endprobe.
- `scripts/test-tmpimage264.py` — ABSENT-SKIP: script ABSENT at prerun/turn, PRESENT 4068 B at endprobe; `TMPIMAGE264-AUDIT.md` PRESENT 20600 B at prerun/endprobe.
- `scripts/test-status195.py` — ABSENT-SKIP: script ABSENT at prerun/turn, PRESENT 17078 B at endprobe; `STATUS195-AUDIT.md` ABSENT at prerun, PRESENT 60003 B at endprobe; not executed this sweep (absent at turn governs).
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe; overall `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name pre-existing at endprobe, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS195 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-status195.py` ABSENT at prerun/turn, PRESENT 17078 B at endprobe; `STATUS195-AUDIT.md` ABSENT at prerun, PRESENT 60003 B at endprobe.
- RELEASE226 — in flight per brief, executed PASS here:
  `scripts/test-release226.py` PRESENT 14420 B at prerun/turn/endprobe; `RELEASE226-AUDIT.md` PRESENT 29679 B at prerun/endprobe.
- HANGSYNTH180 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth180.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH180-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS253 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-assets253.py` ABSENT at prerun/turn/endprobe; `ASSETS253-AUDIT.md` ABSENT at prerun, PRESENT 17767 B at endprobe.
- TMPIMAGE264 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-tmpimage264.py` ABSENT at prerun/turn, PRESENT 4068 B at endprobe; `TMPIMAGE264-AUDIT.md` PRESENT 20600 B at prerun/endprobe.
- PHOTOREC45 — in flight per brief, executed PASS here:
  `scripts/test-photorec45.py` ABSENT at prerun, PRESENT 7494 B at turn/endprobe; `PHOTOREC45-AUDIT.md` PRESENT 12482 B at prerun/endprobe.
- PUSH292 — in flight per brief, not in HEALTH244 list (push293/push294 listed here ABSENT-SKIP; see above):
  push293 ABSENT at prerun/turn/endprobe; push294 ABSENT at prerun/turn/endprobe.

## Harness / seed / cleanup

- Harness: `scripts/test-health244.py` (stdlib only, token asserts on this audit; default validates `HEALTH244-AUDIT.md`, `<path>` validates that file instead).
- Seed: flipped count token in tmp copy must FAIL rc1; harness internal seed line `ok   seed: flipped count PASS: 6->5 rejected` (flips `PASS: 6` to `PASS: 5`, count token rejected). tmp audit FAIL rc1 expected via seed run (`logs/phase-health244-seed.log`).
- Post-cleanup PASS: `scripts/test-health244.py` PASS rc0 after tmp seed copy removed (`logs/phase-health244-test-test-health244.py.log`, `logs/phase-health244-cleanup.log`).
- Scratch `tmp/phase-health244/` removed at end; verify absent recorded in cleanup log.
- Delta vs HEALTH243: PASS7/FAIL1/ABSENT4 (HEALTH243) -> PASS6/FAIL0/ABSENT6 (HEALTH244); PASS7 FAIL1 ABSENT4; now PASS6 FAIL0 ABSENT6. Compact: PASS6/FAIL0/ABSENT6-push293,push294,hangsynth180,assets253,tmpimage264,status195; prior compact PASS7/FAIL1/ABSENT4-push292,push293,hangsynth180,tmpimage264.
- Runner note: HEALTH244 harness seed flips `PASS: 6` -> `PASS: 5`; also quoted prior seed lines `ok   seed: flipped count PASS: 7->6 rejected`, `ok   seed: flipped count PASS: 8->7 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`, `ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected`, `ok   seed: flipped CP-PRESENT: NO token rejected`.
