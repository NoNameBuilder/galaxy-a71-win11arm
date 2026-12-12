# HEALTH231-AUDIT — harness health snapshot #231 (health230, health229, push284, push285, shafix90, pitgate41, hangsynth172, release212, assets240, tmpimage250, status187, safety1; 12 listed, 7 executed PASS listed, 2 executed FAIL listed, 3 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH231 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health231/`, removed at end).
Evidence: `logs/phase-health231-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried (2 this sweep, no retry).

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) pre-existing 3673 B at prerun/endprobe, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push284 executed FAIL-STATE with
`PASS remote-eq-HEAD remote=a054e7cbd894af1e6326720647ec171a6dc00c55 HEAD=a054e7cbd894af1e6326720647ec171a6dc00c55 COMMIT=a054e7cbd894af1e6326720647ec171a6dc00c55`
(no lag), push285 ABSENT-SKIP at turn
(`logs/phase-health231-test-push285.py.log`), no remote-eq-HEAD line executed there.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH231 in-flight state: brief states in-flight
STATUS187/RELEASE212/HANGSYNTH172/ASSETS240/TMPIMAGE250/PITGATE41/PUSH284
(HEALTH230 HEAD e49d1e39c00f724de7ab3d487144a3ec11a6e409 stable PASS8/ABSENT4; actual start governs).
HEAD start/headstart/prerun `a054e7cbd894af1e6326720647ec171a6dc00c55`, HEAD turns/endprobe `a054e7cbd894af1e6326720647ec171a6dc00c55` (actual start governs `a054e7cbd894af1e6326720647ec171a6dc00c55`).

## HEAD (start/end)

- HEAD start (headstart): `a054e7cbd894af1e6326720647ec171a6dc00c55`
  (`logs/phase-health231-headstart.log`).
- HEAD prerun: `a054e7cbd894af1e6326720647ec171a6dc00c55`.
- HEAD turns: 12 listed + substitute at `a054e7cbd894af1e6326720647ec171a6dc00c55` (HEAD-at-turn in each log; stable through sweep turns).
- HEAD endprobe: `a054e7cbd894af1e6326720647ec171a6dc00c55` (stable through sweep turns).
- HEAD end: see `logs/phase-health231-seed.log`, `logs/phase-health231-cleanup.log`, `logs/phase-health231-test-health231.py.log` at audit write; actual end governs there. Endprobe HEAD quoted above `a054e7cbd894af1e6326720647ec171a6dc00c55`.
- HEALTH230 HEAD start `e49d1e39c00f724de7ab3d487144a3ec11a6e409` → endprobe `e49d1e39c00f724de7ab3d487144a3ec11a6e409` (HEALTH230 PASS8/ABSENT4-push284,push285,release212,status186); brief HEALTH231 context HEAD `e49d1e39c00f724de7ab3d487144a3ec11a6e409` stable PASS8/ABSENT4 (actual start governs `a054e7cbd894af1e6326720647ec171a6dc00c55`).
- Delta vs HEALTH230 (PASS8/ABSENT4): now PASS7/FAIL-STATE2/ABSENT3 — PASS -1, FAIL-STATE +2, ABSENT -1. Push284 executed FAIL-STATE this sweep (ABSENT in HEALTH230), release212 executed PASS this sweep (ABSENT in HEALTH230); pitgate41 PASS and tmpimage250 PASS are new-list PASS; hangsynth172 FAIL-STATE new-list; push285/assets240/status187 ABSENT at turn.
- ABSENT-SKIP: 3 at turn — `scripts/test-push285.py`, `scripts/test-assets240.py`, `scripts/test-status187.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health231-test-shafix71-substitute.log`).
  `scripts/test-health230.py` PRESENT 3991 B at prerun/turn/endprobe; `HEALTH230-AUDIT.md` PRESENT 14827 B at prerun/endprobe;
  `scripts/test-health229.py` PRESENT 4443 B at prerun/turn/endprobe; `HEALTH229-AUDIT.md` PRESENT 21281 B at prerun/endprobe;
  `scripts/test-push284.py` PRESENT 10997 B at prerun, 11034 B at endprobe; `PUSH284-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-push285.py` ABSENT at prerun/turn/endprobe; `PUSH285-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix90.py` PRESENT 3393 B at prerun/turn/endprobe; `SHAFIX90-AUDIT.md` PRESENT 3894 B at prerun/endprobe;
  `scripts/test-pitgate41.py` PRESENT 7998 B at prerun/turn/endprobe; `PITGATE41-AUDIT.md` PRESENT 9312 B at prerun/endprobe;
  `scripts/test-hangsynth172.py` PRESENT 17127 B at prerun/turn/endprobe; `HANGSYNTH172-AUDIT.md` ABSENT at root prerun/endprobe (`acpi/HANGSYNTH172-AUDIT.md` PRESENT 62742 B validated by script);
  `scripts/test-release212.py` PRESENT 15099 B at prerun/turn/endprobe; `RELEASE212-AUDIT.md` PRESENT 29838 B at prerun/endprobe;
  `scripts/test-assets240.py` ABSENT at prerun/turn/endprobe; `ASSETS240-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-tmpimage250.py` PRESENT 4176 B at prerun/turn/endprobe; `TMPIMAGE250-AUDIT.md` PRESENT 20811 B at prerun/endprobe;
  `scripts/test-status187.py` ABSENT at prerun/turn/endprobe; `STATUS187-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/turn/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe;
  `scripts/test-shafix71.py` PRESENT 2853 B at prerun/turn/endprobe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe.

## Results (13 table rows: 12 listed, 3 ABSENT-SKIP at turn, 1 substitute extra; 7 executed listed runs PASS + 2 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health230.py | 0 | (none) | logs/phase-health231-test-health230.py.log |
 | scripts/test-health229.py | 0 | (none) | logs/phase-health231-test-health229.py.log |
 | scripts/test-push284.py | 1 | FAIL show-eq-whitelist12; FAIL diff-eq-expected12; FAIL next-lanes-not-in-diff; FAIL push282-in-diff; FAIL status185-in-diff; FAIL release183-in-diff; FAIL health209-in-diff; FAIL assets196-in-diff; FAIL tmpimage184-in-diff; FAIL excluded-absent-diff; FAIL commit-blobs-total-229006B | logs/phase-health231-test-push284.py.log |
 | scripts/test-push285.py | ABSENT-SKIP | (none) | logs/phase-health231-test-push285.py.log |
 | scripts/test-shafix90.py | 0 | (none) | logs/phase-health231-test-shafix90.py.log |
 | scripts/test-pitgate41.py | 0 | (none) | logs/phase-health231-test-pitgate41.py.log |
 | scripts/test-hangsynth172.py | 1 | FAIL MISSING token: version folded PHOTOREC39 at v165; FAIL MISSING token: version folded PHONEREADY41 at v165 | logs/phase-health231-test-hangsynth172.py.log |
 | scripts/test-release212.py | 0 | (none) | logs/phase-health231-test-release212.py.log |
 | scripts/test-assets240.py | ABSENT-SKIP | (none) | logs/phase-health231-test-assets240.py.log |
 | scripts/test-tmpimage250.py | 0 | (none) | logs/phase-health231-test-tmpimage250.py.log |
 | scripts/test-status187.py | ABSENT-SKIP | (none) | logs/phase-health231-test-status187.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health231-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health231-test-shafix71-substitute.log |

Per-log overall lines: health230 `PASS`;
health229 `PASS`;
push284 `OVERALL FAIL (11 fail)`;
push285 `ABSENT-SKIP scripts/test-push285.py absent at turn`;
shafix90 `PASS`;
pitgate41 `RESULT PASS: 0 failure(s), 60 checks`;
hangsynth172 `RESULT FAIL: 2 checks failed`;
release212 `RESULT PASS`;
assets240 `ABSENT-SKIP scripts/test-assets240.py absent at turn`;
tmpimage250 `PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`;
status187 `ABSENT-SKIP scripts/test-status187.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push284 FAIL-STATE with remote-eq-HEAD PASS (no lag), push285 ABSENT-SKIP at turn, no remote-eq-HEAD lag failure (TRANSIENT-RACE count 0).

FAIL classification:

- FAIL-STATE: 2 — `scripts/test-push284.py`, `scripts/test-hangsynth172.py`.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push284 remote-eq-HEAD PASS, push285 ABSENT-SKIP at turn).
- ENV: 0 (no rc 124/timeout), one logged executed run each, FAIL not retried (2).
- ABSENT: 3 — `scripts/test-push285.py`, `scripts/test-assets240.py`, `scripts/test-status187.py` absent at turn.
- PASS: 7 — `scripts/test-health230.py`, `scripts/test-health229.py`, `scripts/test-shafix90.py`, `scripts/test-pitgate41.py`, `scripts/test-release212.py`, `scripts/test-tmpimage250.py`, `scripts/test-safety1.py`.
- TOTAL: 13 — 12 listed + 1 substitute extra (`scripts/test-shafix71.py`).
- FAIL harnesses (2): scripts/test-push284.py, scripts/test-hangsynth172.py
- FAIL-STATE harnesses (2): scripts/test-push284.py, scripts/test-hangsynth172.py
- TRANSIENT-RACE harnesses (0): (none)
- ABSENT harnesses (3): scripts/test-push285.py, scripts/test-assets240.py, scripts/test-status187.py
- PASS harnesses (7): scripts/test-health230.py, scripts/test-health229.py, scripts/test-shafix90.py, scripts/test-pitgate41.py, scripts/test-release212.py, scripts/test-tmpimage250.py, scripts/test-safety1.py
- `scripts/test-health230.py` — PASS rc0: script PRESENT 3991 B; `HEALTH230-AUDIT.md` PRESENT 14827 B; `PASS`; seed line `ok   seed: flipped count PASS: 8->7 rejected`.
- `scripts/test-health229.py` — PASS rc0: script PRESENT 4443 B; `HEALTH229-AUDIT.md` PRESENT 21281 B; `PASS`; seed line `ok   seed: flipped count PASS: 6->5 rejected`.
- `scripts/test-push284.py` — FAIL-STATE rc1: script PRESENT 10997 B at prerun, 11034 B at endprobe; `PUSH284-AUDIT.md` ABSENT at prerun/endprobe; overall `OVERALL FAIL (11 fail)`; remote line `PASS remote-eq-HEAD remote=a054e7cbd894af1e6326720647ec171a6dc00c55 HEAD=a054e7cbd894af1e6326720647ec171a6dc00c55 COMMIT=a054e7cbd894af1e6326720647ec171a6dc00c55`; fail lines verbatim: `FAIL show-eq-whitelist12 12 files actual=['ASSETS197-AUDIT.md', 'HEALTH210-AUDIT.md', 'PUSH283-AUDIT.md', 'RELEASE184-AUDIT.md', 'STATUS186-AUDIT.md', 'TMPIMAGE185-AUDIT.md', 'scripts/test-assets197.py', 'scripts/test-health210.py', 'scripts/test-push283.py', 'scripts/test-release184.py', 'scripts/test-status186.py', 'scripts/test-tmpimage185.py']`; `FAIL diff-eq-expected12 12 files extra=['ASSETS197-AUDIT.md', 'HEALTH210-AUDIT.md', 'PUSH283-AUDIT.md', 'RELEASE184-AUDIT.md', 'STATUS186-AUDIT.md', 'TMPIMAGE185-AUDIT.md', 'scripts/test-assets197.py', 'scripts/test-health210.py', 'scripts/test-push283.py', 'scripts/test-release184.py', 'scripts/test-status186.py', 'scripts/test-tmpimage185.py'] missing=['ASSETS196-AUDIT.md', 'HEALTH209-AUDIT.md', 'PUSH282-AUDIT.md', 'RELEASE183-AUDIT.md', 'STATUS185-AUDIT.md', 'TMPIMAGE184-AUDIT.md', 'scripts/test-assets196.py', 'scripts/test-health209.py', 'scripts/test-push282.py', 'scripts/test-release183.py', 'scripts/test-status185.py', 'scripts/test-tmpimage184.py']`; `FAIL next-lanes-not-in-diff`; `FAIL push282-in-diff`; `FAIL status185-in-diff`; `FAIL release183-in-diff`; `FAIL health209-in-diff`; `FAIL assets196-in-diff`; `FAIL tmpimage184-in-diff`; `FAIL excluded-absent-diff bad=['STATUS186-AUDIT.md', 'scripts/test-status186.py']`; `FAIL commit-blobs-total-229006B total=214725B`.
- `scripts/test-push285.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH285-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix90.py` — PASS rc0: script PRESENT 3393 B; `SHAFIX90-AUDIT.md` PRESENT 3894 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live line `ok   live hangsynth163 PASS-live rc=0 PASS=True`; verdict verbatim `Verdict: TRANSIENT-RACE-STOP-no-edit`. HEALTH219 hangsynth163 FAIL was TRANSIENT-RACE per SHAFIX90 rc0 now; HEAD a46b3071d168a57264537c157d3ee805ef354f69 PUSH276 (per SHAFIX90 audit), actual start governs `a054e7cbd894af1e6326720647ec171a6dc00c55`.
- `scripts/test-pitgate41.py` — PASS rc0: script PRESENT 7998 B; `PITGATE41-AUDIT.md` PRESENT 9312 B; overall `RESULT PASS: 0 failure(s), 60 checks`.
- `scripts/test-hangsynth172.py` — FAIL-STATE rc1: script PRESENT 17127 B; root `HANGSYNTH172-AUDIT.md` ABSENT at prerun/endprobe; `acpi/HANGSYNTH172-AUDIT.md` PRESENT 62742 B; overall `RESULT FAIL: 2 checks failed`; fail lines verbatim `FAIL MISSING token: version folded PHOTOREC39 at v165`, `FAIL MISSING token: version folded PHONEREADY41 at v165`.
- `scripts/test-release212.py` — PASS rc0: script PRESENT 15099 B; `RELEASE212-AUDIT.md` PRESENT 29838 B; overall `RESULT PASS`.
- `scripts/test-assets240.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `ASSETS240-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-tmpimage250.py` — PASS rc0: script PRESENT 4176 B; `TMPIMAGE250-AUDIT.md` PRESENT 20811 B; overall `PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status187.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `STATUS187-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; overall `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name pre-existing 3673 B at prerun/endprobe, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS187 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status187.py` ABSENT at prerun/turn/endprobe; `STATUS187-AUDIT.md` ABSENT at prerun/endprobe.
- RELEASE212 — in flight per brief, executed PASS here:
  `scripts/test-release212.py` PRESENT 15099 B at prerun/turn/endprobe; `RELEASE212-AUDIT.md` PRESENT 29838 B at prerun/endprobe.
- HANGSYNTH172 — in flight per brief, executed FAIL-STATE here:
  `scripts/test-hangsynth172.py` PRESENT 17127 B at prerun/turn/endprobe; root `HANGSYNTH172-AUDIT.md` ABSENT, `acpi/HANGSYNTH172-AUDIT.md` PRESENT 62742 B.
- ASSETS240 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets240.py` ABSENT at prerun/turn/endprobe; `ASSETS240-AUDIT.md` ABSENT at prerun/endprobe.
- TMPIMAGE250 — in flight per brief, executed PASS here:
  `scripts/test-tmpimage250.py` PRESENT 4176 B at prerun/turn/endprobe; `TMPIMAGE250-AUDIT.md` PRESENT 20811 B at prerun/endprobe.
- PITGATE41 — in flight per brief, executed PASS here:
  `scripts/test-pitgate41.py` PRESENT 7998 B at prerun/turn/endprobe; `PITGATE41-AUDIT.md` PRESENT 9312 B at prerun/endprobe.
- PUSH284 — in flight per brief, executed FAIL-STATE here:
  `scripts/test-push284.py` PRESENT 10997 B at prerun, 11034 B at endprobe; `PUSH284-AUDIT.md` ABSENT at prerun/endprobe.
- PUSH285 — listed here ABSENT-SKIP:
  `scripts/test-push285.py` ABSENT at prerun/turn/endprobe; `PUSH285-AUDIT.md` ABSENT at prerun/endprobe.

## Harness / seed / cleanup

- Harness: `scripts/test-health231.py` (stdlib only, token asserts on this audit; default validates `HEALTH231-AUDIT.md`, `<path>` validates that file instead).
- Seed: flipped count token in tmp copy must FAIL rc1; harness internal seed line `ok   seed: flipped count PASS: 7->6 rejected` (flips `PASS: 7` to `PASS: 6`, count token rejected). tmp audit FAIL rc1 expected via seed run (`logs/phase-health231-seed.log`).
- Post-cleanup PASS: `scripts/test-health231.py` PASS rc0 after tmp seed copy removed (`logs/phase-health231-test-health231.py.log`, `logs/phase-health231-cleanup.log`).
- Scratch `tmp/phase-health231/` removed at end; verify absent recorded in cleanup log.
- Delta vs HEALTH230: PASS8/ABSENT4 (HEALTH230) -> PASS7/FAIL-STATE2/ABSENT3 (HEALTH231); PASS7/FAIL-STATE2/ABSENT3-push285,assets240,status187; prior PASS8/FAIL-STATE0/ABSENT4-push284,push285,release212,status186.
- Runner note: HEALTH231 harness seed flips `PASS: 7` -> `PASS: 6`; also quoted prior seed lines `ok   seed: flipped count PASS: 8->7 rejected` and `ok   seed: flipped count PASS: 6->5 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`.
