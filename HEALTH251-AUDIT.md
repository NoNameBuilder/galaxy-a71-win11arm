# HEALTH251-AUDIT — harness health snapshot #251 (health250, health249, push298, push299, shafix97, stocksess50, hangsynth185, release235, assets260, tmpimage273, status200, safety1; 12 listed, 5 executed PASS listed, 0 executed FAIL listed, 7 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH251 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health251/`, removed at end).
Evidence: `logs/phase-health251-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried (0 this sweep, no retry).

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push298 ABSENT-SKIP at turn
(`logs/phase-health251-test-test-push298.py.log`), push299 ABSENT-SKIP at turn
(`logs/phase-health251-test-test-push299.py.log`), no remote-eq-HEAD lag failure line executed.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH251 in-flight state: brief states in-flight
STATUS200/RELEASE235/HANGSYNTH185/ASSETS260/TMPIMAGE273/STOCKSESS50/PUSH298
(HEALTH250 HEAD start e28abd0a2b9e58a7cf0b262728c19a219999fe2e → end 1da7ca692e6807399931b205906b8fea4625cb73 moved concurrent, PASS6/ABSENT6; actual start governs).
Actual start HEAD `1da7ca692e6807399931b205906b8fea4625cb73` governs.
SHAFIX97 live-verdict tokens quoted: `Verdict: TRANSIENT-RACE-STOP-no-edit`; live line `ok  live assets254 PASS-live rc=0 PASS=True`; second live line `ok  live status194 PASS-live rc=0 PASS=True` (quoted via health249/health248 harness lines).

## HEAD (start/end)

- HEAD start (headstart): `1da7ca692e6807399931b205906b8fea4625cb73`
  (`logs/phase-health251-headstart.log`).
- HEAD prerun: `1da7ca692e6807399931b205906b8fea4625cb73`.
- HEAD turns: 12 listed + substitute at `1da7ca692e6807399931b205906b8fea4625cb73` (HEAD-at-turn in each log; stable through sweep turns).
- HEAD endprobe: `1da7ca692e6807399931b205906b8fea4625cb73` (stable through sweep turns and endprobe, `logs/phase-health251-endprobe.log`, `logs/phase-health251-headend.log`).
- HEAD end: see `logs/phase-health251-seed.log`, `logs/phase-health251-cleanup.log`, `logs/phase-health251-test-test-health251.py.log` at audit write; actual end governs there. Endprobe HEAD quoted above `1da7ca692e6807399931b205906b8fea4625cb73`.
- HEALTH250 HEAD start `e28abd0a2b9e58a7cf0b262728c19a219999fe2e` → end `1da7ca692e6807399931b205906b8fea4625cb73` (HEALTH250 PASS6 FAIL0 ABSENT6); brief HEALTH251 context HEAD `e28abd0a2b9e58a7cf0b262728c19a219999fe2e` (actual start governs `1da7ca692e6807399931b205906b8fea4625cb73`).
- HEALTH250 HEAD e28abd0a2b9e58a7cf0b262728c19a219999fe2e stable PASS6/FAIL0/ABSENT6
- Delta vs HEALTH250 (PASS6 FAIL0 ABSENT6): now PASS5/FAIL0/ABSENT7 — PASS -1, FAIL 0, ABSENT +1. health250 new executed PASS; health249 carried PASS; push298 still ABSENT-SKIP; push299 new listed ABSENT-SKIP; shafix97 carried PASS; stocksess50 new listed ABSENT-SKIP at turn; hangsynth185 successor ABSENT-SKIP at turn; release235 successor ABSENT-SKIP at turn (release233 PASS in HEALTH250); assets260 successor ABSENT-SKIP at turn (assets258 PASS in HEALTH250); tmpimage273 successor executed PASS (tmpimage272 ABSENT in HEALTH250); status200 successor ABSENT-SKIP at turn; safety1 carried PASS. PASS6 FAIL0 ABSENT6 -> PASS5 FAIL0 ABSENT7.
- ABSENT-SKIP: 7 at turn — `scripts/test-push298.py`, `scripts/test-push299.py`, `scripts/test-stocksess50.py`, `scripts/test-hangsynth185.py`, `scripts/test-release235.py`, `scripts/test-assets260.py`, `scripts/test-status200.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health251-test-test-shafix71-substitute.log`).
  `scripts/test-health250.py` PRESENT 4741 B at prerun/endprobe; `HEALTH250-AUDIT.md` PRESENT 15899 B at prerun/endprobe;
  `scripts/test-health249.py` PRESENT 4756 B at prerun/endprobe; `HEALTH249-AUDIT.md` PRESENT 16001 B at prerun/endprobe;
  `scripts/test-push298.py` ABSENT at prerun/turn/endprobe; `PUSH298-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-push299.py` ABSENT at prerun/turn/endprobe; `PUSH299-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix97.py` PRESENT 3310 B at prerun/endprobe; `SHAFIX97-AUDIT.md` PRESENT 3264 B at prerun/endprobe;
  `scripts/test-stocksess50.py` ABSENT at prerun/turn/endprobe; `STOCKSESS50-AUDIT.md` PRESENT 16323 B at prerun/endprobe;
  `scripts/test-hangsynth185.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH185-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-release235.py` ABSENT at prerun/turn/endprobe; `RELEASE235-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-assets260.py` ABSENT at prerun/turn/endprobe; `ASSETS260-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-tmpimage273.py` PRESENT 3895 B at prerun/turn/endprobe; `TMPIMAGE273-AUDIT.md` PRESENT 20196 B at prerun/endprobe;
  `scripts/test-status200.py` ABSENT at prerun/turn/endprobe; `STATUS200-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe;
  `scripts/test-shafix71.py` PRESENT 2853 B at prerun/endprobe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe.

## Results (13 table rows: 12 listed, 7 ABSENT-SKIP at turn, 1 substitute extra; 5 executed listed runs PASS + 0 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health250.py | 0 | (none) | logs/phase-health251-test-test-health250.py.log |
 | scripts/test-health249.py | 0 | (none) | logs/phase-health251-test-test-health249.py.log |
 | scripts/test-push298.py | ABSENT-SKIP | (none) | logs/phase-health251-test-test-push298.py.log |
 | scripts/test-push299.py | ABSENT-SKIP | (none) | logs/phase-health251-test-test-push299.py.log |
 | scripts/test-shafix97.py | 0 | (none) | logs/phase-health251-test-test-shafix97.py.log |
 | scripts/test-stocksess50.py | ABSENT-SKIP | (none) | logs/phase-health251-test-test-stocksess50.py.log |
 | scripts/test-hangsynth185.py | ABSENT-SKIP | (none) | logs/phase-health251-test-test-hangsynth185.py.log |
 | scripts/test-release235.py | ABSENT-SKIP | (none) | logs/phase-health251-test-test-release235.py.log |
 | scripts/test-assets260.py | ABSENT-SKIP | (none) | logs/phase-health251-test-test-assets260.py.log |
 | scripts/test-tmpimage273.py | 0 | (none) | logs/phase-health251-test-test-tmpimage273.py.log |
 | scripts/test-status200.py | ABSENT-SKIP | (none) | logs/phase-health251-test-test-status200.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health251-test-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health251-test-test-shafix71-substitute.log |

Per-log overall lines: health250 `PASS`;
health249 `PASS`;
push298 `ABSENT-SKIP scripts/test-push298.py absent at turn`;
push299 `ABSENT-SKIP scripts/test-push299.py absent at turn`;
shafix97 `PASS`;
stocksess50 `ABSENT-SKIP scripts/test-stocksess50.py absent at turn`;
hangsynth185 `ABSENT-SKIP scripts/test-hangsynth185.py absent at turn`;
release235 `ABSENT-SKIP scripts/test-release235.py absent at turn`;
assets260 `ABSENT-SKIP scripts/test-assets260.py absent at turn`;
tmpimage273 `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`;
status200 `ABSENT-SKIP scripts/test-status200.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS` / `RESULT PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push298/push299 ABSENT-SKIP at turn, no remote-eq-HEAD lag failure line executed (TRANSIENT-RACE count 0).

FAIL classification:

- FAIL-STATE: 0 — (none) this sweep.
- FAIL: 0 — (none) this sweep.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push298/push299 ABSENT-SKIP at turn).
- ENV: 0 (no rc 124/timeout), one logged executed run each, FAIL not retried (0 FAIL this sweep).
- ABSENT: 7 — `scripts/test-push298.py`, `scripts/test-push299.py`, `scripts/test-stocksess50.py`, `scripts/test-hangsynth185.py`, `scripts/test-release235.py`, `scripts/test-assets260.py`, `scripts/test-status200.py` absent at turn.
- PASS: 5 — `scripts/test-health250.py`, `scripts/test-health249.py`, `scripts/test-shafix97.py`, `scripts/test-tmpimage273.py`, `scripts/test-safety1.py`.
- TOTAL: 13 — 12 listed + 1 substitute extra (`scripts/test-shafix71.py`).
- OBSOLETE-BY-DESIGN: 0 — excluded exact4 not executed, see below.
- FAIL harnesses (0): (none)
- FAIL-STATE harnesses (0): (none)
- TRANSIENT-RACE harnesses (0): (none)
- ABSENT harnesses (7): scripts/test-push298.py, scripts/test-push299.py, scripts/test-stocksess50.py, scripts/test-hangsynth185.py, scripts/test-release235.py, scripts/test-assets260.py, scripts/test-status200.py
- PASS harnesses (5): scripts/test-health250.py, scripts/test-health249.py, scripts/test-shafix97.py, scripts/test-tmpimage273.py, scripts/test-safety1.py
- `scripts/test-health250.py` — PASS rc0: script PRESENT 4741 B; `HEALTH250-AUDIT.md` PRESENT 15899 B; `PASS`; seed line `ok   seed: flipped count PASS: 6->5 rejected`.
- `scripts/test-health249.py` — PASS rc0: script PRESENT 4756 B; `HEALTH249-AUDIT.md` PRESENT 16001 B; `PASS`; seed line `ok   seed: flipped count PASS: 6->5 rejected`.
- `scripts/test-push298.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH298-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-push299.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH299-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix97.py` — PASS rc0: script PRESENT 3310 B; `SHAFIX97-AUDIT.md` PRESENT 3264 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live line `ok  live assets254 PASS-live rc=0 PASS=True`; overall tokens `RESULT PASS`, `Verdict: TRANSIENT-RACE-STOP-no-edit`. Prior HEALTH250/249/248 fail lines quoted by shafix97/health250/health249: `RESULT FAIL: 9 checks failed`; `FAIL MISSING token: b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a`; `RESULT FAIL (3 fails)`; assets254 prior fail verbatim `RESULT FAIL missing=['34848.464/40263.464/34862.464', '90108f5aabf8acbd276bb27956e3c9510a58f085', '90108f5a', '90108f5']` now TRANSIENT-RACE per SHAFIX97.
- `scripts/test-stocksess50.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `STOCKSESS50-AUDIT.md` PRESENT 16323 B at prerun/endprobe.
- `scripts/test-hangsynth185.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `HANGSYNTH185-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-release235.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `RELEASE235-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-assets260.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `ASSETS260-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-tmpimage273.py` — PASS rc0: script PRESENT 3895 B at prerun/turn/endprobe; `TMPIMAGE273-AUDIT.md` PRESENT 20196 B at prerun/endprobe; overall `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`.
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
- RELEASE235 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-release235.py` ABSENT at prerun/turn/endprobe; `RELEASE235-AUDIT.md` ABSENT at prerun/endprobe.
- HANGSYNTH185 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-hangsynth185.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH185-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS260 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-assets260.py` ABSENT at prerun/turn/endprobe; `ASSETS260-AUDIT.md` ABSENT at prerun/endprobe.
- TMPIMAGE273 — in flight per brief, executed PASS here:
  `scripts/test-tmpimage273.py` PRESENT 3895 B at prerun/turn/endprobe; `TMPIMAGE273-AUDIT.md` PRESENT 20196 B at prerun/endprobe.
- STOCKSESS50 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-stocksess50.py` ABSENT at prerun/turn/endprobe; `STOCKSESS50-AUDIT.md` PRESENT 16323 B at prerun/endprobe.
- PUSH298 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-push298.py` ABSENT at prerun/turn/endprobe; `PUSH298-AUDIT.md` ABSENT at prerun/endprobe; push299 listed here ABSENT-SKIP.

## Harness / seed / cleanup

- Harness: `scripts/test-health251.py` (stdlib only, token asserts on this audit; default validates `HEALTH251-AUDIT.md`, `<path>` validates that file instead).
- Seed: flipped count token in tmp copy must FAIL rc1; harness internal seed line `ok   seed: flipped count PASS: 5->4 rejected` (flips `PASS: 5` to `PASS: 4`, count token rejected). tmp audit FAIL rc1 expected via seed run (`logs/phase-health251-seed.log`).
- Post-cleanup PASS: `scripts/test-health251.py` PASS rc0 after tmp seed copy removed (`logs/phase-health251-test-test-health251.py.log`, `logs/phase-health251-cleanup.log`).
- Scratch `tmp/phase-health251/` removed at end; verify absent recorded in cleanup log.
- Delta vs HEALTH250: PASS6/FAIL0/ABSENT6 (HEALTH250) -> PASS5/FAIL0/ABSENT7 (HEALTH251); PASS5 FAIL0 ABSENT7; now PASS5 FAIL0 ABSENT7. Compact: PASS5/FAIL0/ABSENT7-push298,push299,stocksess50,hangsynth185,release235,assets260,status200; prior compact PASS6/FAIL0/ABSENT6-push297,push298,stockready51,hangsynth184,tmpimage272,status199.
- Runner note: HEALTH251 harness seed flips `PASS: 5` -> `PASS: 4`; also quoted prior seed lines `ok   seed: flipped count PASS: 6->5 rejected`, `ok   seed: flipped count PASS: 7->6 rejected`, `ok   seed: flipped count PASS: 8->7 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`.
