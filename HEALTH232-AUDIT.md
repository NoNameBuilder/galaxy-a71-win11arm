# HEALTH232-AUDIT — harness health snapshot #232 (health231, health230, push285, push286, shafix91, photorec42, hangsynth173, release214, assets241, tmpimage252, status187, safety1; 12 listed, 6 executed PASS listed, 2 executed FAIL listed, 4 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH232 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health232/`, removed at end).
Evidence: `logs/phase-health232-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried (2 this sweep, no retry).

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) pre-existing 3673 B at prerun/endprobe, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push285 ABSENT-SKIP at turn
(`logs/phase-health232-test-push285.py.log`), push286 ABSENT-SKIP at turn
(`logs/phase-health232-test-push286.py.log`), no remote-eq-HEAD line executed there.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH232 in-flight state: brief states in-flight
STATUS187/RELEASE214/HANGSYNTH173/ASSETS241/TMPIMAGE252/PHOTOREC42/PUSH285
(HEALTH231 push284+hangsynth172 FAILs were TRANSIENT-RACE per SHAFIX91 rc0 now, landed after HEALTH231 logs; HEAD a054e7cbd894af1e6326720647ec171a6dc00c55; actual start governs).
HEAD start/headstart/prerun `a054e7cbd894af1e6326720647ec171a6dc00c55`, HEAD turns/endprobe `a054e7cbd894af1e6326720647ec171a6dc00c55` (actual start governs `a054e7cbd894af1e6326720647ec171a6dc00c55`).

## HEAD (start/end)

- HEAD start (headstart): `a054e7cbd894af1e6326720647ec171a6dc00c55`
  (`logs/phase-health232-headstart.log`).
- HEAD prerun: `a054e7cbd894af1e6326720647ec171a6dc00c55`.
- HEAD turns: 12 listed + substitute at `a054e7cbd894af1e6326720647ec171a6dc00c55` (HEAD-at-turn in each log; stable through sweep turns).
- HEAD endprobe: `a054e7cbd894af1e6326720647ec171a6dc00c55` (stable through sweep turns).
- HEAD end: see `logs/phase-health232-seed.log`, `logs/phase-health232-cleanup.log`, `logs/phase-health232-test-health232.py.log` at audit write; actual end governs there. Endprobe HEAD quoted above `a054e7cbd894af1e6326720647ec171a6dc00c55`.
- HEALTH231 HEAD start `a054e7cbd894af1e6326720647ec171a6dc00c55` → endprobe `a054e7cbd894af1e6326720647ec171a6dc00c55` (HEALTH231 PASS7/FAIL-STATE2/ABSENT3-push285,assets240,status187); brief HEALTH232 context HEAD `a054e7cbd894af1e6326720647ec171a6dc00c55` (actual start governs `a054e7cbd894af1e6326720647ec171a6dc00c55`).
- HEALTH230 HEAD start `e49d1e39c00f724de7ab3d487144a3ec11a6e409` → endprobe `e49d1e39c00f724de7ab3d487144a3ec11a6e409` (HEALTH230 PASS8/ABSENT4, per HEALTH231 audit).
- Delta vs HEALTH231 (PASS7/FAIL-STATE2/ABSENT3): now PASS6/FAIL-STATE2/ABSENT4 — PASS -1, FAIL-STATE +0, ABSENT +1. HEALTH231 push284+hangsynth172 FAILs were TRANSIENT-RACE per SHAFIX91 rc0 now (landed after HEALTH231 logs); this sweep shafix91 PASS rc0 with live push284+hangsynth172 PASS-live. New-list hangsynth173 FAIL-STATE and assets241 FAIL-STATE; status187 executed PASS this sweep (ABSENT in HEALTH231); push285 still ABSENT-SKIP; push286/release214/tmpimage252 ABSENT at turn.
- ABSENT-SKIP: 4 at turn — `scripts/test-push285.py`, `scripts/test-push286.py`, `scripts/test-release214.py`, `scripts/test-tmpimage252.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health232-test-shafix71-substitute.log`).
  `scripts/test-health231.py` PRESENT 4959 B at prerun/turn/endprobe; `HEALTH231-AUDIT.md` PRESENT 16701 B at prerun/endprobe;
  `scripts/test-health230.py` PRESENT 3991 B at prerun/turn/endprobe; `HEALTH230-AUDIT.md` PRESENT 14827 B at prerun/endprobe;
  `scripts/test-push285.py` ABSENT at prerun/turn/endprobe; `PUSH285-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-push286.py` ABSENT at prerun/turn/endprobe; `PUSH286-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix91.py` PRESENT 4776 B at prerun/turn/endprobe; `SHAFIX91-AUDIT.md` PRESENT 6382 B at prerun/endprobe;
  `scripts/test-photorec42.py` PRESENT 7495 B at prerun/turn/endprobe; `PHOTOREC42-AUDIT.md` PRESENT 12491 B at prerun/endprobe;
  `scripts/test-hangsynth173.py` PRESENT 17912 B at prerun/turn/endprobe; root `HANGSYNTH173-AUDIT.md` ABSENT at prerun/endprobe (`acpi/HANGSYNTH173-AUDIT.md` PRESENT 61266 B at prerun/endprobe);
  `scripts/test-release214.py` ABSENT at prerun/turn/endprobe; `RELEASE214-AUDIT.md` PRESENT 29411 B at prerun/endprobe;
  `scripts/test-assets241.py` PRESENT 26177 B at prerun/turn/endprobe; `ASSETS241-AUDIT.md` PRESENT 37721 B at prerun/endprobe;
  `scripts/test-tmpimage252.py` ABSENT at prerun/turn/endprobe; `TMPIMAGE252-AUDIT.md` ABSENT at prerun, PRESENT 20801 B at endprobe;
  `scripts/test-status187.py` PRESENT 16674 B at prerun/turn/endprobe; `STATUS187-AUDIT.md` PRESENT 55583 B at prerun/endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/turn/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe;
  `scripts/test-shafix71.py` PRESENT 2853 B at prerun/turn/endprobe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe.

## Results (13 table rows: 12 listed, 4 ABSENT-SKIP at turn, 1 substitute extra; 6 executed listed runs PASS + 2 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health231.py | 0 | (none) | logs/phase-health232-test-health231.py.log |
 | scripts/test-health230.py | 0 | (none) | logs/phase-health232-test-health230.py.log |
 | scripts/test-push285.py | ABSENT-SKIP | (none) | logs/phase-health232-test-push285.py.log |
 | scripts/test-push286.py | ABSENT-SKIP | (none) | logs/phase-health232-test-push286.py.log |
 | scripts/test-shafix91.py | 0 | (none) | logs/phase-health232-test-shafix91.py.log |
 | scripts/test-photorec42.py | 0 | (none) | logs/phase-health232-test-photorec42.py.log |
 | scripts/test-hangsynth173.py | 1 | FAIL MISSING token: DEVSESS44-or-absent; FAIL MISSING token: STOCKREADY45-FOLDED-V169-CLOSURE-WORDS-FLASH-STOP-UNCHANGED; FAIL MISSING token: STOCKSESS44-FOLDED-V169-CLOSURE-WORDS-FLASH-STOP-UNCHANGED; FAIL MISSING token: PHOTOREC40-FOLDED-V168-CLOSURE-WORDS-FLASH-STOP-UNCHANGED; FAIL MISSING token: PHONEREADY42-FOLDED-V168-CLOSURE-WORDS-FLASH-STOP-UNCHANGED; FAIL MISSING token: version folded STOCKREADY45 at v169; FAIL MISSING token: version folded STOCKSESS44 at v169; FAIL MISSING token: version folded PHOTOREC40 at v168; FAIL MISSING token: version folded PHONEREADY42 at v168; FAIL MISSING token: 5052183091236757247c70d546acdd4816f83e7a; FAIL MISSING token: b8c0526d6b57ea861315a1d973c8a16d2bd278f4; FAIL MISSING token: STOCK-READY.md; FAIL MISSING token: 48c0dff12bbf47398384741b8a6b48fd0dbf271b; FAIL MISSING token: 812d238c0b2a8b1291003bcd96236df9684fac51; FAIL MISSING token: 812d238; FAIL MISSING token: BL-PRESENT: YES; FAIL MISSING token: 50958440; FAIL MISSING token: DL_CP_CSC_ANY_COUNT=0; FAIL MISSING token: SLOT-ORDER-PROVEN; FAIL MISSING token: VBMETA-PRESENT: YES; FAIL MISSING token: vbmeta.img.lz4:3339; FAIL MISSING token: Gate: bisect img 1517568 B must be ≤ BOOT size else STOP — do not flash (same-session print-pit/pit-parse).; FAIL MISSING token: not SPEC-STALE; FAIL MISSING token: STOCKREADY45 effect; FAIL MISSING token: STOCKSESS44 effect; FAIL MISSING token: PHOTOREC40-folded-v168; FAIL MISSING token: PHONEREADY42-folded-v168; FAIL live DEVSESS44-AUDIT.md missing token: No STALE DEVSESS1 token to list | logs/phase-health232-test-hangsynth173.py.log |
 | scripts/test-release214.py | ABSENT-SKIP | (none) | logs/phase-health232-test-release214.py.log |
 | scripts/test-assets241.py | 1 | RESULT FAIL missing=['046a34b9228f93cce79e75a876f78657bfd7aa2c'] | logs/phase-health232-test-assets241.py.log |
 | scripts/test-tmpimage252.py | ABSENT-SKIP | (none) | logs/phase-health232-test-tmpimage252.py.log |
 | scripts/test-status187.py | 0 | (none) | logs/phase-health232-test-status187.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health232-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health232-test-shafix71-substitute.log |

Per-log overall lines: health231 `PASS`;
health230 `PASS`;
push285 `ABSENT-SKIP scripts/test-push285.py absent at turn`;
push286 `ABSENT-SKIP scripts/test-push286.py absent at turn`;
shafix91 `PASS`;
photorec42 `OVERALL PASS`;
hangsynth173 `RESULT FAIL: 28 checks failed`;
release214 `ABSENT-SKIP scripts/test-release214.py absent at turn`;
assets241 `RESULT FAIL missing=['046a34b9228f93cce79e75a876f78657bfd7aa2c']`;
tmpimage252 `ABSENT-SKIP scripts/test-tmpimage252.py absent at turn`;
status187 `RESULT PASS`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push285/push286 ABSENT-SKIP at turn, no remote-eq-HEAD lag failure line executed (TRANSIENT-RACE count 0).

FAIL classification:

- FAIL-STATE: 2 — `scripts/test-hangsynth173.py`, `scripts/test-assets241.py`.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push285/push286 ABSENT-SKIP at turn).
- ENV: 0 (no rc 124/timeout), one logged executed run each, FAIL not retried (2).
- ABSENT: 4 — `scripts/test-push285.py`, `scripts/test-push286.py`, `scripts/test-release214.py`, `scripts/test-tmpimage252.py` absent at turn.
- PASS: 6 — `scripts/test-health231.py`, `scripts/test-health230.py`, `scripts/test-shafix91.py`, `scripts/test-photorec42.py`, `scripts/test-status187.py`, `scripts/test-safety1.py`.
- TOTAL: 13 — 12 listed + 1 substitute extra (`scripts/test-shafix71.py`).
- FAIL harnesses (2): scripts/test-hangsynth173.py, scripts/test-assets241.py
- FAIL-STATE harnesses (2): scripts/test-hangsynth173.py, scripts/test-assets241.py
- TRANSIENT-RACE harnesses (0): (none)
- ABSENT harnesses (4): scripts/test-push285.py, scripts/test-push286.py, scripts/test-release214.py, scripts/test-tmpimage252.py
- PASS harnesses (6): scripts/test-health231.py, scripts/test-health230.py, scripts/test-shafix91.py, scripts/test-photorec42.py, scripts/test-status187.py, scripts/test-safety1.py
- `scripts/test-health231.py` — PASS rc0: script PRESENT 4959 B; `HEALTH231-AUDIT.md` PRESENT 16701 B; `PASS`; seed line `ok   seed: flipped count PASS: 7->6 rejected`.
- `scripts/test-health230.py` — PASS rc0: script PRESENT 3991 B; `HEALTH230-AUDIT.md` PRESENT 14827 B; `PASS`; seed line `ok   seed: flipped count PASS: 8->7 rejected`.
- `scripts/test-push285.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH285-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-push286.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH286-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix91.py` — PASS rc0: script PRESENT 4776 B; `SHAFIX91-AUDIT.md` PRESENT 6382 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live lines `ok  live push284 PASS-live rc=0 PASS=True`, `ok  live hangsynth172 PASS-live rc=0 PASS=True`; verdict verbatim `Verdict: TRANSIENT-RACE-STOP-no-edit`. HEALTH231 push284+hangsynth172 FAILs were TRANSIENT-RACE per SHAFIX91 rc0 now (landed after HEALTH231 logs); HEAD a054e7cbd894af1e6326720647ec171a6dc00c55, actual start governs `a054e7cbd894af1e6326720647ec171a6dc00c55`. SHAFIX91 recheck lines: `OVERALL PASS (0 fail)`, `RESULT PASS`.
- `scripts/test-photorec42.py` — PASS rc0: script PRESENT 7495 B; `PHOTOREC42-AUDIT.md` PRESENT 12491 B; overall `RESULT passes=86 fails=0 scratch_absent=True`, `OVERALL PASS`.
- `scripts/test-hangsynth173.py` — FAIL-STATE rc1: script PRESENT 17912 B; root `HANGSYNTH173-AUDIT.md` ABSENT at prerun/endprobe; `acpi/HANGSYNTH173-AUDIT.md` PRESENT 61266 B; overall `RESULT FAIL: 28 checks failed`; preamble `snapshot-or-absent PRESENT: RELEASE213-AUDIT.md`; fail lines verbatim: `FAIL MISSING token: DEVSESS44-or-absent`; `FAIL MISSING token: STOCKREADY45-FOLDED-V169-CLOSURE-WORDS-FLASH-STOP-UNCHANGED`; `FAIL MISSING token: STOCKSESS44-FOLDED-V169-CLOSURE-WORDS-FLASH-STOP-UNCHANGED`; `FAIL MISSING token: PHOTOREC40-FOLDED-V168-CLOSURE-WORDS-FLASH-STOP-UNCHANGED`; `FAIL MISSING token: PHONEREADY42-FOLDED-V168-CLOSURE-WORDS-FLASH-STOP-UNCHANGED`; `FAIL MISSING token: version folded STOCKREADY45 at v169`; `FAIL MISSING token: version folded STOCKSESS44 at v169`; `FAIL MISSING token: version folded PHOTOREC40 at v168`; `FAIL MISSING token: version folded PHONEREADY42 at v168`; `FAIL MISSING token: 5052183091236757247c70d546acdd4816f83e7a`; `FAIL MISSING token: b8c0526d6b57ea861315a1d973c8a16d2bd278f4`; `FAIL MISSING token: STOCK-READY.md`; `FAIL MISSING token: 48c0dff12bbf47398384741b8a6b48fd0dbf271b`; `FAIL MISSING token: 812d238c0b2a8b1291003bcd96236df9684fac51`; `FAIL MISSING token: 812d238`; `FAIL MISSING token: BL-PRESENT: YES`; `FAIL MISSING token: 50958440`; `FAIL MISSING token: DL_CP_CSC_ANY_COUNT=0`; `FAIL MISSING token: SLOT-ORDER-PROVEN`; `FAIL MISSING token: VBMETA-PRESENT: YES`; `FAIL MISSING token: vbmeta.img.lz4:3339`; `FAIL MISSING token: Gate: bisect img 1517568 B must be ≤ BOOT size else STOP — do not flash (same-session print-pit/pit-parse).`; `FAIL MISSING token: not SPEC-STALE`; `FAIL MISSING token: STOCKREADY45 effect`; `FAIL MISSING token: STOCKSESS44 effect`; `FAIL MISSING token: PHOTOREC40-folded-v168`; `FAIL MISSING token: PHONEREADY42-folded-v168`; `FAIL live DEVSESS44-AUDIT.md missing token: No STALE DEVSESS1 token to list`.
- `scripts/test-release214.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `RELEASE214-AUDIT.md` PRESENT 29411 B at prerun/endprobe.
- `scripts/test-assets241.py` — FAIL-STATE rc1: script PRESENT 26177 B; `ASSETS241-AUDIT.md` PRESENT 37721 B; overall `RESULT FAIL missing=['046a34b9228f93cce79e75a876f78657bfd7aa2c']`.
- `scripts/test-tmpimage252.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `TMPIMAGE252-AUDIT.md` ABSENT at prerun, PRESENT 20801 B at endprobe.
- `scripts/test-status187.py` — PASS rc0: script PRESENT 16674 B; `STATUS187-AUDIT.md` PRESENT 55583 B; overall `RESULT PASS`.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; overall `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name pre-existing 3673 B at prerun/endprobe, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS187 — in flight per brief, executed PASS here:
  `scripts/test-status187.py` PRESENT 16674 B at prerun/turn/endprobe; `STATUS187-AUDIT.md` PRESENT 55583 B at prerun/endprobe.
- RELEASE214 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-release214.py` ABSENT at prerun/turn/endprobe; `RELEASE214-AUDIT.md` PRESENT 29411 B at prerun/endprobe.
- HANGSYNTH173 — in flight per brief, executed FAIL-STATE here:
  `scripts/test-hangsynth173.py` PRESENT 17912 B at prerun/turn/endprobe; root `HANGSYNTH173-AUDIT.md` ABSENT, `acpi/HANGSYNTH173-AUDIT.md` PRESENT 61266 B.
- ASSETS241 — in flight per brief, executed FAIL-STATE here:
  `scripts/test-assets241.py` PRESENT 26177 B at prerun/turn/endprobe; `ASSETS241-AUDIT.md` PRESENT 37721 B at prerun/endprobe.
- TMPIMAGE252 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-tmpimage252.py` ABSENT at prerun/turn/endprobe; `TMPIMAGE252-AUDIT.md` ABSENT at prerun, PRESENT 20801 B at endprobe.
- PHOTOREC42 — in flight per brief, executed PASS here:
  `scripts/test-photorec42.py` PRESENT 7495 B at prerun/turn/endprobe; `PHOTOREC42-AUDIT.md` PRESENT 12491 B at prerun/endprobe.
- PUSH285 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push285.py` ABSENT at prerun/turn/endprobe; `PUSH285-AUDIT.md` ABSENT at prerun/endprobe.

## Harness / seed / cleanup

- Harness: `scripts/test-health232.py` (stdlib only, token asserts on this audit; default validates `HEALTH232-AUDIT.md`, `<path>` validates that file instead).
- Seed: flipped count token in tmp copy must FAIL rc1; harness internal seed line `ok   seed: flipped count PASS: 6->5 rejected` (flips `PASS: 6` to `PASS: 5`, count token rejected). tmp audit FAIL rc1 expected via seed run (`logs/phase-health232-seed.log`).
- Post-cleanup PASS: `scripts/test-health232.py` PASS rc0 after tmp seed copy removed (`logs/phase-health232-test-health232.py.log`, `logs/phase-health232-cleanup.log`).
- Scratch `tmp/phase-health232/` removed at end; verify absent recorded in cleanup log.
- Delta vs HEALTH231: PASS7/FAIL-STATE2/ABSENT3 (HEALTH231) -> PASS6/FAIL-STATE2/ABSENT4 (HEALTH232); PASS6/FAIL-STATE2/ABSENT4-push285,push286,release214,tmpimage252; prior PASS7/FAIL-STATE2/ABSENT3-push285,assets240,status187.
- Runner note: HEALTH232 harness seed flips `PASS: 6` -> `PASS: 5`; also quoted prior seed lines `ok   seed: flipped count PASS: 7->6 rejected` and `ok   seed: flipped count PASS: 8->7 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`.
