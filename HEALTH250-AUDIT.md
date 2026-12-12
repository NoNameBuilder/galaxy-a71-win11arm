# HEALTH250-AUDIT — harness health snapshot #250 (health249, health248, push297, push298, shafix97, stockready51, hangsynth184, release233, assets258, tmpimage272, status199, safety1; 12 listed, 6 executed PASS listed, 0 executed FAIL listed, 6 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH250 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health250/`, removed at end).
Evidence: `logs/phase-health250-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried (0 this sweep, no retry).

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push297 ABSENT-SKIP at turn
(`logs/phase-health250-test-test-push297.py.log`), push298 ABSENT-SKIP at turn
(`logs/phase-health250-test-test-push298.py.log`), no remote-eq-HEAD lag failure line executed.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH250 in-flight state: brief states in-flight
STATUS199/RELEASE233/HANGSYNTH184/ASSETS258/TMPIMAGE272/STOCKREADY51/PUSH297
(HEALTH249 HEAD e28abd0a2b9e58a7cf0b262728c19a219999fe2e stable PASS6/ABSENT6; actual start governs).
Actual start HEAD `e28abd0a2b9e58a7cf0b262728c19a219999fe2e` governs.
SHAFIX97 live-verdict tokens quoted: `Verdict: TRANSIENT-RACE-STOP-no-edit`; live lines `ok  live assets254 PASS-live rc=0 PASS=True`, `ok  live status194 PASS-live rc=0 PASS=True` (the latter quoted via health249/health248 harness lines).

## HEAD (start/end)

- HEAD start (headstart): `e28abd0a2b9e58a7cf0b262728c19a219999fe2e`
  (`logs/phase-health250-headstart.log`).
- HEAD prerun: `e28abd0a2b9e58a7cf0b262728c19a219999fe2e`.
- HEAD turns: 12 listed + substitute at `e28abd0a2b9e58a7cf0b262728c19a219999fe2e` (HEAD-at-turn in each log; stable through sweep turns).
- HEAD endprobe: `e28abd0a2b9e58a7cf0b262728c19a219999fe2e` (stable through sweep turns and endprobe, `logs/phase-health250-endprobe.log`, `logs/phase-health250-headend.log`).
- HEAD end: see `logs/phase-health250-seed.log`, `logs/phase-health250-cleanup.log`, `logs/phase-health250-test-test-health250.py.log` at audit write; actual end governs there. Endprobe HEAD quoted above `e28abd0a2b9e58a7cf0b262728c19a219999fe2e`.
- HEALTH249 HEAD start `e28abd0a2b9e58a7cf0b262728c19a219999fe2e` → endprobe `e28abd0a2b9e58a7cf0b262728c19a219999fe2e` (HEALTH249 PASS6 FAIL0 ABSENT6); brief HEALTH250 context HEAD `e28abd0a2b9e58a7cf0b262728c19a219999fe2e` (actual start governs `e28abd0a2b9e58a7cf0b262728c19a219999fe2e`).
- HEALTH249 HEAD e28abd0a2b9e58a7cf0b262728c19a219999fe2e stable PASS6/FAIL0/ABSENT6
- Delta vs HEALTH249 (PASS6 FAIL0 ABSENT6): now PASS6/FAIL0/ABSENT6 — PASS 0, FAIL 0, ABSENT 0. health249 new executed PASS; health248 carried PASS; push297 still ABSENT-SKIP; push298 new listed ABSENT-SKIP; shafix97 carried PASS; stockready51 new listed ABSENT-SKIP at turn; hangsynth184 still ABSENT-SKIP at turn (PRESENT at endprobe); release233 successor executed PASS (release232 PASS in HEALTH249); assets258 now executed PASS (ABSENT at turn in HEALTH249); tmpimage272 successor ABSENT-SKIP at turn (tmpimage271 ABSENT in HEALTH249); status199 successor ABSENT-SKIP at turn (status198 PASS in HEALTH249); safety1 carried PASS. PASS6 FAIL0 ABSENT6 -> PASS6 FAIL0 ABSENT6.
- ABSENT-SKIP: 6 at turn — `scripts/test-push297.py`, `scripts/test-push298.py`, `scripts/test-stockready51.py`, `scripts/test-hangsynth184.py`, `scripts/test-tmpimage272.py`, `scripts/test-status199.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health250-test-shafix71-substitute.log`).
  `scripts/test-health249.py` PRESENT 4756 B at prerun/endprobe; `HEALTH249-AUDIT.md` PRESENT 16001 B at prerun/endprobe;
  `scripts/test-health248.py` PRESENT 4930 B at prerun/endprobe; `HEALTH248-AUDIT.md` PRESENT 16307 B at prerun/endprobe;
  `scripts/test-push297.py` ABSENT at prerun/turn/endprobe; `PUSH297-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-push298.py` ABSENT at prerun/turn/endprobe; `PUSH298-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix97.py` PRESENT 3310 B at prerun/endprobe; `SHAFIX97-AUDIT.md` PRESENT 3264 B at prerun/endprobe;
  `scripts/test-stockready51.py` ABSENT at prerun/turn/endprobe; `STOCKREADY51-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-hangsynth184.py` ABSENT at prerun/turn, PRESENT 15421 B at endprobe; `HANGSYNTH184-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-release233.py` PRESENT 14467 B at prerun/turn/endprobe; `RELEASE233-AUDIT.md` PRESENT 29549 B at prerun/endprobe;
  `scripts/test-assets258.py` PRESENT 9140 B at prerun/turn/endprobe; `ASSETS258-AUDIT.md` PRESENT 20337 B at prerun/endprobe;
  `scripts/test-tmpimage272.py` ABSENT at prerun/turn/endprobe; `TMPIMAGE272-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-status199.py` ABSENT at prerun/turn/endprobe; `STATUS199-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe;
  `scripts/test-shafix71.py` PRESENT 2853 B at prerun/endprobe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe.

## Results (13 table rows: 12 listed, 6 ABSENT-SKIP at turn, 1 substitute extra; 6 executed listed runs PASS + 0 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health249.py | 0 | (none) | logs/phase-health250-test-test-health249.py.log |
 | scripts/test-health248.py | 0 | (none) | logs/phase-health250-test-test-health248.py.log |
 | scripts/test-push297.py | ABSENT-SKIP | (none) | logs/phase-health250-test-test-push297.py.log |
 | scripts/test-push298.py | ABSENT-SKIP | (none) | logs/phase-health250-test-test-push298.py.log |
 | scripts/test-shafix97.py | 0 | (none) | logs/phase-health250-test-test-shafix97.py.log |
 | scripts/test-stockready51.py | ABSENT-SKIP | (none) | logs/phase-health250-test-test-stockready51.py.log |
 | scripts/test-hangsynth184.py | ABSENT-SKIP | (none) | logs/phase-health250-test-test-hangsynth184.py.log |
 | scripts/test-release233.py | 0 | (none) | logs/phase-health250-test-test-release233.py.log |
 | scripts/test-assets258.py | 0 | (none) | logs/phase-health250-test-test-assets258.py.log |
 | scripts/test-tmpimage272.py | ABSENT-SKIP | (none) | logs/phase-health250-test-test-tmpimage272.py.log |
 | scripts/test-status199.py | ABSENT-SKIP | (none) | logs/phase-health250-test-test-status199.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health250-test-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health250-test-test-shafix71-substitute.log |

Per-log overall lines: health249 `PASS`;
health248 `PASS`;
push297 `ABSENT-SKIP scripts/test-push297.py absent at turn`;
push298 `ABSENT-SKIP scripts/test-push298.py absent at turn`;
shafix97 `PASS`;
stockready51 `ABSENT-SKIP scripts/test-stockready51.py absent at turn`;
hangsynth184 `ABSENT-SKIP scripts/test-hangsynth184.py absent at turn`;
release233 `RESULT PASS`;
assets258 `RESULT PASS`;
tmpimage272 `ABSENT-SKIP scripts/test-tmpimage272.py absent at turn`;
status199 `ABSENT-SKIP scripts/test-status199.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS` / `RESULT PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push297/push298 ABSENT-SKIP at turn, no remote-eq-HEAD lag failure line executed (TRANSIENT-RACE count 0).

FAIL classification:

- FAIL-STATE: 0 — (none) this sweep.
- FAIL: 0 — (none) this sweep.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push297/push298 ABSENT-SKIP at turn).
- ENV: 0 (no rc 124/timeout), one logged executed run each, FAIL not retried (0 FAIL this sweep).
- ABSENT: 6 — `scripts/test-push297.py`, `scripts/test-push298.py`, `scripts/test-stockready51.py`, `scripts/test-hangsynth184.py`, `scripts/test-tmpimage272.py`, `scripts/test-status199.py` absent at turn.
- PASS: 6 — `scripts/test-health249.py`, `scripts/test-health248.py`, `scripts/test-shafix97.py`, `scripts/test-release233.py`, `scripts/test-assets258.py`, `scripts/test-safety1.py`.
- TOTAL: 13 — 12 listed + 1 substitute extra (`scripts/test-shafix71.py`).
- OBSOLETE-BY-DESIGN: 0 — excluded exact4 not executed, see below.
- FAIL harnesses (0): (none)
- FAIL-STATE harnesses (0): (none)
- TRANSIENT-RACE harnesses (0): (none)
- ABSENT harnesses (6): scripts/test-push297.py, scripts/test-push298.py, scripts/test-stockready51.py, scripts/test-hangsynth184.py, scripts/test-tmpimage272.py, scripts/test-status199.py
- PASS harnesses (6): scripts/test-health249.py, scripts/test-health248.py, scripts/test-shafix97.py, scripts/test-release233.py, scripts/test-assets258.py, scripts/test-safety1.py
- `scripts/test-health249.py` — PASS rc0: script PRESENT 4756 B; `HEALTH249-AUDIT.md` PRESENT 16001 B; `PASS`; seed line `ok   seed: flipped count PASS: 6->5 rejected`.
- `scripts/test-health248.py` — PASS rc0: script PRESENT 4930 B; `HEALTH248-AUDIT.md` PRESENT 16307 B; `PASS`; seed line `ok   seed: flipped count PASS: 7->6 rejected`.
- `scripts/test-push297.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH297-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-push298.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH298-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix97.py` — PASS rc0: script PRESENT 3310 B; `SHAFIX97-AUDIT.md` PRESENT 3264 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live line `ok  live assets254 PASS-live rc=0 PASS=True`; overall tokens `RESULT PASS`, `Verdict: TRANSIENT-RACE-STOP-no-edit`. Prior HEALTH249/248/247 fail lines quoted by shafix97/health249/health248: `RESULT FAIL: 9 checks failed`; `FAIL MISSING token: b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a`; `FAIL MISSING token: out/Mu-a71-boot12-fd12.img`; `FAIL MISSING token: MemoryProtectionSupport.c(529)`; `FAIL MISSING token: Gcd.c(2791)`; `RESULT FAIL (3 fails)`; `FAIL audit token missing: 'RUNBOOK-CURRENT'`; `FAIL audit token missing: '64a3f6bb3488aabe17a65ede97dee20dfbb6fc82'`; `FAIL audit token missing: 'tmp/phase-push290'`; `FAIL audit token missing: 'scripts/test-phoneready45.py'`; `FAIL audit token missing: 'scripts/test-push287.py'`; `FAIL audit token missing: 'scripts/test-tmpimage258.py'`; assets254 prior fail verbatim `RESULT FAIL missing=['34848.464/40263.464/34862.464', '90108f5aabf8acbd276bb27956e3c9510a58f085', '90108f5a', '90108f5']` now TRANSIENT-RACE per SHAFIX97.
- `scripts/test-stockready51.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `STOCKREADY51-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-hangsynth184.py` — ABSENT-SKIP: script ABSENT at prerun/turn, PRESENT 15421 B at endprobe; `HANGSYNTH184-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-release233.py` — PASS rc0: script PRESENT 14467 B at prerun/turn/endprobe; `RELEASE233-AUDIT.md` PRESENT 29549 B at prerun/endprobe; overall `RESULT PASS`.
- `scripts/test-assets258.py` — PASS rc0: script PRESENT 9140 B at prerun/turn/endprobe; `ASSETS258-AUDIT.md` PRESENT 20337 B at prerun/endprobe; overall `RESULT PASS`.
- `scripts/test-tmpimage272.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `TMPIMAGE272-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-status199.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `STATUS199-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe; overall `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS199 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-status199.py` ABSENT at prerun/turn/endprobe; `STATUS199-AUDIT.md` ABSENT at prerun/endprobe.
- RELEASE233 — in flight per brief, executed PASS here:
  `scripts/test-release233.py` PRESENT 14467 B at prerun/turn/endprobe; `RELEASE233-AUDIT.md` PRESENT 29549 B at prerun/endprobe.
- HANGSYNTH184 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-hangsynth184.py` ABSENT at prerun/turn, PRESENT 15421 B at endprobe; `HANGSYNTH184-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS258 — in flight per brief, executed PASS here:
  `scripts/test-assets258.py` PRESENT 9140 B at prerun/turn/endprobe; `ASSETS258-AUDIT.md` PRESENT 20337 B at prerun/endprobe.
- TMPIMAGE272 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-tmpimage272.py` ABSENT at prerun/turn/endprobe; `TMPIMAGE272-AUDIT.md` ABSENT at prerun/endprobe.
- STOCKREADY51 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-stockready51.py` ABSENT at prerun/turn/endprobe; `STOCKREADY51-AUDIT.md` ABSENT at prerun/endprobe.
- PUSH297 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-push297.py` ABSENT at prerun/turn/endprobe; `PUSH297-AUDIT.md` ABSENT at prerun/endprobe; push298 listed here ABSENT-SKIP.

## Harness / seed / cleanup

- Harness: `scripts/test-health250.py` (stdlib only, token asserts on this audit; default validates `HEALTH250-AUDIT.md`, `<path>` validates that file instead).
- Seed: flipped count token in tmp copy must FAIL rc1; harness internal seed line `ok   seed: flipped count PASS: 6->5 rejected` (flips `PASS: 6` to `PASS: 5`, count token rejected). tmp audit FAIL rc1 expected via seed run (`logs/phase-health250-seed.log`).
- Post-cleanup PASS: `scripts/test-health250.py` PASS rc0 after tmp seed copy removed (`logs/phase-health250-test-test-health250.py.log`, `logs/phase-health250-cleanup.log`).
- Scratch `tmp/phase-health250/` removed at end; verify absent recorded in cleanup log.
- Delta vs HEALTH249: PASS6/FAIL0/ABSENT6 (HEALTH249) -> PASS6/FAIL0/ABSENT6 (HEALTH250); PASS6 FAIL0 ABSENT6; now PASS6 FAIL0 ABSENT6. Compact: PASS6/FAIL0/ABSENT6-push297,push298,stockready51,hangsynth184,tmpimage272,status199; prior compact PASS6/FAIL0/ABSENT6-push296,push297,phoneready48,hangsynth184,assets258,tmpimage271.
- Runner note: HEALTH250 harness seed flips `PASS: 6` -> `PASS: 5`; also quoted prior seed lines `ok   seed: flipped count PASS: 7->6 rejected`, `ok   seed: flipped count PASS: 8->7 rejected`, `ok   seed: flipped count PASS: 9->8 rejected`, `ok   seed: flipped count PASS: 6->5 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`, `ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected`, `ok   seed: flipped CP-PRESENT: NO token rejected`.
