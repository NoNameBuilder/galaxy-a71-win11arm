# HEALTH253-AUDIT — harness health snapshot #253 (health252, health251, push299, push300, shafix98, photorec47, hangsynth186, release237, assets261, tmpimage275, status200, safety1; 12 listed, 7 executed PASS listed, 0 executed FAIL listed, 5 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH253 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health253/`, removed at end).
Evidence: `logs/phase-health253-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried (0 FAIL this sweep, no retry).

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push299 ABSENT-SKIP at turn
(`logs/phase-health253-test-test-push299.py.log`), push300 ABSENT-SKIP at turn
(`logs/phase-health253-test-test-push300.py.log`), no remote-eq-HEAD lag failure line executed.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH253 in-flight state: brief states in-flight
STATUS200/RELEASE237/HANGSYNTH186/ASSETS261/TMPIMAGE275/PHOTOREC47/PUSH299
(HEALTH252 assets260 FAIL TRANSIENT-RACE per SHAFIX98 rc0 now; HEAD 78804753edcc5090b748c4ad85ee2f88d1893a62; actual start governs).
Actual start HEAD `78804753edcc5090b748c4ad85ee2f88d1893a62` governs.
SHAFIX98 live-verdict tokens quoted: `Verdict: TRANSIENT-RACE-STOP-no-edit`; live line `ok  live assets260 PASS-live rc=0 PASS=True`; prior live lines `ok  live assets254 PASS-live rc=0 PASS=True`, `ok  live status194 PASS-live rc=0 PASS=True` (quoted via health252/health251 harness lines).

## HEAD (start/end)

- HEAD start (headstart): `78804753edcc5090b748c4ad85ee2f88d1893a62`
  (`logs/phase-health253-headstart.log`).
- HEAD prerun: `78804753edcc5090b748c4ad85ee2f88d1893a62`.
- HEAD turns: 12 listed + substitute at `78804753edcc5090b748c4ad85ee2f88d1893a62` (HEAD-at-turn in each log; stable through sweep turns).
- HEAD endprobe: `78804753edcc5090b748c4ad85ee2f88d1893a62` (stable through sweep turns and endprobe, `logs/phase-health253-endprobe.log`, `logs/phase-health253-headend.log`).
- HEAD end: see `logs/phase-health253-seed.log`, `logs/phase-health253-cleanup.log`, `logs/phase-health253-test-test-health253.py.log` at audit write; actual end governs there. Endprobe HEAD quoted above `78804753edcc5090b748c4ad85ee2f88d1893a62`.
- HEALTH252 HEAD 78804753edcc5090b748c4ad85ee2f88d1893a62 stable PASS7/FAIL1/ABSENT4
- HEALTH252 HEAD start `78804753edcc5090b748c4ad85ee2f88d1893a62` → end `78804753edcc5090b748c4ad85ee2f88d1893a62` (HEALTH252 PASS7 FAIL1 ABSENT4); brief HEALTH253 context HEAD `78804753edcc5090b748c4ad85ee2f88d1893a62` (actual start governs `78804753edcc5090b748c4ad85ee2f88d1893a62`).
- Delta vs HEALTH252 (PASS7 FAIL1 ABSENT4): now PASS7/FAIL0/ABSENT5 — PASS +0, FAIL -1, ABSENT +1. health252 new executed PASS; health251 carried PASS; push299 still ABSENT-SKIP; push300 new listed ABSENT-SKIP; shafix98 carried PASS (HEALTH252 assets260 FAIL TRANSIENT-RACE per SHAFIX98 rc0 now); photorec47 new listed ABSENT-SKIP at turn (audit appeared by endprobe); hangsynth186 new listed ABSENT-SKIP at turn; release237 executed PASS; assets261 executed PASS (assets260 FAIL rc1 in HEALTH252, now superseded/transient-race); tmpimage275 ABSENT-SKIP at turn; status200 now executed PASS (ABSENT in HEALTH252); safety1 carried PASS. PASS7 FAIL1 ABSENT4 -> PASS7 FAIL0 ABSENT5.
- ABSENT-SKIP: 5 at turn — `scripts/test-push299.py`, `scripts/test-push300.py`, `scripts/test-photorec47.py`, `scripts/test-hangsynth186.py`, `scripts/test-tmpimage275.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health253-test-test-shafix71-substitute.log`).
  `scripts/test-health252.py` PRESENT 4628 B at prerun/endprobe; `HEALTH252-AUDIT.md` PRESENT 15665 B at prerun/endprobe;
  `scripts/test-health251.py` PRESENT 4671 B at prerun/endprobe; `HEALTH251-AUDIT.md` PRESENT 15475 B at prerun/endprobe;
  `scripts/test-push299.py` ABSENT at prerun/turn/endprobe; `PUSH299-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-push300.py` ABSENT at prerun/turn/endprobe; `PUSH300-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix98.py` PRESENT 3347 B at prerun/endprobe; `SHAFIX98-AUDIT.md` PRESENT 3375 B at prerun/endprobe;
  `scripts/test-photorec47.py` ABSENT at prerun/turn/endprobe; `PHOTOREC47-AUDIT.md` ABSENT at prerun, PRESENT 12540 B at endprobe;
  `scripts/test-hangsynth186.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH186-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-release237.py` PRESENT 14686 B at prerun/turn/endprobe; `RELEASE237-AUDIT.md` PRESENT 29863 B at prerun/endprobe;
  `scripts/test-assets261.py` PRESENT 11110 B at prerun/turn/endprobe; `ASSETS261-AUDIT.md` PRESENT 22872 B at prerun/endprobe;
  `scripts/test-tmpimage275.py` ABSENT at prerun/turn/endprobe; `TMPIMAGE275-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-status200.py` PRESENT 18675 B at prerun/turn/endprobe; `STATUS200-AUDIT.md` PRESENT 71491 B at prerun/endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe;
  `scripts/test-shafix71.py` PRESENT 2853 B at prerun/endprobe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe.

## Results (13 table rows: 12 listed, 5 ABSENT-SKIP at turn, 1 substitute extra; 7 executed listed runs PASS + 0 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health252.py | 0 | (none) | logs/phase-health253-test-test-health252.py.log |
 | scripts/test-health251.py | 0 | (none) | logs/phase-health253-test-test-health251.py.log |
 | scripts/test-push299.py | ABSENT-SKIP | (none) | logs/phase-health253-test-test-push299.py.log |
 | scripts/test-push300.py | ABSENT-SKIP | (none) | logs/phase-health253-test-test-push300.py.log |
 | scripts/test-shafix98.py | 0 | (none) | logs/phase-health253-test-test-shafix98.py.log |
 | scripts/test-photorec47.py | ABSENT-SKIP | (none) | logs/phase-health253-test-test-photorec47.py.log |
 | scripts/test-hangsynth186.py | ABSENT-SKIP | (none) | logs/phase-health253-test-test-hangsynth186.py.log |
 | scripts/test-release237.py | 0 | (none) | logs/phase-health253-test-test-release237.py.log |
 | scripts/test-assets261.py | 0 | (none) | logs/phase-health253-test-test-assets261.py.log |
 | scripts/test-tmpimage275.py | ABSENT-SKIP | (none) | logs/phase-health253-test-test-tmpimage275.py.log |
 | scripts/test-status200.py | 0 | (none) | logs/phase-health253-test-test-status200.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health253-test-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health253-test-test-shafix71-substitute.log |

Per-log overall lines: health252 `PASS`;
health251 `PASS`;
push299 `ABSENT-SKIP scripts/test-push299.py absent at turn`;
push300 `ABSENT-SKIP scripts/test-push300.py absent at turn`;
shafix98 `PASS`;
photorec47 `ABSENT-SKIP scripts/test-photorec47.py absent at turn`;
hangsynth186 `ABSENT-SKIP scripts/test-hangsynth186.py absent at turn`;
release237 `RESULT PASS`;
assets261 `RESULT PASS`;
tmpimage275 `ABSENT-SKIP scripts/test-tmpimage275.py absent at turn`;
status200 `RESULT PASS`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS` / `RESULT PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no FAIL log this sweep (0 FAIL, no retry).
Traceback count: 0
Push299/push300 ABSENT-SKIP at turn, no remote-eq-HEAD lag failure line executed (TRANSIENT-RACE count 0).

FAIL classification:

- FAIL-STATE: 0 — (none) this sweep.
- FAIL: 0 — (none) this sweep.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push299/push300 ABSENT-SKIP at turn).
- ENV: 0 (no rc 124/timeout), one logged executed run each, FAIL not retried (0 FAIL this sweep).
- ABSENT: 5 — `scripts/test-push299.py`, `scripts/test-push300.py`, `scripts/test-photorec47.py`, `scripts/test-hangsynth186.py`, `scripts/test-tmpimage275.py` absent at turn.
- PASS: 7 — `scripts/test-health252.py`, `scripts/test-health251.py`, `scripts/test-shafix98.py`, `scripts/test-release237.py`, `scripts/test-assets261.py`, `scripts/test-status200.py`, `scripts/test-safety1.py`.
- TOTAL: 13 — 12 listed + 1 substitute extra (`scripts/test-shafix71.py`).
- OBSOLETE-BY-DESIGN: 0 — excluded exact4 not executed, see below.
- FAIL harnesses (0): (none)
- FAIL-STATE harnesses (0): (none)
- TRANSIENT-RACE harnesses (0): (none)
- ABSENT harnesses (5): scripts/test-push299.py, scripts/test-push300.py, scripts/test-photorec47.py, scripts/test-hangsynth186.py, scripts/test-tmpimage275.py
- PASS harnesses (7): scripts/test-health252.py, scripts/test-health251.py, scripts/test-shafix98.py, scripts/test-release237.py, scripts/test-assets261.py, scripts/test-status200.py, scripts/test-safety1.py
- `scripts/test-health252.py` — PASS rc0: script PRESENT 4628 B; `HEALTH252-AUDIT.md` PRESENT 15665 B; `PASS`; seed line `ok   seed: flipped count PASS: 7->6 rejected`.
- `scripts/test-health251.py` — PASS rc0: script PRESENT 4671 B; `HEALTH251-AUDIT.md` PRESENT 15475 B; `PASS`; seed line `ok   seed: flipped count PASS: 5->4 rejected`.
- `scripts/test-push299.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH299-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-push300.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH300-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix98.py` — PASS rc0: script PRESENT 3347 B; `SHAFIX98-AUDIT.md` PRESENT 3375 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live line `ok  live assets260 PASS-live rc=0 PASS=True`; overall tokens `RESULT PASS`, `Verdict: TRANSIENT-RACE-STOP-no-edit`. Prior HEALTH252 fail verbatim `IndentationError: expected an indented block after 'for' statement on line 29` now TRANSIENT-RACE per SHAFIX98. Prior fail lines quoted by shafix98/health252/health251: `RESULT FAIL: 9 checks failed`; `RESULT FAIL (3 fails)`; assets254 prior fail verbatim `RESULT FAIL missing=['34848.464/40263.464/34862.464', '90108f5aabf8acbd276bb27956e3c9510a58f085', '90108f5a', '90108f5']` now TRANSIENT-RACE per SHAFIX97.
- `scripts/test-photorec47.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PHOTOREC47-AUDIT.md` ABSENT at prerun, PRESENT 12540 B at endprobe.
- `scripts/test-hangsynth186.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `HANGSYNTH186-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-release237.py` — PASS rc0: script PRESENT 14686 B at prerun/turn/endprobe; `RELEASE237-AUDIT.md` PRESENT 29863 B at prerun/endprobe; overall `RESULT PASS`.
- `scripts/test-assets261.py` — PASS rc0: script PRESENT 11110 B at prerun/turn/endprobe; `ASSETS261-AUDIT.md` PRESENT 22872 B at prerun/endprobe; overall `RESULT PASS`.
- `scripts/test-tmpimage275.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `TMPIMAGE275-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-status200.py` — PASS rc0: script PRESENT 18675 B at prerun/turn/endprobe; `STATUS200-AUDIT.md` PRESENT 71491 B at prerun/endprobe; overall `RESULT PASS`.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe; overall `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS200 — in flight per brief, executed PASS here:
  `scripts/test-status200.py` PRESENT 18675 B at prerun/turn/endprobe; `STATUS200-AUDIT.md` PRESENT 71491 B at prerun/endprobe.
- RELEASE237 — in flight per brief, executed PASS here:
  `scripts/test-release237.py` PRESENT 14686 B at prerun/turn/endprobe; `RELEASE237-AUDIT.md` PRESENT 29863 B at prerun/endprobe.
- HANGSYNTH186 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-hangsynth186.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH186-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS261 — in flight per brief, executed PASS here:
  `scripts/test-assets261.py` PRESENT 11110 B at prerun/turn/endprobe; `ASSETS261-AUDIT.md` PRESENT 22872 B at prerun/endprobe.
- TMPIMAGE275 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-tmpimage275.py` ABSENT at prerun/turn/endprobe; `TMPIMAGE275-AUDIT.md` ABSENT at prerun/endprobe.
- PHOTOREC47 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-photorec47.py` ABSENT at prerun/turn/endprobe; `PHOTOREC47-AUDIT.md` ABSENT at prerun, PRESENT 12540 B at endprobe.
- PUSH299 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-push299.py` ABSENT at prerun/turn/endprobe; `PUSH299-AUDIT.md` ABSENT at prerun/endprobe; push300 listed here ABSENT-SKIP.

## Harness / seed / cleanup

- Harness: `scripts/test-health253.py` (stdlib only, token asserts on this audit; default validates `HEALTH253-AUDIT.md`, `<path>` validates that file instead).
- Seed: flipped count token in tmp copy must FAIL rc1; harness internal seed line `ok   seed: flipped count PASS: 7->6 rejected` (flips `PASS: 7` to `PASS: 6`, count token rejected). tmp audit FAIL rc1 expected via seed run (`logs/phase-health253-seed.log`).
- Post-cleanup PASS: `scripts/test-health253.py` PASS rc0 after tmp seed copy removed (`logs/phase-health253-test-test-health253.py.log`, `logs/phase-health253-cleanup.log`).
- Scratch `tmp/phase-health253/` removed at end; verify absent recorded in cleanup log.
- Delta vs HEALTH252: PASS7/FAIL1/ABSENT4 (HEALTH252) -> PASS7/FAIL0/ABSENT5 (HEALTH253); PASS7 FAIL0 ABSENT5; now PASS7 FAIL0 ABSENT5. Compact: PASS7/FAIL0/ABSENT5-push299,push300,photorec47,hangsynth186,tmpimage275; prior compact PASS7/FAIL1/ABSENT4-push298,push299,hangsynth185,status200.
- Runner note: HEALTH253 harness seed flips `PASS: 7` -> `PASS: 6`; also quoted prior seed lines `ok   seed: flipped count PASS: 5->4 rejected`, `ok   seed: flipped count PASS: 6->5 rejected`, `ok   seed: flipped count PASS: 7->6 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`.
