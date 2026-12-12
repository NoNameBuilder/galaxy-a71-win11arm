# HEALTH237-AUDIT — harness health snapshot #237 (health236, health235, push289, push290, shafix93, phoneready45, hangsynth177, release219, assets246, tmpimage256, status190, safety1; 12 listed, 6 executed PASS listed, 1 executed FAIL listed, 5 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH237 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health237/`, removed at end).
Evidence: `logs/phase-health237-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried (1 this sweep, no retry).

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) pre-existing 3673 B at endprobe, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push289 ABSENT-SKIP at turn
(`logs/phase-health237-test-test-push289.py.log`), push290 ABSENT-SKIP at turn
(`logs/phase-health237-test-test-push290.py.log`), no remote-eq-HEAD line executed there.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH237 in-flight state: brief states in-flight
STATUS190/RELEASE219/HANGSYNTH177/ASSETS246/TMPIMAGE256/PHONEREADY45/PUSH288
(HEALTH236 HEAD 02b8b911b30f575552769d24127ce2cc0b00c618→90108f5aabf8acbd276bb27956e3c9510a58f085 PASS5/ABSENT7; actual start governs).

## HEAD (start/end)

- HEAD start (headstart): `90108f5aabf8acbd276bb27956e3c9510a58f085`
  (`logs/phase-health237-headstart.log`).
- HEAD prerun: `90108f5aabf8acbd276bb27956e3c9510a58f085`.
- HEAD turns: 12 listed + substitute at `90108f5aabf8acbd276bb27956e3c9510a58f085` (HEAD-at-turn in each log; stable through sweep turns).
- HEAD endprobe: `90108f5aabf8acbd276bb27956e3c9510a58f085` (stable through sweep turns and endprobe).
- HEAD end: see `logs/phase-health237-seed.log`, `logs/phase-health237-cleanup.log`, `logs/phase-health237-test-test-health237.py.log` at audit write; actual end governs there. Endprobe HEAD quoted above `90108f5aabf8acbd276bb27956e3c9510a58f085`.
- HEALTH236 HEAD start `02b8b911b30f575552769d24127ce2cc0b00c618` → end `90108f5aabf8acbd276bb27956e3c9510a58f085` (HEALTH236 PASS5/FAIL0/ABSENT7-push289,push290,photorec43,release218,assets245,tmpimage256,status190); brief HEALTH237 context HEAD `02b8b911b30f575552769d24127ce2cc0b00c618`→`90108f5aabf8acbd276bb27956e3c9510a58f085` stable PASS5/ABSENT7 (actual start governs `90108f5aabf8acbd276bb27956e3c9510a58f085`).
- Delta vs HEALTH236 (PASS5 FAIL0 ABSENT7): now PASS6/FAIL-STATE1/ABSENT5 — PASS +1, FAIL-STATE +1, ABSENT -2. status190/tmpimage256 now PRESENT PASS rc0 (were ABSENT-SKIP in HEALTH236); phoneready45 new-list executed FAIL rc2 at turn (audit/phone arrived after its turn, PRESENT at endprobe, not retried); push289/push290 still ABSENT-SKIP at turn; hangsynth177/release219/assets246 ABSENT-SKIP at turn (new-list absences; release219 script+audit arrived after its turn, PRESENT at endprobe; hangsynth176/release218/assets245/photorec43 dropped from list).
- ABSENT-SKIP: 5 at turn — `scripts/test-push289.py`, `scripts/test-push290.py`, `scripts/test-hangsynth177.py`, `scripts/test-release219.py`, `scripts/test-assets246.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health237-test-shafix71-substitute.log`).
  `scripts/test-health236.py` PRESENT 4574 B at prerun/turn/endprobe; `HEALTH236-AUDIT.md` PRESENT 14604 B at prerun/endprobe;
  `scripts/test-health235.py` PRESENT 4473 B at prerun/turn/endprobe; `HEALTH235-AUDIT.md` PRESENT 14180 B at prerun/endprobe;
  `scripts/test-push289.py` ABSENT at prerun/turn/endprobe; `PUSH289-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-push290.py` ABSENT at prerun/turn/endprobe; `PUSH290-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix93.py` PRESENT 4010 B at prerun/turn/endprobe; `SHAFIX93-AUDIT.md` PRESENT 3430 B at prerun/endprobe;
  `scripts/test-phoneready45.py` PRESENT 12488 B at prerun/turn/endprobe; `PHONEREADY45-AUDIT.md` ABSENT at prerun, PRESENT 14197 B at endprobe; `PHONE-READY.md` PRESENT 4724 B at endprobe (absent at phoneready45 turn per BLOCKED line);
  `scripts/test-hangsynth177.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH177-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-release219.py` ABSENT at prerun/turn, PRESENT 14756 B at endprobe; `RELEASE219-AUDIT.md` ABSENT at prerun, PRESENT 29094 B at endprobe;
  `scripts/test-assets246.py` ABSENT at prerun/turn/endprobe; `ASSETS246-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-tmpimage256.py` PRESENT 4236 B at prerun/turn/endprobe; `TMPIMAGE256-AUDIT.md` PRESENT 20888 B at prerun/endprobe;
  `scripts/test-status190.py` PRESENT 16628 B at prerun/turn/endprobe; `STATUS190-AUDIT.md` PRESENT 53133 B at prerun/endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/turn/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe;
  `scripts/test-shafix71.py` PRESENT 2853 B at prerun/turn/endprobe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe.

## Results (13 table rows: 12 listed, 5 ABSENT-SKIP at turn, 1 substitute extra; 6 executed listed runs PASS + 1 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health236.py | 0 | (none) | logs/phase-health237-test-test-health236.py.log |
 | scripts/test-health235.py | 0 | (none) | logs/phase-health237-test-test-health235.py.log |
 | scripts/test-push289.py | ABSENT-SKIP | (none) | logs/phase-health237-test-test-push289.py.log |
 | scripts/test-push290.py | ABSENT-SKIP | (none) | logs/phase-health237-test-test-push290.py.log |
 | scripts/test-shafix93.py | 0 | (none) | logs/phase-health237-test-test-shafix93.py.log |
 | scripts/test-phoneready45.py | 2 | BLOCKED phone/audit absent: phone=/home/signalss/galaxy-a71-win11arm/PHONE-READY.md audit=/home/signalss/galaxy-a71-win11arm/PHONEREADY45-AUDIT.md | logs/phase-health237-test-test-phoneready45.py.log |
 | scripts/test-hangsynth177.py | ABSENT-SKIP | (none) | logs/phase-health237-test-test-hangsynth177.py.log |
 | scripts/test-release219.py | ABSENT-SKIP | (none) | logs/phase-health237-test-test-release219.py.log |
 | scripts/test-assets246.py | ABSENT-SKIP | (none) | logs/phase-health237-test-test-assets246.py.log |
 | scripts/test-tmpimage256.py | 0 | (none) | logs/phase-health237-test-test-tmpimage256.py.log |
 | scripts/test-status190.py | 0 | (none) | logs/phase-health237-test-test-status190.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health237-test-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health237-test-shafix71-substitute.log |

Per-log overall lines: health236 `PASS`;
health235 `PASS`;
push289 `ABSENT-SKIP scripts/test-push289.py absent at turn`;
push290 `ABSENT-SKIP scripts/test-push290.py absent at turn`;
shafix93 `PASS`;
phoneready45 `BLOCKED phone/audit absent: phone=/home/signalss/galaxy-a71-win11arm/PHONE-READY.md audit=/home/signalss/galaxy-a71-win11arm/PHONEREADY45-AUDIT.md`;
hangsynth177 `ABSENT-SKIP scripts/test-hangsynth177.py absent at turn`;
release219 `ABSENT-SKIP scripts/test-release219.py absent at turn`;
assets246 `ABSENT-SKIP scripts/test-assets246.py absent at turn`;
tmpimage256 `PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 25 STALE_CANDIDATE_COUNT 0 1366644356`;
status190 `RESULT PASS`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push289/push290 ABSENT-SKIP at turn, no remote-eq-HEAD lag failure line executed (TRANSIENT-RACE count 0).

FAIL classification:

- FAIL-STATE: 1 — `scripts/test-phoneready45.py` rc2 BLOCKED line above (audit/phone absent at turn; both PRESENT at endprobe, not retried).
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push289/push290 ABSENT-SKIP at turn).
- ENV: 0 (no rc 124/timeout), one logged executed run each, FAIL not retried (1).
- ABSENT: 5 — `scripts/test-push289.py`, `scripts/test-push290.py`, `scripts/test-hangsynth177.py`, `scripts/test-release219.py`, `scripts/test-assets246.py` absent at turn.
- PASS: 6 — `scripts/test-health236.py`, `scripts/test-health235.py`, `scripts/test-shafix93.py`, `scripts/test-tmpimage256.py`, `scripts/test-status190.py`, `scripts/test-safety1.py`.
- TOTAL: 13 — 12 listed + 1 substitute extra (`scripts/test-shafix71.py`).
- FAIL harnesses (1): scripts/test-phoneready45.py
- FAIL-STATE harnesses (1): scripts/test-phoneready45.py
- TRANSIENT-RACE harnesses (0): (none)
- ABSENT harnesses (5): scripts/test-push289.py, scripts/test-push290.py, scripts/test-hangsynth177.py, scripts/test-release219.py, scripts/test-assets246.py
- PASS harnesses (6): scripts/test-health236.py, scripts/test-health235.py, scripts/test-shafix93.py, scripts/test-tmpimage256.py, scripts/test-status190.py, scripts/test-safety1.py
- `scripts/test-health236.py` — PASS rc0: script PRESENT 4574 B; `HEALTH236-AUDIT.md` PRESENT 14604 B; `PASS`; seed line `ok   seed: flipped count PASS: 5->4 rejected`.
- `scripts/test-health235.py` — PASS rc0: script PRESENT 4473 B; `HEALTH235-AUDIT.md` PRESENT 14180 B; `PASS`; seed line `ok   seed: flipped count PASS: 6->5 rejected`.
- `scripts/test-push289.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH289-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-push290.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH290-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix93.py` — PASS rc0: script PRESENT 4010 B; `SHAFIX93-AUDIT.md` PRESENT 3430 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live lines `ok  live hangsynth174 PASS-live rc=0 PASS=True`, `ok  live assets242 PASS-live rc=0 PASS=True`; verdict verbatim `Verdict: TRANSIENT-RACE-STOP-no-edit`. Prior HEALTH233/HEALTH234 fail lines quoted by shafix93: `RESULT FAIL: 1 checks failed`; `FAIL MISSING token: e49d1e39c00f724de7ab3d487144a3ec11a6e409`; `RESULT FAIL missing=['7317450752', '7317426176', '7317405696', '36814.128/42229.128/36828.128', '36814.006/42229.006/36828.006']`.
- `scripts/test-phoneready45.py` — FAIL-STATE rc2: script PRESENT 12488 B at prerun/turn/endprobe; `PHONEREADY45-AUDIT.md` ABSENT at prerun, PRESENT 14197 B at endprobe; `PHONE-READY.md` PRESENT 4724 B at endprobe; fail verbatim `BLOCKED phone/audit absent: phone=/home/signalss/galaxy-a71-win11arm/PHONE-READY.md audit=/home/signalss/galaxy-a71-win11arm/PHONEREADY45-AUDIT.md`; not retried.
- `scripts/test-hangsynth177.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `HANGSYNTH177-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-release219.py` — ABSENT-SKIP at turn: script ABSENT at prerun/turn, PRESENT 14756 B at endprobe (arrived after turn, not run this sweep); `RELEASE219-AUDIT.md` ABSENT at prerun, PRESENT 29094 B at endprobe.
- `scripts/test-assets246.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `ASSETS246-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-tmpimage256.py` — PASS rc0: script PRESENT 4236 B at prerun/turn/endprobe; `TMPIMAGE256-AUDIT.md` PRESENT 20888 B at prerun/endprobe; overall `PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 25 STALE_CANDIDATE_COUNT 0 1366644356`. Was ABSENT-SKIP in HEALTH236, now PRESENT PASS.
- `scripts/test-status190.py` — PASS rc0: script PRESENT 16628 B at prerun/turn/endprobe; `STATUS190-AUDIT.md` PRESENT 53133 B at prerun/endprobe; overall `RESULT PASS`. Was ABSENT-SKIP in HEALTH236, now PRESENT PASS.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe; overall `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name pre-existing 3673 B at endprobe, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS190 — in flight per brief, executed PASS here:
  `scripts/test-status190.py` PRESENT 16628 B at prerun/turn/endprobe; `STATUS190-AUDIT.md` PRESENT 53133 B at prerun/endprobe.
- RELEASE219 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-release219.py` ABSENT at prerun/turn, PRESENT 14756 B at endprobe; `RELEASE219-AUDIT.md` ABSENT at prerun, PRESENT 29094 B at endprobe.
- HANGSYNTH177 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth177.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH177-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS246 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets246.py` ABSENT at prerun/turn/endprobe; `ASSETS246-AUDIT.md` ABSENT at prerun/endprobe.
- TMPIMAGE256 — in flight per brief, executed PASS here:
  `scripts/test-tmpimage256.py` PRESENT 4236 B at prerun/turn/endprobe; `TMPIMAGE256-AUDIT.md` PRESENT 20888 B at prerun/endprobe.
- PHONEREADY45 — in flight per brief, executed FAIL-STATE rc2 here:
  `scripts/test-phoneready45.py` PRESENT 12488 B at prerun/turn/endprobe; `PHONEREADY45-AUDIT.md` ABSENT at prerun, PRESENT 14197 B at endprobe; `PHONE-READY.md` PRESENT 4724 B at endprobe.
- PUSH288 — in flight per brief, not in HEALTH237 list (push289/push290 listed ABSENT-SKIP):
  `PUSH288-AUDIT.md` PRESENT 4435 B at prerun/endprobe.

## Harness / seed / cleanup

- Harness: `scripts/test-health237.py` (stdlib only, token asserts on this audit; default validates `HEALTH237-AUDIT.md`, `<path>` validates that file instead).
- Seed: flipped count token in tmp copy must FAIL rc1; harness internal seed line `ok   seed: flipped count PASS: 6->5 rejected` (flips `PASS: 6` to `PASS: 5`, count token rejected). tmp audit FAIL rc1 expected via seed run (`logs/phase-health237-seed.log`).
- Post-cleanup PASS: `scripts/test-health237.py` PASS rc0 after tmp seed copy removed (`logs/phase-health237-test-test-health237.py.log`, `logs/phase-health237-cleanup.log`).
- Scratch `tmp/phase-health237/` removed at end; verify absent recorded in cleanup log.
- Delta vs HEALTH236: PASS5/FAIL0/ABSENT7 (HEALTH236) -> PASS6/FAIL-STATE1/ABSENT5 (HEALTH237); PASS5/FAIL-STATE0/ABSENT7-push289,push290,photorec43,release218,assets245,tmpimage256,status190; now PASS6/FAIL-STATE1/ABSENT5-push289,push290,hangsynth177,release219,assets246.
- Runner note: HEALTH237 harness seed flips `PASS: 6` -> `PASS: 5`; also quoted prior seed lines `ok   seed: flipped count PASS: 5->4 rejected`, `ok   seed: flipped count PASS: 6->5 rejected`, `ok   seed: flipped count PASS: 8->7 rejected`, `ok   seed: flipped count PASS: 7->6 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`.
