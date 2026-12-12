# SHAFIX102-AUDIT — HEALTH273 FAIL recheck (hangsynth200)

Lane SHAFIX102 (LIGHT only, no emulation/QEMU ever, no builds/compiles; Python only `nice -n 10` ≤60s; scratch only `tmp/phase-shafix102/`, removed at end verified absent).
Evidence: `logs/phase-shafix102-*.log`, never staged by this lane.
HEALTH273-AUDIT.md: PASS8 FAIL1 ABSENT3 (PASS8/FAIL1/ABSENT3); HEAD start 51b5981fc18f32f29436e2dc46e14815040d69a4 sweep-end same, endprobe 62d86e9520239bfe2eca67df3c2bf5b4b7cf298c; FAIL `scripts/test-hangsynth200.py` rc1 `RESULT FAIL: 34 checks failed`; Traceback count: 0. Note hangsynth200 lane may have been in-flight during sweep (it completed after).

Verdict: TRANSIENT-RACE-STOP-no-edit
- `scripts/test-hangsynth200.py`: TRANSIENT-RACE-STOP-no-edit

## HEALTH273 FAIL lines verbatim

- hangsynth200 (`logs/phase-health273-test-hangsynth200.log`): rc=1; `FAIL MISSING token: PHOTOREC50-or-absent`; `FAIL MISSING token: PHONEREADY52-or-absent`; `FAIL MISSING token: PITGATE49-or-absent`; `FAIL MISSING token: DEVSESS52-or-absent`; `FAIL MISSING token: RELEASE257-or-absent`; `FAIL MISSING token: PHONEREADY52-FOLDED-V198-CLOSURE-WORDS-FLASH-STOP-UNCHANGED`; `FAIL MISSING token: PITGATE49-FOLDED-V197-CLOSURE-WORDS-FLASH-STOP-UNCHANGED`; `FAIL MISSING token: DEVSESS52-FOLDED-V197-CLOSURE-WORDS-FLASH-STOP-UNCHANGED`; `FAIL MISSING token: version folded STOCKREADY54 at v196`; `FAIL MISSING token: version folded STOCKSESS53 at v196`; `FAIL MISSING token: version folded PHOTOREC49 at v195`; `FAIL MISSING token: version folded PHONEREADY51 at v195`; `FAIL MISSING token: version folded PITGATE48 at v194`; `FAIL MISSING token: version folded DEVSESS51 at v194`; `FAIL MISSING token: version folded STOCKREADY53 at v193`; `FAIL MISSING token: version folded STOCKSESS52 at v193`; `FAIL MISSING token: version folded PHOTOREC48 at v192`; `FAIL MISSING token: version folded PHONEREADY50 at v192`; `FAIL MISSING token: version folded PITGATE47 at v191`; `FAIL MISSING token: version folded DEVSESS50 at v191`; `FAIL MISSING token: 6375 B`; `FAIL MISSING token: 11291 B`; `FAIL MISSING token: test-photorec50.py`; `FAIL MISSING token: 7564 B`; `FAIL MISSING token: test-phoneready52.py`; `FAIL MISSING token: 11837 B`; `FAIL MISSING token: 140 lines`; `FAIL MISSING token: 11637 B`; `FAIL MISSING token: lines <=52 (got 52)`; `FAIL MISSING token: 651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe`; `FAIL MISSING token: count 3 `stale``; `FAIL MISSING token: count 9 `STALE``; `FAIL MISSING token: count 6 `STALE``; `FAIL MISSING token: count 8 `stale``; `RESULT FAIL: 34 checks failed`
- HEALTH273 context: `scripts/test-hangsynth200.py` ABSENT at prerun, PRESENT at turn/endprobe (13738 B at endprobe), `HANGSYNTH200-AUDIT.md` ABSENT at prerun/endprobe (harness audit path is `acpi/HANGSYNTH200-AUDIT.md`). HEAD at turn `51b5981fc18f32f29436e2dc46e14815040d69a4`.
- Traceback count: 0 (no retry in HEALTH273).

## Recheck NOW (once, ≤60s)

- `scripts/test-hangsynth200.py` rc=0 NOW: `RESULT PASS`; `rc=0` (`logs/phase-shafix102-repro.log`).
- HEAD now `62d86e9520239bfe2eca67df3c2bf5b4b7cf298c` (HEALTH273 HEAD start/sweep-end was `51b5981fc18f32f29436e2dc46e14815040d69a4`, endprobe `62d86e9520239bfe2eca67df3c2bf5b4b7cf298c`).
- Sizes now: `scripts/test-hangsynth200.py` 13738 B (same as HEALTH273 endprobe); `acpi/HANGSYNTH200-AUDIT.md` 78227 B PRESENT now; `HEALTH273-AUDIT.md` 26738 B (`logs/phase-shafix102-stat.log`).
- ABSENT-in-flight alternative not applicable: harness/audit PRESENT now, PASS-live rc0 (not ABSENT).

## Classification

- PASS rc0 NOW = TRANSIENT-RACE (hangsynth200 harness/audit landing in-flight during HEALTH273 sweep: script ABSENT at prerun, audit ABSENT at prerun/endprobe then PRESENT 78227 B at recheck, HEAD moved 51b5981fc18f32f29436e2dc46e14815040d69a4 -> 62d86e9520239bfe2eca67df3c2bf5b4b7cf298c): STOP, NO edits to harness/audit.
- successor/status recheck: hangsynth200 PASS-live rc0 now, HEAD `62d86e9520239bfe2eca67df3c2bf5b4b7cf298c` (= HEALTH273 endprobe); `acpi/HANGSYNTH200-AUDIT.md` PRESENT 78227 B at recheck; no genuine FAIL reproduced, so no harness token fix, no edit to `scripts/test-hangsynth200.py` or `acpi/HANGSYNTH200-AUDIT.md`.
- GENUINE-FIX: none (no files changed under `scripts/test-hangsynth200.py`, `acpi/HANGSYNTH200-AUDIT.md`).

## Harness / seed / cleanup

- Harness: `scripts/test-shafix102.py` (stdlib only, token asserts on this audit + live rerun of hangsynth200 expecting rc0 PASS, or ABSENT-in-flight stated if absent; `<path>` validates that file instead).
- Live lines: `ok  live hangsynth200 PASS-live rc=0 PASS=True`
- Seed: `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; tmp audit copy flipped → FAIL rc1 (`logs/phase-shafix102-seed.log`).
- Post-cleanup PASS: `scripts/test-shafix102.py` PASS rc0 after tmp seed copy removed (`logs/phase-shafix102-test-shafix102.log`, `logs/phase-shafix102-postcleanup.log`, `logs/phase-shafix102-cleanup.log`).
- Scratch `tmp/phase-shafix102/` removed at end; verify absent recorded in cleanup log.
- Deliverables: SHAFIX102-AUDIT.md, scripts/test-shafix102.py, logs/phase-shafix102-*.log only.
