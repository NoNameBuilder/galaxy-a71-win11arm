# SHAFIX100-AUDIT — HEALTH266 FAIL-STATE recheck (status208)

Lane SHAFIX100 (LIGHT only, no emulation/QEMU ever, no builds/compiles; Python only `nice -n 10` ≤60s; scratch only `tmp/phase-shafix100/`, removed at end verified absent).
Evidence: `logs/phase-shafix100-*.log`, never staged by this lane.
HEALTH266-AUDIT.md: PASS7 FAIL1 ABSENT4 (PASS7/FAIL1/ABSENT4); HEAD start/endprobe 084b8602c93b7afb3c05d294901737e15c15b150 stable; FAIL `scripts/test-status208.py` rc1 `RESULT FAIL (11 fails)`; Traceback count: 0. Note status208 lane may have been in-flight during sweep (harness/audit landing).

Verdict: TRANSIENT-RACE-STOP-no-edit
- `scripts/test-status208.py`: TRANSIENT-RACE-STOP-no-edit

## HEALTH266 FAIL lines verbatim

- status208 (`logs/phase-health266-test-scripts-test-status208.py.log`): rc=1; `FAIL audit token missing: 'v0.1.0-alpha-309-g084b860'`; `FAIL audit token missing: 'UNCHANGED: 11'`; `FAIL audit token missing: 'ls-remote origin HEAD = 084b8602c93b7afb3c05d294901737e15c15b150'`; `FAIL audit token missing: '6472187904'`; `FAIL audit token missing: '-969732096'`; `FAIL audit token missing: '-20525056'`; `FAIL audit token missing: '7838832260'`; `FAIL audit token missing: '396912260'`; `FAIL audit token missing: '4533'`; `FAIL audit token missing: '10592'`; ``FAIL audit token missing: 'token form as found `084b8602`'``; `RESULT FAIL (11 fails)`
- HEALTH266 context: `scripts/test-status208.py` PRESENT 19581 B at prerun/turn/endprobe, `STATUS208-AUDIT.md` PRESENT 56919 B at prerun/endprobe. HEAD at turn `084b8602c93b7afb3c05d294901737e15c15b150`.
- Traceback count: 0 (no retry in HEALTH266).

## Recheck NOW (once, ≤60s)

- `scripts/test-status208.py` rc=0 NOW: `RESULT PASS`; `rc=0` (`logs/phase-shafix100-repro-status208.log`).
- HEAD now `675777aca4a5e95bbbb20a860ea43317ce3c2fcd` (HEALTH266 HEAD was `084b8602c93b7afb3c05d294901737e15c15b150`).
- Sizes now: `scripts/test-status208.py` 19552 B (was 19581 B at HEALTH266); `STATUS208-AUDIT.md` 59010 B PRESENT now (was 56919 B at HEALTH266); `HEALTH266-AUDIT.md` 21117 B (`logs/phase-shafix100-stat.log`).
- ABSENT-in-flight alternative not applicable: harness/audit PRESENT now, PASS-live rc0 (not ABSENT).

## Classification

- PASS rc0 NOW = TRANSIENT-RACE (harness/audit landing truncated/outdated during HEALTH266 sweep: status208 script/audit sizes changed since HEALTH266, 19581 B -> 19552 B and 56919 B -> 59010 B, HEAD moved 084b8602c93b7afb3c05d294901737e15c15b150 -> 675777aca4a5e95bbbb20a860ea43317ce3c2fcd): STOP, NO edits to harness/audit.
- successor/status recheck: status208 PASS-live rc0 now, HEAD `675777aca4a5e95bbbb20a860ea43317ce3c2fcd`; `STATUS208-AUDIT.md` PRESENT 59010 B at recheck; no genuine FAIL reproduced, so no harness token fix, no edit to `scripts/test-status208.py` or `STATUS208-AUDIT.md`.
- GENUINE-FIX: none (no files changed under `scripts/test-status208.py`, `STATUS208-AUDIT.md`).

## Harness / seed / cleanup

- Harness: `scripts/test-shafix100.py` (stdlib only, token asserts on this audit + live rerun of status208 expecting rc0 PASS, or ABSENT-in-flight stated if absent; `<path>` validates that file instead).
- Live lines: `ok  live status208 PASS-live rc=0 PASS=True`
- Seed: `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; tmp audit copy flipped → FAIL rc1 (`logs/phase-shafix100-seed.log`).
- Post-cleanup PASS: `scripts/test-shafix100.py` PASS rc0 after tmp seed copy removed (`logs/phase-shafix100-test-shafix100.py.log`, `logs/phase-shafix100-postcleanup.log`, `logs/phase-shafix100-cleanup.log`).
- Scratch `tmp/phase-shafix100/` removed at end; verify absent recorded in cleanup log.
- Deliverables: SHAFIX100-AUDIT.md, scripts/test-shafix100.py, logs/phase-shafix100-*.log only.
