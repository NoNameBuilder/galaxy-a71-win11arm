# HEALTH254-AUDIT — harness health snapshot #254 (health253, health252, push300, push301, shafix98, phoneready49, hangsynth187, release238, assets263, tmpimage276, status201, safety1; 12 listed, 8 executed PASS listed, 0 executed FAIL listed, 4 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH254 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health254/`, removed at end).
Evidence: `logs/phase-health254-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried (0 FAIL this sweep, no retry).

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push300 ABSENT-SKIP at turn
(`logs/phase-health254-test-test-push300.py.log`), push301 ABSENT-SKIP at turn
(`logs/phase-health254-test-test-push301.py.log`), no remote-eq-HEAD lag failure line executed.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH254 in-flight state: brief states in-flight
STATUS201/RELEASE238/HANGSYNTH187/ASSETS263/TMPIMAGE276/PHONEREADY49/PUSH300
(HEALTH253 HEAD start 78804753edcc5090b748c4ad85ee2f88d1893a62 end 5a9f9a653b970576cb4b732a6039686bdcc1090d PASS7/ABSENT5; actual start governs).
Actual start HEAD `5a9f9a653b970576cb4b732a6039686bdcc1090d` governs.
SHAFIX98 live-verdict tokens quoted: `Verdict: TRANSIENT-RACE-STOP-no-edit`; live line `ok  live assets260 PASS-live rc=0 PASS=True`; prior live lines `ok  live assets254 PASS-live rc=0 PASS=True`, `ok  live status194 PASS-live rc=0 PASS=True` (quoted via health253/health252 harness lines).

## HEAD (start/end)

- HEAD start (headstart): `5a9f9a653b970576cb4b732a6039686bdcc1090d`
  (`logs/phase-health254-headstart.log`).
- HEAD prerun: `5a9f9a653b970576cb4b732a6039686bdcc1090d`.
- HEAD turns: 12 listed + substitute at `5a9f9a653b970576cb4b732a6039686bdcc1090d` (HEAD-at-turn in each log; stable through sweep turns).
- HEAD endprobe: `5a9f9a653b970576cb4b732a6039686bdcc1090d` (stable through sweep turns and endprobe, `logs/phase-health254-endprobe.log`, `logs/phase-health254-headend.log`).
- HEAD end: see `logs/phase-health254-seed.log`, `logs/phase-health254-cleanup.log` at audit write; actual end governs there. Endprobe HEAD quoted above `5a9f9a653b970576cb4b732a6039686bdcc1090d`.
- HEALTH253 HEAD 5a9f9a653b970576cb4b732a6039686bdcc1090d stable PASS7/FAIL0/ABSENT5
- HEALTH253 HEAD start `78804753edcc5090b748c4ad85ee2f88d1893a62` → end `5a9f9a653b970576cb4b732a6039686bdcc1090d` (HEALTH253 PASS7 FAIL0 ABSENT5); brief HEALTH254 context HEAD `78804753edcc5090b748c4ad85ee2f88d1893a62` start / `5a9f9a653b970576cb4b732a6039686bdcc1090d` end (actual start governs `5a9f9a653b970576cb4b732a6039686bdcc1090d`).
- Delta vs HEALTH253 (PASS7 FAIL0 ABSENT5): now PASS8/FAIL0/ABSENT4 — PASS +1, FAIL +0, ABSENT -1. health253 new executed PASS; health252 carried PASS; push300 listed ABSENT-SKIP; push301 new listed ABSENT-SKIP; shafix98 carried PASS; phoneready49 new listed executed PASS; hangsynth187 new listed ABSENT-SKIP at turn; release238 executed PASS; assets263 new listed ABSENT-SKIP at turn (script PRESENT at endprobe, no retry); tmpimage276 now executed PASS (ABSENT in HEALTH253 as tmpimage275); status201 now executed PASS (status200 PASS in HEALTH253); safety1 carried PASS. PASS7 FAIL0 ABSENT5 -> PASS8 FAIL0 ABSENT4.
- ABSENT-SKIP: 4 at turn — `scripts/test-push300.py`, `scripts/test-push301.py`, `scripts/test-hangsynth187.py`, `scripts/test-assets263.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health254-test-test-shafix71-substitute.log`).
  `scripts/test-health253.py` PRESENT 4522 B at prerun/endprobe; `HEALTH253-AUDIT.md` PRESENT 15329 B at prerun/endprobe;
  `scripts/test-health252.py` PRESENT 4628 B at prerun/endprobe; `HEALTH252-AUDIT.md` PRESENT 15665 B at prerun/endprobe;
  `scripts/test-push300.py` ABSENT at prerun/turn/endprobe; `PUSH300-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-push301.py` ABSENT at prerun/turn/endprobe; `PUSH301-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix98.py` PRESENT 3347 B at prerun/endprobe; `SHAFIX98-AUDIT.md` PRESENT 3375 B at prerun/endprobe;
  `scripts/test-phoneready49.py` PRESENT 11096 B at prerun/endprobe; `PHONEREADY49-AUDIT.md` PRESENT 11029 B at prerun/endprobe;
  `scripts/test-hangsynth187.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH187-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-release238.py` PRESENT 14700 B at prerun/endprobe; `RELEASE238-AUDIT.md` PRESENT 30060 B at prerun/endprobe;
  `scripts/test-assets263.py` ABSENT at prerun/turn, PRESENT 11857 B at endprobe; `ASSETS263-AUDIT.md` PRESENT 22495 B at prerun/endprobe;
  `scripts/test-tmpimage276.py` PRESENT 4205 B at prerun/endprobe; `TMPIMAGE276-AUDIT.md` PRESENT 21058 B at prerun/endprobe;
  `scripts/test-status201.py` PRESENT 16672 B at prerun/endprobe; `STATUS201-AUDIT.md` PRESENT 60023 B at prerun/endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe;
  `scripts/test-shafix71.py` PRESENT 2853 B at prerun/endprobe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe.

## Results (13 table rows: 12 listed, 4 ABSENT-SKIP at turn, 1 substitute extra; 8 executed listed runs PASS + 0 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health253.py | 0 | (none) | logs/phase-health254-test-test-health253.py.log |
 | scripts/test-health252.py | 0 | (none) | logs/phase-health254-test-test-health252.py.log |
 | scripts/test-push300.py | ABSENT-SKIP | (none) | logs/phase-health254-test-test-push300.py.log |
 | scripts/test-push301.py | ABSENT-SKIP | (none) | logs/phase-health254-test-test-push301.py.log |
 | scripts/test-shafix98.py | 0 | (none) | logs/phase-health254-test-test-shafix98.py.log |
 | scripts/test-phoneready49.py | 0 | (none) | logs/phase-health254-test-test-phoneready49.py.log |
 | scripts/test-hangsynth187.py | ABSENT-SKIP | (none) | logs/phase-health254-test-test-hangsynth187.py.log |
 | scripts/test-release238.py | 0 | (none) | logs/phase-health254-test-test-release238.py.log |
 | scripts/test-assets263.py | ABSENT-SKIP | (none) | logs/phase-health254-test-test-assets263.py.log |
 | scripts/test-tmpimage276.py | 0 | (none) | logs/phase-health254-test-test-tmpimage276.py.log |
 | scripts/test-status201.py | 0 | (none) | logs/phase-health254-test-test-status201.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health254-test-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health254-test-test-shafix71-substitute.log |

Per-log overall lines: health253 `PASS`;
health252 `PASS`;
push300 `ABSENT-SKIP scripts/test-push300.py absent at turn`;
push301 `ABSENT-SKIP scripts/test-push301.py absent at turn`;
shafix98 `PASS`;
phoneready49 `OVERALL PASS` / `RESULT passes=178 fails=0 scratch_absent=True`;
hangsynth187 `ABSENT-SKIP scripts/test-hangsynth187.py absent at turn`;
release238 `RESULT PASS`;
assets263 `ABSENT-SKIP scripts/test-assets263.py absent at turn`;
tmpimage276 `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`;
status201 `RESULT PASS`;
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
- ABSENT: 4 — `scripts/test-push300.py`, `scripts/test-push301.py`, `scripts/test-hangsynth187.py`, `scripts/test-assets263.py` absent at turn.
- PASS: 8 — `scripts/test-health253.py`, `scripts/test-health252.py`, `scripts/test-shafix98.py`, `scripts/test-phoneready49.py`, `scripts/test-release238.py`, `scripts/test-tmpimage276.py`, `scripts/test-status201.py`, `scripts/test-safety1.py`.
- TOTAL: 13 — 12 listed + 1 substitute extra (`scripts/test-shafix71.py`).
- OBSOLETE-BY-DESIGN: 0 — excluded exact4 not executed, see below.
- FAIL harnesses (0): (none)
- FAIL-STATE harnesses (0): (none)
- TRANSIENT-RACE harnesses (0): (none)
- ABSENT harnesses (4): scripts/test-push300.py, scripts/test-push301.py, scripts/test-hangsynth187.py, scripts/test-assets263.py
- PASS harnesses (8): scripts/test-health253.py, scripts/test-health252.py, scripts/test-shafix98.py, scripts/test-phoneready49.py, scripts/test-release238.py, scripts/test-tmpimage276.py, scripts/test-status201.py, scripts/test-safety1.py
- `scripts/test-health253.py` — PASS rc0: script PRESENT 4522 B; `HEALTH253-AUDIT.md` PRESENT 15329 B; `PASS`; seed line `ok   seed: flipped count PASS: 7->6 rejected`.
- `scripts/test-health252.py` — PASS rc0: script PRESENT 4628 B; `HEALTH252-AUDIT.md` PRESENT 15665 B; `PASS`; seed line `ok   seed: flipped count PASS: 7->6 rejected`.
- `scripts/test-push300.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH300-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-push301.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH301-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix98.py` — PASS rc0: script PRESENT 3347 B; `SHAFIX98-AUDIT.md` PRESENT 3375 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live line `ok  live assets260 PASS-live rc=0 PASS=True`; overall tokens `RESULT PASS`, `Verdict: TRANSIENT-RACE-STOP-no-edit`. Prior HEALTH252 fail verbatim `IndentationError: expected an indented block after 'for' statement on line 29` now TRANSIENT-RACE per SHAFIX98. Prior fail lines quoted by shafix98/health253/health252: `RESULT FAIL: 9 checks failed`; `RESULT FAIL (3 fails)`; assets254 prior fail verbatim `RESULT FAIL missing=['34848.464/40263.464/34862.464', '90108f5aabf8acbd276bb27956e3c9510a58f085', '90108f5a', '90108f5']` now TRANSIENT-RACE per SHAFIX97.
- `scripts/test-phoneready49.py` — PASS rc0: script PRESENT 11096 B at prerun/endprobe; `PHONEREADY49-AUDIT.md` PRESENT 11029 B at prerun/endprobe; overall `OVERALL PASS`, `RESULT passes=178 fails=0 scratch_absent=True`.
- `scripts/test-hangsynth187.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `HANGSYNTH187-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-release238.py` — PASS rc0: script PRESENT 14700 B at prerun/endprobe; `RELEASE238-AUDIT.md` PRESENT 30060 B at prerun/endprobe; overall `RESULT PASS`.
- `scripts/test-assets263.py` — ABSENT-SKIP: script ABSENT at prerun/turn, PRESENT 11857 B at endprobe (no retry); `ASSETS263-AUDIT.md` PRESENT 22495 B at prerun/endprobe.
- `scripts/test-tmpimage276.py` — PASS rc0: script PRESENT 4205 B at prerun/endprobe; `TMPIMAGE276-AUDIT.md` PRESENT 21058 B at prerun/endprobe; overall `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status201.py` — PASS rc0: script PRESENT 16672 B at prerun/endprobe; `STATUS201-AUDIT.md` PRESENT 60023 B at prerun/endprobe; overall `RESULT PASS`.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe; overall `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS201 — in flight per brief, executed PASS here:
  `scripts/test-status201.py` PRESENT 16672 B at prerun/turn/endprobe; `STATUS201-AUDIT.md` PRESENT 60023 B at prerun/endprobe.
- RELEASE238 — in flight per brief, executed PASS here:
  `scripts/test-release238.py` PRESENT 14700 B at prerun/turn/endprobe; `RELEASE238-AUDIT.md` PRESENT 30060 B at prerun/endprobe.
- HANGSYNTH187 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-hangsynth187.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH187-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS263 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-assets263.py` ABSENT at prerun/turn, PRESENT 11857 B at endprobe; `ASSETS263-AUDIT.md` PRESENT 22495 B at prerun/endprobe (no retry).
- TMPIMAGE276 — in flight per brief, executed PASS here:
  `scripts/test-tmpimage276.py` PRESENT 4205 B at prerun/turn/endprobe; `TMPIMAGE276-AUDIT.md` PRESENT 21058 B at prerun/endprobe.
- PHONEREADY49 — in flight per brief, executed PASS here:
  `scripts/test-phoneready49.py` PRESENT 11096 B at prerun/turn/endprobe; `PHONEREADY49-AUDIT.md` PRESENT 11029 B at prerun/endprobe.
- PUSH300 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-push300.py` ABSENT at prerun/turn/endprobe; `PUSH300-AUDIT.md` ABSENT at prerun/endprobe; push301 listed here ABSENT-SKIP.

## Harness / seed / cleanup

- Harness: `scripts/test-health254.py` (stdlib only, token asserts on this audit; default validates `HEALTH254-AUDIT.md`, `<path>` validates that file instead).
- Seed: flipped count token in tmp copy must FAIL rc1; harness internal seed line `ok   seed: flipped count PASS: 8->7 rejected` (flips `PASS: 8` to `PASS: 7`, count token rejected). tmp audit FAIL rc1 expected via seed run (`logs/phase-health254-seed.log`).
- Post-cleanup PASS: `scripts/test-health254.py` PASS rc0 after tmp seed copy removed (`logs/phase-health254-cleanup.log`).
- Scratch `tmp/phase-health254/` removed at end; verify absent recorded in cleanup log.
- Delta vs HEALTH253: PASS7/FAIL0/ABSENT5 (HEALTH253) -> PASS8/FAIL0/ABSENT4 (HEALTH254); PASS8 FAIL0 ABSENT4; now PASS8 FAIL0 ABSENT4. Compact: PASS8/FAIL0/ABSENT4-push300,push301,hangsynth187,assets263; prior compact PASS7/FAIL0/ABSENT5-push299,push300,photorec47,hangsynth186,tmpimage275.
- Runner note: HEALTH254 harness seed flips `PASS: 8` -> `PASS: 7`; also quoted prior seed lines `ok   seed: flipped count PASS: 5->4 rejected`, `ok   seed: flipped count PASS: 6->5 rejected`, `ok   seed: flipped count PASS: 7->6 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`.
