# HEALTH252-AUDIT — harness health snapshot #252 (health251, health250, push298, push299, shafix97, pitgate46, hangsynth185, release235, assets260, tmpimage273, status200, safety1; 12 listed, 7 executed PASS listed, 1 executed FAIL listed, 4 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH252 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health252/`, removed at end).
Evidence: `logs/phase-health252-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried (1 FAIL this sweep, no retry).

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push298 ABSENT-SKIP at turn
(`logs/phase-health252-test-test-push298.py.log`), push299 ABSENT-SKIP at turn
(`logs/phase-health252-test-test-push299.py.log`), no remote-eq-HEAD lag failure line executed.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH252 in-flight state: brief states in-flight
STATUS200/RELEASE235/HANGSYNTH185/ASSETS260/TMPIMAGE273/PITGATE46/PUSH298
(HEALTH251 HEAD 1da7ca692e6807399931b205906b8fea4625cb73 stable PASS5/ABSENT7; actual start governs).
Actual start HEAD `78804753edcc5090b748c4ad85ee2f88d1893a62` governs.
SHAFIX97 live-verdict tokens quoted: `Verdict: TRANSIENT-RACE-STOP-no-edit`; live line `ok  live assets254 PASS-live rc=0 PASS=True`; second live line `ok  live status194 PASS-live rc=0 PASS=True` (quoted via health251/health250 harness lines).

## HEAD (start/end)

- HEAD start (headstart): `78804753edcc5090b748c4ad85ee2f88d1893a62`
  (`logs/phase-health252-headstart.log`).
- HEAD prerun: `78804753edcc5090b748c4ad85ee2f88d1893a62`.
- HEAD turns: 12 listed + substitute at `78804753edcc5090b748c4ad85ee2f88d1893a62` (HEAD-at-turn in each log; stable through sweep turns).
- HEAD endprobe: `78804753edcc5090b748c4ad85ee2f88d1893a62` (stable through sweep turns and endprobe, `logs/phase-health252-endprobe.log`, `logs/phase-health252-headend.log`).
- HEAD end: see `logs/phase-health252-seed.log`, `logs/phase-health252-cleanup.log`, `logs/phase-health252-test-test-health252.py.log` at audit write; actual end governs there. Endprobe HEAD quoted above `78804753edcc5090b748c4ad85ee2f88d1893a62`.
- HEALTH251 HEAD start `1da7ca692e6807399931b205906b8fea4625cb73` → end `1da7ca692e6807399931b205906b8fea4625cb73` (HEALTH251 PASS5 FAIL0 ABSENT7); brief HEALTH252 context HEAD `1da7ca692e6807399931b205906b8fea4625cb73` (actual start governs `78804753edcc5090b748c4ad85ee2f88d1893a62`).
- HEALTH251 HEAD 1da7ca692e6807399931b205906b8fea4625cb73 stable PASS5/FAIL0/ABSENT7
- Delta vs HEALTH251 (PASS5 FAIL0 ABSENT7): now PASS7/FAIL1/ABSENT4 — PASS +2, FAIL +1, ABSENT -3. health251 new executed PASS; health250 carried PASS; push298 still ABSENT-SKIP; push299 still ABSENT-SKIP; shafix97 carried PASS; pitgate46 new listed executed PASS; hangsynth185 still ABSENT-SKIP at turn; release235 now executed PASS (ABSENT in HEALTH251); assets260 now executed FAIL rc1 IndentationError (ABSENT in HEALTH251); tmpimage273 carried PASS; status200 still ABSENT-SKIP at turn; safety1 carried PASS. PASS5 FAIL0 ABSENT7 -> PASS7 FAIL1 ABSENT4.
- ABSENT-SKIP: 4 at turn — `scripts/test-push298.py`, `scripts/test-push299.py`, `scripts/test-hangsynth185.py`, `scripts/test-status200.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health252-test-test-shafix71-substitute.log`).
  `scripts/test-health251.py` PRESENT 4671 B at prerun/endprobe; `HEALTH251-AUDIT.md` PRESENT 15475 B at prerun/endprobe;
  `scripts/test-health250.py` PRESENT 4741 B at prerun/endprobe; `HEALTH250-AUDIT.md` PRESENT 15899 B at prerun/endprobe;
  `scripts/test-push298.py` ABSENT at prerun/turn/endprobe; `PUSH298-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-push299.py` ABSENT at prerun/turn/endprobe; `PUSH299-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix97.py` PRESENT 3310 B at prerun/endprobe; `SHAFIX97-AUDIT.md` PRESENT 3264 B at prerun/endprobe;
  `scripts/test-pitgate46.py` PRESENT 8472 B at prerun/turn/endprobe; `PITGATE46-AUDIT.md` PRESENT 10340 B at prerun/endprobe;
  `scripts/test-hangsynth185.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH185-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-release235.py` PRESENT 14536 B at prerun/turn/endprobe; `RELEASE235-AUDIT.md` PRESENT 29271 B at prerun/endprobe;
  `scripts/test-assets260.py` PRESENT 10428 B at prerun/turn/endprobe; `ASSETS260-AUDIT.md` PRESENT 22106 B at prerun/endprobe;
  `scripts/test-tmpimage273.py` PRESENT 3991 B at prerun/turn/endprobe; `TMPIMAGE273-AUDIT.md` PRESENT 20700 B at prerun/endprobe;
  `scripts/test-status200.py` ABSENT at prerun/turn/endprobe; `STATUS200-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe;
  `scripts/test-shafix71.py` PRESENT 2853 B at prerun/endprobe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe.

## Results (13 table rows: 12 listed, 4 ABSENT-SKIP at turn, 1 substitute extra; 7 executed listed runs PASS + 1 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health251.py | 0 | (none) | logs/phase-health252-test-test-health251.py.log |
 | scripts/test-health250.py | 0 | (none) | logs/phase-health252-test-test-health250.py.log |
 | scripts/test-push298.py | ABSENT-SKIP | (none) | logs/phase-health252-test-test-push298.py.log |
 | scripts/test-push299.py | ABSENT-SKIP | (none) | logs/phase-health252-test-test-push299.py.log |
 | scripts/test-shafix97.py | 0 | (none) | logs/phase-health252-test-test-shafix97.py.log |
 | scripts/test-pitgate46.py | 0 | (none) | logs/phase-health252-test-test-pitgate46.py.log |
 | scripts/test-hangsynth185.py | ABSENT-SKIP | (none) | logs/phase-health252-test-test-hangsynth185.py.log |
 | scripts/test-release235.py | 0 | (none) | logs/phase-health252-test-test-release235.py.log |
 | scripts/test-assets260.py | 1 | IndentationError: expected an indented block after 'for' statement on line 29 | logs/phase-health252-test-test-assets260.py.log |
 | scripts/test-tmpimage273.py | 0 | (none) | logs/phase-health252-test-test-tmpimage273.py.log |
 | scripts/test-status200.py | ABSENT-SKIP | (none) | logs/phase-health252-test-test-status200.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health252-test-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health252-test-test-shafix71-substitute.log |

Per-log overall lines: health251 `PASS`;
health250 `PASS`;
push298 `ABSENT-SKIP scripts/test-push298.py absent at turn`;
push299 `ABSENT-SKIP scripts/test-push299.py absent at turn`;
shafix97 `PASS`;
pitgate46 `RESULT PASS: 0 failure(s), 76 checks`;
hangsynth185 `ABSENT-SKIP scripts/test-hangsynth185.py absent at turn`;
release235 `RESULT PASS`;
assets260 `IndentationError: expected an indented block after 'for' statement on line 29`;
tmpimage273 `PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`;
status200 `ABSENT-SKIP scripts/test-status200.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS` / `RESULT PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
IndentationError in 1 executed log here (assets260, rc1; no retry).
Traceback count: 0
Push298/push299 ABSENT-SKIP at turn, no remote-eq-HEAD lag failure line executed (TRANSIENT-RACE count 0).

FAIL classification:

- FAIL-STATE: 0 — (none) this sweep.
- FAIL: 1 — `scripts/test-assets260.py` rc1 `IndentationError: expected an indented block after 'for' statement on line 29`.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push298/push299 ABSENT-SKIP at turn).
- ENV: 0 (no rc 124/timeout), one logged executed run each, FAIL not retried (1 FAIL this sweep).
- ABSENT: 4 — `scripts/test-push298.py`, `scripts/test-push299.py`, `scripts/test-hangsynth185.py`, `scripts/test-status200.py` absent at turn.
- PASS: 7 — `scripts/test-health251.py`, `scripts/test-health250.py`, `scripts/test-shafix97.py`, `scripts/test-pitgate46.py`, `scripts/test-release235.py`, `scripts/test-tmpimage273.py`, `scripts/test-safety1.py`.
- TOTAL: 13 — 12 listed + 1 substitute extra (`scripts/test-shafix71.py`).
- OBSOLETE-BY-DESIGN: 0 — excluded exact4 not executed, see below.
- FAIL harnesses (1): scripts/test-assets260.py
- FAIL-STATE harnesses (0): (none)
- TRANSIENT-RACE harnesses (0): (none)
- ABSENT harnesses (4): scripts/test-push298.py, scripts/test-push299.py, scripts/test-hangsynth185.py, scripts/test-status200.py
- PASS harnesses (7): scripts/test-health251.py, scripts/test-health250.py, scripts/test-shafix97.py, scripts/test-pitgate46.py, scripts/test-release235.py, scripts/test-tmpimage273.py, scripts/test-safety1.py
- `scripts/test-health251.py` — PASS rc0: script PRESENT 4671 B; `HEALTH251-AUDIT.md` PRESENT 15475 B; `PASS`; seed line `ok   seed: flipped count PASS: 5->4 rejected`.
- `scripts/test-health250.py` — PASS rc0: script PRESENT 4741 B; `HEALTH250-AUDIT.md` PRESENT 15899 B; `PASS`; seed line `ok   seed: flipped count PASS: 6->5 rejected`.
- `scripts/test-push298.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH298-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-push299.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH299-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix97.py` — PASS rc0: script PRESENT 3310 B; `SHAFIX97-AUDIT.md` PRESENT 3264 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live line `ok  live assets254 PASS-live rc=0 PASS=True`; overall tokens `RESULT PASS`, `Verdict: TRANSIENT-RACE-STOP-no-edit`. Prior HEALTH251/250/249 fail lines quoted by shafix97/health251/health250: `RESULT FAIL: 9 checks failed`; `FAIL MISSING token: b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a`; `RESULT FAIL (3 fails)`; assets254 prior fail verbatim `RESULT FAIL missing=['34848.464/40263.464/34862.464', '90108f5aabf8acbd276bb27956e3c9510a58f085', '90108f5a', '90108f5']` now TRANSIENT-RACE per SHAFIX97.
- `scripts/test-pitgate46.py` — PASS rc0: script PRESENT 8472 B at prerun/turn/endprobe; `PITGATE46-AUDIT.md` PRESENT 10340 B at prerun/endprobe; overall `RESULT PASS: 0 failure(s), 76 checks`.
- `scripts/test-hangsynth185.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `HANGSYNTH185-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-release235.py` — PASS rc0: script PRESENT 14536 B at prerun/turn/endprobe; `RELEASE235-AUDIT.md` PRESENT 29271 B at prerun/endprobe; overall `RESULT PASS`.
- `scripts/test-assets260.py` — FAIL rc1: script PRESENT 10428 B at prerun/turn/endprobe; `ASSETS260-AUDIT.md` PRESENT 22106 B at prerun/endprobe; verbatim `IndentationError: expected an indented block after 'for' statement on line 29`; source line `pp=ROOT/si; print(f"SIBLING_LIVE {si} present={pp.exists()} size={pp.stat().st_size if pp.exists() else None}")`; not retried.
- `scripts/test-tmpimage273.py` — PASS rc0: script PRESENT 3991 B at prerun/turn/endprobe; `TMPIMAGE273-AUDIT.md` PRESENT 20700 B at prerun/endprobe; overall `PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status200.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `STATUS200-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe; overall `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS200 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-status200.py` ABSENT at prerun/turn/endprobe; `STATUS200-AUDIT.md` ABSENT at prerun/endprobe.
- RELEASE235 — in flight per brief, executed PASS here:
  `scripts/test-release235.py` PRESENT 14536 B at prerun/turn/endprobe; `RELEASE235-AUDIT.md` PRESENT 29271 B at prerun/endprobe.
- HANGSYNTH185 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-hangsynth185.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH185-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS260 — in flight per brief, executed FAIL rc1 here:
  `scripts/test-assets260.py` PRESENT 10428 B at prerun/turn/endprobe; `ASSETS260-AUDIT.md` PRESENT 22106 B at prerun/endprobe.
- TMPIMAGE273 — in flight per brief, executed PASS here:
  `scripts/test-tmpimage273.py` PRESENT 3991 B at prerun/turn/endprobe; `TMPIMAGE273-AUDIT.md` PRESENT 20700 B at prerun/endprobe.
- PITGATE46 — in flight per brief, executed PASS here:
  `scripts/test-pitgate46.py` PRESENT 8472 B at prerun/turn/endprobe; `PITGATE46-AUDIT.md` PRESENT 10340 B at prerun/endprobe.
- PUSH298 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-push298.py` ABSENT at prerun/turn/endprobe; `PUSH298-AUDIT.md` ABSENT at prerun/endprobe; push299 listed here ABSENT-SKIP.

## Harness / seed / cleanup

- Harness: `scripts/test-health252.py` (stdlib only, token asserts on this audit; default validates `HEALTH252-AUDIT.md`, `<path>` validates that file instead).
- Seed: flipped count token in tmp copy must FAIL rc1; harness internal seed line `ok   seed: flipped count PASS: 7->6 rejected` (flips `PASS: 7` to `PASS: 6`, count token rejected). tmp audit FAIL rc1 expected via seed run (`logs/phase-health252-seed.log`).
- Post-cleanup PASS: `scripts/test-health252.py` PASS rc0 after tmp seed copy removed (`logs/phase-health252-test-test-health252.py.log`, `logs/phase-health252-cleanup.log`).
- Scratch `tmp/phase-health252/` removed at end; verify absent recorded in cleanup log.
- Delta vs HEALTH251: PASS5/FAIL0/ABSENT7 (HEALTH251) -> PASS7/FAIL1/ABSENT4 (HEALTH252); PASS7 FAIL1 ABSENT4; now PASS7 FAIL1 ABSENT4. Compact: PASS7/FAIL1/ABSENT4-push298,push299,hangsynth185,status200; prior compact PASS5/FAIL0/ABSENT7-push298,push299,stocksess50,hangsynth185,release235,assets260,status200.
- Runner note: HEALTH252 harness seed flips `PASS: 7` -> `PASS: 6`; also quoted prior seed lines `ok   seed: flipped count PASS: 5->4 rejected`, `ok   seed: flipped count PASS: 6->5 rejected`, `ok   seed: flipped count PASS: 7->6 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`.
