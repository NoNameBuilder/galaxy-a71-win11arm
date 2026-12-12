# HEALTH235-AUDIT — harness health snapshot #235 (health234, health233, push288, push289, shafix93, devsess45, hangsynth176, release217, assets244, tmpimage255, status190, safety1; 12 listed, 6 executed PASS listed, 0 executed FAIL listed, 6 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH235 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health235/`, removed at end).
Evidence: `logs/phase-health235-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried (0 this sweep, no retry).

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) pre-existing 3673 B at endprobe, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push288 ABSENT-SKIP at turn
(`logs/phase-health235-test-push288.py.log`), push289 ABSENT-SKIP at turn
(`logs/phase-health235-test-push289.py.log`), no remote-eq-HEAD line executed there.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH235 in-flight state: brief states in-flight
STATUS190/RELEASE217/HANGSYNTH176/ASSETS244/TMPIMAGE255/DEVSESS45/PUSH288
(HEALTH234 PASS8/ABSENT4 HEAD 168450908fcc009dd38e9354535186e448ae90c5→02b8b911b30f575552769d24127ce2cc0b00c618; actual start governs).

## HEAD (start/end)

- HEAD start (headstart): `02b8b911b30f575552769d24127ce2cc0b00c618`
  (`logs/phase-health235-headstart.log`).
- HEAD prerun: `02b8b911b30f575552769d24127ce2cc0b00c618`.
- HEAD turns: 12 listed + substitute at `02b8b911b30f575552769d24127ce2cc0b00c618` (HEAD-at-turn in each log; stable through sweep turns).
- HEAD endprobe: `02b8b911b30f575552769d24127ce2cc0b00c618` (stable through sweep turns and endprobe).
- HEAD end: see `logs/phase-health235-seed.log`, `logs/phase-health235-cleanup.log`, `logs/phase-health235-test-health235.py.log` at audit write; actual end governs there. Endprobe HEAD quoted above `02b8b911b30f575552769d24127ce2cc0b00c618`.
- HEALTH234 HEAD start `168450908fcc009dd38e9354535186e448ae90c5` → end `02b8b911b30f575552769d24127ce2cc0b00c618` (HEALTH234 PASS8/FAIL0/ABSENT4-push287,push288,hangsynth175,release217); brief HEALTH235 context HEAD `168450908fcc009dd38e9354535186e448ae90c5`→`02b8b911b30f575552769d24127ce2cc0b00c618` (actual start governs `02b8b911b30f575552769d24127ce2cc0b00c618`).
- Delta vs HEALTH234 (PASS8 FAIL0 ABSENT4): now PASS6/FAIL-STATE0/ABSENT6 — PASS -2, FAIL-STATE +0, ABSENT +2. New-list release217+devsess45 PASS rc0 (release217 was ABSENT-SKIP in HEALTH234, now PRESENT 14820 B); push289/hangsynth176/assets244/tmpimage255/status190 ABSENT-SKIP at turn (new-list absences), push288 still ABSENT-SKIP.
- ABSENT-SKIP: 6 at turn — `scripts/test-push288.py`, `scripts/test-push289.py`, `scripts/test-hangsynth176.py`, `scripts/test-assets244.py`, `scripts/test-tmpimage255.py`, `scripts/test-status190.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health235-test-shafix71-substitute.log`).
  `scripts/test-health234.py` PRESENT 4681 B at prerun/turn/endprobe; `HEALTH234-AUDIT.md` PRESENT 15196 B at prerun/endprobe;
  `scripts/test-health233.py` PRESENT 4499 B at prerun/turn/endprobe; `HEALTH233-AUDIT.md` PRESENT 15394 B at prerun/endprobe;
  `scripts/test-push288.py` ABSENT at prerun/turn/endprobe; `PUSH288-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-push289.py` ABSENT at prerun/turn/endprobe; `PUSH289-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix93.py` PRESENT 4010 B at prerun/turn/endprobe; `SHAFIX93-AUDIT.md` PRESENT 3430 B at prerun/endprobe;
  `scripts/test-devsess45.py` PRESENT 6775 B at prerun/turn/endprobe; `DEVSESS45-AUDIT.md` PRESENT 19504 B at prerun/endprobe;
  `scripts/test-hangsynth176.py` ABSENT at prerun/turn/endprobe; root `HANGSYNTH176-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-release217.py` PRESENT 14820 B at prerun/turn/endprobe; `RELEASE217-AUDIT.md` PRESENT 29829 B at prerun/endprobe;
  `scripts/test-assets244.py` ABSENT at prerun/turn/endprobe; `ASSETS244-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-tmpimage255.py` ABSENT at prerun/turn/endprobe; `TMPIMAGE255-AUDIT.md` PRESENT 20737 B at prerun/endprobe;
  `scripts/test-status190.py` ABSENT at prerun/turn/endprobe; `STATUS190-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/turn/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe;
  `scripts/test-shafix71.py` PRESENT 2853 B at prerun/turn/endprobe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe.

## Results (13 table rows: 12 listed, 6 ABSENT-SKIP at turn, 1 substitute extra; 6 executed listed runs PASS + 0 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health234.py | 0 | (none) | logs/phase-health235-test-health234.py.log |
 | scripts/test-health233.py | 0 | (none) | logs/phase-health235-test-health233.py.log |
 | scripts/test-push288.py | ABSENT-SKIP | (none) | logs/phase-health235-test-push288.py.log |
 | scripts/test-push289.py | ABSENT-SKIP | (none) | logs/phase-health235-test-push289.py.log |
 | scripts/test-shafix93.py | 0 | (none) | logs/phase-health235-test-shafix93.py.log |
 | scripts/test-devsess45.py | 0 | (none) | logs/phase-health235-test-devsess45.py.log |
 | scripts/test-hangsynth176.py | ABSENT-SKIP | (none) | logs/phase-health235-test-hangsynth176.py.log |
 | scripts/test-release217.py | 0 | (none) | logs/phase-health235-test-release217.py.log |
 | scripts/test-assets244.py | ABSENT-SKIP | (none) | logs/phase-health235-test-assets244.py.log |
 | scripts/test-tmpimage255.py | ABSENT-SKIP | (none) | logs/phase-health235-test-tmpimage255.py.log |
 | scripts/test-status190.py | ABSENT-SKIP | (none) | logs/phase-health235-test-status190.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health235-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health235-test-shafix71-substitute.log |

Per-log overall lines: health234 `PASS`;
health233 `PASS`;
push288 `ABSENT-SKIP scripts/test-push288.py absent at turn`;
push289 `ABSENT-SKIP scripts/test-push289.py absent at turn`;
shafix93 `PASS`;
devsess45 `RESULT PASS: 0 failure(s), 95 checks`;
hangsynth176 `ABSENT-SKIP scripts/test-hangsynth176.py absent at turn`;
release217 `RESULT PASS`;
assets244 `ABSENT-SKIP scripts/test-assets244.py absent at turn`;
tmpimage255 `ABSENT-SKIP scripts/test-tmpimage255.py absent at turn`;
status190 `ABSENT-SKIP scripts/test-status190.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push288/push289 ABSENT-SKIP at turn, no remote-eq-HEAD lag failure line executed (TRANSIENT-RACE count 0).

FAIL classification:

- FAIL-STATE: 0 — (none).
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push288/push289 ABSENT-SKIP at turn).
- ENV: 0 (no rc 124/timeout), one logged executed run each, FAIL not retried (0).
- ABSENT: 6 — `scripts/test-push288.py`, `scripts/test-push289.py`, `scripts/test-hangsynth176.py`, `scripts/test-assets244.py`, `scripts/test-tmpimage255.py`, `scripts/test-status190.py` absent at turn.
- PASS: 6 — `scripts/test-health234.py`, `scripts/test-health233.py`, `scripts/test-shafix93.py`, `scripts/test-devsess45.py`, `scripts/test-release217.py`, `scripts/test-safety1.py`.
- TOTAL: 13 — 12 listed + 1 substitute extra (`scripts/test-shafix71.py`).
- FAIL harnesses (0): (none)
- FAIL-STATE harnesses (0): (none)
- TRANSIENT-RACE harnesses (0): (none)
- ABSENT harnesses (6): scripts/test-push288.py, scripts/test-push289.py, scripts/test-hangsynth176.py, scripts/test-assets244.py, scripts/test-tmpimage255.py, scripts/test-status190.py
- PASS harnesses (6): scripts/test-health234.py, scripts/test-health233.py, scripts/test-shafix93.py, scripts/test-devsess45.py, scripts/test-release217.py, scripts/test-safety1.py
- `scripts/test-health234.py` — PASS rc0: script PRESENT 4681 B; `HEALTH234-AUDIT.md` PRESENT 15196 B; `PASS`; seed line `ok   seed: flipped count PASS: 8->7 rejected`.
- `scripts/test-health233.py` — PASS rc0: script PRESENT 4499 B; `HEALTH233-AUDIT.md` PRESENT 15394 B; `PASS`; seed line `ok   seed: flipped count PASS: 6->5 rejected`.
- `scripts/test-push288.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH288-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-push289.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH289-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix93.py` — PASS rc0: script PRESENT 4010 B; `SHAFIX93-AUDIT.md` PRESENT 3430 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live lines `ok  live hangsynth174 PASS-live rc=0 PASS=True`, `ok  live assets242 PASS-live rc=0 PASS=True`; verdict verbatim `Verdict: TRANSIENT-RACE-STOP-no-edit`. Prior HEALTH233/HEALTH234 fail lines quoted by shafix93: `RESULT FAIL: 1 checks failed`; `FAIL MISSING token: e49d1e39c00f724de7ab3d487144a3ec11a6e409`; `RESULT FAIL missing=['7317450752', '7317426176', '7317405696', '36814.128/42229.128/36828.128', '36814.006/42229.006/36828.006']`.
- `scripts/test-devsess45.py` — PASS rc0: script PRESENT 6775 B; `DEVSESS45-AUDIT.md` PRESENT 19504 B; overall `RESULT PASS: 0 failure(s), 95 checks`.
- `scripts/test-hangsynth176.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; root `HANGSYNTH176-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-release217.py` — PASS rc0: script PRESENT 14820 B; `RELEASE217-AUDIT.md` PRESENT 29829 B at prerun/endprobe; overall `RESULT PASS`. Was ABSENT-SKIP in HEALTH234, now PRESENT PASS.
- `scripts/test-assets244.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `ASSETS244-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-tmpimage255.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `TMPIMAGE255-AUDIT.md` PRESENT 20737 B at prerun/endprobe.
- `scripts/test-status190.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `STATUS190-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe; overall `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name pre-existing 3673 B at endprobe, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS190 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status190.py` ABSENT at prerun/turn/endprobe; `STATUS190-AUDIT.md` ABSENT at prerun/endprobe.
- RELEASE217 — in flight per brief, executed PASS here:
  `scripts/test-release217.py` PRESENT 14820 B at prerun/turn/endprobe; `RELEASE217-AUDIT.md` PRESENT 29829 B at prerun/endprobe.
- HANGSYNTH176 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth176.py` ABSENT at prerun/turn/endprobe; root `HANGSYNTH176-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS244 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets244.py` ABSENT at prerun/turn/endprobe; `ASSETS244-AUDIT.md` ABSENT at prerun/endprobe.
- TMPIMAGE255 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-tmpimage255.py` ABSENT at prerun/turn/endprobe; `TMPIMAGE255-AUDIT.md` PRESENT 20737 B at prerun/endprobe.
- DEVSESS45 — in flight per brief, executed PASS here:
  `scripts/test-devsess45.py` PRESENT 6775 B at prerun/turn/endprobe; `DEVSESS45-AUDIT.md` PRESENT 19504 B at prerun/endprobe.
- PUSH288 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push288.py` ABSENT at prerun/turn/endprobe; `PUSH288-AUDIT.md` ABSENT at prerun/endprobe.

## Harness / seed / cleanup

- Harness: `scripts/test-health235.py` (stdlib only, token asserts on this audit; default validates `HEALTH235-AUDIT.md`, `<path>` validates that file instead).
- Seed: flipped count token in tmp copy must FAIL rc1; harness internal seed line `ok   seed: flipped count PASS: 6->5 rejected` (flips `PASS: 6` to `PASS: 5`, count token rejected). tmp audit FAIL rc1 expected via seed run (`logs/phase-health235-seed.log`).
- Post-cleanup PASS: `scripts/test-health235.py` PASS rc0 after tmp seed copy removed (`logs/phase-health235-test-health235.py.log`, `logs/phase-health235-cleanup.log`).
- Scratch `tmp/phase-health235/` removed at end; verify absent recorded in cleanup log.
- Delta vs HEALTH234: PASS8/FAIL0/ABSENT4 (HEALTH234) -> PASS6/FAIL-STATE0/ABSENT6 (HEALTH235); PASS8/FAIL-STATE0/ABSENT4-push287,push288,hangsynth175,release217; now PASS6/FAIL-STATE0/ABSENT6-push288,push289,hangsynth176,assets244,tmpimage255,status190.
- Runner note: HEALTH235 harness seed flips `PASS: 6` -> `PASS: 5`; also quoted prior seed lines `ok   seed: flipped count PASS: 8->7 rejected`, `ok   seed: flipped count PASS: 6->5 rejected`, `ok   seed: flipped count PASS: 7->6 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`.
