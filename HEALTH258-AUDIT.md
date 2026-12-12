# HEALTH258-AUDIT — harness health snapshot #258 (health257, health256, push302, push303, shafix98, phoneready50, hangsynth190, release242, assets266, tmpimage280, status203, safety1; 12 enumerated listed, 8 executed PASS listed, 0 executed FAIL listed, 4 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH258 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health258/`, removed at end).
Evidence: `logs/phase-health258-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried (0 FAIL this sweep, no retry).
This sweep ran exactly the 12 enumerated names plus 1 substitute extra (13 table rows total).

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push302 ABSENT-SKIP at turn
(`logs/phase-health258-test-scripts-test-push302.py.log`), push303 ABSENT-SKIP at turn
(`logs/phase-health258-test-scripts-test-push303.py.log`), no remote-eq-HEAD lag failure line executed.
Prior push301 line quoted via health257: `PASS remote-eq-HEAD remote=31625b10a5c3c1c4945df1c90d28f764ba30c9ce HEAD=31625b10a5c3c1c4945df1c90d28f764ba30c9ce COMMIT=31625b10a5c3c1c4945df1c90d28f764ba30c9ce` / `OVERALL PASS (0 fail)`.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH258 in-flight state: brief states in-flight
STATUS203/RELEASE242/HANGSYNTH190/ASSETS266/TMPIMAGE280/PHONEREADY50/PUSH302
(HEALTH257 HEAD 31625b10a5c3c1c4945df1c90d28f764ba30c9ce stable PASS7/ABSENT5; actual start governs).
HEALTH257 HEAD start 31625b10a5c3c1c4945df1c90d28f764ba30c9ce → end 31625b10a5c3c1c4945df1c90d28f764ba30c9ce PASS7/FAIL0/ABSENT5.
Actual start HEAD `31625b10a5c3c1c4945df1c90d28f764ba30c9ce` governs.
SHAFIX98 live-verdict tokens quoted: `Verdict: TRANSIENT-RACE-STOP-no-edit`; live line `ok  live assets260 PASS-live rc=0 PASS=True`; prior live lines `ok  live assets254 PASS-live rc=0 PASS=True`, `ok  live status194 PASS-live rc=0 PASS=True` (quoted via health257/health256 harness lines).

## HEAD (start/end)

- HEAD start (headstart): `31625b10a5c3c1c4945df1c90d28f764ba30c9ce`
  (`logs/phase-health258-headstart.log`).
- HEAD prerun: `31625b10a5c3c1c4945df1c90d28f764ba30c9ce`.
- HEAD turns: 12 enumerated listed + substitute at `31625b10a5c3c1c4945df1c90d28f764ba30c9ce` (HEAD-at-turn in each log; HEAD stable at start value through sweep turns).
- HEAD endprobe: `31625b10a5c3c1c4945df1c90d28f764ba30c9ce` (stable through sweep turns and endprobe, `logs/phase-health258-endprobe.log`).
- HEAD end (sweep): `31625b10a5c3c1c4945df1c90d28f764ba30c9ce` (`logs/phase-health258-headend.log`; HEAD stable at `31625b10a5c3c1c4945df1c90d28f764ba30c9ce` through all sweep turns/endprobe).
- HEAD cleanup/final: `954e2cfba64019f82c70ec0ead31e60fdf25ffc0` External HEAD-move after sweep/headend, before cleanup log (`logs/phase-health258-cleanup.log` HEAD end `954e2cfba64019f82c70ec0ead31e60fdf25ffc0`); counts/tokens unaffected, actual start `31625b10a5c3c1c4945df1c90d28f764ba30c9ce` governs sweep.
- HEALTH257 HEAD 31625b10a5c3c1c4945df1c90d28f764ba30c9ce stable PASS7/FAIL0/ABSENT5 — see delta below (HEALTH257 actual: start 31625b10a5c3c1c4945df1c90d28f764ba30c9ce → end 31625b10a5c3c1c4945df1c90d28f764ba30c9ce PASS7/FAIL0/ABSENT5).
- Delta vs HEALTH257 (PASS7 FAIL0 ABSENT5): now PASS8/FAIL0/ABSENT4 — PASS +1, FAIL +0, ABSENT -1 on listed set (12 listed in HEALTH258 vs 12 enumerated in HEALTH257). health257 new executed PASS; health256 carried PASS; push302 carried ABSENT-SKIP; push303 new listed ABSENT-SKIP; shafix98 carried PASS; phoneready50 now executed PASS (ABSENT-SKIP in HEALTH257); hangsynth190 new listed ABSENT-SKIP; release242 now executed PASS (ABSENT-SKIP in HEALTH257); assets266 now executed PASS (ABSENT-SKIP in HEALTH257); tmpimage280 new listed ABSENT-SKIP; status203 now executed PASS (ABSENT-SKIP in HEALTH257); safety1 carried PASS. PASS7 FAIL0 ABSENT5 -> PASS8 FAIL0 ABSENT4.
- ABSENT-SKIP: 4 at turn — `scripts/test-push302.py`, `scripts/test-push303.py`, `scripts/test-hangsynth190.py`, `scripts/test-tmpimage280.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health258-test-test-shafix71.py-substitute.log`).
  `scripts/test-health257.py` PRESENT 4981 B at prerun/endprobe; `HEALTH257-AUDIT.md` PRESENT 16094 B at prerun/endprobe;
  `scripts/test-health256.py` PRESENT 4965 B at prerun/endprobe; `HEALTH256-AUDIT.md` PRESENT 16616 B at prerun/endprobe;
  `scripts/test-push302.py` ABSENT at prerun/turn/endprobe; `PUSH302-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-push303.py` ABSENT at prerun/turn/endprobe; `PUSH303-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix98.py` PRESENT 3347 B at prerun/endprobe; `SHAFIX98-AUDIT.md` PRESENT 3375 B at prerun/endprobe;
  `scripts/test-phoneready50.py` PRESENT 10823 B at prerun/endprobe; `PHONEREADY50-AUDIT.md` PRESENT 10892 B at prerun/endprobe;
  `scripts/test-hangsynth190.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH190-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-release242.py` PRESENT 14571 B at prerun/endprobe; `RELEASE242-AUDIT.md` PRESENT 29678 B at prerun/endprobe;
  `scripts/test-assets266.py` PRESENT 12226 B at prerun/endprobe; `ASSETS266-AUDIT.md` PRESENT 23689 B at prerun/endprobe;
  `scripts/test-tmpimage280.py` ABSENT at prerun/turn/endprobe; `TMPIMAGE280-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-status203.py` PRESENT 16565 B at prerun/endprobe; `STATUS203-AUDIT.md` PRESENT 54409 B at prerun/endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe;
  `scripts/test-shafix71.py` PRESENT 2853 B at prerun/endprobe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe.

## Results (13 table rows: 12 listed, 4 ABSENT-SKIP at turn, 1 substitute extra; 8 executed listed runs PASS + 0 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health257.py | 0 | (none) | logs/phase-health258-test-scripts-test-health257.py.log |
 | scripts/test-health256.py | 0 | (none) | logs/phase-health258-test-scripts-test-health256.py.log |
 | scripts/test-push302.py | ABSENT-SKIP | (none) | logs/phase-health258-test-scripts-test-push302.py.log |
 | scripts/test-push303.py | ABSENT-SKIP | (none) | logs/phase-health258-test-scripts-test-push303.py.log |
 | scripts/test-shafix98.py | 0 | (none) | logs/phase-health258-test-scripts-test-shafix98.py.log |
 | scripts/test-phoneready50.py | 0 | (none) | logs/phase-health258-test-scripts-test-phoneready50.py.log |
 | scripts/test-hangsynth190.py | ABSENT-SKIP | (none) | logs/phase-health258-test-scripts-test-hangsynth190.py.log |
 | scripts/test-release242.py | 0 | (none) | logs/phase-health258-test-scripts-test-release242.py.log |
 | scripts/test-assets266.py | 0 | (none) | logs/phase-health258-test-scripts-test-assets266.py.log |
 | scripts/test-tmpimage280.py | ABSENT-SKIP | (none) | logs/phase-health258-test-scripts-test-tmpimage280.py.log |
 | scripts/test-status203.py | 0 | (none) | logs/phase-health258-test-scripts-test-status203.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health258-test-scripts-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health258-test-test-shafix71.py-substitute.log |

Per-log overall lines: health257 `PASS`;
health256 `PASS`;
push302 `ABSENT-SKIP scripts/test-push302.py absent at turn`;
push303 `ABSENT-SKIP scripts/test-push303.py absent at turn`;
shafix98 `PASS`;
phoneready50 `RESULT passes=170 fails=0 scratch_absent=True` / `OVERALL PASS`;
hangsynth190 `ABSENT-SKIP scripts/test-hangsynth190.py absent at turn`;
release242 `RESULT PASS`;
assets266 `RESULT PASS`;
tmpimage280 `ABSENT-SKIP scripts/test-tmpimage280.py absent at turn`;
status203 `RESULT PASS`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS` / `RESULT PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no FAIL log this sweep (0 FAIL, no retry).
Traceback count: 0
Push302/push303 ABSENT-SKIP at turn, no remote-eq-HEAD lag failure line executed (TRANSIENT-RACE count 0).

FAIL classification:

- FAIL-STATE: 0 — (none) this sweep.
- FAIL: 0 — (none) this sweep.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push302/push303 ABSENT-SKIP at turn).
- ENV: 0 (no rc 124/timeout), one logged executed run each, FAIL not retried (0 FAIL this sweep).
- ABSENT: 4 — `scripts/test-push302.py`, `scripts/test-push303.py`, `scripts/test-hangsynth190.py`, `scripts/test-tmpimage280.py` absent at turn.
- PASS: 8 — `scripts/test-health257.py`, `scripts/test-health256.py`, `scripts/test-shafix98.py`, `scripts/test-phoneready50.py`, `scripts/test-release242.py`, `scripts/test-assets266.py`, `scripts/test-status203.py`, `scripts/test-safety1.py`.
- TOTAL: 13 — 12 listed + 1 substitute extra (`scripts/test-shafix71.py`).
- OBSOLETE-BY-DESIGN: 0 — excluded exact4 not executed, see below.
- FAIL harnesses (0): (none)
- FAIL-STATE harnesses (0): (none)
- TRANSIENT-RACE harnesses (0): (none)
- ABSENT harnesses (4): scripts/test-push302.py, scripts/test-push303.py, scripts/test-hangsynth190.py, scripts/test-tmpimage280.py
- PASS harnesses (8): scripts/test-health257.py, scripts/test-health256.py, scripts/test-shafix98.py, scripts/test-phoneready50.py, scripts/test-release242.py, scripts/test-assets266.py, scripts/test-status203.py, scripts/test-safety1.py
- `scripts/test-health257.py` — PASS rc0: script PRESENT 4981 B; `HEALTH257-AUDIT.md` PRESENT 16094 B; `PASS`; seed line `ok   seed: flipped count PASS: 7->6 rejected`.
- `scripts/test-health256.py` — PASS rc0: script PRESENT 4965 B; `HEALTH256-AUDIT.md` PRESENT 16616 B; `PASS`; seed line `ok   seed: flipped count PASS: 8->7 rejected`.
- `scripts/test-push302.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH302-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-push303.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH303-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix98.py` — PASS rc0: script PRESENT 3347 B; `SHAFIX98-AUDIT.md` PRESENT 3375 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live line `ok  live assets260 PASS-live rc=0 PASS=True`; overall tokens `RESULT PASS`, `Verdict: TRANSIENT-RACE-STOP-no-edit`. Prior HEALTH254 fail verbatim `IndentationError: expected an indented block after 'for' statement on line 29` now TRANSIENT-RACE per SHAFIX98. Prior fail lines quoted by shafix98/health257/health256: `RESULT FAIL: 9 checks failed`; `RESULT FAIL (3 fails)`; assets254 prior fail verbatim `RESULT FAIL missing=['34848.464/40263.464/34862.464', '90108f5aabf8acbd276bb27956e3c9510a58f085', '90108f5a', '90108f5']` now TRANSIENT-RACE per SHAFIX97.
- `scripts/test-phoneready50.py` — PASS rc0: script PRESENT 10823 B at prerun/endprobe; `PHONEREADY50-AUDIT.md` PRESENT 10892 B at prerun/endprobe; overall `RESULT passes=170 fails=0 scratch_absent=True` / `OVERALL PASS`.
- `scripts/test-hangsynth190.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `HANGSYNTH190-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-release242.py` — PASS rc0: script PRESENT 14571 B at prerun/endprobe; `RELEASE242-AUDIT.md` PRESENT 29678 B at prerun/endprobe; overall `RESULT PASS`.
- `scripts/test-assets266.py` — PASS rc0: script PRESENT 12226 B at prerun/endprobe; `ASSETS266-AUDIT.md` PRESENT 23689 B at prerun/endprobe; overall `RESULT PASS`.
- `scripts/test-tmpimage280.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `TMPIMAGE280-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-status203.py` — PASS rc0: script PRESENT 16565 B at prerun/endprobe; `STATUS203-AUDIT.md` PRESENT 54409 B at prerun/endprobe; overall `RESULT PASS`; snapshot-only line `DISK_GATE_LIVE free=6715617280 gate=7441920000 margin=-726302720 verdict=FAIL (snapshot-only, not asserted; gate watch)` not asserted, harness rc0.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe; overall `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS203 — in flight per brief, executed PASS here:
  `scripts/test-status203.py` PRESENT 16565 B at prerun/turn/endprobe; `STATUS203-AUDIT.md` PRESENT 54409 B at prerun/endprobe.
- RELEASE242 — in flight per brief, executed PASS here:
  `scripts/test-release242.py` PRESENT 14571 B at prerun/turn/endprobe; `RELEASE242-AUDIT.md` PRESENT 29678 B at prerun/endprobe.
- HANGSYNTH190 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-hangsynth190.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH190-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS266 — in flight per brief, executed PASS here:
  `scripts/test-assets266.py` PRESENT 12226 B at prerun/turn/endprobe; `ASSETS266-AUDIT.md` PRESENT 23689 B at prerun/endprobe.
- TMPIMAGE280 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-tmpimage280.py` ABSENT at prerun/turn/endprobe; `TMPIMAGE280-AUDIT.md` ABSENT at prerun/endprobe.
- PHONEREADY50 — in flight per brief, executed PASS here:
  `scripts/test-phoneready50.py` PRESENT 10823 B at prerun/turn/endprobe; `PHONEREADY50-AUDIT.md` PRESENT 10892 B at prerun/endprobe.
- PUSH302 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-push302.py` ABSENT at prerun/turn/endprobe; `PUSH302-AUDIT.md` ABSENT at prerun/endprobe; push303 also ABSENT-SKIP at turn.

## Harness / seed / cleanup

- Harness: `scripts/test-health258.py` (stdlib only, token asserts on this audit; default validates `HEALTH258-AUDIT.md`, `<path>` validates that file instead).
- Seed: flipped count token in tmp copy must FAIL rc1; harness internal seed line `ok   seed: flipped count PASS: 8->7 rejected` (flips `PASS: 8` to `PASS: 7`, count token rejected). tmp audit FAIL rc1 expected via seed run (`logs/phase-health258-seed.log`).
- Post-cleanup PASS: `scripts/test-health258.py` PASS rc0 after tmp seed copy removed (`logs/phase-health258-cleanup.log`).
- Scratch `tmp/phase-health258/` removed at end; verify absent recorded in cleanup log.
- Delta vs HEALTH257: PASS7/FAIL0/ABSENT5 (HEALTH257) -> PASS8/FAIL0/ABSENT4 (HEALTH258); PASS7 FAIL0 ABSENT5; now PASS8 FAIL0 ABSENT4. Compact: PASS8/FAIL0/ABSENT4-push302,push303,hangsynth190,tmpimage280; prior compact PASS7/FAIL0/ABSENT5-push302,phoneready50,release242,assets266,status203.
- Runner note: HEALTH258 harness seed flips `PASS: 8` -> `PASS: 7`; also quoted prior seed lines `ok   seed: flipped count PASS: 5->4 rejected`, `ok   seed: flipped count PASS: 6->5 rejected`, `ok   seed: flipped count PASS: 7->6 rejected`, `ok   seed: flipped count PASS: 8->7 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`.
- Prior tmpimage line quoted via health257: `PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`.
