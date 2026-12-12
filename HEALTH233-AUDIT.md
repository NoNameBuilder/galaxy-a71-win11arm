# HEALTH233-AUDIT — harness health snapshot #233 (health232, health231, push286, push287, shafix92, stockready47, hangsynth174, release216, assets242, tmpimage253, status188, safety1; 12 listed, 6 executed PASS listed, 2 executed FAIL listed, 4 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH233 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health233/`, removed at end).
Evidence: `logs/phase-health233-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried (2 this sweep, no retry).

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) pre-existing 3673 B at prerun/endprobe, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push286 ABSENT-SKIP at turn
(`logs/phase-health233-test-push286.py.log`), push287 ABSENT-SKIP at turn
(`logs/phase-health233-test-push287.py.log`), no remote-eq-HEAD line executed there.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH233 in-flight state: brief states in-flight
STATUS188/RELEASE216/HANGSYNTH174/ASSETS242/TMPIMAGE253/STOCKREADY47/PUSH286
(HEALTH232 hangsynth173+assets241 FAILs TRANSIENT-RACE per SHAFIX92 rc0 now; HEAD cf409d2e149c0891a872f258aa3ba640863dab27 PUSH285, actual start governs).
HEAD start/headstart/prerun `cf409d2e149c0891a872f258aa3ba640863dab27`, HEAD turns `cf409d2e149c0891a872f258aa3ba640863dab27`, HEAD endprobe `168450908fcc009dd38e9354535186e448ae90c5` (actual start governs `cf409d2e149c0891a872f258aa3ba640863dab27`).

## HEAD (start/end)

- HEAD start (headstart): `cf409d2e149c0891a872f258aa3ba640863dab27`
  (`logs/phase-health233-headstart.log`).
- HEAD prerun: `cf409d2e149c0891a872f258aa3ba640863dab27`.
- HEAD turns: 12 listed + substitute at `cf409d2e149c0891a872f258aa3ba640863dab27` (HEAD-at-turn in each log; stable through sweep turns).
- HEAD endprobe: `168450908fcc009dd38e9354535186e448ae90c5` (HEAD moved after sweep turns, before endprobe).
- HEAD end: see `logs/phase-health233-seed.log`, `logs/phase-health233-cleanup.log`, `logs/phase-health233-test-health233.py.log` at audit write; actual end governs there. Endprobe HEAD quoted above `168450908fcc009dd38e9354535186e448ae90c5`.
- HEALTH232 HEAD start `a054e7cbd894af1e6326720647ec171a6dc00c55` → endprobe `a054e7cbd894af1e6326720647ec171a6dc00c55` (HEALTH232 PASS6/FAIL-STATE2/ABSENT4-push285,push286,release214,tmpimage252); brief HEALTH233 context HEAD `cf409d2e149c0891a872f258aa3ba640863dab27` (actual start governs `cf409d2e149c0891a872f258aa3ba640863dab27`).
- HEALTH231 HEAD start `a054e7cbd894af1e6326720647ec171a6dc00c55` → endprobe `a054e7cbd894af1e6326720647ec171a6dc00c55` (HEALTH231 PASS7/FAIL-STATE2/ABSENT3-push285,assets240,status187).
- Delta vs HEALTH232 (PASS6 FAIL-STATE2 hangsynth173+assets241 ABSENT4): now PASS6/FAIL-STATE2/ABSENT4 — PASS +0, FAIL-STATE +0, ABSENT +0. HEALTH232 hangsynth173+assets241 FAILs were TRANSIENT-RACE per SHAFIX92 rc0 now (landed after HEALTH232 logs); this sweep shafix92 PASS rc0 with live hangsynth173+assets241 PASS-live. New-list hangsynth174 FAIL-STATE and assets242 FAIL-STATE; push286 still ABSENT-SKIP; push287/release216/tmpimage253 ABSENT at turn.
- ABSENT-SKIP: 4 at turn — `scripts/test-push286.py`, `scripts/test-push287.py`, `scripts/test-release216.py`, `scripts/test-tmpimage253.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health233-test-shafix71-substitute.log`).
  `scripts/test-health232.py` PRESENT 6098 B at prerun/turn/endprobe; `HEALTH232-AUDIT.md` PRESENT 18098 B at prerun/endprobe;
  `scripts/test-health231.py` PRESENT 4959 B at prerun/turn/endprobe; `HEALTH231-AUDIT.md` PRESENT 16701 B at prerun/endprobe;
  `scripts/test-push286.py` ABSENT at prerun/turn/endprobe; `PUSH286-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-push287.py` ABSENT at prerun/turn/endprobe; `PUSH287-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix92.py` PRESENT 5945 B at prerun/turn/endprobe; `SHAFIX92-AUDIT.md` PRESENT 6882 B at prerun/endprobe;
  `scripts/test-stockready47.py` PRESENT 9729 B at prerun/turn/endprobe; `STOCKREADY47-AUDIT.md` PRESENT 10054 B at prerun/endprobe;
  `scripts/test-hangsynth174.py` PRESENT 19747 B at prerun/turn/endprobe; root `HANGSYNTH174-AUDIT.md` ABSENT at prerun/endprobe (`acpi/HANGSYNTH174-AUDIT.md` PRESENT 71479 B at prerun, PRESENT 71560 B at endprobe);
  `scripts/test-release216.py` ABSENT at prerun/turn/endprobe; `RELEASE216-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-assets242.py` PRESENT 26860 B at prerun/turn/endprobe; `ASSETS242-AUDIT.md` PRESENT 38032 B at prerun, PRESENT 38183 B at endprobe;
  `scripts/test-tmpimage253.py` ABSENT at prerun/turn, PRESENT 4147 B at endprobe; `TMPIMAGE253-AUDIT.md` PRESENT 20496 B at prerun/endprobe;
  `scripts/test-status188.py` PRESENT 16225 B at prerun/turn/endprobe; `STATUS188-AUDIT.md` PRESENT 54442 B at prerun/endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/turn/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe;
  `scripts/test-shafix71.py` PRESENT 2853 B at prerun/turn/endprobe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe.

## Results (13 table rows: 12 listed, 4 ABSENT-SKIP at turn, 1 substitute extra; 6 executed listed runs PASS + 2 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health232.py | 0 | (none) | logs/phase-health233-test-health232.py.log |
 | scripts/test-health231.py | 0 | (none) | logs/phase-health233-test-health231.py.log |
 | scripts/test-push286.py | ABSENT-SKIP | (none) | logs/phase-health233-test-push286.py.log |
 | scripts/test-push287.py | ABSENT-SKIP | (none) | logs/phase-health233-test-push287.py.log |
 | scripts/test-shafix92.py | 0 | (none) | logs/phase-health233-test-shafix92.py.log |
 | scripts/test-stockready47.py | 0 | (none) | logs/phase-health233-test-stockready47.py.log |
 | scripts/test-hangsynth174.py | 1 | FAIL MISSING token: e49d1e39c00f724de7ab3d487144a3ec11a6e409 | logs/phase-health233-test-hangsynth174.py.log |
 | scripts/test-release216.py | ABSENT-SKIP | (none) | logs/phase-health233-test-release216.py.log |
 | scripts/test-assets242.py | 1 | RESULT FAIL missing=['7317450752', '7317426176', '7317405696', '36814.128/42229.128/36828.128', '36814.006/42229.006/36828.006'] | logs/phase-health233-test-assets242.py.log |
 | scripts/test-tmpimage253.py | ABSENT-SKIP | (none) | logs/phase-health233-test-tmpimage253.py.log |
 | scripts/test-status188.py | 0 | (none) | logs/phase-health233-test-status188.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health233-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health233-test-shafix71-substitute.log |

Per-log overall lines: health232 `PASS`;
health231 `PASS`;
push286 `ABSENT-SKIP scripts/test-push286.py absent at turn`;
push287 `ABSENT-SKIP scripts/test-push287.py absent at turn`;
shafix92 `PASS`;
stockready47 `PASS`;
hangsynth174 `RESULT FAIL: 1 checks failed`;
release216 `ABSENT-SKIP scripts/test-release216.py absent at turn`;
assets242 `RESULT FAIL missing=['7317450752', '7317426176', '7317405696', '36814.128/42229.128/36828.128', '36814.006/42229.006/36828.006']`;
tmpimage253 `ABSENT-SKIP scripts/test-tmpimage253.py absent at turn`;
status188 `RESULT PASS`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push286/push287 ABSENT-SKIP at turn, no remote-eq-HEAD lag failure line executed (TRANSIENT-RACE count 0).

FAIL classification:

- FAIL-STATE: 2 — `scripts/test-hangsynth174.py`, `scripts/test-assets242.py`.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push286/push287 ABSENT-SKIP at turn).
- ENV: 0 (no rc 124/timeout), one logged executed run each, FAIL not retried (2).
- ABSENT: 4 — `scripts/test-push286.py`, `scripts/test-push287.py`, `scripts/test-release216.py`, `scripts/test-tmpimage253.py` absent at turn.
- PASS: 6 — `scripts/test-health232.py`, `scripts/test-health231.py`, `scripts/test-shafix92.py`, `scripts/test-stockready47.py`, `scripts/test-status188.py`, `scripts/test-safety1.py`.
- TOTAL: 13 — 12 listed + 1 substitute extra (`scripts/test-shafix71.py`).
- FAIL harnesses (2): scripts/test-hangsynth174.py, scripts/test-assets242.py
- FAIL-STATE harnesses (2): scripts/test-hangsynth174.py, scripts/test-assets242.py
- TRANSIENT-RACE harnesses (0): (none)
- ABSENT harnesses (4): scripts/test-push286.py, scripts/test-push287.py, scripts/test-release216.py, scripts/test-tmpimage253.py
- PASS harnesses (6): scripts/test-health232.py, scripts/test-health231.py, scripts/test-shafix92.py, scripts/test-stockready47.py, scripts/test-status188.py, scripts/test-safety1.py
- `scripts/test-health232.py` — PASS rc0: script PRESENT 6098 B; `HEALTH232-AUDIT.md` PRESENT 18098 B; `PASS`; seed line `ok   seed: flipped count PASS: 6->5 rejected`.
- `scripts/test-health231.py` — PASS rc0: script PRESENT 4959 B; `HEALTH231-AUDIT.md` PRESENT 16701 B; `PASS`; seed line `ok   seed: flipped count PASS: 7->6 rejected`.
- `scripts/test-push286.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH286-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-push287.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH287-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix92.py` — PASS rc0: script PRESENT 5945 B; `SHAFIX92-AUDIT.md` PRESENT 6882 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live lines `ok  live hangsynth173 PASS-live rc=0 PASS=True`, `ok  live assets241 PASS-live rc=0 PASS=True`; verdict verbatim `Verdict: TRANSIENT-RACE-STOP-no-edit`. HEALTH232 hangsynth173+assets241 FAILs were TRANSIENT-RACE per SHAFIX92 rc0 now (landed after HEALTH232 logs); HEAD cf409d2e149c0891a872f258aa3ba640863dab27 PUSH285, actual start governs `cf409d2e149c0891a872f258aa3ba640863dab27`.
- `scripts/test-stockready47.py` — PASS rc0: script PRESENT 9729 B; `STOCKREADY47-AUDIT.md` PRESENT 10054 B; `PASS`.
- `scripts/test-hangsynth174.py` — FAIL-STATE rc1: script PRESENT 19747 B; root `HANGSYNTH174-AUDIT.md` ABSENT at prerun/endprobe; `acpi/HANGSYNTH174-AUDIT.md` PRESENT 71479 B at prerun, PRESENT 71560 B at endprobe; overall `RESULT FAIL: 1 checks failed`; preamble `snapshot-or-absent PRESENT: RELEASE214-AUDIT.md`; fail lines verbatim: `FAIL MISSING token: e49d1e39c00f724de7ab3d487144a3ec11a6e409`.
- `scripts/test-release216.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `RELEASE216-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-assets242.py` — FAIL-STATE rc1: script PRESENT 26860 B; `ASSETS242-AUDIT.md` PRESENT 38032 B at prerun, PRESENT 38183 B at endprobe; overall `RESULT FAIL missing=['7317450752', '7317426176', '7317405696', '36814.128/42229.128/36828.128', '36814.006/42229.006/36828.006']`.
- `scripts/test-tmpimage253.py` — ABSENT-SKIP: script ABSENT at prerun/turn, PRESENT 4147 B at endprobe; `TMPIMAGE253-AUDIT.md` PRESENT 20496 B at prerun/endprobe.
- `scripts/test-status188.py` — PASS rc0: script PRESENT 16225 B; `STATUS188-AUDIT.md` PRESENT 54442 B; overall `RESULT PASS`.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; overall `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name pre-existing 3673 B at prerun/endprobe, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS188 — in flight per brief, executed PASS here:
  `scripts/test-status188.py` PRESENT 16225 B at prerun/turn/endprobe; `STATUS188-AUDIT.md` PRESENT 54442 B at prerun/endprobe.
- RELEASE216 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-release216.py` ABSENT at prerun/turn/endprobe; `RELEASE216-AUDIT.md` ABSENT at prerun/endprobe.
- HANGSYNTH174 — in flight per brief, executed FAIL-STATE here:
  `scripts/test-hangsynth174.py` PRESENT 19747 B at prerun/turn/endprobe; root `HANGSYNTH174-AUDIT.md` ABSENT, `acpi/HANGSYNTH174-AUDIT.md` PRESENT 71479 B at prerun, PRESENT 71560 B at endprobe.
- ASSETS242 — in flight per brief, executed FAIL-STATE here:
  `scripts/test-assets242.py` PRESENT 26860 B at prerun/turn/endprobe; `ASSETS242-AUDIT.md` PRESENT 38032 B at prerun, PRESENT 38183 B at endprobe.
- TMPIMAGE253 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-tmpimage253.py` ABSENT at prerun/turn, PRESENT 4147 B at endprobe; `TMPIMAGE253-AUDIT.md` PRESENT 20496 B at prerun/endprobe.
- STOCKREADY47 — in flight per brief, executed PASS here:
  `scripts/test-stockready47.py` PRESENT 9729 B at prerun/turn/endprobe; `STOCKREADY47-AUDIT.md` PRESENT 10054 B at prerun/endprobe.
- PUSH286 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push286.py` ABSENT at prerun/turn/endprobe; `PUSH286-AUDIT.md` ABSENT at prerun/endprobe.

## Harness / seed / cleanup

- Harness: `scripts/test-health233.py` (stdlib only, token asserts on this audit; default validates `HEALTH233-AUDIT.md`, `<path>` validates that file instead).
- Seed: flipped count token in tmp copy must FAIL rc1; harness internal seed line `ok   seed: flipped count PASS: 6->5 rejected` (flips `PASS: 6` to `PASS: 5`, count token rejected). tmp audit FAIL rc1 expected via seed run (`logs/phase-health233-seed.log`).
- Post-cleanup PASS: `scripts/test-health233.py` PASS rc0 after tmp seed copy removed (`logs/phase-health233-test-health233.py.log`, `logs/phase-health233-cleanup.log`).
- Scratch `tmp/phase-health233/` removed at end; verify absent recorded in cleanup log.
- Delta vs HEALTH232: PASS6/FAIL-STATE2/ABSENT4 (HEALTH232) -> PASS6/FAIL-STATE2/ABSENT4 (HEALTH233); PASS6/FAIL-STATE2/ABSENT4-push286,push287,release216,tmpimage253; prior PASS6/FAIL-STATE2/ABSENT4-push285,push286,release214,tmpimage252.
- Runner note: HEALTH233 harness seed flips `PASS: 6` -> `PASS: 5`; also quoted prior seed lines `ok   seed: flipped count PASS: 6->5 rejected` and `ok   seed: flipped count PASS: 7->6 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`.
