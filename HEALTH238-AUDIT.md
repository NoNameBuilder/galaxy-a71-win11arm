# HEALTH238-AUDIT — harness health snapshot #238 (health237, health236, push289, push290, shafix94, stocksess47, hangsynth178, release220, assets247, tmpimage257, status191, safety1; 12 listed, 7 executed PASS listed, 0 executed FAIL listed, 5 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH238 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health238/`, removed at end).
Evidence: `logs/phase-health238-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried (0 this sweep, no retry).

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) pre-existing 3673 B at endprobe, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push289 executed PASS here with
`PASS remote-eq-HEAD remote=efb36023bb45727d245b83479d39736c3a5250cd HEAD=efb36023bb45727d245b83479d39736c3a5250cd COMMIT=efb36023bb45727d245b83479d39736c3a5250cd`
(`logs/phase-health238-test-test-push289.py.log`), push290 ABSENT-SKIP at turn
(`logs/phase-health238-test-test-push290.py.log`), no remote-eq-HEAD lag failure line executed.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH238 in-flight state: brief states in-flight
STATUS191/RELEASE220/HANGSYNTH178/ASSETS247/TMPIMAGE257/STOCKSESS47/PUSH289
(HEALTH237 phoneready45 FAIL TRANSIENT-RACE per SHAFIX94 rc0 now; HEAD 90108f5aabf8acbd276bb27956e3c9510a58f085; actual start governs).

## HEAD (start/end)

- HEAD start (headstart): `efb36023bb45727d245b83479d39736c3a5250cd`
  (`logs/phase-health238-headstart.log`).
- HEAD prerun: `efb36023bb45727d245b83479d39736c3a5250cd`.
- HEAD turns: 12 listed + substitute at `efb36023bb45727d245b83479d39736c3a5250cd` (HEAD-at-turn in each log; stable through sweep turns).
- HEAD endprobe: `efb36023bb45727d245b83479d39736c3a5250cd` (stable through sweep turns and endprobe).
- HEAD end: see `logs/phase-health238-seed.log`, `logs/phase-health238-cleanup.log`, `logs/phase-health238-test-test-health238.py.log` at audit write; actual end governs there. Endprobe HEAD quoted above `efb36023bb45727d245b83479d39736c3a5250cd`.
- HEALTH237 HEAD start `90108f5aabf8acbd276bb27956e3c9510a58f085` → end `90108f5aabf8acbd276bb27956e3c9510a58f085` (HEALTH237 PASS6 FAIL1 phoneready45 ABSENT5); brief HEALTH238 context HEAD `90108f5aabf8acbd276bb27956e3c9510a58f085` stable (actual start governs `efb36023bb45727d245b83479d39736c3a5250cd`).
- Delta vs HEALTH237 (PASS6 FAIL1 phoneready45 ABSENT5): now PASS7/FAIL0/ABSENT5 — PASS +1, FAIL -1, ABSENT 0. phoneready45 dropped from list (its HEALTH237 FAIL reclassified TRANSIENT-RACE per SHAFIX94 rc0 now, live phoneready45 PASS); push289/release220 now PRESENT PASS rc0 (were ABSENT-SKIP at turn in HEALTH237 as push289/release219); health237/shafix94/tmpimage257 new-list executed PASS; push290/stocksess47/hangsynth178/assets247/status191 ABSENT-SKIP at turn (stocksess47/status191 audits arrived by endprobe).
- ABSENT-SKIP: 5 at turn — `scripts/test-push290.py`, `scripts/test-stocksess47.py`, `scripts/test-hangsynth178.py`, `scripts/test-assets247.py`, `scripts/test-status191.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health238-test-shafix71-substitute.log`).
  `scripts/test-health237.py` PRESENT 4619 B at prerun/turn/endprobe; `HEALTH237-AUDIT.md` PRESENT 15774 B at prerun/endprobe;
  `scripts/test-health236.py` PRESENT 4574 B at prerun/turn/endprobe; `HEALTH236-AUDIT.md` PRESENT 14604 B at prerun/endprobe;
  `scripts/test-push289.py` PRESENT 10619 B at prerun/turn/endprobe; `PUSH289-AUDIT.md` ABSENT at prerun, PRESENT 4213 B at endprobe;
  `scripts/test-push290.py` ABSENT at prerun/turn/endprobe; `PUSH290-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix94.py` PRESENT 3412 B at prerun/turn/endprobe; `SHAFIX94-AUDIT.md` PRESENT 2948 B at prerun/endprobe;
  `scripts/test-stocksess47.py` ABSENT at prerun/turn/endprobe; `STOCKSESS47-AUDIT.md` ABSENT at prerun, PRESENT 14688 B at endprobe;
  `scripts/test-hangsynth178.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH178-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-release220.py` PRESENT 14803 B at prerun/turn, PRESENT 14823 B at endprobe; `RELEASE220-AUDIT.md` PRESENT 29240 B at prerun, PRESENT 29348 B at endprobe;
  `scripts/test-assets247.py` ABSENT at prerun/turn/endprobe; `ASSETS247-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-tmpimage257.py` PRESENT 4180 B at prerun/turn/endprobe; `TMPIMAGE257-AUDIT.md` PRESENT 20510 B at prerun/endprobe;
  `scripts/test-status191.py` ABSENT at prerun/turn/endprobe; `STATUS191-AUDIT.md` ABSENT at prerun, PRESENT 56268 B at endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/turn/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe;
  `scripts/test-shafix71.py` PRESENT 2853 B at prerun/turn/endprobe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe.

## Results (13 table rows: 12 listed, 5 ABSENT-SKIP at turn, 1 substitute extra; 7 executed listed runs PASS + 0 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health237.py | 0 | (none) | logs/phase-health238-test-test-health237.py.log |
 | scripts/test-health236.py | 0 | (none) | logs/phase-health238-test-test-health236.py.log |
 | scripts/test-push289.py | 0 | (none) | logs/phase-health238-test-test-push289.py.log |
 | scripts/test-push290.py | ABSENT-SKIP | (none) | logs/phase-health238-test-test-push290.py.log |
 | scripts/test-shafix94.py | 0 | (none) | logs/phase-health238-test-test-shafix94.py.log |
 | scripts/test-stocksess47.py | ABSENT-SKIP | (none) | logs/phase-health238-test-test-stocksess47.py.log |
 | scripts/test-hangsynth178.py | ABSENT-SKIP | (none) | logs/phase-health238-test-test-hangsynth178.py.log |
 | scripts/test-release220.py | 0 | (none) | logs/phase-health238-test-test-release220.py.log |
 | scripts/test-assets247.py | ABSENT-SKIP | (none) | logs/phase-health238-test-test-assets247.py.log |
 | scripts/test-tmpimage257.py | 0 | (none) | logs/phase-health238-test-test-tmpimage257.py.log |
 | scripts/test-status191.py | ABSENT-SKIP | (none) | logs/phase-health238-test-test-status191.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health238-test-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health238-test-shafix71-substitute.log |

Per-log overall lines: health237 `PASS`;
health236 `PASS`;
push289 `OVERALL PASS (0 fail)`;
push290 `ABSENT-SKIP scripts/test-push290.py absent at turn`;
shafix94 `PASS`;
stocksess47 `ABSENT-SKIP scripts/test-stocksess47.py absent at turn`;
hangsynth178 `ABSENT-SKIP scripts/test-hangsynth178.py absent at turn`;
release220 `RESULT PASS`;
assets247 `ABSENT-SKIP scripts/test-assets247.py absent at turn`;
tmpimage257 `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`;
status191 `ABSENT-SKIP scripts/test-status191.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push289 executed PASS remote-eq-HEAD equal at turn, push290 ABSENT-SKIP at turn, no remote-eq-HEAD lag failure line executed (TRANSIENT-RACE count 0).

FAIL classification:

- FAIL-STATE: 0 — (none).
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push289 remote-eq-HEAD PASS, push290 ABSENT-SKIP at turn).
- ENV: 0 (no rc 124/timeout), one logged executed run each, FAIL not retried (0).
- ABSENT: 5 — `scripts/test-push290.py`, `scripts/test-stocksess47.py`, `scripts/test-hangsynth178.py`, `scripts/test-assets247.py`, `scripts/test-status191.py` absent at turn.
- PASS: 7 — `scripts/test-health237.py`, `scripts/test-health236.py`, `scripts/test-push289.py`, `scripts/test-shafix94.py`, `scripts/test-release220.py`, `scripts/test-tmpimage257.py`, `scripts/test-safety1.py`.
- TOTAL: 13 — 12 listed + 1 substitute extra (`scripts/test-shafix71.py`).
- FAIL harnesses (0): (none)
- FAIL-STATE harnesses (0): (none)
- TRANSIENT-RACE harnesses (0): (none)
- ABSENT harnesses (5): scripts/test-push290.py, scripts/test-stocksess47.py, scripts/test-hangsynth178.py, scripts/test-assets247.py, scripts/test-status191.py
- PASS harnesses (7): scripts/test-health237.py, scripts/test-health236.py, scripts/test-push289.py, scripts/test-shafix94.py, scripts/test-release220.py, scripts/test-tmpimage257.py, scripts/test-safety1.py
- `scripts/test-health237.py` — PASS rc0: script PRESENT 4619 B; `HEALTH237-AUDIT.md` PRESENT 15774 B; `PASS`; seed line `ok   seed: flipped count PASS: 6->5 rejected`.
- `scripts/test-health236.py` — PASS rc0: script PRESENT 4574 B; `HEALTH236-AUDIT.md` PRESENT 14604 B; `PASS`; seed line `ok   seed: flipped count PASS: 5->4 rejected`.
- `scripts/test-push289.py` — PASS rc0: script PRESENT 10619 B at prerun/turn/endprobe; `PUSH289-AUDIT.md` ABSENT at prerun, PRESENT 4213 B at endprobe; overall `OVERALL PASS (0 fail)`; remote-eq-HEAD equal line quoted above. Was ABSENT-SKIP in HEALTH237, now PRESENT PASS. TRANSIENT-RACE count 0 (no lag line).
- `scripts/test-push290.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH290-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix94.py` — PASS rc0: script PRESENT 3412 B; `SHAFIX94-AUDIT.md` PRESENT 2948 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live line `ok  live phoneready45 PASS-live rc=0 PASS=True`; overall tokens `RESULT passes=209 fails=0 scratch_absent=True`, `OVERALL PASS`; verdict verbatim `Verdict: TRANSIENT-RACE-STOP-no-edit`. Prior HEALTH237 phoneready45 fail lines quoted by shafix94/health237: `BLOCKED phone/audit absent: phone=/home/signalss/galaxy-a71-win11arm/PHONE-READY.md audit=/home/signalss/galaxy-a71-win11arm/PHONEREADY45-AUDIT.md`; `RESULT FAIL: 1 checks failed`; `FAIL MISSING token: e49d1e39c00f724de7ab3d487144a3ec11a6e409`.
- `scripts/test-stocksess47.py` — ABSENT-SKIP at turn: script ABSENT at prerun/turn/endprobe; `STOCKSESS47-AUDIT.md` ABSENT at prerun, PRESENT 14688 B at endprobe.
- `scripts/test-hangsynth178.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `HANGSYNTH178-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-release220.py` — PASS rc0: script PRESENT 14803 B at prerun/turn, PRESENT 14823 B at endprobe; `RELEASE220-AUDIT.md` PRESENT 29240 B at prerun, PRESENT 29348 B at endprobe; overall `RESULT PASS`. Successor of release219 (ABSENT-SKIP at turn in HEALTH237, PRESENT at its endprobe).
- `scripts/test-assets247.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `ASSETS247-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-tmpimage257.py` — PASS rc0: script PRESENT 4180 B at prerun/turn/endprobe; `TMPIMAGE257-AUDIT.md` PRESENT 20510 B at prerun/endprobe; overall `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`. Successor of tmpimage256 PASS in HEALTH237.
- `scripts/test-status191.py` — ABSENT-SKIP at turn: script ABSENT at prerun/turn/endprobe; `STATUS191-AUDIT.md` ABSENT at prerun, PRESENT 56268 B at endprobe.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe; overall `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name pre-existing 3673 B at endprobe, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS191 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-status191.py` ABSENT at prerun/turn/endprobe; `STATUS191-AUDIT.md` ABSENT at prerun, PRESENT 56268 B at endprobe.
- RELEASE220 — in flight per brief, executed PASS here:
  `scripts/test-release220.py` PRESENT 14803 B at prerun/turn, PRESENT 14823 B at endprobe; `RELEASE220-AUDIT.md` PRESENT 29240 B at prerun, PRESENT 29348 B at endprobe.
- HANGSYNTH178 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth178.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH178-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS247 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets247.py` ABSENT at prerun/turn/endprobe; `ASSETS247-AUDIT.md` ABSENT at prerun/endprobe.
- TMPIMAGE257 — in flight per brief, executed PASS here:
  `scripts/test-tmpimage257.py` PRESENT 4180 B at prerun/turn/endprobe; `TMPIMAGE257-AUDIT.md` PRESENT 20510 B at prerun/endprobe.
- STOCKSESS47 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-stocksess47.py` ABSENT at prerun/turn/endprobe; `STOCKSESS47-AUDIT.md` ABSENT at prerun, PRESENT 14688 B at endprobe.
- PUSH289 — in flight per brief, executed PASS here:
  `scripts/test-push289.py` PRESENT 10619 B at prerun/turn/endprobe; `PUSH289-AUDIT.md` ABSENT at prerun, PRESENT 4213 B at endprobe.
- PUSH288 — not in HEALTH238 list (push289/push290 listed here):
  `PUSH288-AUDIT.md` PRESENT 4435 B at prerun/endprobe.

## Harness / seed / cleanup

- Harness: `scripts/test-health238.py` (stdlib only, token asserts on this audit; default validates `HEALTH238-AUDIT.md`, `<path>` validates that file instead).
- Seed: flipped count token in tmp copy must FAIL rc1; harness internal seed line `ok   seed: flipped count PASS: 7->6 rejected` (flips `PASS: 7` to `PASS: 6`, count token rejected). tmp audit FAIL rc1 expected via seed run (`logs/phase-health238-seed.log`).
- Post-cleanup PASS: `scripts/test-health238.py` PASS rc0 after tmp seed copy removed (`logs/phase-health238-test-test-health238.py.log`, `logs/phase-health238-cleanup.log`).
- Scratch `tmp/phase-health238/` removed at end; verify absent recorded in cleanup log.
- Delta vs HEALTH237: PASS6/FAIL1/ABSENT5 (HEALTH237) -> PASS7/FAIL0/ABSENT5 (HEALTH238); PASS6 FAIL1 phoneready45 ABSENT5; now PASS7 FAIL0 ABSENT5. Compact: PASS7/FAIL0/ABSENT5-push290,stocksess47,hangsynth178,assets247,status191; prior compact PASS6/FAIL-STATE1/ABSENT5-push289,push290,hangsynth177,release219,assets246.
- Runner note: HEALTH238 harness seed flips `PASS: 7` -> `PASS: 6`; also quoted prior seed lines `ok   seed: flipped count PASS: 6->5 rejected`, `ok   seed: flipped count PASS: 5->4 rejected`, `ok   seed: flipped count PASS: 8->7 rejected`, `ok   seed: flipped count PASS: 7->6 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`.
