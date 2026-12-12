# SHAFIX103-AUDIT — HEALTH277 FAIL recheck (hangsynth203, release265)

Lane SHAFIX103 (LIGHT only, no emulation/QEMU ever, no builds/compiles; Python only `nice -n 10` ≤60s each; scratch only `tmp/phase-shafix103/`, removed at end verified absent).
Evidence: `logs/phase-shafix103-*.log`, never staged by this lane.
HEALTH277-AUDIT.md: PASS4 FAIL2 ABSENT6 (PASS4/FAIL2/ABSENT6); HEAD start 7564aa7ec437ca04f751583c3fcf84a77c224c98 sweep-end same, endprobe same; FAIL `scripts/test-hangsynth203.py` rc1 and `scripts/test-release265.py` rc1; Traceback count: 0. Note both lanes may have been in-flight during sweep (both completed after).

Verdict: TRANSIENT-RACE-STOP-no-edit
- `scripts/test-hangsynth203.py`: TRANSIENT-RACE-STOP-no-edit
- `scripts/test-release265.py`: TRANSIENT-RACE-STOP-no-edit

## HEALTH277 FAIL lines verbatim

- hangsynth203 (`logs/phase-health277-test-hangsynth203.log`): rc=1; `RESULT FAIL: 5 checks failed`; `FAIL MISSING token: 6320 B`; `FAIL MISSING token: 11389 B`; `FAIL MISSING token: 30397 B`; `FAIL MISSING token: 14532 B`; `FAIL MISSING token: tmp/phase-hangsynth201`
- release265 (`logs/phase-health277-test-release265.log`): rc=1; `RESULT FAIL: 4 checks failed`; `FAIL  token 'test-release264' present`; `FAIL  token 'RELEASE263' present`; `FAIL  token 'DEVSESS53' present`; `FAIL  token 'PITGATE51' present`
- HEALTH277 context: `scripts/test-hangsynth203.py` PRESENT 20626 B at prerun, 20514 B at endprobe (external edit during sweep); `HANGSYNTH203-AUDIT.md` ABSENT at prerun/endprobe (root path); `scripts/test-release265.py` PRESENT 14532 B at prerun, 14535 B at endprobe (external edit during sweep); `RELEASE265-AUDIT.md` PRESENT 30556 B at prerun/endprobe. HEAD at turn `7564aa7ec437ca04f751583c3fcf84a77c224c98` in both logs.
- Traceback count: 0 (no retry in HEALTH277).

## Recheck NOW (once each, ≤60s)

- `scripts/test-hangsynth203.py` rc=0 NOW: `RESULT PASS`; `rc=0` (`logs/phase-shafix103-test-hangsynth203.log`).
- `scripts/test-release265.py` rc=0 NOW: `RESULT PASS`; `rc=0` (`logs/phase-shafix103-test-release265.log`); now `ok    token 'test-release265' present`; `ok    token 'RELEASE265' present`; `ok    token 'DEVSESS54' present`.
- HEAD now `7564aa7ec437ca04f751583c3fcf84a77c224c98` (same as HEALTH277 HEAD start/sweep-end/endprobe).
- Sizes now: `scripts/test-hangsynth203.py` 20457 B; `acpi/HANGSYNTH203-AUDIT.md` 97134 B PRESENT now; root `HANGSYNTH203-AUDIT.md` ABSENT; `scripts/test-release265.py` 14535 B; `RELEASE265-AUDIT.md` 30556 B; `HEALTH277-AUDIT.md` 20167 B (`logs/phase-shafix103-stat.log`).
- ABSENT-in-flight alternative not applicable: both harnesses PRESENT now, PASS-live rc0 (not ABSENT).

## Classification

- PASS rc0 NOW = TRANSIENT-RACE for both (hangsynth203 and release265 lanes in-flight during HEALTH277 sweep: scripts changed size during sweep, release265 tokens flipped from 264/263/DEVSESS53/PITGATE51 expectations to landed 265 tokens, hangsynth203 audit absent at sweep then PRESENT at `acpi/HANGSYNTH203-AUDIT.md` 97134 B at recheck): STOP, NO edits to either harness/audit.
- successor/status recheck: hangsynth203 PASS-live rc0 now and release265 PASS-live rc0 now, HEAD `7564aa7ec437ca04f751583c3fcf84a77c224c98`; no genuine FAIL reproduced, so no harness token fix, no edit to `scripts/test-hangsynth203.py`, `scripts/test-release265.py`, `acpi/HANGSYNTH203-AUDIT.md`, or `RELEASE265-AUDIT.md`.
- GENUINE-FIX: none (no files changed under `scripts/test-hangsynth203.py`, `scripts/test-release265.py`, `acpi/HANGSYNTH203-AUDIT.md`, `RELEASE265-AUDIT.md`).

## Harness / seed / cleanup

- Harness: `scripts/test-shafix103.py` (stdlib only, token asserts on this audit + live rerun of hangsynth203 and release265 expecting rc0 PASS, or ABSENT-in-flight stated if absent; `<path>` validates that file instead).
- Live lines: `ok  live hangsynth203 PASS-live rc=0 PASS=True`; `ok  live release265 PASS-live rc=0 PASS=True`
- Seed: `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; tmp audit copy flipped → FAIL rc1 (`logs/phase-shafix103-seed.log`).
- Post-cleanup PASS: `scripts/test-shafix103.py` PASS rc0 after tmp seed copy removed (`logs/phase-shafix103-test-shafix103.log`, `logs/phase-shafix103-postcleanup.log`, `logs/phase-shafix103-cleanup.log`).
- Scratch `tmp/phase-shafix103/` removed at end; verify absent recorded in cleanup log.
- Deliverables: SHAFIX103-AUDIT.md, scripts/test-shafix103.py, logs/phase-shafix103-*.log only.
