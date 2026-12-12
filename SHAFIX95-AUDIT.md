# SHAFIX95-AUDIT — HEALTH240 FAIL-STATE recheck (hangsynth178, status192)

Lane SHAFIX95 (LIGHT only, no emulation/QEMU ever, no builds/compiles; Python only `nice -n 10` ≤60s; scratch only `tmp/phase-shafix95/`, removed at end verified absent).
Evidence: `logs/phase-shafix95-*.log`, never staged by this lane.
HEALTH240-AUDIT.md: PASS5 FAIL2 ABSENT5 (+substitute PASS); HEAD c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c stable; FAIL-STATE: scripts/test-hangsynth178.py rc1, scripts/test-status192.py rc1; Traceback 0.

Verdict: TRANSIENT-RACE-STOP-no-edit
- `scripts/test-hangsynth178.py`: TRANSIENT-RACE-STOP-no-edit
- `scripts/test-status192.py`: TRANSIENT-RACE-STOP-no-edit

## HEALTH240 FAIL lines verbatim

- hangsynth178 (`logs/phase-health240-test-test-hangsynth178.py.log`): rc=1; `RESULT FAIL: 9 checks failed`; `FAIL MISSING token: b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a`; `FAIL MISSING token: b8ef0e6`; `FAIL MISSING token: 093a3aec29c966d0f660da13fcca2df228e27078`; `FAIL MISSING token: 093a3ae`; `FAIL MISSING token: 812d238c0b2a8b1291003bcd96236df9684fac51`; `FAIL MISSING token: 812d238`; `FAIL MISSING token: out/Mu-a71-boot12-fd12.img`; `FAIL MISSING token: MemoryProtectionSupport.c(529)`; `FAIL MISSING token: Gcd.c(2791)`
- status192 (`logs/phase-health240-test-test-status192.py.log`): rc=1; `FAIL audit token missing: 'scripts/test-phoneready45.py'`; `FAIL audit token missing: 'scripts/test-push287.py'`; `FAIL audit token missing: 'scripts/test-tmpimage258.py'`; `RESULT FAIL (3 fails)`
- HEALTH240 context: `scripts/test-hangsynth178.py` PRESENT 14855 B at turn, 15402 B at endprobe (in-flight edit during sweep); root `HANGSYNTH178-AUDIT.md` ABSENT at prerun/endprobe; `scripts/test-status192.py` ABSENT at prerun, PRESENT 17479 B at turn/endprobe; `STATUS192-AUDIT.md` PRESENT 58058 B at endprobe.

## Recheck NOW (once each, ≤60s)

- `scripts/test-hangsynth178.py` rc=0 NOW: `RESULT PASS`; `rc=0` (`logs/phase-shafix95-repro.log`).
- `scripts/test-status192.py` rc=0 NOW: `RESULT PASS`; `rc=0` (`logs/phase-shafix95-repro.log`).
- HEAD now `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` (HEALTH240 HEAD, stable).
- Sizes now: `scripts/test-hangsynth178.py` 15353 B; `scripts/test-status192.py` 17479 B; `STATUS192-AUDIT.md` 58058 B; `acpi/HANGSYNTH178-AUDIT.md` 70750 B; `HEALTH240-AUDIT.md` 15994 B (`logs/phase-shafix95-stat.log`); root `HANGSYNTH178-AUDIT.md` ABSENT (`logs/phase-shafix95-stat.log`).

## Classification

- PASS rc0 NOW → TRANSIENT-RACE (audit/harness landing during HEALTH240 sweep): STOP, NO edits to harnesses/audits.
- successor/status recheck: hangsynth178 PASS-live rc0 now and status192 PASS-live rc0 now; no genuine FAIL reproduced, so no harness token fix, no audit edit to `scripts/test-hangsynth178.py`, `scripts/test-status192.py`, `STATUS192-AUDIT.md`, or `acpi/HANGSYNTH178-AUDIT.md`.
- GENUINE-FIX: none (no files changed under `scripts/test-hangsynth178.py`, `scripts/test-status192.py`, `STATUS192-AUDIT.md`, `acpi/HANGSYNTH178-AUDIT.md`).

## Harness / seed / cleanup

- Harness: `scripts/test-shafix95.py` (stdlib only, token asserts on this audit + live rerun of hangsynth178 and status192 expecting rc0 PASS; `<path>` validates that file instead).
- Live lines: `ok  live hangsynth178 PASS-live rc=0 PASS=True`; `ok  live status192 PASS-live rc=0 PASS=True`
- Seed: `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; tmp audit copy flipped → FAIL rc1 (`logs/phase-shafix95-seed.log`).
- Post-cleanup PASS: `scripts/test-shafix95.py` PASS rc0 after tmp seed copy removed (`logs/phase-shafix95-test-shafix95.py.log`, `logs/phase-shafix95-postcleanup.log`, `logs/phase-shafix95-cleanup.log`).
- Scratch `tmp/phase-shafix95/` removed at end; verify absent recorded in cleanup log.
- Deliverables: SHAFIX95-AUDIT.md, scripts/test-shafix95.py, logs/phase-shafix95-*.log only.
