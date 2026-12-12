# HEALTH230-AUDIT — harness health snapshot #230 (health229, health228, push284, push285, shafix90, stocksess45, hangsynth171, release212, assets239, tmpimage249, status186, safety1; 12 listed, 8 executed PASS listed, 0 executed FAIL listed, 4 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH230 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health230/`, removed at end).
Evidence: `logs/phase-health230-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried (none this sweep).

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) pre-existing 3673 B at prerun/endprobe, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push284 ABSENT-SKIP at turn
(`logs/phase-health230-test-push284.py.log`), push285 ABSENT-SKIP at turn
(`logs/phase-health230-test-push285.py.log`), no remote-eq-HEAD line executed there.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH230 in-flight state: brief states in-flight
STATUS186/RELEASE212/HANGSYNTH171/ASSETS239/TMPIMAGE249/STOCKSESS45/PUSH284
(HEALTH229 HEAD e49d1e39c00f724de7ab3d487144a3ec11a6e409 stable PASS6/ABSENT6; actual start governs).
HEAD start/headstart/prerun `e49d1e39c00f724de7ab3d487144a3ec11a6e409`, HEAD turns/endprobe `e49d1e39c00f724de7ab3d487144a3ec11a6e409` (actual start governs `e49d1e39c00f724de7ab3d487144a3ec11a6e409`).

## HEAD (start/end)

- HEAD start (headstart): `e49d1e39c00f724de7ab3d487144a3ec11a6e409`
  (`logs/phase-health230-headstart.log`).
- HEAD prerun: `e49d1e39c00f724de7ab3d487144a3ec11a6e409`.
- HEAD turns: 12 listed + substitute at `e49d1e39c00f724de7ab3d487144a3ec11a6e409` (HEAD-at-turn in each log; stable through sweep turns).
- HEAD endprobe: `e49d1e39c00f724de7ab3d487144a3ec11a6e409` (stable through sweep turns).
- HEAD end: see `logs/phase-health230-seed.log`, `logs/phase-health230-cleanup.log`, `logs/phase-health230-test-health230.py.log` at audit write; actual end governs there. Endprobe HEAD quoted above `e49d1e39c00f724de7ab3d487144a3ec11a6e409`.
- HEALTH229 HEAD start `e49d1e39c00f724de7ab3d487144a3ec11a6e409` → endprobe `e49d1e39c00f724de7ab3d487144a3ec11a6e409` (HEALTH229 PASS6/ABSENT6-push284,stocksess45,hangsynth171,release211,assets239,status186); brief HEALTH230 context HEAD `e49d1e39c00f724de7ab3d487144a3ec11a6e409` stable PASS6/ABSENT6 (actual start governs `e49d1e39c00f724de7ab3d487144a3ec11a6e409`).
- Delta vs HEALTH229 (PASS6/ABSENT6): now PASS8/ABSENT4 — PASS +2, ABSENT -2. Stocksess45, hangsynth171, assets239, tmpimage249 executed PASS this sweep (absent in HEALTH229 run list except tmpimage248 PASS there); push285 added ABSENT, release212 replaces release211 still ABSENT; status186 still ABSENT at turn (script PRESENT 17882 B at endprobe, landed after its turn).
- ABSENT-SKIP: 4 at turn — `scripts/test-push284.py`, `scripts/test-push285.py`, `scripts/test-release212.py`, `scripts/test-status186.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health230-test-shafix71-substitute.log`).
  `scripts/test-health229.py` PRESENT 4443 B at prerun/turn/endprobe; `HEALTH229-AUDIT.md` PRESENT 21281 B at prerun/endprobe;
  `scripts/test-health228.py` PRESENT 4102 B at prerun/turn/endprobe; `HEALTH228-AUDIT.md` PRESENT 20500 B at prerun/endprobe;
  `scripts/test-push284.py` ABSENT at prerun/turn/endprobe; `PUSH284-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-push285.py` ABSENT at prerun/turn/endprobe; `PUSH285-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix90.py` PRESENT 3393 B at prerun/turn/endprobe; `SHAFIX90-AUDIT.md` PRESENT 3894 B at prerun/endprobe;
  `scripts/test-stocksess45.py` PRESENT 11323 B at prerun/turn/endprobe; `STOCKSESS45-AUDIT.md` PRESENT 15289 B at prerun/endprobe;
  `scripts/test-hangsynth171.py` PRESENT 14829 B at prerun/turn/endprobe; `HANGSYNTH171-AUDIT.md` ABSENT at root prerun/endprobe (`acpi/HANGSYNTH171-AUDIT.md` PRESENT 55431 B validated by script);
  `scripts/test-release212.py` ABSENT at prerun/turn/endprobe; `RELEASE212-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-assets239.py` PRESENT 25244 B at prerun/turn/endprobe; `ASSETS239-AUDIT.md` PRESENT 36796 B at prerun, 36993 B at endprobe;
  `scripts/test-tmpimage249.py` ABSENT at prerun, PRESENT 4161 B at turn/endprobe; `TMPIMAGE249-AUDIT.md` PRESENT 20571 B at prerun/endprobe;
  `scripts/test-status186.py` ABSENT at prerun/turn, PRESENT 17882 B at endprobe; `STATUS186-AUDIT.md` PRESENT 52700 B at prerun/endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/turn/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe;
  `scripts/test-shafix71.py` PRESENT 2853 B at prerun/turn/endprobe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe.

## Results (13 table rows: 12 listed, 4 ABSENT-SKIP at turn, 1 substitute extra; 8 executed listed runs PASS + 0 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health229.py | 0 | (none) | logs/phase-health230-test-health229.py.log |
 | scripts/test-health228.py | 0 | (none) | logs/phase-health230-test-health228.py.log |
 | scripts/test-push284.py | ABSENT-SKIP | (none) | logs/phase-health230-test-push284.py.log |
 | scripts/test-push285.py | ABSENT-SKIP | (none) | logs/phase-health230-test-push285.py.log |
 | scripts/test-shafix90.py | 0 | (none) | logs/phase-health230-test-shafix90.py.log |
 | scripts/test-stocksess45.py | 0 | (none) | logs/phase-health230-test-stocksess45.py.log |
 | scripts/test-hangsynth171.py | 0 | (none) | logs/phase-health230-test-hangsynth171.py.log |
 | scripts/test-release212.py | ABSENT-SKIP | (none) | logs/phase-health230-test-release212.py.log |
 | scripts/test-assets239.py | 0 | (none) | logs/phase-health230-test-assets239.py.log |
 | scripts/test-tmpimage249.py | 0 | (none) | logs/phase-health230-test-tmpimage249.py.log |
 | scripts/test-status186.py | ABSENT-SKIP | (none) | logs/phase-health230-test-status186.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health230-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health230-test-shafix71-substitute.log |

Per-log overall lines: health229 `PASS`;
health228 `PASS`;
push284 `ABSENT-SKIP scripts/test-push284.py absent at turn`;
push285 `ABSENT-SKIP scripts/test-push285.py absent at turn`;
shafix90 `PASS`;
stocksess45 `PASS`;
hangsynth171 `RESULT PASS`;
release212 `ABSENT-SKIP scripts/test-release212.py absent at turn`;
assets239 `RESULT PASS`;
tmpimage249 `PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 25 STALE_CANDIDATE_COUNT 0 1366644356`;
status186 `ABSENT-SKIP scripts/test-status186.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push284 ABSENT-SKIP at turn, push285 ABSENT-SKIP at turn, no remote-eq-HEAD lag failure (TRANSIENT-RACE count 0).

FAIL classification:

- FAIL-STATE: 0 — none this sweep.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push284 ABSENT-SKIP at turn, push285 ABSENT-SKIP at turn).
- ENV: 0 (no rc 124/timeout), one logged executed run each, FAIL not retried (none).
- ABSENT: 4 — `scripts/test-push284.py`, `scripts/test-push285.py`, `scripts/test-release212.py`, `scripts/test-status186.py` absent at turn.
- PASS: 8 — `scripts/test-health229.py`, `scripts/test-health228.py`, `scripts/test-shafix90.py`, `scripts/test-stocksess45.py`, `scripts/test-hangsynth171.py`, `scripts/test-assets239.py`, `scripts/test-tmpimage249.py`, `scripts/test-safety1.py`.
- TOTAL: 13 — 12 listed + 1 substitute extra (`scripts/test-shafix71.py`).
- FAIL harnesses (0): (none)
- FAIL-STATE harnesses (0): (none)
- TRANSIENT-RACE harnesses (0): (none)
- ABSENT harnesses (4): scripts/test-push284.py, scripts/test-push285.py, scripts/test-release212.py, scripts/test-status186.py
- PASS harnesses (8): scripts/test-health229.py, scripts/test-health228.py, scripts/test-shafix90.py, scripts/test-stocksess45.py, scripts/test-hangsynth171.py, scripts/test-assets239.py, scripts/test-tmpimage249.py, scripts/test-safety1.py
- `scripts/test-health229.py` — PASS rc0: script PRESENT 4443 B; `HEALTH229-AUDIT.md` PRESENT 21281 B; `PASS`; seed line `ok   seed: flipped count PASS: 6->5 rejected`.
- `scripts/test-health228.py` — PASS rc0: script PRESENT 4102 B; `HEALTH228-AUDIT.md` PRESENT 20500 B; `PASS`; seed line `ok   seed: flipped count PASS: 8->7 rejected`.
- `scripts/test-push284.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH284-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-push285.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH285-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix90.py` — PASS rc0: script PRESENT 3393 B; `SHAFIX90-AUDIT.md` PRESENT 3894 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live line `ok   live hangsynth163 PASS-live rc=0 PASS=True`; verdict verbatim `Verdict: TRANSIENT-RACE-STOP-no-edit`. HEALTH219 hangsynth163 FAIL was TRANSIENT-RACE per SHAFIX90 rc0 now; HEAD a46b3071d168a57264537c157d3ee805ef354f69 PUSH276 (per SHAFIX90 audit), actual start governs `e49d1e39c00f724de7ab3d487144a3ec11a6e409`.
- `scripts/test-stocksess45.py` — PASS rc0: script PRESENT 11323 B; `STOCKSESS45-AUDIT.md` PRESENT 15289 B; `PASS`; seed line `ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected`.
- `scripts/test-hangsynth171.py` — PASS rc0: script PRESENT 14829 B; root `HANGSYNTH171-AUDIT.md` ABSENT at prerun/endprobe; `acpi/HANGSYNTH171-AUDIT.md` PRESENT 55431 B; overall `RESULT PASS`.
- `scripts/test-release212.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `RELEASE212-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-assets239.py` — PASS rc0: script PRESENT 25244 B; `ASSETS239-AUDIT.md` PRESENT 36796 B at prerun, 36993 B at endprobe; overall `RESULT PASS`.
- `scripts/test-tmpimage249.py` — PASS rc0: script ABSENT at prerun, PRESENT 4161 B at turn/endprobe; `TMPIMAGE249-AUDIT.md` PRESENT 20571 B; overall `PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 25 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status186.py` — ABSENT-SKIP at turn: script ABSENT at prerun/turn, PRESENT 17882 B at endprobe; `STATUS186-AUDIT.md` PRESENT 52700 B at prerun/endprobe.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; overall `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name pre-existing 3673 B at prerun/endprobe, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS186 — in flight per brief, listed here ABSENT-SKIP at turn (PRESENT 17882 B at endprobe):
  `scripts/test-status186.py` ABSENT at prerun/turn, PRESENT 17882 B at endprobe; `STATUS186-AUDIT.md` PRESENT 52700 B at prerun/endprobe.
- RELEASE212 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-release212.py` ABSENT at prerun/turn/endprobe; `RELEASE212-AUDIT.md` ABSENT at prerun/endprobe.
- HANGSYNTH171 — in flight per brief, executed PASS here:
  `scripts/test-hangsynth171.py` PRESENT 14829 B at prerun/turn/endprobe; root `HANGSYNTH171-AUDIT.md` ABSENT, `acpi/HANGSYNTH171-AUDIT.md` PRESENT 55431 B.
- ASSETS239 — in flight per brief, executed PASS here:
  `scripts/test-assets239.py` PRESENT 25244 B at prerun/turn/endprobe; `ASSETS239-AUDIT.md` PRESENT 36796 B at prerun, 36993 B at endprobe.
- TMPIMAGE249 — in flight per brief, executed PASS here (ABSENT at prerun, PRESENT at turn):
  `scripts/test-tmpimage249.py` ABSENT at prerun, PRESENT 4161 B at turn/endprobe; `TMPIMAGE249-AUDIT.md` PRESENT 20571 B at prerun/endprobe.
- STOCKSESS45 — in flight per brief, executed PASS here:
  `scripts/test-stocksess45.py` PRESENT 11323 B at prerun/turn/endprobe; `STOCKSESS45-AUDIT.md` PRESENT 15289 B at prerun/endprobe.
- PUSH284 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push284.py` ABSENT at prerun/turn/endprobe; `PUSH284-AUDIT.md` ABSENT at prerun/endprobe.
- PUSH285 — listed here ABSENT-SKIP:
  `scripts/test-push285.py` ABSENT at prerun/turn/endprobe; `PUSH285-AUDIT.md` ABSENT at prerun/endprobe.

## Harness / seed / cleanup

- Harness: `scripts/test-health230.py` (stdlib only, token asserts on this audit; default validates `HEALTH230-AUDIT.md`, `<path>` validates that file instead).
- Seed: flipped count token in tmp copy must FAIL rc1; harness internal seed line `ok   seed: flipped count PASS: 8->7 rejected` (flips `PASS: 8` to `PASS: 7`, count token rejected). tmp audit FAIL rc1 expected via seed run (`logs/phase-health230-seed.log`).
- Post-cleanup PASS: `scripts/test-health230.py` PASS rc0 after tmp seed copy removed (`logs/phase-health230-test-health230.py.log`, `logs/phase-health230-cleanup.log`).
- Scratch `tmp/phase-health230/` removed at end; verify absent recorded in cleanup log.
- Delta vs HEALTH229: PASS6/ABSENT6 (HEALTH229) -> PASS8/ABSENT4 (HEALTH230); PASS8/FAIL-STATE0/ABSENT4-push284,push285,release212,status186; prior PASS6/FAIL-STATE0/ABSENT6-push284,stocksess45,hangsynth171,release211,assets239,status186.
- Runner note: HEALTH230 harness seed flips `PASS: 8` -> `PASS: 7`; also quoted prior seed lines `ok   seed: flipped count PASS: 6->5 rejected` and `ok   seed: flipped count PASS: 8->7 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`, `ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected`.
