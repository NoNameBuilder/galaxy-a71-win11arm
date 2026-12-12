# SHAFIX106-AUDIT — HEALTH281 FAIL recheck (hangsynth206)

Lane SHAFIX106 (LIGHT only, no emulation/QEMU ever, no builds/compiles; Python only `nice -n 10` ≤60s each; scratch only `tmp/phase-shafix106/`, removed at end verified absent).
Evidence: `logs/phase-shafix106-*.log`, never staged by this lane.
HEALTH281-AUDIT.md: PASS7 FAIL1 ABSENT4 (PASS7/FAIL1/ABSENT4); HEAD start/sweep-end/endprobe 897e79cd00d160359fec77611728cadb8a8714a5; FAIL `scripts/test-hangsynth206.py` rc1; Traceback count: 0. Note hangsynth206 lane may have been in-flight during sweep (completed after; root HANGSYNTH206-AUDIT.md ABSENT at HEALTH281 prerun/endprobe).

Verdict: TRANSIENT-RACE-STOP-no-edit
- `scripts/test-hangsynth206.py`: TRANSIENT-RACE-STOP-no-edit

## HEALTH281 FAIL lines verbatim

- hangsynth206 (`logs/phase-health281-test-hangsynth206.log`): rc=1; `RESULT FAIL: 14 checks failed`; `FAIL MISSING token: versions folded STOCKREADY57-at-v205+STOCKSESS56-at-v205`; `FAIL MISSING token: 6438 B`; `FAIL MISSING token: 62d86e9520239bfe2eca67df3c2bf5b4b7cf298c`; `FAIL MISSING token: 62d86e9`; `FAIL MISSING token: e3a889c3ea8739e3022764b65fe7e9b6d64bb15f`; `FAIL MISSING token: 11701 B`; `FAIL MISSING token: WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`; `FAIL MISSING token: WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND`; `FAIL MISSING token: Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)`; `FAIL MISSING token: 30070 B`; `FAIL MISSING token: 14506 B`; `FAIL MISSING token: 56434 B`; `FAIL MISSING token: 213 lines`; `FAIL MISSING token: HANGSYNTH204-AUDIT.md`
- HEALTH281 context: `scripts/test-hangsynth206.py` PRESENT 16355 B at prerun/endprobe; root `HANGSYNTH206-AUDIT.md` ABSENT at prerun/endprobe; HEAD at turn `897e79cd00d160359fec77611728cadb8a8714a5` in log.
- Traceback count: 0 (no retry in HEALTH281 delivered sweep).

## Recheck NOW (once, ≤60s)

- `scripts/test-hangsynth206.py` rc=0 NOW: `RESULT PASS`; `rc=0` (`logs/phase-shafix106-test-hangsynth206.log`).
- HEAD now `48c32e66559a0783056b7e75e84bec406b473792` (moved from HEALTH281 `897e79cd00d160359fec77611728cadb8a8714a5` by external commits after sweep).
- Sizes now: `scripts/test-hangsynth206.py` 14563 B (was 16355 B at HEALTH281 prerun/endprobe — external edit after sweep); `acpi/HANGSYNTH206-AUDIT.md` 67127 B PRESENT now; root `HANGSYNTH206-AUDIT.md` ABSENT; `HEALTH281-AUDIT.md` 21848 B (`logs/phase-shafix106-stat.log`).
- ABSENT-in-flight alternative not applicable: harness PRESENT now, PASS-live rc0 (not ABSENT).
- `rc=1` is HEALTH281 sweep result only; `rc=0` is live recheck result now.

## Classification

- PASS rc0 NOW = TRANSIENT-RACE (hangsynth206 lane in-flight during HEALTH281 sweep: root HANGSYNTH206-AUDIT.md ABSENT at HEALTH281 prerun/endprobe, script 16355 B then; now script 14563 B and `acpi/HANGSYNTH206-AUDIT.md` 67127 B PRESENT, matching completed lane): STOP, NO edits to harness/audit.
- successor/status recheck: hangsynth206 PASS-live rc0 now, HEAD `48c32e66559a0783056b7e75e84bec406b473792`; no genuine FAIL reproduced, so no harness token fix, no edit to `scripts/test-hangsynth206.py`, `HANGSYNTH206-AUDIT.md`, or `acpi/HANGSYNTH206-AUDIT.md`.
- GENUINE-FIX: none (no files changed under `scripts/test-hangsynth206.py`, `HANGSYNTH206-AUDIT.md`, `acpi/HANGSYNTH206-AUDIT.md`).

## Harness / seed / cleanup

- Harness: `scripts/test-shafix106.py` (stdlib only, token asserts on this audit + live rerun of hangsynth206 expecting rc0 PASS, or ABSENT-in-flight stated if absent; `<path>` validates that file instead).
- Live line: `ok  live hangsynth206 PASS-live rc=0 PASS=True`
- Seed: `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; tmp audit copy flipped → FAIL rc1 (`logs/phase-shafix106-seed.log`).
- Post-cleanup PASS: `scripts/test-shafix106.py` PASS rc0 after tmp seed copy removed (`logs/phase-shafix106-test-shafix106.log`, `logs/phase-shafix106-postcleanup.log`, `logs/phase-shafix106-cleanup.log`).
- Scratch `tmp/phase-shafix106/` removed at end; verify absent recorded in cleanup log.
- Deliverables: SHAFIX106-AUDIT.md, scripts/test-shafix106.py, logs/phase-shafix106-*.log only.
