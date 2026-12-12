# HEALTH241-AUDIT — harness health snapshot #241 (health240, health239, push291, push292, shafix95, stockready49, hangsynth179, release223, assets251, tmpimage262, status193, safety1; 12 listed, 8 executed PASS listed, 0 executed FAIL listed, 4 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH241 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health241/`, removed at end).
Evidence: `logs/phase-health241-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried (0 this sweep, no retry).

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) pre-existing 3673 B at endprobe, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push291 ABSENT-SKIP at turn
(`logs/phase-health241-test-test-push291.py.log`), push292 ABSENT-SKIP at turn
(`logs/phase-health241-test-test-push292.py.log`), no remote-eq-HEAD lag failure line executed.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH241 in-flight state: brief states in-flight
STATUS193/RELEASE223/HANGSYNTH179/ASSETS251/TMPIMAGE262/STOCKREADY49/PUSH291
(HEALTH240 hangsynth178+status192 FAILs TRANSIENT-RACE per SHAFIX95 rc0 now; HEAD c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c; actual start governs).
SHAFIX95 live verdict quoted: `Verdict: TRANSIENT-RACE-STOP-no-edit`; live lines `ok  live hangsynth178 PASS-live rc=0 PASS=True`, `ok  live status192 PASS-live rc=0 PASS=True`.

## HEAD (start/end)

- HEAD start (headstart): `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5`
  (`logs/phase-health241-headstart.log`).
- HEAD prerun: `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5`.
- HEAD turns: 12 listed + substitute at `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` (HEAD-at-turn in each log; stable through sweep turns).
- HEAD endprobe: `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` (stable through sweep turns and endprobe).
- HEAD end: see `logs/phase-health241-seed.log`, `logs/phase-health241-cleanup.log`, `logs/phase-health241-test-test-health241.py.log` at audit write; actual end governs there. Endprobe HEAD quoted above `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5`.
- HEALTH240 HEAD start `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` → endprobe `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` (HEALTH240 PASS5 FAIL2 ABSENT5); brief HEALTH241 context HEAD `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` (actual start governs `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5`).
- HEALTH240 HEAD c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c→1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5 PASS5/FAIL2/ABSENT5
- Delta vs HEALTH240 (PASS5 FAIL2 ABSENT5): now PASS8/FAIL0/ABSENT4 — PASS +3, FAIL -2, ABSENT -1. health240 new executed PASS; hangsynth179 successor executed PASS (hangsynth178 FAIL in HEALTH240, now TRANSIENT-RACE per SHAFIX95 live rc0 quoted above); status193 successor executed PASS (status192 FAIL in HEALTH240, now TRANSIENT-RACE per SHAFIX95 live rc0); shafix95/stockready49/release223 replace shafix94/devsess46/release222 slots PASS/PASS/ABSENT-SKIP; push291/push292 still ABSENT-SKIP; assets251/tmpimage262 ABSENT-SKIP (assets249/tmpimage260 slots); health238 dropped from list (present at probe, not run).
- ABSENT-SKIP: 4 at turn — `scripts/test-push291.py`, `scripts/test-push292.py`, `scripts/test-assets251.py`, `scripts/test-tmpimage262.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health241-test-shafix71-substitute.log`).
  `scripts/test-health240.py` PRESENT 5079 B at prerun/turn/endprobe; `HEALTH240-AUDIT.md` PRESENT 15994 B at prerun/endprobe;
  `scripts/test-health239.py` PRESENT 4567 B at prerun/turn/endprobe; `HEALTH239-AUDIT.md` PRESENT 14786 B at prerun/endprobe;
  `scripts/test-push291.py` ABSENT at prerun/turn/endprobe; `PUSH291-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-push292.py` ABSENT at prerun/turn/endprobe; `PUSH292-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix95.py` PRESENT 4150 B at prerun/turn/endprobe; `SHAFIX95-AUDIT.md` PRESENT 3887 B at prerun/endprobe;
  `scripts/test-stockready49.py` PRESENT 9965 B at prerun/turn/endprobe; `STOCKREADY49-AUDIT.md` PRESENT 10540 B at prerun/endprobe;
  `scripts/test-hangsynth179.py` PRESENT 15514 B at prerun/turn/endprobe; `HANGSYNTH179-AUDIT.md` ABSENT (root) at prerun/endprobe;
  `scripts/test-release223.py` PRESENT 14355 B at prerun/turn/endprobe; `RELEASE223-AUDIT.md` PRESENT 29296 B at prerun/endprobe;
  `scripts/test-assets251.py` ABSENT at prerun/turn/endprobe; `ASSETS251-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-tmpimage262.py` ABSENT at prerun/turn/endprobe; `TMPIMAGE262-AUDIT.md` PRESENT 20143 B at prerun/endprobe;
  `scripts/test-status193.py` PRESENT 17038 B at prerun/turn/endprobe; `STATUS193-AUDIT.md` PRESENT 59005 B at prerun/endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/turn/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe;
  `scripts/test-shafix71.py` PRESENT 2853 B at prerun/turn/endprobe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe.

## Results (13 table rows: 12 listed, 4 ABSENT-SKIP at turn, 1 substitute extra; 8 executed listed runs PASS + 0 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health240.py | 0 | (none) | logs/phase-health241-test-test-health240.py.log |
 | scripts/test-health239.py | 0 | (none) | logs/phase-health241-test-test-health239.py.log |
 | scripts/test-push291.py | ABSENT-SKIP | (none) | logs/phase-health241-test-test-push291.py.log |
 | scripts/test-push292.py | ABSENT-SKIP | (none) | logs/phase-health241-test-test-push292.py.log |
 | scripts/test-shafix95.py | 0 | (none) | logs/phase-health241-test-test-shafix95.py.log |
 | scripts/test-stockready49.py | 0 | (none) | logs/phase-health241-test-test-stockready49.py.log |
 | scripts/test-hangsynth179.py | 0 | (none) | logs/phase-health241-test-test-hangsynth179.py.log |
 | scripts/test-release223.py | 0 | (none) | logs/phase-health241-test-test-release223.py.log |
 | scripts/test-assets251.py | ABSENT-SKIP | (none) | logs/phase-health241-test-test-assets251.py.log |
 | scripts/test-tmpimage262.py | ABSENT-SKIP | (none) | logs/phase-health241-test-test-tmpimage262.py.log |
 | scripts/test-status193.py | 0 | (none) | logs/phase-health241-test-test-status193.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health241-test-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health241-test-shafix71-substitute.log |

Per-log overall lines: health240 `PASS`;
health239 `PASS`;
push291 `ABSENT-SKIP scripts/test-push291.py absent at turn`;
push292 `ABSENT-SKIP scripts/test-push292.py absent at turn`;
shafix95 `PASS`;
stockready49 `PASS`;
hangsynth179 `RESULT PASS`;
release223 `RESULT PASS`;
assets251 `ABSENT-SKIP scripts/test-assets251.py absent at turn`;
tmpimage262 `ABSENT-SKIP scripts/test-tmpimage262.py absent at turn`;
status193 `RESULT PASS`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push291/push292 ABSENT-SKIP at turn, no remote-eq-HEAD lag failure line executed (TRANSIENT-RACE count 0).

FAIL classification:

- FAIL-STATE: 0 — none executed FAIL this sweep.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push291/push292 ABSENT-SKIP at turn).
- ENV: 0 (no rc 124/timeout), one logged executed run each, FAIL not retried (0).
- ABSENT: 4 — `scripts/test-push291.py`, `scripts/test-push292.py`, `scripts/test-assets251.py`, `scripts/test-tmpimage262.py` absent at turn.
- PASS: 8 — `scripts/test-health240.py`, `scripts/test-health239.py`, `scripts/test-shafix95.py`, `scripts/test-stockready49.py`, `scripts/test-hangsynth179.py`, `scripts/test-release223.py`, `scripts/test-status193.py`, `scripts/test-safety1.py`.
- TOTAL: 13 — 12 listed + 1 substitute extra (`scripts/test-shafix71.py`).
- FAIL harnesses (0): (none)
- FAIL-STATE harnesses (0): (none)
- TRANSIENT-RACE harnesses (0): (none)
- ABSENT harnesses (4): scripts/test-push291.py, scripts/test-push292.py, scripts/test-assets251.py, scripts/test-tmpimage262.py
- PASS harnesses (8): scripts/test-health240.py, scripts/test-health239.py, scripts/test-shafix95.py, scripts/test-stockready49.py, scripts/test-hangsynth179.py, scripts/test-release223.py, scripts/test-status193.py, scripts/test-safety1.py
- `scripts/test-health240.py` — PASS rc0: script PRESENT 5079 B; `HEALTH240-AUDIT.md` PRESENT 15994 B; `PASS`; seed line `ok   seed: flipped count PASS: 5->4 rejected`.
- `scripts/test-health239.py` — PASS rc0: script PRESENT 4567 B; `HEALTH239-AUDIT.md` PRESENT 14786 B; `PASS`; seed line `ok   seed: flipped count PASS: 9->8 rejected`.
- `scripts/test-push291.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH291-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-push292.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH292-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix95.py` — PASS rc0: script PRESENT 4150 B; `SHAFIX95-AUDIT.md` PRESENT 3887 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live lines `ok  live hangsynth178 PASS-live rc=0 PASS=True`, `ok  live status192 PASS-live rc=0 PASS=True`; overall tokens `RESULT PASS`, `Verdict: TRANSIENT-RACE-STOP-no-edit`. Prior HEALTH240 fail lines quoted by shafix95/health240: `RESULT FAIL: 9 checks failed`; `FAIL MISSING token: b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a`; `FAIL MISSING token: out/Mu-a71-boot12-fd12.img`; `FAIL MISSING token: MemoryProtectionSupport.c(529)`; `FAIL MISSING token: Gcd.c(2791)`; `RESULT FAIL (3 fails)`; `FAIL audit token missing: 'scripts/test-phoneready45.py'`; `FAIL audit token missing: 'scripts/test-push287.py'`; `FAIL audit token missing: 'scripts/test-tmpimage258.py'`.
- `scripts/test-stockready49.py` — PASS rc0: script PRESENT 9965 B; `STOCKREADY49-AUDIT.md` PRESENT 10540 B; overall `PASS`; seed line `ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected`.
- `scripts/test-hangsynth179.py` — PASS rc0: script PRESENT 15514 B at prerun/turn/endprobe; root `HANGSYNTH179-AUDIT.md` ABSENT at prerun/endprobe; overall `RESULT PASS`.
- `scripts/test-release223.py` — PASS rc0: script PRESENT 14355 B at prerun/turn/endprobe; `RELEASE223-AUDIT.md` PRESENT 29296 B at prerun/endprobe; overall `RESULT PASS`.
- `scripts/test-assets251.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `ASSETS251-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-tmpimage262.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `TMPIMAGE262-AUDIT.md` PRESENT 20143 B at prerun/endprobe.
- `scripts/test-status193.py` — PASS rc0: script PRESENT 17038 B at prerun/turn/endprobe; `STATUS193-AUDIT.md` PRESENT 59005 B at prerun/endprobe; overall `RESULT PASS`.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe; overall `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name pre-existing 3673 B at endprobe, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS193 — in flight per brief, executed PASS here:
  `scripts/test-status193.py` PRESENT 17038 B at prerun/turn/endprobe; `STATUS193-AUDIT.md` PRESENT 59005 B at prerun/endprobe.
- RELEASE223 — in flight per brief, executed PASS here:
  `scripts/test-release223.py` PRESENT 14355 B at prerun/turn/endprobe; `RELEASE223-AUDIT.md` PRESENT 29296 B at prerun/endprobe.
- HANGSYNTH179 — in flight per brief, executed PASS here:
  `scripts/test-hangsynth179.py` PRESENT 15514 B at prerun/turn/endprobe; root `HANGSYNTH179-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS251 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets251.py` ABSENT at prerun/turn/endprobe; `ASSETS251-AUDIT.md` ABSENT at prerun/endprobe.
- TMPIMAGE262 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-tmpimage262.py` ABSENT at prerun/turn/endprobe; `TMPIMAGE262-AUDIT.md` PRESENT 20143 B at prerun/endprobe.
- STOCKREADY49 — in flight per brief, executed PASS here:
  `scripts/test-stockready49.py` PRESENT 9965 B at prerun/turn/endprobe; `STOCKREADY49-AUDIT.md` PRESENT 10540 B at prerun/endprobe.
- PUSH291 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push291.py` ABSENT at prerun/turn/endprobe; `PUSH291-AUDIT.md` ABSENT at prerun/endprobe.
- PUSH292 — listed here ABSENT-SKIP (still absent):
  `scripts/test-push292.py` ABSENT at prerun/turn/endprobe; `PUSH292-AUDIT.md` ABSENT at prerun/endprobe.

## Harness / seed / cleanup

- Harness: `scripts/test-health241.py` (stdlib only, token asserts on this audit; default validates `HEALTH241-AUDIT.md`, `<path>` validates that file instead).
- Seed: flipped count token in tmp copy must FAIL rc1; harness internal seed line `ok   seed: flipped count PASS: 8->7 rejected` (flips `PASS: 8` to `PASS: 7`, count token rejected). tmp audit FAIL rc1 expected via seed run (`logs/phase-health241-seed.log`).
- Post-cleanup PASS: `scripts/test-health241.py` PASS rc0 after tmp seed copy removed (`logs/phase-health241-test-test-health241.py.log`, `logs/phase-health241-cleanup.log`).
- Scratch `tmp/phase-health241/` removed at end; verify absent recorded in cleanup log.
- Delta vs HEALTH240: PASS5/FAIL2/ABSENT5 (HEALTH240) -> PASS8/FAIL0/ABSENT4 (HEALTH241); PASS5 FAIL2 ABSENT5; now PASS8 FAIL0 ABSENT4. Compact: PASS8/FAIL0/ABSENT4-push291,push292,assets251,tmpimage262; prior compact PASS5/FAIL2/ABSENT5-push291,push292,release222,assets249,tmpimage260.
- Runner note: HEALTH241 harness seed flips `PASS: 8` -> `PASS: 7`; also quoted prior seed lines `ok   seed: flipped count PASS: 5->4 rejected`, `ok   seed: flipped count PASS: 9->8 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`, `ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected`.
