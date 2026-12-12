# HEALTH240-AUDIT — harness health snapshot #240 (health239, health238, push291, push292, shafix94, devsess46, hangsynth178, release222, assets249, tmpimage260, status192, safety1; 12 listed, 5 executed PASS listed, 2 executed FAIL listed, 5 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH240 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health240/`, removed at end).
Evidence: `logs/phase-health240-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried (2 this sweep, no retry).

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) pre-existing 3673 B at endprobe, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push291 ABSENT-SKIP at turn
(`logs/phase-health240-test-test-push291.py.log`), push292 ABSENT-SKIP at turn
(`logs/phase-health240-test-test-push292.py.log`), no remote-eq-HEAD lag failure line executed.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH240 in-flight state: brief states in-flight
STATUS192/RELEASE222/HANGSYNTH178/ASSETS249/TMPIMAGE260/DEVSESS46/PUSH290
(HEALTH239 HEAD efb36023→c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c PASS9/ABSENT3; actual start governs).

## HEAD (start/end)

- HEAD start (headstart): `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c`
  (`logs/phase-health240-headstart.log`).
- HEAD prerun: `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c`.
- HEAD turns: 12 listed + substitute at `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` (HEAD-at-turn in each log; stable through sweep turns).
- HEAD endprobe: `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` (stable through sweep turns and endprobe).
- HEAD end: see `logs/phase-health240-seed.log`, `logs/phase-health240-cleanup.log`, `logs/phase-health240-test-test-health240.py.log` at audit write; actual end governs there. Endprobe HEAD quoted above `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c`.
- HEALTH239 HEAD start `efb36023bb45727d245b83479d39736c3a5250cd` → endprobe `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` (HEALTH239 PASS9 FAIL0 ABSENT3); brief HEALTH240 context HEAD `efb36023→c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` (actual start governs `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c`).
- Delta vs HEALTH239 (PASS9 FAIL0 ABSENT3): now PASS5/FAIL2/ABSENT5 — PASS -4, FAIL +2, ABSENT +2. health239 new-or-returning executed PASS; hangsynth178 was ABSENT-SKIP at turn in HEALTH239, now PRESENT executed FAIL; status192 absent at prerun, present at turn executed FAIL; release222 absent at turn (present at endprobe, not executed); devsess46/push292 new-list (devsess46 PASS, push292 ABSENT-SKIP); health237/pitgate43/release221/assets247/tmpimage258/status191 dropped from list.
- ABSENT-SKIP: 5 at turn — `scripts/test-push291.py`, `scripts/test-push292.py`, `scripts/test-release222.py`, `scripts/test-assets249.py`, `scripts/test-tmpimage260.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health240-test-shafix71-substitute.log`).
  `scripts/test-health239.py` PRESENT 4567 B at prerun/turn/endprobe; `HEALTH239-AUDIT.md` PRESENT 14786 B at prerun/endprobe;
  `scripts/test-health238.py` PRESENT 4745 B at prerun/turn/endprobe; `HEALTH238-AUDIT.md` PRESENT 15646 B at prerun/endprobe;
  `scripts/test-push291.py` ABSENT at prerun/turn/endprobe; `PUSH291-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-push292.py` ABSENT at prerun/turn/endprobe; `PUSH292-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix94.py` PRESENT 3412 B at prerun/turn/endprobe; `SHAFIX94-AUDIT.md` PRESENT 2948 B at prerun/endprobe;
  `scripts/test-devsess46.py` PRESENT 6867 B at prerun/turn/endprobe; `DEVSESS46-AUDIT.md` PRESENT 19827 B at prerun/endprobe;
  `scripts/test-hangsynth178.py` PRESENT 14855 B at prerun/turn, 15402 B at endprobe (in-flight edit during sweep); `HANGSYNTH178-AUDIT.md` ABSENT (root) at prerun/endprobe;
  `scripts/test-release222.py` ABSENT at prerun/turn, PRESENT 14423 B at endprobe (appeared after turn, not executed); `RELEASE222-AUDIT.md` PRESENT 29531 B at prerun/endprobe;
  `scripts/test-assets249.py` ABSENT at prerun/turn/endprobe; `ASSETS249-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-tmpimage260.py` ABSENT at prerun/turn/endprobe; `TMPIMAGE260-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-status192.py` ABSENT at prerun, PRESENT 17479 B at turn/endprobe (appeared before turn, executed); `STATUS192-AUDIT.md` PRESENT 58058 B at endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/turn/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe;
  `scripts/test-shafix71.py` PRESENT 2853 B at prerun/turn/endprobe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe.

## Results (13 table rows: 12 listed, 5 ABSENT-SKIP at turn, 1 substitute extra; 5 executed listed runs PASS + 2 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health239.py | 0 | (none) | logs/phase-health240-test-test-health239.py.log |
 | scripts/test-health238.py | 0 | (none) | logs/phase-health240-test-test-health238.py.log |
 | scripts/test-push291.py | ABSENT-SKIP | (none) | logs/phase-health240-test-test-push291.py.log |
 | scripts/test-push292.py | ABSENT-SKIP | (none) | logs/phase-health240-test-test-push292.py.log |
 | scripts/test-shafix94.py | 0 | (none) | logs/phase-health240-test-test-shafix94.py.log |
 | scripts/test-devsess46.py | 0 | (none) | logs/phase-health240-test-test-devsess46.py.log |
 | scripts/test-hangsynth178.py | 1 | RESULT FAIL: 9 checks failed; FAIL MISSING token: b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a; FAIL MISSING token: b8ef0e6; FAIL MISSING token: 093a3aec29c966d0f660da13fcca2df228e27078; FAIL MISSING token: 093a3ae; FAIL MISSING token: 812d238c0b2a8b1291003bcd96236df9684fac51; FAIL MISSING token: 812d238; FAIL MISSING token: out/Mu-a71-boot12-fd12.img; FAIL MISSING token: MemoryProtectionSupport.c(529); FAIL MISSING token: Gcd.c(2791) | logs/phase-health240-test-test-hangsynth178.py.log |
 | scripts/test-release222.py | ABSENT-SKIP | (none) | logs/phase-health240-test-test-release222.py.log |
 | scripts/test-assets249.py | ABSENT-SKIP | (none) | logs/phase-health240-test-test-assets249.py.log |
 | scripts/test-tmpimage260.py | ABSENT-SKIP | (none) | logs/phase-health240-test-test-tmpimage260.py.log |
 | scripts/test-status192.py | 1 | FAIL audit token missing: 'scripts/test-phoneready45.py'; FAIL audit token missing: 'scripts/test-push287.py'; FAIL audit token missing: 'scripts/test-tmpimage258.py'; RESULT FAIL (3 fails) | logs/phase-health240-test-test-status192.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health240-test-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health240-test-shafix71-substitute.log |

Per-log overall lines: health239 `PASS`;
health238 `PASS`;
push291 `ABSENT-SKIP scripts/test-push291.py absent at turn`;
push292 `ABSENT-SKIP scripts/test-push292.py absent at turn`;
shafix94 `PASS`;
devsess46 `RESULT PASS: 0 failure(s), 100 checks`;
hangsynth178 `RESULT FAIL: 9 checks failed`;
release222 `ABSENT-SKIP scripts/test-release222.py absent at turn`;
assets249 `ABSENT-SKIP scripts/test-assets249.py absent at turn`;
tmpimage260 `ABSENT-SKIP scripts/test-tmpimage260.py absent at turn`;
status192 `RESULT FAIL (3 fails)`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push291/push292 ABSENT-SKIP at turn, no remote-eq-HEAD lag failure line executed (TRANSIENT-RACE count 0).

FAIL classification:

- FAIL-STATE: 2 — `scripts/test-hangsynth178.py` rc1, `scripts/test-status192.py` rc1 (neither is remote-eq-HEAD lag).
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push291/push292 ABSENT-SKIP at turn).
- ENV: 0 (no rc 124/timeout), one logged executed run each, FAIL not retried (2).
- ABSENT: 5 — `scripts/test-push291.py`, `scripts/test-push292.py`, `scripts/test-release222.py`, `scripts/test-assets249.py`, `scripts/test-tmpimage260.py` absent at turn.
- PASS: 5 — `scripts/test-health239.py`, `scripts/test-health238.py`, `scripts/test-shafix94.py`, `scripts/test-devsess46.py`, `scripts/test-safety1.py`.
- TOTAL: 13 — 12 listed + 1 substitute extra (`scripts/test-shafix71.py`).
- FAIL harnesses (2): scripts/test-hangsynth178.py, scripts/test-status192.py
- FAIL-STATE harnesses (2): scripts/test-hangsynth178.py, scripts/test-status192.py
- TRANSIENT-RACE harnesses (0): (none)
- ABSENT harnesses (5): scripts/test-push291.py, scripts/test-push292.py, scripts/test-release222.py, scripts/test-assets249.py, scripts/test-tmpimage260.py
- PASS harnesses (5): scripts/test-health239.py, scripts/test-health238.py, scripts/test-shafix94.py, scripts/test-devsess46.py, scripts/test-safety1.py
- `scripts/test-health239.py` — PASS rc0: script PRESENT 4567 B; `HEALTH239-AUDIT.md` PRESENT 14786 B; `PASS`; seed line `ok   seed: flipped count PASS: 9->8 rejected`.
- `scripts/test-health238.py` — PASS rc0: script PRESENT 4745 B; `HEALTH238-AUDIT.md` PRESENT 15646 B; `PASS`; seed line `ok   seed: flipped count PASS: 7->6 rejected`.
- `scripts/test-push291.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH291-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-push292.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH292-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix94.py` — PASS rc0: script PRESENT 3412 B; `SHAFIX94-AUDIT.md` PRESENT 2948 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live line `ok  live phoneready45 PASS-live rc=0 PASS=True`; overall tokens `RESULT passes=209 fails=0 scratch_absent=True`, `OVERALL PASS`; verdict verbatim `Verdict: TRANSIENT-RACE-STOP-no-edit`. Prior HEALTH237 phoneready45 fail lines quoted by shafix94/health237/health238: `BLOCKED phone/audit absent: phone=/home/signalss/galaxy-a71-win11arm/PHONE-READY.md audit=/home/signalss/galaxy-a71-win11arm/PHONEREADY45-AUDIT.md`; `RESULT FAIL: 1 checks failed`; `FAIL MISSING token: e49d1e39c00f724de7ab3d487144a3ec11a6e409`.
- `scripts/test-devsess46.py` — PASS rc0: script PRESENT 6867 B; `DEVSESS46-AUDIT.md` PRESENT 19827 B; overall `RESULT PASS: 0 failure(s), 100 checks`.
- `scripts/test-hangsynth178.py` — FAIL rc1 FAIL-STATE: script PRESENT 14855 B at turn (15402 B at endprobe); root `HANGSYNTH178-AUDIT.md` ABSENT at prerun/endprobe; overall `RESULT FAIL: 9 checks failed`; fails verbatim in table above. Was ABSENT-SKIP at turn in HEALTH239, now PRESENT FAIL.
- `scripts/test-release222.py` — ABSENT-SKIP at turn: script ABSENT at prerun/turn, PRESENT 14423 B at endprobe (appeared after turn, not executed, no retry); `RELEASE222-AUDIT.md` PRESENT 29531 B at prerun/endprobe.
- `scripts/test-assets249.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `ASSETS249-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-tmpimage260.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `TMPIMAGE260-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-status192.py` — FAIL rc1 FAIL-STATE: script ABSENT at prerun, PRESENT 17479 B at turn/endprobe (appeared before turn, executed once, no retry); `STATUS192-AUDIT.md` PRESENT 58058 B at endprobe; overall `RESULT FAIL (3 fails)`; fails verbatim in table above.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe; overall `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name pre-existing 3673 B at endprobe, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS192 — in flight per brief, executed FAIL here:
  `scripts/test-status192.py` ABSENT at prerun, PRESENT 17479 B at turn/endprobe; `STATUS192-AUDIT.md` PRESENT 58058 B at endprobe.
- RELEASE222 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-release222.py` ABSENT at prerun/turn, PRESENT 14423 B at endprobe; `RELEASE222-AUDIT.md` PRESENT 29531 B at prerun/endprobe.
- HANGSYNTH178 — in flight per brief, executed FAIL here:
  `scripts/test-hangsynth178.py` PRESENT 14855 B at prerun/turn, 15402 B at endprobe; root `HANGSYNTH178-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS249 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets249.py` ABSENT at prerun/turn/endprobe; `ASSETS249-AUDIT.md` ABSENT at prerun/endprobe.
- TMPIMAGE260 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-tmpimage260.py` ABSENT at prerun/turn/endprobe; `TMPIMAGE260-AUDIT.md` ABSENT at prerun/endprobe.
- DEVSESS46 — in flight per brief, executed PASS here:
  `scripts/test-devsess46.py` PRESENT 6867 B at prerun/turn/endprobe; `DEVSESS46-AUDIT.md` PRESENT 19827 B at prerun/endprobe.
- PUSH290 — in flight per brief, not in HEALTH240 run list, not run here:
  `scripts/test-push290.py` PRESENT 10553 B at endprobe (not listed this sweep); `PUSH290-AUDIT.md` ABSENT (root) at endprobe.
- PUSH291 — listed here ABSENT-SKIP (successor slot):
  `scripts/test-push291.py` ABSENT at prerun/turn/endprobe; `PUSH291-AUDIT.md` ABSENT at prerun/endprobe.
- PUSH292 — listed here ABSENT-SKIP (new-list):
  `scripts/test-push292.py` ABSENT at prerun/turn/endprobe; `PUSH292-AUDIT.md` ABSENT at prerun/endprobe.

## Harness / seed / cleanup

- Harness: `scripts/test-health240.py` (stdlib only, token asserts on this audit; default validates `HEALTH240-AUDIT.md`, `<path>` validates that file instead).
- Seed: flipped count token in tmp copy must FAIL rc1; harness internal seed line `ok   seed: flipped count PASS: 5->4 rejected` (flips `PASS: 5` to `PASS: 4`, count token rejected). tmp audit FAIL rc1 expected via seed run (`logs/phase-health240-seed.log`).
- Post-cleanup PASS: `scripts/test-health240.py` PASS rc0 after tmp seed copy removed (`logs/phase-health240-test-test-health240.py.log`, `logs/phase-health240-cleanup.log`).
- Scratch `tmp/phase-health240/` removed at end; verify absent recorded in cleanup log.
- Delta vs HEALTH239: PASS9/FAIL0/ABSENT3 (HEALTH239) -> PASS5/FAIL2/ABSENT5 (HEALTH240); PASS9 FAIL0 ABSENT3; now PASS5 FAIL2 ABSENT5. Compact: PASS5/FAIL2/ABSENT5-push291,push292,release222,assets249,tmpimage260; prior compact PASS9/FAIL0/ABSENT3-push290,push291,hangsynth178.
- Runner note: HEALTH240 harness seed flips `PASS: 5` -> `PASS: 4`; also quoted prior seed lines `ok   seed: flipped count PASS: 9->8 rejected`, `ok   seed: flipped count PASS: 7->6 rejected`, `ok   seed: flipped count PASS: 6->5 rejected`, `ok   seed: flipped count PASS: 5->4 rejected`, `ok   seed: flipped count PASS: 8->7 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`.
