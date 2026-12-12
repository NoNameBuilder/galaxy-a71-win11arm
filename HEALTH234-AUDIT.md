# HEALTH234-AUDIT — harness health snapshot #234 (health233, health232, push287, push288, shafix93, pitgate42, hangsynth175, release217, assets243, tmpimage254, status189, safety1; 12 listed, 8 executed PASS listed, 0 executed FAIL listed, 4 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH234 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health234/`, removed at end).
Evidence: `logs/phase-health234-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried (0 this sweep, no retry).

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) pre-existing 3673 B at endprobe, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push287 ABSENT-SKIP at turn
(`logs/phase-health234-test-push287.py.log`), push288 ABSENT-SKIP at turn
(`logs/phase-health234-test-push288.py.log`), no remote-eq-HEAD line executed there.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH234 in-flight state: brief states in-flight
STATUS189/RELEASE217/HANGSYNTH175/ASSETS243/TMPIMAGE254/PITGATE42/PUSH287
(HEALTH233 hangsynth174+assets242 FAILs TRANSIENT-RACE per SHAFIX93 rc0 now; HEAD 168450908fcc009dd38e9354535186e448ae90c5; actual start governs).
HEAD start/headstart/prerun `168450908fcc009dd38e9354535186e448ae90c5`, HEAD turns `168450908fcc009dd38e9354535186e448ae90c5`, HEAD endprobe `168450908fcc009dd38e9354535186e448ae90c5` (actual start governs `168450908fcc009dd38e9354535186e448ae90c5`).

## HEAD (start/end)

- HEAD start (headstart): `168450908fcc009dd38e9354535186e448ae90c5`
  (`logs/phase-health234-headstart.log`).
- HEAD prerun: `168450908fcc009dd38e9354535186e448ae90c5`.
- HEAD turns: 12 listed + substitute at `168450908fcc009dd38e9354535186e448ae90c5` (HEAD-at-turn in each log; stable through sweep turns).
- HEAD endprobe: `168450908fcc009dd38e9354535186e448ae90c5` (stable through sweep turns and endprobe).
- HEAD end: see `logs/phase-health234-seed.log`, `logs/phase-health234-cleanup.log`, `logs/phase-health234-test-health234.py.log` at audit write; actual end governs there. Endprobe HEAD quoted above `168450908fcc009dd38e9354535186e448ae90c5`.
- HEALTH233 HEAD start `cf409d2e149c0891a872f258aa3ba640863dab27` → endprobe `168450908fcc009dd38e9354535186e448ae90c5` (HEALTH233 PASS6/FAIL-STATE2/ABSENT4-push286,push287,release216,tmpimage253); brief HEALTH234 context HEAD `168450908fcc009dd38e9354535186e448ae90c5` (actual start governs `168450908fcc009dd38e9354535186e448ae90c5`).
- HEALTH232 HEAD start `a054e7cbd894af1e6326720647ec171a6dc00c55` → endprobe `a054e7cbd894af1e6326720647ec171a6dc00c55` (HEALTH232 PASS6/FAIL-STATE2/ABSENT4-push285,push286,release214,tmpimage252).
- Delta vs HEALTH233 (PASS6 FAIL-STATE2 hangsynth174+assets242 ABSENT4): now PASS8/FAIL-STATE0/ABSENT4 — PASS +2, FAIL-STATE -2, ABSENT +0. HEALTH233 hangsynth174+assets242 FAILs were TRANSIENT-RACE per SHAFIX93 rc0 now (landed after HEALTH233 logs); this sweep shafix93 PASS rc0 with live hangsynth174+assets242 PASS-live. New-list hangsynth175 ABSENT-SKIP and assets243 PASS rc0; push287/push288/release217 ABSENT at turn.
- ABSENT-SKIP: 4 at turn — `scripts/test-push287.py`, `scripts/test-push288.py`, `scripts/test-hangsynth175.py`, `scripts/test-release217.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health234-test-shafix71-substitute.log`).
  `scripts/test-health233.py` PRESENT 4499 B at prerun/turn/endprobe; `HEALTH233-AUDIT.md` PRESENT 15394 B at prerun/endprobe;
  `scripts/test-health232.py` PRESENT 6098 B at prerun/turn/endprobe; `HEALTH232-AUDIT.md` PRESENT 18098 B at prerun/endprobe;
  `scripts/test-push287.py` ABSENT at prerun/turn/endprobe; `PUSH287-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-push288.py` ABSENT at prerun/turn/endprobe; `PUSH288-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix93.py` PRESENT 4010 B at prerun/turn/endprobe; `SHAFIX93-AUDIT.md` PRESENT 3430 B at prerun/endprobe;
  `scripts/test-pitgate42.py` PRESENT 7935 B at prerun/turn/endprobe; `PITGATE42-AUDIT.md` PRESENT 9177 B at prerun/endprobe;
  `scripts/test-hangsynth175.py` ABSENT at prerun/turn/endprobe; root `HANGSYNTH175-AUDIT.md` ABSENT at prerun/endprobe (`acpi/HANGSYNTH175-AUDIT.md` PRESENT 78888 B at prerun/endprobe);
  `scripts/test-release217.py` ABSENT at prerun/turn/endprobe; `RELEASE217-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-assets243.py` PRESENT 27535 B at prerun/turn/endprobe; `ASSETS243-AUDIT.md` PRESENT 38974 B at prerun/endprobe;
  `scripts/test-tmpimage254.py` PRESENT 4168 B at prerun/turn/endprobe; `TMPIMAGE254-AUDIT.md` PRESENT 20554 B at prerun/endprobe;
  `scripts/test-status189.py` PRESENT 16405 B at prerun/turn/endprobe; `STATUS189-AUDIT.md` PRESENT 53534 B at prerun/endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/turn/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe;
  `scripts/test-shafix71.py` PRESENT 2853 B at prerun/turn/endprobe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe.

## Results (13 table rows: 12 listed, 4 ABSENT-SKIP at turn, 1 substitute extra; 8 executed listed runs PASS + 0 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health233.py | 0 | (none) | logs/phase-health234-test-health233.py.log |
 | scripts/test-health232.py | 0 | (none) | logs/phase-health234-test-health232.py.log |
 | scripts/test-push287.py | ABSENT-SKIP | (none) | logs/phase-health234-test-push287.py.log |
 | scripts/test-push288.py | ABSENT-SKIP | (none) | logs/phase-health234-test-push288.py.log |
 | scripts/test-shafix93.py | 0 | (none) | logs/phase-health234-test-shafix93.py.log |
 | scripts/test-pitgate42.py | 0 | (none) | logs/phase-health234-test-pitgate42.py.log |
 | scripts/test-hangsynth175.py | ABSENT-SKIP | (none) | logs/phase-health234-test-hangsynth175.py.log |
 | scripts/test-release217.py | ABSENT-SKIP | (none) | logs/phase-health234-test-release217.py.log |
 | scripts/test-assets243.py | 0 | (none) | logs/phase-health234-test-assets243.py.log |
 | scripts/test-tmpimage254.py | 0 | (none) | logs/phase-health234-test-tmpimage254.py.log |
 | scripts/test-status189.py | 0 | (none) | logs/phase-health234-test-status189.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health234-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health234-test-shafix71-substitute.log |

Per-log overall lines: health233 `PASS`;
health232 `PASS`;
push287 `ABSENT-SKIP scripts/test-push287.py absent at turn`;
push288 `ABSENT-SKIP scripts/test-push288.py absent at turn`;
shafix93 `PASS`;
pitgate42 `RESULT PASS: 0 failure(s), 58 checks`;
hangsynth175 `ABSENT-SKIP scripts/test-hangsynth175.py absent at turn`;
release217 `ABSENT-SKIP scripts/test-release217.py absent at turn`;
assets243 `RESULT PASS`;
tmpimage254 `PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`;
status189 `RESULT PASS`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push287/push288 ABSENT-SKIP at turn, no remote-eq-HEAD lag failure line executed (TRANSIENT-RACE count 0).

FAIL classification:

- FAIL-STATE: 0 — (none).
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push287/push288 ABSENT-SKIP at turn).
- ENV: 0 (no rc 124/timeout), one logged executed run each, FAIL not retried (0).
- ABSENT: 4 — `scripts/test-push287.py`, `scripts/test-push288.py`, `scripts/test-hangsynth175.py`, `scripts/test-release217.py` absent at turn.
- PASS: 8 — `scripts/test-health233.py`, `scripts/test-health232.py`, `scripts/test-shafix93.py`, `scripts/test-pitgate42.py`, `scripts/test-assets243.py`, `scripts/test-tmpimage254.py`, `scripts/test-status189.py`, `scripts/test-safety1.py`.
- TOTAL: 13 — 12 listed + 1 substitute extra (`scripts/test-shafix71.py`).
- FAIL harnesses (0): (none)
- FAIL-STATE harnesses (0): (none)
- TRANSIENT-RACE harnesses (0): (none)
- ABSENT harnesses (4): scripts/test-push287.py, scripts/test-push288.py, scripts/test-hangsynth175.py, scripts/test-release217.py
- PASS harnesses (8): scripts/test-health233.py, scripts/test-health232.py, scripts/test-shafix93.py, scripts/test-pitgate42.py, scripts/test-assets243.py, scripts/test-tmpimage254.py, scripts/test-status189.py, scripts/test-safety1.py
- `scripts/test-health233.py` — PASS rc0: script PRESENT 4499 B; `HEALTH233-AUDIT.md` PRESENT 15394 B; `PASS`; seed line `ok   seed: flipped count PASS: 6->5 rejected`.
- `scripts/test-health232.py` — PASS rc0: script PRESENT 6098 B; `HEALTH232-AUDIT.md` PRESENT 18098 B; `PASS`; seed line `ok   seed: flipped count PASS: 6->5 rejected`.
- `scripts/test-push287.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH287-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-push288.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH288-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix93.py` — PASS rc0: script PRESENT 4010 B; `SHAFIX93-AUDIT.md` PRESENT 3430 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live lines `ok  live hangsynth174 PASS-live rc=0 PASS=True`, `ok  live assets242 PASS-live rc=0 PASS=True`; verdict verbatim `Verdict: TRANSIENT-RACE-STOP-no-edit`. HEALTH233 hangsynth174+assets242 FAILs were TRANSIENT-RACE per SHAFIX93 rc0 now (landed after HEALTH233 logs); HEAD 168450908fcc009dd38e9354535186e448ae90c5, actual start governs `168450908fcc009dd38e9354535186e448ae90c5`. Prior HEALTH233 fail lines quoted by shafix93: `RESULT FAIL: 1 checks failed`; `FAIL MISSING token: e49d1e39c00f724de7ab3d487144a3ec11a6e409`; `RESULT FAIL missing=['7317450752', '7317426176', '7317405696', '36814.128/42229.128/36828.128', '36814.006/42229.006/36828.006']`.
- `scripts/test-pitgate42.py` — PASS rc0: script PRESENT 7935 B; `PITGATE42-AUDIT.md` PRESENT 9177 B; overall `RESULT PASS: 0 failure(s), 58 checks`.
- `scripts/test-hangsynth175.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; root `HANGSYNTH175-AUDIT.md` ABSENT at prerun/endprobe; `acpi/HANGSYNTH175-AUDIT.md` PRESENT 78888 B at prerun/endprobe.
- `scripts/test-release217.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `RELEASE217-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-assets243.py` — PASS rc0: script PRESENT 27535 B; `ASSETS243-AUDIT.md` PRESENT 38974 B at prerun/endprobe; overall `RESULT PASS`.
- `scripts/test-tmpimage254.py` — PASS rc0: script PRESENT 4168 B; `TMPIMAGE254-AUDIT.md` PRESENT 20554 B at prerun/endprobe; overall `PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status189.py` — PASS rc0: script PRESENT 16405 B; `STATUS189-AUDIT.md` PRESENT 53534 B at prerun/endprobe; overall `RESULT PASS`.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe; overall `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name pre-existing 3673 B at endprobe, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS189 — in flight per brief, executed PASS here:
  `scripts/test-status189.py` PRESENT 16405 B at prerun/turn/endprobe; `STATUS189-AUDIT.md` PRESENT 53534 B at prerun/endprobe.
- RELEASE217 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-release217.py` ABSENT at prerun/turn/endprobe; `RELEASE217-AUDIT.md` ABSENT at prerun/endprobe.
- HANGSYNTH175 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth175.py` ABSENT at prerun/turn/endprobe; root `HANGSYNTH175-AUDIT.md` ABSENT, `acpi/HANGSYNTH175-AUDIT.md` PRESENT 78888 B at prerun/endprobe.
- ASSETS243 — in flight per brief, executed PASS here:
  `scripts/test-assets243.py` PRESENT 27535 B at prerun/turn/endprobe; `ASSETS243-AUDIT.md` PRESENT 38974 B at prerun/endprobe.
- TMPIMAGE254 — in flight per brief, executed PASS here:
  `scripts/test-tmpimage254.py` PRESENT 4168 B at prerun/turn/endprobe; `TMPIMAGE254-AUDIT.md` PRESENT 20554 B at prerun/endprobe.
- PITGATE42 — in flight per brief, executed PASS here:
  `scripts/test-pitgate42.py` PRESENT 7935 B at prerun/turn/endprobe; `PITGATE42-AUDIT.md` PRESENT 9177 B at prerun/endprobe.
- PUSH287 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push287.py` ABSENT at prerun/turn/endprobe; `PUSH287-AUDIT.md` ABSENT at prerun/endprobe.

## Harness / seed / cleanup

- Harness: `scripts/test-health234.py` (stdlib only, token asserts on this audit; default validates `HEALTH234-AUDIT.md`, `<path>` validates that file instead).
- Seed: flipped count token in tmp copy must FAIL rc1; harness internal seed line `ok   seed: flipped count PASS: 8->7 rejected` (flips `PASS: 8` to `PASS: 7`, count token rejected). tmp audit FAIL rc1 expected via seed run (`logs/phase-health234-seed.log`).
- Post-cleanup PASS: `scripts/test-health234.py` PASS rc0 after tmp seed copy removed (`logs/phase-health234-test-health234.py.log`, `logs/phase-health234-cleanup.log`).
- Scratch `tmp/phase-health234/` removed at end; verify absent recorded in cleanup log.
- Delta vs HEALTH233: PASS6/FAIL-STATE2/ABSENT4 (HEALTH233) -> PASS8/FAIL-STATE0/ABSENT4 (HEALTH234); PASS8/FAIL-STATE0/ABSENT4-push287,push288,hangsynth175,release217; prior PASS6/FAIL-STATE2/ABSENT4-push286,push287,release216,tmpimage253; HEALTH232 PASS6/FAIL-STATE2/ABSENT4-push285,push286,release214,tmpimage252.
- Runner note: HEALTH234 harness seed flips `PASS: 8` -> `PASS: 7`; also quoted prior seed lines `ok   seed: flipped count PASS: 8->7 rejected`, `ok   seed: flipped count PASS: 6->5 rejected`, `ok   seed: flipped count PASS: 7->6 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`.
