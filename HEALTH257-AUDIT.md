# HEALTH257-AUDIT — harness health snapshot #257 (health256, health255, push301, push302, shafix98, phoneready50, hangsynth189, release242, assets266, tmpimage279, status203, safety1; 12 enumerated listed, 7 executed PASS listed, 0 executed FAIL listed, 5 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH257 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health257/`, removed at end).
Evidence: `logs/phase-health257-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried (0 FAIL this sweep, no retry).
This sweep ran exactly the 12 enumerated names plus 1 substitute extra (13 table rows total).

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push301 executed PASS rc0 with
`PASS remote-eq-HEAD remote=31625b10a5c3c1c4945df1c90d28f764ba30c9ce HEAD=31625b10a5c3c1c4945df1c90d28f764ba30c9ce COMMIT=31625b10a5c3c1c4945df1c90d28f764ba30c9ce`
(no lag), push302 ABSENT-SKIP at turn
(`logs/phase-health257-test-scripts-test-push302.py.log`), no remote-eq-HEAD lag failure line executed.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH257 in-flight state: brief states in-flight
STATUS203/RELEASE242/HANGSYNTH189/ASSETS266/TMPIMAGE279/PHONEREADY50/PUSH302
(HEALTH256 HEAD start 22f5a8287764be60913a0e1199ef5286bfdf9cb9 → end 31625b10a5c3c1c4945df1c90d28f764ba30c9ce PASS8/ABSENT4; actual start governs).
HEALTH256 HEAD start 22f5a8287764be60913a0e1199ef5286bfdf9cb9 → end 31625b10a5c3c1c4945df1c90d28f764ba30c9ce PASS8/FAIL0/ABSENT4.
Actual start HEAD `31625b10a5c3c1c4945df1c90d28f764ba30c9ce` governs.
SHAFIX98 live-verdict tokens quoted: `Verdict: TRANSIENT-RACE-STOP-no-edit`; live line `ok  live assets260 PASS-live rc=0 PASS=True`; prior live lines `ok  live assets254 PASS-live rc=0 PASS=True`, `ok  live status194 PASS-live rc=0 PASS=True` (quoted via health256/health255 harness lines).

## HEAD (start/end)

- HEAD start (headstart): `31625b10a5c3c1c4945df1c90d28f764ba30c9ce`
  (`logs/phase-health257-headstart.log`).
- HEAD prerun: `31625b10a5c3c1c4945df1c90d28f764ba30c9ce`.
- HEAD turns: 12 enumerated listed + substitute at `31625b10a5c3c1c4945df1c90d28f764ba30c9ce` (HEAD-at-turn in each log; HEAD stable at start value through sweep turns).
- HEAD endprobe: `31625b10a5c3c1c4945df1c90d28f764ba30c9ce` (stable through sweep turns and endprobe, `logs/phase-health257-endprobe.log`).
- HEAD end: `31625b10a5c3c1c4945df1c90d28f764ba30c9ce` (`logs/phase-health257-headend.log`, `logs/phase-health257-seed.log`, `logs/phase-health257-cleanup.log`; HEAD stable at `31625b10a5c3c1c4945df1c90d28f764ba30c9ce`).
- HEALTH256 HEAD 22f5a8287764be60913a0e1199ef5286bfdf9cb9 stable PASS7/FAIL0/ABSENT5 — see delta below (HEALTH256 actual: start 22f5a8287764be60913a0e1199ef5286bfdf9cb9 → end 31625b10a5c3c1c4945df1c90d28f764ba30c9ce PASS8/FAIL0/ABSENT4).
- Delta vs HEALTH256 (PASS8 FAIL0 ABSENT4): now PASS7/FAIL0/ABSENT5 — PASS -1, FAIL +0, ABSENT +1 on listed set (12 listed in HEALTH257 vs 12 enumerated in HEALTH256). health256 new executed PASS; health255 carried PASS; push301 now executed PASS (ABSENT-SKIP in HEALTH256); push302 new listed ABSENT-SKIP; shafix98 carried PASS; phoneready50 new listed ABSENT-SKIP; hangsynth189 new listed executed PASS; release242 new listed ABSENT-SKIP at turn; assets266 new listed ABSENT-SKIP at turn; tmpimage279 new listed executed PASS; status203 new listed ABSENT-SKIP at turn; safety1 carried PASS. PASS8 FAIL0 ABSENT4 -> PASS7 FAIL0 ABSENT5.
- ABSENT-SKIP: 5 at turn — `scripts/test-push302.py`, `scripts/test-phoneready50.py`, `scripts/test-release242.py`, `scripts/test-assets266.py`, `scripts/test-status203.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health257-test-test-shafix71.py-substitute.log`).
  `scripts/test-health256.py` PRESENT 4965 B at prerun/endprobe; `HEALTH256-AUDIT.md` PRESENT 16616 B at prerun/endprobe;
  `scripts/test-health255.py` PRESENT 4706 B at prerun/endprobe; `HEALTH255-AUDIT.md` PRESENT 15427 B at prerun/endprobe;
  `scripts/test-push301.py` PRESENT 10659 B at prerun/endprobe; `PUSH301-AUDIT.md` PRESENT 4718 B at prerun/endprobe;
  `scripts/test-push302.py` ABSENT at prerun/turn/endprobe; `PUSH302-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix98.py` PRESENT 3347 B at prerun/endprobe; `SHAFIX98-AUDIT.md` PRESENT 3375 B at prerun/endprobe;
  `scripts/test-phoneready50.py` ABSENT at prerun/turn/endprobe; `PHONEREADY50-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-hangsynth189.py` PRESENT 14672 B at prerun/endprobe; `HANGSYNTH189-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-release242.py` ABSENT at prerun/turn/endprobe; `RELEASE242-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-assets266.py` ABSENT at prerun/turn/endprobe; `ASSETS266-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-tmpimage279.py` PRESENT 4378 B at prerun/endprobe; `TMPIMAGE279-AUDIT.md` PRESENT 21601 B at prerun/endprobe;
  `scripts/test-status203.py` ABSENT at prerun/turn/endprobe; `STATUS203-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe;
  `scripts/test-shafix71.py` PRESENT 2853 B at prerun/endprobe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe.

## Results (13 table rows: 12 listed, 5 ABSENT-SKIP at turn, 1 substitute extra; 7 executed listed runs PASS + 0 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health256.py | 0 | (none) | logs/phase-health257-test-scripts-test-health256.py.log |
 | scripts/test-health255.py | 0 | (none) | logs/phase-health257-test-scripts-test-health255.py.log |
 | scripts/test-push301.py | 0 | (none) | logs/phase-health257-test-scripts-test-push301.py.log |
 | scripts/test-push302.py | ABSENT-SKIP | (none) | logs/phase-health257-test-scripts-test-push302.py.log |
 | scripts/test-shafix98.py | 0 | (none) | logs/phase-health257-test-scripts-test-shafix98.py.log |
 | scripts/test-phoneready50.py | ABSENT-SKIP | (none) | logs/phase-health257-test-scripts-test-phoneready50.py.log |
 | scripts/test-hangsynth189.py | 0 | (none) | logs/phase-health257-test-scripts-test-hangsynth189.py.log |
 | scripts/test-release242.py | ABSENT-SKIP | (none) | logs/phase-health257-test-scripts-test-release242.py.log |
 | scripts/test-assets266.py | ABSENT-SKIP | (none) | logs/phase-health257-test-scripts-test-assets266.py.log |
 | scripts/test-tmpimage279.py | 0 | (none) | logs/phase-health257-test-scripts-test-tmpimage279.py.log |
 | scripts/test-status203.py | ABSENT-SKIP | (none) | logs/phase-health257-test-scripts-test-status203.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health257-test-scripts-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health257-test-test-shafix71.py-substitute.log |

Per-log overall lines: health256 `PASS`;
health255 `PASS`;
push301 `PASS remote-eq-HEAD remote=31625b10a5c3c1c4945df1c90d28f764ba30c9ce HEAD=31625b10a5c3c1c4945df1c90d28f764ba30c9ce COMMIT=31625b10a5c3c1c4945df1c90d28f764ba30c9ce` / `OVERALL PASS (0 fail)`;
push302 `ABSENT-SKIP scripts/test-push302.py absent at turn`;
shafix98 `PASS`;
phoneready50 `ABSENT-SKIP scripts/test-phoneready50.py absent at turn`;
hangsynth189 `RESULT PASS`;
release242 `ABSENT-SKIP scripts/test-release242.py absent at turn`;
assets266 `ABSENT-SKIP scripts/test-assets266.py absent at turn`;
tmpimage279 `PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`;
status203 `ABSENT-SKIP scripts/test-status203.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS` / `RESULT PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no FAIL log this sweep (0 FAIL, no retry).
Traceback count: 0
Push301 executed PASS rc0, no remote-eq-HEAD lag failure line executed (TRANSIENT-RACE count 0); push302 ABSENT-SKIP at turn.

FAIL classification:

- FAIL-STATE: 0 — (none) this sweep.
- FAIL: 0 — (none) this sweep.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push301 remote-eq-HEAD PASS, push302 ABSENT-SKIP at turn).
- ENV: 0 (no rc 124/timeout), one logged executed run each, FAIL not retried (0 FAIL this sweep).
- ABSENT: 5 — `scripts/test-push302.py`, `scripts/test-phoneready50.py`, `scripts/test-release242.py`, `scripts/test-assets266.py`, `scripts/test-status203.py` absent at turn.
- PASS: 7 — `scripts/test-health256.py`, `scripts/test-health255.py`, `scripts/test-push301.py`, `scripts/test-shafix98.py`, `scripts/test-hangsynth189.py`, `scripts/test-tmpimage279.py`, `scripts/test-safety1.py`.
- TOTAL: 13 — 12 listed + 1 substitute extra (`scripts/test-shafix71.py`).
- OBSOLETE-BY-DESIGN: 0 — excluded exact4 not executed, see below.
- FAIL harnesses (0): (none)
- FAIL-STATE harnesses (0): (none)
- TRANSIENT-RACE harnesses (0): (none)
- ABSENT harnesses (5): scripts/test-push302.py, scripts/test-phoneready50.py, scripts/test-release242.py, scripts/test-assets266.py, scripts/test-status203.py
- PASS harnesses (7): scripts/test-health256.py, scripts/test-health255.py, scripts/test-push301.py, scripts/test-shafix98.py, scripts/test-hangsynth189.py, scripts/test-tmpimage279.py, scripts/test-safety1.py
- `scripts/test-health256.py` — PASS rc0: script PRESENT 4965 B; `HEALTH256-AUDIT.md` PRESENT 16616 B; `PASS`; seed line `ok   seed: flipped count PASS: 8->7 rejected`.
- `scripts/test-health255.py` — PASS rc0: script PRESENT 4706 B; `HEALTH255-AUDIT.md` PRESENT 15427 B; `PASS`; seed line `ok   seed: flipped count PASS: 6->5 rejected`.
- `scripts/test-push301.py` — PASS rc0: script PRESENT 10659 B at prerun/endprobe; `PUSH301-AUDIT.md` PRESENT 4718 B at prerun/endprobe; remote-eq-HEAD PASS verbatim `PASS remote-eq-HEAD remote=31625b10a5c3c1c4945df1c90d28f764ba30c9ce HEAD=31625b10a5c3c1c4945df1c90d28f764ba30c9ce COMMIT=31625b10a5c3c1c4945df1c90d28f764ba30c9ce`.
- `scripts/test-push302.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH302-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix98.py` — PASS rc0: script PRESENT 3347 B; `SHAFIX98-AUDIT.md` PRESENT 3375 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live line `ok  live assets260 PASS-live rc=0 PASS=True`; overall tokens `RESULT PASS`, `Verdict: TRANSIENT-RACE-STOP-no-edit`. Prior HEALTH254 fail verbatim `IndentationError: expected an indented block after 'for' statement on line 29` now TRANSIENT-RACE per SHAFIX98. Prior fail lines quoted by shafix98/health256/health255: `RESULT FAIL: 9 checks failed`; `RESULT FAIL (3 fails)`; assets254 prior fail verbatim `RESULT FAIL missing=['34848.464/40263.464/34862.464', '90108f5aabf8acbd276bb27956e3c9510a58f085', '90108f5a', '90108f5']` now TRANSIENT-RACE per SHAFIX97.
- `scripts/test-phoneready50.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PHONEREADY50-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-hangsynth189.py` — PASS rc0: script PRESENT 14672 B at prerun/endprobe; `HANGSYNTH189-AUDIT.md` ABSENT at prerun/endprobe; overall `RESULT PASS`.
- `scripts/test-release242.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `RELEASE242-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-assets266.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `ASSETS266-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-tmpimage279.py` — PASS rc0: script PRESENT 4378 B at prerun/endprobe; `TMPIMAGE279-AUDIT.md` PRESENT 21601 B at prerun/endprobe; overall `PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status203.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `STATUS203-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe; overall `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS203 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-status203.py` ABSENT at prerun/turn/endprobe; `STATUS203-AUDIT.md` ABSENT at prerun/endprobe.
- RELEASE242 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-release242.py` ABSENT at prerun/turn/endprobe; `RELEASE242-AUDIT.md` ABSENT at prerun/endprobe.
- HANGSYNTH189 — in flight per brief, executed PASS here:
  `scripts/test-hangsynth189.py` PRESENT 14672 B at prerun/turn/endprobe; `HANGSYNTH189-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS266 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-assets266.py` ABSENT at prerun/turn/endprobe; `ASSETS266-AUDIT.md` ABSENT at prerun/endprobe.
- TMPIMAGE279 — in flight per brief, executed PASS here:
  `scripts/test-tmpimage279.py` PRESENT 4378 B at prerun/turn/endprobe; `TMPIMAGE279-AUDIT.md` PRESENT 21601 B at prerun/endprobe.
- PHONEREADY50 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-phoneready50.py` ABSENT at prerun/turn/endprobe; `PHONEREADY50-AUDIT.md` ABSENT at prerun/endprobe.
- PUSH302 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-push302.py` ABSENT at prerun/turn/endprobe; `PUSH302-AUDIT.md` ABSENT at prerun/endprobe; push301 executed PASS here.

## Harness / seed / cleanup

- Harness: `scripts/test-health257.py` (stdlib only, token asserts on this audit; default validates `HEALTH257-AUDIT.md`, `<path>` validates that file instead).
- Seed: flipped count token in tmp copy must FAIL rc1; harness internal seed line `ok   seed: flipped count PASS: 7->6 rejected` (flips `PASS: 7` to `PASS: 6`, count token rejected). tmp audit FAIL rc1 expected via seed run (`logs/phase-health257-seed.log`).
- Post-cleanup PASS: `scripts/test-health257.py` PASS rc0 after tmp seed copy removed (`logs/phase-health257-cleanup.log`).
- Scratch `tmp/phase-health257/` removed at end; verify absent recorded in cleanup log.
- Delta vs HEALTH256: PASS8/FAIL0/ABSENT4 (HEALTH256) -> PASS7/FAIL0/ABSENT5 (HEALTH257); PASS8 FAIL0 ABSENT4; now PASS7 FAIL0 ABSENT5. Compact: PASS7/FAIL0/ABSENT5-push302,phoneready50,release242,assets266,status203; prior compact PASS8/FAIL0/ABSENT4-push301,release240,assets265,status202.
- Runner note: HEALTH257 harness seed flips `PASS: 7` -> `PASS: 6`; also quoted prior seed lines `ok   seed: flipped count PASS: 5->4 rejected`, `ok   seed: flipped count PASS: 6->5 rejected`, `ok   seed: flipped count PASS: 7->6 rejected`, `ok   seed: flipped count PASS: 8->7 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`.
