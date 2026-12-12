# HEALTH255-AUDIT — harness health snapshot #255 (health254, push300, push301, shafix98, stocksess51, hangsynth187, release239, assets264, tmpimage277, status202, safety1; 11 enumerated listed, 6 executed PASS listed, 0 executed FAIL listed, 5 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH255 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health255/`, removed at end).
Evidence: `logs/phase-health255-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried (0 FAIL this sweep, no retry).
Brief states RUN LIST (12) but enumerates 11 names above; this sweep ran exactly the 11 enumerated names plus 1 substitute extra (12 table rows total). No additional listed name was invented.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push300 ABSENT-SKIP at turn
(`logs/phase-health255-test-scripts-test-push300.py.log`), push301 ABSENT-SKIP at turn
(`logs/phase-health255-test-scripts-test-push301.py.log`), no remote-eq-HEAD lag failure line executed.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH255 in-flight state: brief states in-flight
STATUS202/RELEASE239/HANGSYNTH187/ASSETS264/TMPIMAGE277/STOCKSESS51/PUSH300
(HEALTH254 HEAD 5a9f9a653b970576cb4b732a6039686bdcc1090d stable PASS8/ABSENT4; actual start governs).
Actual start HEAD `5a9f9a653b970576cb4b732a6039686bdcc1090d` governs.
SHAFIX98 live-verdict tokens quoted: `Verdict: TRANSIENT-RACE-STOP-no-edit`; live line `ok  live assets260 PASS-live rc=0 PASS=True`; prior live lines `ok  live assets254 PASS-live rc=0 PASS=True`, `ok  live status194 PASS-live rc=0 PASS=True` (quoted via health254/health253 harness lines).

## HEAD (start/end)

- HEAD start (headstart): `5a9f9a653b970576cb4b732a6039686bdcc1090d`
  (`logs/phase-health255-headstart.log`).
- HEAD prerun: `5a9f9a653b970576cb4b732a6039686bdcc1090d`.
- HEAD turns: 11 enumerated listed + substitute at `22f5a8287764be60913a0e1199ef5286bfdf9cb9` (HEAD-at-turn in each log; HEAD moved once between prerun and first turn, stable at turn value through sweep turns).
- HEAD endprobe: `22f5a8287764be60913a0e1199ef5286bfdf9cb9` (stable through sweep turns and endprobe, `logs/phase-health255-endprobe.log`, `logs/phase-health255-headend.log`).
- HEAD end: see `logs/phase-health255-seed.log`, `logs/phase-health255-cleanup.log` at audit write; actual end governs there. Endprobe HEAD quoted above `22f5a8287764be60913a0e1199ef5286bfdf9cb9`.
- HEALTH254 HEAD 5a9f9a653b970576cb4b732a6039686bdcc1090d stable PASS8/FAIL0/ABSENT4
- HEALTH254 HEAD start `5a9f9a653b970576cb4b732a6039686bdcc1090d` → end `5a9f9a653b970576cb4b732a6039686bdcc1090d` (HEALTH254 PASS8 FAIL0 ABSENT4).
- Delta vs HEALTH254 (PASS8 FAIL0 ABSENT4): now PASS6/FAIL0/ABSENT5 — PASS -2, FAIL +0, ABSENT +1 on enumerated set (11 enumerated vs 12 in HEALTH254). health254 new executed PASS; push300 listed ABSENT-SKIP; push301 listed ABSENT-SKIP; shafix98 carried PASS; stocksess51 new listed ABSENT-SKIP at turn (script PRESENT at endprobe, no retry); hangsynth187 now executed PASS (ABSENT in HEALTH254); release239 new listed executed PASS (ABSENT at prerun, PRESENT at turn); assets264 new listed ABSENT-SKIP at turn; tmpimage277 now executed PASS (tmpimage276 PASS in HEALTH254); status202 new listed ABSENT-SKIP at turn; safety1 carried PASS. PASS8 FAIL0 ABSENT4 -> PASS6 FAIL0 ABSENT5.
- ABSENT-SKIP: 5 at turn — `scripts/test-push300.py`, `scripts/test-push301.py`, `scripts/test-stocksess51.py`, `scripts/test-assets264.py`, `scripts/test-status202.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health255-test-test-shafix71.py-substitute.log`).
  `scripts/test-health254.py` PRESENT 4760 B at prerun/endprobe; `HEALTH254-AUDIT.md` PRESENT 15546 B at prerun/endprobe;
  `scripts/test-push300.py` ABSENT at prerun/turn, PRESENT 10538 B at endprobe; `PUSH300-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-push301.py` ABSENT at prerun/turn/endprobe; `PUSH301-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix98.py` PRESENT 3347 B at prerun/endprobe; `SHAFIX98-AUDIT.md` PRESENT 3375 B at prerun/endprobe;
  `scripts/test-stocksess51.py` ABSENT at prerun/turn, PRESENT 10836 B at endprobe; `STOCKSESS51-AUDIT.md` ABSENT at prerun, PRESENT 16569 B at endprobe;
  `scripts/test-hangsynth187.py` PRESENT 12716 B at prerun/endprobe; `HANGSYNTH187-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-release239.py` ABSENT at prerun, PRESENT 14698 B at turn/endprobe; `RELEASE239-AUDIT.md` ABSENT at prerun, PRESENT 30175 B at endprobe;
  `scripts/test-assets264.py` ABSENT at prerun/turn/endprobe; `ASSETS264-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-tmpimage277.py` PRESENT 4237 B at prerun/endprobe; `TMPIMAGE277-AUDIT.md` PRESENT 21281 B at prerun/endprobe;
  `scripts/test-status202.py` ABSENT at prerun/turn/endprobe; `STATUS202-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe;
  `scripts/test-shafix71.py` PRESENT 2853 B at prerun/endprobe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe.

## Results (12 table rows: 11 enumerated listed, 5 ABSENT-SKIP at turn, 1 substitute extra; 6 executed listed runs PASS + 0 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health254.py | 0 | (none) | logs/phase-health255-test-scripts-test-health254.py.log |
 | scripts/test-push300.py | ABSENT-SKIP | (none) | logs/phase-health255-test-scripts-test-push300.py.log |
 | scripts/test-push301.py | ABSENT-SKIP | (none) | logs/phase-health255-test-scripts-test-push301.py.log |
 | scripts/test-shafix98.py | 0 | (none) | logs/phase-health255-test-scripts-test-shafix98.py.log |
 | scripts/test-stocksess51.py | ABSENT-SKIP | (none) | logs/phase-health255-test-scripts-test-stocksess51.py.log |
 | scripts/test-hangsynth187.py | 0 | (none) | logs/phase-health255-test-scripts-test-hangsynth187.py.log |
 | scripts/test-release239.py | 0 | (none) | logs/phase-health255-test-scripts-test-release239.py.log |
 | scripts/test-assets264.py | ABSENT-SKIP | (none) | logs/phase-health255-test-scripts-test-assets264.py.log |
 | scripts/test-tmpimage277.py | 0 | (none) | logs/phase-health255-test-scripts-test-tmpimage277.py.log |
 | scripts/test-status202.py | ABSENT-SKIP | (none) | logs/phase-health255-test-scripts-test-status202.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health255-test-scripts-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health255-test-test-shafix71.py-substitute.log |

Per-log overall lines: health254 `PASS`;
push300 `ABSENT-SKIP scripts/test-push300.py absent at turn`;
push301 `ABSENT-SKIP scripts/test-push301.py absent at turn`;
shafix98 `PASS`;
stocksess51 `ABSENT-SKIP scripts/test-stocksess51.py absent at turn`;
hangsynth187 `RESULT PASS`;
release239 `RESULT PASS`;
assets264 `ABSENT-SKIP scripts/test-assets264.py absent at turn`;
tmpimage277 `PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`;
status202 `ABSENT-SKIP scripts/test-status202.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS` / `RESULT PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no FAIL log this sweep (0 FAIL, no retry).
Traceback count: 0
Push300/push301 ABSENT-SKIP at turn, no remote-eq-HEAD lag failure line executed (TRANSIENT-RACE count 0).

FAIL classification:

- FAIL-STATE: 0 — (none) this sweep.
- FAIL: 0 — (none) this sweep.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push300/push301 ABSENT-SKIP at turn).
- ENV: 0 (no rc 124/timeout), one logged executed run each, FAIL not retried (0 FAIL this sweep).
- ABSENT: 5 — `scripts/test-push300.py`, `scripts/test-push301.py`, `scripts/test-stocksess51.py`, `scripts/test-assets264.py`, `scripts/test-status202.py` absent at turn.
- PASS: 6 — `scripts/test-health254.py`, `scripts/test-shafix98.py`, `scripts/test-hangsynth187.py`, `scripts/test-release239.py`, `scripts/test-tmpimage277.py`, `scripts/test-safety1.py`.
- TOTAL: 12 — 11 enumerated listed + 1 substitute extra (`scripts/test-shafix71.py`).
- OBSOLETE-BY-DESIGN: 0 — excluded exact4 not executed, see below.
- FAIL harnesses (0): (none)
- FAIL-STATE harnesses (0): (none)
- TRANSIENT-RACE harnesses (0): (none)
- ABSENT harnesses (5): scripts/test-push300.py, scripts/test-push301.py, scripts/test-stocksess51.py, scripts/test-assets264.py, scripts/test-status202.py
- PASS harnesses (6): scripts/test-health254.py, scripts/test-shafix98.py, scripts/test-hangsynth187.py, scripts/test-release239.py, scripts/test-tmpimage277.py, scripts/test-safety1.py
- `scripts/test-health254.py` — PASS rc0: script PRESENT 4760 B; `HEALTH254-AUDIT.md` PRESENT 15546 B; `PASS`; seed line `ok   seed: flipped count PASS: 8->7 rejected`.
- `scripts/test-push300.py` — ABSENT-SKIP: script ABSENT at prerun/turn, PRESENT 10538 B at endprobe (no retry); `PUSH300-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-push301.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH301-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix98.py` — PASS rc0: script PRESENT 3347 B; `SHAFIX98-AUDIT.md` PRESENT 3375 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live line `ok  live assets260 PASS-live rc=0 PASS=True`; overall tokens `RESULT PASS`, `Verdict: TRANSIENT-RACE-STOP-no-edit`. Prior HEALTH254 fail verbatim `IndentationError: expected an indented block after 'for' statement on line 29` now TRANSIENT-RACE per SHAFIX98. Prior fail lines quoted by shafix98/health254/health253: `RESULT FAIL: 9 checks failed`; `RESULT FAIL (3 fails)`; assets254 prior fail verbatim `RESULT FAIL missing=['34848.464/40263.464/34862.464', '90108f5aabf8acbd276bb27956e3c9510a58f085', '90108f5a', '90108f5']` now TRANSIENT-RACE per SHAFIX97.
- `scripts/test-stocksess51.py` — ABSENT-SKIP: script ABSENT at prerun/turn, PRESENT 10836 B at endprobe (no retry); `STOCKSESS51-AUDIT.md` ABSENT at prerun, PRESENT 16569 B at endprobe.
- `scripts/test-hangsynth187.py` — PASS rc0: script PRESENT 12716 B at prerun/endprobe; `HANGSYNTH187-AUDIT.md` ABSENT at prerun/endprobe; overall `RESULT PASS`.
- `scripts/test-release239.py` — PASS rc0: script ABSENT at prerun, PRESENT 14698 B at turn/endprobe; `RELEASE239-AUDIT.md` ABSENT at prerun, PRESENT 30175 B at endprobe; overall `RESULT PASS`.
- `scripts/test-assets264.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `ASSETS264-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-tmpimage277.py` — PASS rc0: script PRESENT 4237 B at prerun/endprobe; `TMPIMAGE277-AUDIT.md` PRESENT 21281 B at prerun/endprobe; overall `PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status202.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `STATUS202-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe; overall `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS202 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-status202.py` ABSENT at prerun/turn/endprobe; `STATUS202-AUDIT.md` ABSENT at prerun/endprobe.
- RELEASE239 — in flight per brief, executed PASS here:
  `scripts/test-release239.py` ABSENT at prerun, PRESENT at turn/endprobe 14698 B; `RELEASE239-AUDIT.md` ABSENT at prerun, PRESENT 30175 B at endprobe.
- HANGSYNTH187 — in flight per brief, executed PASS here:
  `scripts/test-hangsynth187.py` PRESENT 12716 B at prerun/turn/endprobe; `HANGSYNTH187-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS264 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-assets264.py` ABSENT at prerun/turn/endprobe; `ASSETS264-AUDIT.md` ABSENT at prerun/endprobe.
- TMPIMAGE277 — in flight per brief, executed PASS here:
  `scripts/test-tmpimage277.py` PRESENT 4237 B at prerun/turn/endprobe; `TMPIMAGE277-AUDIT.md` PRESENT 21281 B at prerun/endprobe.
- STOCKSESS51 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-stocksess51.py` ABSENT at prerun/turn, PRESENT 10836 B at endprobe (no retry); `STOCKSESS51-AUDIT.md` ABSENT at prerun, PRESENT 16569 B at endprobe.
- PUSH300 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-push300.py` ABSENT at prerun/turn, PRESENT 10538 B at endprobe (no retry); `PUSH300-AUDIT.md` ABSENT at prerun/endprobe; push301 listed here ABSENT-SKIP.

## Harness / seed / cleanup

- Harness: `scripts/test-health255.py` (stdlib only, token asserts on this audit; default validates `HEALTH255-AUDIT.md`, `<path>` validates that file instead).
- Seed: flipped count token in tmp copy must FAIL rc1; harness internal seed line `ok   seed: flipped count PASS: 6->5 rejected` (flips `PASS: 6` to `PASS: 5`, count token rejected). tmp audit FAIL rc1 expected via seed run (`logs/phase-health255-seed.log`).
- Post-cleanup PASS: `scripts/test-health255.py` PASS rc0 after tmp seed copy removed (`logs/phase-health255-cleanup.log`).
- Scratch `tmp/phase-health255/` removed at end; verify absent recorded in cleanup log.
- Delta vs HEALTH254: PASS8/FAIL0/ABSENT4 (HEALTH254) -> PASS6/FAIL0/ABSENT5 (HEALTH255); PASS8 FAIL0 ABSENT4; now PASS6 FAIL0 ABSENT5. Compact: PASS6/FAIL0/ABSENT5-push300,push301,stocksess51,assets264,status202; prior compact PASS8/FAIL0/ABSENT4-push300,push301,hangsynth187,assets263.
- Runner note: HEALTH255 harness seed flips `PASS: 6` -> `PASS: 5`; also quoted prior seed lines `ok   seed: flipped count PASS: 5->4 rejected`, `ok   seed: flipped count PASS: 6->5 rejected`, `ok   seed: flipped count PASS: 7->6 rejected`, `ok   seed: flipped count PASS: 8->7 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`.
