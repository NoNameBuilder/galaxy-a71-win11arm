# SHAFIX105-AUDIT — HEALTH280 FAIL recheck (hangsynth205)

Lane SHAFIX105 (LIGHT only, no emulation/QEMU ever, no builds/compiles; Python only `nice -n 10` ≤60s each; scratch only `tmp/phase-shafix105/`, removed at end verified absent).
Evidence: `logs/phase-shafix105-*.log`, never staged by this lane.
HEALTH280-AUDIT.md: PASS7 FAIL1 ABSENT4 (PASS7/FAIL1/ABSENT4); HEAD start/sweep-end/endprobe 24345ae1435fedf1264af37af4244d9eeec4c22a; FAIL `scripts/test-hangsynth205.py` rc1; Traceback count: 0. Note hangsynth205 lane may have been in-flight during sweep (completed after; HANGSYNTH205-AUDIT.md ABSENT at HEALTH280 prerun/endprobe).

Verdict: TRANSIENT-RACE-STOP-no-edit
- `scripts/test-hangsynth205.py`: TRANSIENT-RACE-STOP-no-edit

## HEALTH280 FAIL lines verbatim

- hangsynth205 (`logs/phase-health280-test-hangsynth205.log`): rc=1; `RESULT FAIL: 15 checks failed`; `FAIL MISSING token: PHOTO-STALE`; `FAIL MISSING token: PHOTOREC52-or-absent`; `FAIL MISSING token: PHONEREADY54-or-absent`; `FAIL MISSING token: 6458 B`; `FAIL MISSING token: OUTCOME-CURRENT`; `FAIL MISSING token: 3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb`; `FAIL MISSING token: gaps-not-stale`; `FAIL MISSING token: 11709 B`; `FAIL MISSING token: lines <=52 (got 52)`; `FAIL MISSING token: 651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe`; `FAIL MISSING token: test-release266.py`; `FAIL MISSING token: 30519 B`; `FAIL MISSING token: 152 lines`; `FAIL MISSING token: 14592 B`; `FAIL MISSING token: RELEASE264 effect`
- HEALTH280 context: `scripts/test-hangsynth205.py` PRESENT 14698 B at prerun/endprobe; `HANGSYNTH205-AUDIT.md` ABSENT at prerun/endprobe; HEAD at turn `24345ae1435fedf1264af37af4244d9eeec4c22a` in log.
- Traceback count: 0 (no retry in HEALTH280 delivered sweep).

## Recheck NOW (once, ≤60s)

- `scripts/test-hangsynth205.py` rc=0 NOW: `RESULT PASS`; `rc=0` (`logs/phase-shafix105-test-hangsynth205.log`).
- HEAD now `24345ae1435fedf1264af37af4244d9eeec4c22a` (same as HEALTH280 start/sweep-end/endprobe).
- Sizes now: `scripts/test-hangsynth205.py` 14770 B (was 14698 B at HEALTH280 prerun/endprobe — external edit after sweep); `acpi/HANGSYNTH205-AUDIT.md` 62008 B PRESENT now; root `HANGSYNTH205-AUDIT.md` ABSENT; `HEALTH280-AUDIT.md` 22408 B (`logs/phase-shafix105-stat.log`).
- ABSENT-in-flight alternative not applicable: harness PRESENT now, PASS-live rc0 (not ABSENT).

## Classification

- PASS rc0 NOW = TRANSIENT-RACE (hangsynth205 lane in-flight during HEALTH280 sweep: HANGSYNTH205-AUDIT.md ABSENT at HEALTH280 prerun/endprobe, script 14698 B then; now script 14770 B and `acpi/HANGSYNTH205-AUDIT.md` 62008 B PRESENT, matching completed lane): STOP, NO edits to harness/audit.
- successor/status recheck: hangsynth205 PASS-live rc0 now, HEAD `24345ae1435fedf1264af37af4244d9eeec4c22a`; no genuine FAIL reproduced, so no harness token fix, no edit to `scripts/test-hangsynth205.py`, `HANGSYNTH205-AUDIT.md`, or `acpi/HANGSYNTH205-AUDIT.md`.
- GENUINE-FIX: none (no files changed under `scripts/test-hangsynth205.py`, `HANGSYNTH205-AUDIT.md`, `acpi/HANGSYNTH205-AUDIT.md`).

## Harness / seed / cleanup

- Harness: `scripts/test-shafix105.py` (stdlib only, token asserts on this audit + live rerun of hangsynth205 expecting rc0 PASS, or ABSENT-in-flight stated if absent; `<path>` validates that file instead).
- Live line: `ok  live hangsynth205 PASS-live rc=0 PASS=True`
- Seed: `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; tmp audit copy flipped → FAIL rc1 (`logs/phase-shafix105-seed.log`).
- Post-cleanup PASS: `scripts/test-shafix105.py` PASS rc0 after tmp seed copy removed (`logs/phase-shafix105-test-shafix105.log`, `logs/phase-shafix105-postcleanup.log`, `logs/phase-shafix105-cleanup.log`).
- Scratch `tmp/phase-shafix105/` removed at end; verify absent recorded in cleanup log.
- Deliverables: SHAFIX105-AUDIT.md, scripts/test-shafix105.py, logs/phase-shafix105-*.log only.
