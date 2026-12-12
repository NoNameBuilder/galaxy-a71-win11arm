# HEALTH256-AUDIT — harness health snapshot #256 (health255, health254, push300, push301, shafix98, pitgate47, hangsynth188, release240, assets265, tmpimage278, status202, safety1; 12 enumerated listed, 8 executed PASS listed, 0 executed FAIL listed, 4 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH256 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health256/`, removed at end).
Evidence: `logs/phase-health256-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried (0 FAIL this sweep, no retry).
This sweep ran exactly the 12 enumerated names plus 1 substitute extra (13 table rows total).

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push300 executed PASS rc0 with
`PASS remote-eq-HEAD remote=22f5a8287764be60913a0e1199ef5286bfdf9cb9 HEAD=22f5a8287764be60913a0e1199ef5286bfdf9cb9 COMMIT=22f5a8287764be60913a0e1199ef5286bfdf9cb9`
(no lag), push301 ABSENT-SKIP at turn
(`logs/phase-health256-test-scripts-test-push301.py.log`), no remote-eq-HEAD lag failure line executed.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH256 in-flight state: brief states in-flight
STATUS202/RELEASE240/HANGSYNTH188/ASSETS265/TMPIMAGE278/PITGATE47/PUSH300
(HEALTH255 HEAD start 5a9f9a653b970576cb4b732a6039686bdcc1090d → end 22f5a8287764be60913a0e1199ef5286bfdf9cb9 PASS6/ABSENT5; actual start governs).
HEALTH255 HEAD start 5a9f9a653b970576cb4b732a6039686bdcc1090d → end 22f5a8287764be60913a0e1199ef5286bfdf9cb9 PASS6/FAIL0/ABSENT5.
Actual start HEAD `22f5a8287764be60913a0e1199ef5286bfdf9cb9` governs.
SHAFIX98 live-verdict tokens quoted: `Verdict: TRANSIENT-RACE-STOP-no-edit`; live line `ok  live assets260 PASS-live rc=0 PASS=True`; prior live lines `ok  live assets254 PASS-live rc=0 PASS=True`, `ok  live status194 PASS-live rc=0 PASS=True` (quoted via health255/health254 harness lines).

## HEAD (start/end)

- HEAD start (headstart): `22f5a8287764be60913a0e1199ef5286bfdf9cb9`
  (`logs/phase-health256-headstart.log`).
- HEAD prerun: `22f5a8287764be60913a0e1199ef5286bfdf9cb9`.
- HEAD turns: 12 enumerated listed + substitute at `22f5a8287764be60913a0e1199ef5286bfdf9cb9` (HEAD-at-turn in each log; HEAD stable at start value through sweep turns).
- HEAD endprobe: `22f5a8287764be60913a0e1199ef5286bfdf9cb9` (stable through sweep turns and endprobe, `logs/phase-health256-endprobe.log`).
- HEAD end: `31625b10a5c3c1c4945df1c90d28f764ba30c9ce` (`logs/phase-health256-headend.log`, `logs/phase-health256-seed.log`, `logs/phase-health256-cleanup.log`; HEAD moved once between endprobe at `22f5a8287764be60913a0e1199ef5286bfdf9cb9` and seed, stable at `31625b10a5c3c1c4945df1c90d28f764ba30c9ce` through seed/cleanup/headend).
- HEALTH255 HEAD 5a9f9a653b970576cb4b732a6039686bdcc1090d stable PASS8/FAIL0/ABSENT4 — see delta below (HEALTH255 actual: start 5a9f9a653b970576cb4b732a6039686bdcc1090d → end 22f5a8287764be60913a0e1199ef5286bfdf9cb9 PASS6/FAIL0/ABSENT5).
- Delta vs HEALTH255 (PASS6 FAIL0 ABSENT5): now PASS8/FAIL0/ABSENT4 — PASS +2, FAIL +0, ABSENT -1 on listed set (12 listed in HEALTH256 vs 11 enumerated in HEALTH255). health255 new executed PASS; health254 carried PASS; push300 now executed PASS (ABSENT-SKIP in HEALTH255); push301 listed ABSENT-SKIP; shafix98 carried PASS; pitgate47 new listed executed PASS (ABSENT at prerun, PRESENT at turn); hangsynth188 new listed executed PASS; release240 new listed ABSENT-SKIP at turn (PRESENT at endprobe, no retry); assets265 new listed ABSENT-SKIP at turn; tmpimage278 new listed executed PASS (ABSENT at prerun, PRESENT at turn); status202 listed ABSENT-SKIP at turn; safety1 carried PASS. PASS6 FAIL0 ABSENT5 -> PASS8 FAIL0 ABSENT4.
- ABSENT-SKIP: 4 at turn — `scripts/test-push301.py`, `scripts/test-release240.py`, `scripts/test-assets265.py`, `scripts/test-status202.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health256-test-test-shafix71.py-substitute.log`).
  `scripts/test-health255.py` PRESENT 4706 B at prerun/endprobe; `HEALTH255-AUDIT.md` PRESENT 15427 B at prerun/endprobe;
  `scripts/test-health254.py` PRESENT 4760 B at prerun/endprobe; `HEALTH254-AUDIT.md` PRESENT 15546 B at prerun/endprobe;
  `scripts/test-push300.py` PRESENT 10538 B at prerun/endprobe; `PUSH300-AUDIT.md` PRESENT 4710 B at prerun/endprobe;
  `scripts/test-push301.py` ABSENT at prerun/turn/endprobe; `PUSH301-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix98.py` PRESENT 3347 B at prerun/endprobe; `SHAFIX98-AUDIT.md` PRESENT 3375 B at prerun/endprobe;
  `scripts/test-pitgate47.py` ABSENT at prerun, PRESENT 8583 B at turn/endprobe; `PITGATE47-AUDIT.md` ABSENT at prerun, PRESENT 10570 B at endprobe;
  `scripts/test-hangsynth188.py` PRESENT 13073 B at prerun/endprobe; `HANGSYNTH188-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-release240.py` ABSENT at prerun/turn, PRESENT 14605 B at endprobe (no retry); `RELEASE240-AUDIT.md` ABSENT at prerun, PRESENT 30072 B at endprobe;
  `scripts/test-assets265.py` ABSENT at prerun/turn/endprobe; `ASSETS265-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-tmpimage278.py` ABSENT at prerun, PRESENT 4362 B at turn/endprobe; `TMPIMAGE278-AUDIT.md` ABSENT at prerun, PRESENT 21319 B at endprobe;
  `scripts/test-status202.py` ABSENT at prerun/turn/endprobe; `STATUS202-AUDIT.md` ABSENT at prerun, PRESENT 61133 B at endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe;
  `scripts/test-shafix71.py` PRESENT 2853 B at prerun/endprobe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe.

## Results (13 table rows: 12 listed, 4 ABSENT-SKIP at turn, 1 substitute extra; 8 executed listed runs PASS + 0 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health255.py | 0 | (none) | logs/phase-health256-test-scripts-test-health255.py.log |
 | scripts/test-health254.py | 0 | (none) | logs/phase-health256-test-scripts-test-health254.py.log |
 | scripts/test-push300.py | 0 | (none) | logs/phase-health256-test-scripts-test-push300.py.log |
 | scripts/test-push301.py | ABSENT-SKIP | (none) | logs/phase-health256-test-scripts-test-push301.py.log |
 | scripts/test-shafix98.py | 0 | (none) | logs/phase-health256-test-scripts-test-shafix98.py.log |
 | scripts/test-pitgate47.py | 0 | (none) | logs/phase-health256-test-scripts-test-pitgate47.py.log |
 | scripts/test-hangsynth188.py | 0 | (none) | logs/phase-health256-test-scripts-test-hangsynth188.py.log |
 | scripts/test-release240.py | ABSENT-SKIP | (none) | logs/phase-health256-test-scripts-test-release240.py.log |
 | scripts/test-assets265.py | ABSENT-SKIP | (none) | logs/phase-health256-test-scripts-test-assets265.py.log |
 | scripts/test-tmpimage278.py | 0 | (none) | logs/phase-health256-test-scripts-test-tmpimage278.py.log |
 | scripts/test-status202.py | ABSENT-SKIP | (none) | logs/phase-health256-test-scripts-test-status202.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health256-test-scripts-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health256-test-test-shafix71.py-substitute.log |

Per-log overall lines: health255 `PASS`;
health254 `PASS`;
push300 `PASS remote-eq-HEAD remote=22f5a8287764be60913a0e1199ef5286bfdf9cb9 HEAD=22f5a8287764be60913a0e1199ef5286bfdf9cb9 COMMIT=22f5a8287764be60913a0e1199ef5286bfdf9cb9`;
push301 `ABSENT-SKIP scripts/test-push301.py absent at turn`;
shafix98 `PASS`;
pitgate47 `RESULT PASS: 0 failure(s), 80 checks`;
hangsynth188 `RESULT PASS`;
release240 `ABSENT-SKIP scripts/test-release240.py absent at turn`;
assets265 `ABSENT-SKIP scripts/test-assets265.py absent at turn`;
tmpimage278 `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`;
status202 `ABSENT-SKIP scripts/test-status202.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS` / `RESULT PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no FAIL log this sweep (0 FAIL, no retry).
Traceback count: 0
Push300 executed PASS rc0, no remote-eq-HEAD lag failure line executed (TRANSIENT-RACE count 0); push301 ABSENT-SKIP at turn.

FAIL classification:

- FAIL-STATE: 0 — (none) this sweep.
- FAIL: 0 — (none) this sweep.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push300 remote-eq-HEAD PASS, push301 ABSENT-SKIP at turn).
- ENV: 0 (no rc 124/timeout), one logged executed run each, FAIL not retried (0 FAIL this sweep).
- ABSENT: 4 — `scripts/test-push301.py`, `scripts/test-release240.py`, `scripts/test-assets265.py`, `scripts/test-status202.py` absent at turn.
- PASS: 8 — `scripts/test-health255.py`, `scripts/test-health254.py`, `scripts/test-push300.py`, `scripts/test-shafix98.py`, `scripts/test-pitgate47.py`, `scripts/test-hangsynth188.py`, `scripts/test-tmpimage278.py`, `scripts/test-safety1.py`.
- TOTAL: 13 — 12 listed + 1 substitute extra (`scripts/test-shafix71.py`).
- OBSOLETE-BY-DESIGN: 0 — excluded exact4 not executed, see below.
- FAIL harnesses (0): (none)
- FAIL-STATE harnesses (0): (none)
- TRANSIENT-RACE harnesses (0): (none)
- ABSENT harnesses (4): scripts/test-push301.py, scripts/test-release240.py, scripts/test-assets265.py, scripts/test-status202.py
- PASS harnesses (8): scripts/test-health255.py, scripts/test-health254.py, scripts/test-push300.py, scripts/test-shafix98.py, scripts/test-pitgate47.py, scripts/test-hangsynth188.py, scripts/test-tmpimage278.py, scripts/test-safety1.py
- `scripts/test-health255.py` — PASS rc0: script PRESENT 4706 B; `HEALTH255-AUDIT.md` PRESENT 15427 B; `PASS`; seed line `ok   seed: flipped count PASS: 6->5 rejected`.
- `scripts/test-health254.py` — PASS rc0: script PRESENT 4760 B; `HEALTH254-AUDIT.md` PRESENT 15546 B; `PASS`; seed line `ok   seed: flipped count PASS: 8->7 rejected`.
- `scripts/test-push300.py` — PASS rc0: script PRESENT 10538 B at prerun/endprobe; `PUSH300-AUDIT.md` PRESENT 4710 B at prerun/endprobe; remote-eq-HEAD PASS verbatim `PASS remote-eq-HEAD remote=22f5a8287764be60913a0e1199ef5286bfdf9cb9 HEAD=22f5a8287764be60913a0e1199ef5286bfdf9cb9 COMMIT=22f5a8287764be60913a0e1199ef5286bfdf9cb9`.
- `scripts/test-push301.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH301-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix98.py` — PASS rc0: script PRESENT 3347 B; `SHAFIX98-AUDIT.md` PRESENT 3375 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live line `ok  live assets260 PASS-live rc=0 PASS=True`; overall tokens `RESULT PASS`, `Verdict: TRANSIENT-RACE-STOP-no-edit`. Prior HEALTH254 fail verbatim `IndentationError: expected an indented block after 'for' statement on line 29` now TRANSIENT-RACE per SHAFIX98. Prior fail lines quoted by shafix98/health255/health254: `RESULT FAIL: 9 checks failed`; `RESULT FAIL (3 fails)`; assets254 prior fail verbatim `RESULT FAIL missing=['34848.464/40263.464/34862.464', '90108f5aabf8acbd276bb27956e3c9510a58f085', '90108f5a', '90108f5']` now TRANSIENT-RACE per SHAFIX97.
- `scripts/test-pitgate47.py` — PASS rc0: script ABSENT at prerun, PRESENT 8583 B at turn/endprobe; `PITGATE47-AUDIT.md` ABSENT at prerun, PRESENT 10570 B at endprobe; overall `RESULT PASS: 0 failure(s), 80 checks`.
- `scripts/test-hangsynth188.py` — PASS rc0: script PRESENT 13073 B at prerun/endprobe; `HANGSYNTH188-AUDIT.md` ABSENT at prerun/endprobe; overall `RESULT PASS`.
- `scripts/test-release240.py` — ABSENT-SKIP: script ABSENT at prerun/turn, PRESENT 14605 B at endprobe (no retry); `RELEASE240-AUDIT.md` ABSENT at prerun, PRESENT 30072 B at endprobe.
- `scripts/test-assets265.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `ASSETS265-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-tmpimage278.py` — PASS rc0: script ABSENT at prerun, PRESENT 4362 B at turn/endprobe; `TMPIMAGE278-AUDIT.md` ABSENT at prerun, PRESENT 21319 B at endprobe; overall `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status202.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `STATUS202-AUDIT.md` ABSENT at prerun, PRESENT 61133 B at endprobe.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe; overall `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS202 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-status202.py` ABSENT at prerun/turn/endprobe; `STATUS202-AUDIT.md` ABSENT at prerun, PRESENT 61133 B at endprobe.
- RELEASE240 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-release240.py` ABSENT at prerun/turn, PRESENT 14605 B at endprobe (no retry); `RELEASE240-AUDIT.md` ABSENT at prerun, PRESENT 30072 B at endprobe.
- HANGSYNTH188 — in flight per brief, executed PASS here:
  `scripts/test-hangsynth188.py` PRESENT 13073 B at prerun/turn/endprobe; `HANGSYNTH188-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS265 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-assets265.py` ABSENT at prerun/turn/endprobe; `ASSETS265-AUDIT.md` ABSENT at prerun/endprobe.
- TMPIMAGE278 — in flight per brief, executed PASS here:
  `scripts/test-tmpimage278.py` ABSENT at prerun, PRESENT 4362 B at turn/endprobe; `TMPIMAGE278-AUDIT.md` ABSENT at prerun, PRESENT 21319 B at endprobe.
- PITGATE47 — in flight per brief, executed PASS here:
  `scripts/test-pitgate47.py` ABSENT at prerun, PRESENT 8583 B at turn/endprobe; `PITGATE47-AUDIT.md` ABSENT at prerun, PRESENT 10570 B at endprobe.
- PUSH300 — in flight per brief, executed PASS here:
  `scripts/test-push300.py` PRESENT 10538 B at prerun/turn/endprobe; `PUSH300-AUDIT.md` PRESENT 4710 B at prerun/endprobe; push301 listed here ABSENT-SKIP.

## Harness / seed / cleanup

- Harness: `scripts/test-health256.py` (stdlib only, token asserts on this audit; default validates `HEALTH256-AUDIT.md`, `<path>` validates that file instead).
- Seed: flipped count token in tmp copy must FAIL rc1; harness internal seed line `ok   seed: flipped count PASS: 8->7 rejected` (flips `PASS: 8` to `PASS: 7`, count token rejected). tmp audit FAIL rc1 expected via seed run (`logs/phase-health256-seed.log`).
- Post-cleanup PASS: `scripts/test-health256.py` PASS rc0 after tmp seed copy removed (`logs/phase-health256-cleanup.log`).
- Scratch `tmp/phase-health256/` removed at end; verify absent recorded in cleanup log.
- Delta vs HEALTH255: PASS6/FAIL0/ABSENT5 (HEALTH255) -> PASS8/FAIL0/ABSENT4 (HEALTH256); PASS6 FAIL0 ABSENT5; now PASS8 FAIL0 ABSENT4. Compact: PASS8/FAIL0/ABSENT4-push301,release240,assets265,status202; prior compact PASS6/FAIL0/ABSENT5-push300,push301,stocksess51,assets264,status202.
- Runner note: HEALTH256 harness seed flips `PASS: 8` -> `PASS: 7`; also quoted prior seed lines `ok   seed: flipped count PASS: 5->4 rejected`, `ok   seed: flipped count PASS: 6->5 rejected`, `ok   seed: flipped count PASS: 7->6 rejected`, `ok   seed: flipped count PASS: 8->7 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`.
