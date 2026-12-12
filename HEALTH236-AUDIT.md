# HEALTH236-AUDIT — harness health snapshot #236 (health235, health234, push289, push290, shafix93, photorec43, hangsynth176, release218, assets245, tmpimage256, status190, safety1; 12 listed, 5 executed PASS listed, 0 executed FAIL listed, 7 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH236 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health236/`, removed at end).
Evidence: `logs/phase-health236-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried (0 this sweep, no retry).

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) pre-existing 3673 B at endprobe, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push289 ABSENT-SKIP at turn
(`logs/phase-health236-test-test-push289.py.log`), push290 ABSENT-SKIP at turn
(`logs/phase-health236-test-test-push290.py.log`), no remote-eq-HEAD line executed there.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH236 in-flight state: brief states in-flight
STATUS190/RELEASE218/HANGSYNTH176/ASSETS245/TMPIMAGE256/PHOTOREC43/PUSH288
(HEALTH235 PASS6/ABSENT6 HEAD 02b8b911b30f575552769d24127ce2cc0b00c618 stable; actual start governs).

## HEAD (start/end)

- HEAD start (headstart): `02b8b911b30f575552769d24127ce2cc0b00c618`
  (`logs/phase-health236-headstart.log`).
- HEAD prerun: `02b8b911b30f575552769d24127ce2cc0b00c618`.
- HEAD turns: 12 listed + substitute at `90108f5aabf8acbd276bb27956e3c9510a58f085` (HEAD-at-turn in each log; HEAD moved between prerun and first turn, stable through sweep turns).
- HEAD endprobe: `90108f5aabf8acbd276bb27956e3c9510a58f085` (stable through sweep turns and endprobe).
- HEAD end: see `logs/phase-health236-seed.log`, `logs/phase-health236-cleanup.log`, `logs/phase-health236-test-test-health236.py.log` at audit write; actual end governs there. Endprobe HEAD quoted above `90108f5aabf8acbd276bb27956e3c9510a58f085`.
- HEALTH235 HEAD start `02b8b911b30f575552769d24127ce2cc0b00c618` → end `02b8b911b30f575552769d24127ce2cc0b00c618` (HEALTH235 PASS6/FAIL0/ABSENT6-push288,push289,hangsynth176,assets244,tmpimage255,status190); brief HEALTH236 context HEAD `02b8b911b30f575552769d24127ce2cc0b00c618` stable PASS6/ABSENT6 (actual start governs `02b8b911b30f575552769d24127ce2cc0b00c618`).
- Delta vs HEALTH235 (PASS6 FAIL0 ABSENT6): now PASS5/FAIL-STATE0/ABSENT7 — PASS -1, FAIL-STATE +0, ABSENT +1. hangsynth176 now PRESENT PASS rc0 (was ABSENT-SKIP in HEALTH235); push290/photorec43/release218/assets245/tmpimage256 ABSENT-SKIP at turn (new-list absences), push289/status190 still ABSENT-SKIP at turn (status190 script arrived after its turn, PRESENT at endprobe).
- ABSENT-SKIP: 7 at turn — `scripts/test-push289.py`, `scripts/test-push290.py`, `scripts/test-photorec43.py`, `scripts/test-release218.py`, `scripts/test-assets245.py`, `scripts/test-tmpimage256.py`, `scripts/test-status190.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health236-test-shafix71-substitute.log`).
  `scripts/test-health235.py` PRESENT 4473 B at prerun/turn/endprobe; `HEALTH235-AUDIT.md` PRESENT 14180 B at prerun/endprobe;
  `scripts/test-health234.py` PRESENT 4681 B at prerun/turn/endprobe; `HEALTH234-AUDIT.md` PRESENT 15196 B at prerun/endprobe;
  `scripts/test-push289.py` ABSENT at prerun/turn/endprobe; `PUSH289-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-push290.py` ABSENT at prerun/turn/endprobe; `PUSH290-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix93.py` PRESENT 4010 B at prerun/turn/endprobe; `SHAFIX93-AUDIT.md` PRESENT 3430 B at prerun/endprobe;
  `scripts/test-photorec43.py` ABSENT at prerun/turn/endprobe; `PHOTOREC43-AUDIT.md` PRESENT 12687 B at endprobe (ABSENT at prerun);
  `scripts/test-hangsynth176.py` PRESENT 11663 B at prerun/turn/endprobe; root `HANGSYNTH176-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-release218.py` ABSENT at prerun/turn/endprobe; `RELEASE218-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-assets245.py` ABSENT at prerun/turn/endprobe; `ASSETS245-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-tmpimage256.py` ABSENT at prerun/turn/endprobe; `TMPIMAGE256-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-status190.py` ABSENT at prerun/turn, PRESENT 16628 B at endprobe; `STATUS190-AUDIT.md` PRESENT 52859 B at prerun/endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/turn/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe;
  `scripts/test-shafix71.py` PRESENT 2853 B at prerun/turn/endprobe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe.

## Results (13 table rows: 12 listed, 7 ABSENT-SKIP at turn, 1 substitute extra; 5 executed listed runs PASS + 0 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health235.py | 0 | (none) | logs/phase-health236-test-test-health235.py.log |
 | scripts/test-health234.py | 0 | (none) | logs/phase-health236-test-test-health234.py.log |
 | scripts/test-push289.py | ABSENT-SKIP | (none) | logs/phase-health236-test-test-push289.py.log |
 | scripts/test-push290.py | ABSENT-SKIP | (none) | logs/phase-health236-test-test-push290.py.log |
 | scripts/test-shafix93.py | 0 | (none) | logs/phase-health236-test-test-shafix93.py.log |
 | scripts/test-photorec43.py | ABSENT-SKIP | (none) | logs/phase-health236-test-test-photorec43.py.log |
 | scripts/test-hangsynth176.py | 0 | (none) | logs/phase-health236-test-test-hangsynth176.py.log |
 | scripts/test-release218.py | ABSENT-SKIP | (none) | logs/phase-health236-test-test-release218.py.log |
 | scripts/test-assets245.py | ABSENT-SKIP | (none) | logs/phase-health236-test-test-assets245.py.log |
 | scripts/test-tmpimage256.py | ABSENT-SKIP | (none) | logs/phase-health236-test-test-tmpimage256.py.log |
 | scripts/test-status190.py | ABSENT-SKIP | (none) | logs/phase-health236-test-test-status190.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health236-test-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health236-test-shafix71-substitute.log |

Per-log overall lines: health235 `PASS`;
health234 `PASS`;
push289 `ABSENT-SKIP scripts/test-push289.py absent at turn`;
push290 `ABSENT-SKIP scripts/test-push290.py absent at turn`;
shafix93 `PASS`;
photorec43 `ABSENT-SKIP scripts/test-photorec43.py absent at turn`;
hangsynth176 `RESULT PASS`;
release218 `ABSENT-SKIP scripts/test-release218.py absent at turn`;
assets245 `ABSENT-SKIP scripts/test-assets245.py absent at turn`;
tmpimage256 `ABSENT-SKIP scripts/test-tmpimage256.py absent at turn`;
status190 `ABSENT-SKIP scripts/test-status190.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push289/push290 ABSENT-SKIP at turn, no remote-eq-HEAD lag failure line executed (TRANSIENT-RACE count 0).

FAIL classification:

- FAIL-STATE: 0 — (none).
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push289/push290 ABSENT-SKIP at turn).
- ENV: 0 (no rc 124/timeout), one logged executed run each, FAIL not retried (0).
- ABSENT: 7 — `scripts/test-push289.py`, `scripts/test-push290.py`, `scripts/test-photorec43.py`, `scripts/test-release218.py`, `scripts/test-assets245.py`, `scripts/test-tmpimage256.py`, `scripts/test-status190.py` absent at turn.
- PASS: 5 — `scripts/test-health235.py`, `scripts/test-health234.py`, `scripts/test-shafix93.py`, `scripts/test-hangsynth176.py`, `scripts/test-safety1.py`.
- TOTAL: 13 — 12 listed + 1 substitute extra (`scripts/test-shafix71.py`).
- FAIL harnesses (0): (none)
- FAIL-STATE harnesses (0): (none)
- TRANSIENT-RACE harnesses (0): (none)
- ABSENT harnesses (7): scripts/test-push289.py, scripts/test-push290.py, scripts/test-photorec43.py, scripts/test-release218.py, scripts/test-assets245.py, scripts/test-tmpimage256.py, scripts/test-status190.py
- PASS harnesses (5): scripts/test-health235.py, scripts/test-health234.py, scripts/test-shafix93.py, scripts/test-hangsynth176.py, scripts/test-safety1.py
- `scripts/test-health235.py` — PASS rc0: script PRESENT 4473 B; `HEALTH235-AUDIT.md` PRESENT 14180 B; `PASS`; seed line `ok   seed: flipped count PASS: 6->5 rejected`.
- `scripts/test-health234.py` — PASS rc0: script PRESENT 4681 B; `HEALTH234-AUDIT.md` PRESENT 15196 B; `PASS`; seed line `ok   seed: flipped count PASS: 8->7 rejected`.
- `scripts/test-push289.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH289-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-push290.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH290-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix93.py` — PASS rc0: script PRESENT 4010 B; `SHAFIX93-AUDIT.md` PRESENT 3430 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live lines `ok  live hangsynth174 PASS-live rc=0 PASS=True`, `ok  live assets242 PASS-live rc=0 PASS=True`; verdict verbatim `Verdict: TRANSIENT-RACE-STOP-no-edit`. Prior HEALTH233/HEALTH234 fail lines quoted by shafix93: `RESULT FAIL: 1 checks failed`; `FAIL MISSING token: e49d1e39c00f724de7ab3d487144a3ec11a6e409`; `RESULT FAIL missing=['7317450752', '7317426176', '7317405696', '36814.128/42229.128/36828.128', '36814.006/42229.006/36828.006']`.
- `scripts/test-photorec43.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PHOTOREC43-AUDIT.md` PRESENT 12687 B at endprobe (ABSENT at prerun).
- `scripts/test-hangsynth176.py` — PASS rc0: script PRESENT 11663 B at prerun/turn/endprobe; root `HANGSYNTH176-AUDIT.md` ABSENT at prerun/endprobe; overall `RESULT PASS`; live line `snapshot-or-absent PRESENT: RELEASE217-AUDIT.md (snapshot §0 only, never folded)`. Was ABSENT-SKIP in HEALTH235, now PRESENT PASS.
- `scripts/test-release218.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `RELEASE218-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-assets245.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `ASSETS245-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-tmpimage256.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `TMPIMAGE256-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-status190.py` — ABSENT-SKIP at turn: script ABSENT at prerun/turn, PRESENT 16628 B at endprobe (arrived after turn, not run this sweep); `STATUS190-AUDIT.md` PRESENT 52859 B at prerun/endprobe.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe; overall `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name pre-existing 3673 B at endprobe, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS190 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-status190.py` ABSENT at prerun/turn, PRESENT 16628 B at endprobe; `STATUS190-AUDIT.md` PRESENT 52859 B at prerun/endprobe.
- RELEASE218 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-release218.py` ABSENT at prerun/turn/endprobe; `RELEASE218-AUDIT.md` ABSENT at prerun/endprobe.
- HANGSYNTH176 — in flight per brief, executed PASS here:
  `scripts/test-hangsynth176.py` PRESENT 11663 B at prerun/turn/endprobe; root `HANGSYNTH176-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS245 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets245.py` ABSENT at prerun/turn/endprobe; `ASSETS245-AUDIT.md` ABSENT at prerun/endprobe.
- TMPIMAGE256 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-tmpimage256.py` ABSENT at prerun/turn/endprobe; `TMPIMAGE256-AUDIT.md` ABSENT at prerun/endprobe.
- PHOTOREC43 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-photorec43.py` ABSENT at prerun/turn/endprobe; `PHOTOREC43-AUDIT.md` PRESENT 12687 B at endprobe (ABSENT at prerun).
- PUSH288 — in flight per brief, not in HEALTH236 list (push289/push290 listed ABSENT-SKIP):
  `PUSH288-AUDIT.md` ABSENT at prerun/endprobe.

## Harness / seed / cleanup

- Harness: `scripts/test-health236.py` (stdlib only, token asserts on this audit; default validates `HEALTH236-AUDIT.md`, `<path>` validates that file instead).
- Seed: flipped count token in tmp copy must FAIL rc1; harness internal seed line `ok   seed: flipped count PASS: 5->4 rejected` (flips `PASS: 5` to `PASS: 4`, count token rejected). tmp audit FAIL rc1 expected via seed run (`logs/phase-health236-seed.log`).
- Post-cleanup PASS: `scripts/test-health236.py` PASS rc0 after tmp seed copy removed (`logs/phase-health236-test-test-health236.py.log`, `logs/phase-health236-cleanup.log`).
- Scratch `tmp/phase-health236/` removed at end; verify absent recorded in cleanup log.
- Delta vs HEALTH235: PASS6/FAIL0/ABSENT6 (HEALTH235) -> PASS5/FAIL-STATE0/ABSENT7 (HEALTH236); PASS6/FAIL-STATE0/ABSENT6-push288,push289,hangsynth176,assets244,tmpimage255,status190; now PASS5/FAIL-STATE0/ABSENT7-push289,push290,photorec43,release218,assets245,tmpimage256,status190.
- Runner note: HEALTH236 harness seed flips `PASS: 5` -> `PASS: 4`; also quoted prior seed lines `ok   seed: flipped count PASS: 6->5 rejected`, `ok   seed: flipped count PASS: 8->7 rejected`, `ok   seed: flipped count PASS: 7->6 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`.
