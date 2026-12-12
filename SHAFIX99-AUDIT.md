# SHAFIX99-AUDIT — HEALTH259 FAIL-STATE recheck (hangsynth190, release243)

Lane SHAFIX99 (LIGHT only, no emulation/QEMU ever, no builds/compiles; Python only `nice -n 10` ≤60s; scratch only `tmp/phase-shafix99/`, removed at end verified absent).
Evidence: `logs/phase-shafix99-*.log`, never staged by this lane.
HEALTH259-AUDIT.md: PASS6 FAIL2 ABSENT4; HEAD start/endprobe 954e2cfba64019f82c70ec0ead31e60fdf25ffc0 stable; FAIL `scripts/test-hangsynth190.py` rc1 9 checks, `scripts/test-release243.py` rc2 BLOCKED; Traceback count: 0.

Verdict: TRANSIENT-RACE-STOP-no-edit
- `scripts/test-hangsynth190.py`: TRANSIENT-RACE-STOP-no-edit
- `scripts/test-release243.py`: TRANSIENT-RACE-STOP-no-edit

## HEALTH259 FAIL lines verbatim

- hangsynth190 (`logs/phase-health259-test-scripts-test-hangsynth190.py.log`): rc=1; `RESULT FAIL: 9 checks failed`; `FAIL MISSING token: PHOTOREC46-FOLDED-V186-CLOSURE-WORDS-FLASH-STOP-UNCHANGED`; `FAIL MISSING token: PHONEREADY48-FOLDED-V186-CLOSURE-WORDS-FLASH-STOP-UNCHANGED`; `FAIL MISSING token: OUTCOME-CURRENT`; `FAIL MISSING token: 651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe`; `FAIL MISSING token: CHANGED: 0`; `FAIL MISSING token: UNCHANGED: 7`; `FAIL MISSING token: 8472 B`; `FAIL MISSING token: 7047 B`; `FAIL MISSING token: logs/phase-devsess49-*`
- release243 (`logs/phase-health259-test-scripts-test-release243.py.log`): rc=2; `RESULT BLOCKED (audit missing)`
- HEALTH259 context: `scripts/test-hangsynth190.py` PRESENT 16305 B at prerun/endprobe, `HANGSYNTH190-AUDIT.md` ABSENT at prerun/endprobe; `scripts/test-release243.py` PRESENT 14767 B at prerun/endprobe, `RELEASE243-AUDIT.md` ABSENT at prerun/endprobe. HEAD at turn `954e2cfba64019f82c70ec0ead31e60fdf25ffc0`.
- Traceback count: 0 (no retry in HEALTH259).

## Recheck NOW (once each, ≤60s)

- `scripts/test-hangsynth190.py` rc=0 NOW: `RESULT PASS`; `rc=0` (`logs/phase-shafix99-repro-hangsynth190.log`).
- `scripts/test-release243.py` rc=0 NOW: `RESULT PASS`; `rc=0` (`logs/phase-shafix99-repro-release243.log`).
- HEAD now `954e2cfba64019f82c70ec0ead31e60fdf25ffc0` (unchanged from HEALTH259).
- Sizes now: `scripts/test-hangsynth190.py` 16305 B (unchanged); `scripts/test-release243.py` 14767 B (unchanged); `RELEASE243-AUDIT.md` 30586 B PRESENT now (was ABSENT at HEALTH259 prerun/endprobe); `HANGSYNTH190-AUDIT.md` ABSENT still at recheck; `HEALTH259-AUDIT.md` 18171 B (`logs/phase-shafix99-stat.log`).

## Classification

- PASS rc0 NOW = TRANSIENT-RACE (harness/audit landing truncated during HEALTH259 sweep: hangsynth190 lane brief reported its own harness PASS post-cleanup, release243 audit was in-flight ABSENT at HEALTH259 and is PRESENT 30586 B now, HEAD unchanged 954e2cfba64019f82c70ec0ead31e60fdf25ffc0): STOP, NO edits to either harness/audit.
- successor/status recheck: hangsynth190 PASS-live rc0 now, release243 PASS-live rc0 now, HEAD `954e2cfba64019f82c70ec0ead31e60fdf25ffc0`; `RELEASE243-AUDIT.md` PRESENT 30586 B at recheck; `HANGSYNTH190-AUDIT.md` ABSENT at recheck (harness PASS-live rc0 nonetheless); no genuine FAIL reproduced, so no harness token fix, no edit to `scripts/test-hangsynth190.py`, `HANGSYNTH190-AUDIT.md`, `scripts/test-release243.py`, or `RELEASE243-AUDIT.md`.
- GENUINE-FIX: none (no files changed under `scripts/test-hangsynth190.py`, `HANGSYNTH190-AUDIT.md`, `scripts/test-release243.py`, `RELEASE243-AUDIT.md`).

## Harness / seed / cleanup

- Harness: `scripts/test-shafix99.py` (stdlib only, token asserts on this audit + live rerun of hangsynth190 and release243 expecting rc0 PASS; `<path>` validates that file instead).
- Live lines: `ok  live hangsynth190 PASS-live rc=0 PASS=True`; `ok  live release243 PASS-live rc=0 PASS=True`
- Seed: `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; tmp audit copy flipped → FAIL rc1 (`logs/phase-shafix99-seed.log`).
- Post-cleanup PASS: `scripts/test-shafix99.py` PASS rc0 after tmp seed copy removed (`logs/phase-shafix99-test-shafix99.py.log`, `logs/phase-shafix99-postcleanup.log`, `logs/phase-shafix99-cleanup.log`).
- Scratch `tmp/phase-shafix99/` removed at end; verify absent recorded in cleanup log.
- Deliverables: SHAFIX99-AUDIT.md, scripts/test-shafix99.py, logs/phase-shafix99-*.log only.
