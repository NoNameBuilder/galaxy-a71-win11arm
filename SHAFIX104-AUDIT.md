# SHAFIX104-AUDIT — HEALTH278 FAIL recheck (stockready58, hangsynth204)

Lane SHAFIX104 (LIGHT only, no emulation/QEMU ever, no builds/compiles; Python only `nice -n 10` ≤60s each; scratch only `tmp/phase-shafix104/`, removed at end verified absent).
Evidence: `logs/phase-shafix104-*.log`, never staged by this lane.
HEALTH278-AUDIT.md: PASS7 FAIL2 ABSENT3 (PASS7/FAIL2/ABSENT3); HEAD start/sweep-end 7564aa7ec437ca04f751583c3fcf84a77c224c98 final 7dade916729b866e0e002ee50d21e131d666a44c (HEAD final cleanup probe in HEALTH278); FAIL `scripts/test-stockready58.py` rc1 and `scripts/test-hangsynth204.py` rc1; Traceback count: 0. Note both lanes may have been in-flight during sweep (STOCKREADY58-AUDIT.md ABSENT at turn/present at endprobe, HANGSYNTH204-AUDIT.md ABSENT at prerun/endprobe per HEALTH278).

Verdict: TRANSIENT-RACE-STOP-no-edit
- `scripts/test-stockready58.py`: TRANSIENT-RACE-STOP-no-edit
- `scripts/test-hangsynth204.py`: TRANSIENT-RACE-STOP-no-edit

## HEALTH278 FAIL lines verbatim

- stockready58 (`logs/phase-health278-test-stockready58.log`): rc=1; `FAIL`; ` - audit unreadable: [Errno 2] No such file or directory: '/home/signalss/galaxy-a71-win11arm/STOCKREADY58-AUDIT.md'`
- hangsynth204 (`logs/phase-health278-test-hangsynth204.log`): rc=1; `RESULT FAIL: 59 checks failed`; `FAIL MISSING token: SPEC-STALE`; `FAIL MISSING token: PITGATE51-or-absent`; `FAIL MISSING token: DEVSESS54-or-absent`; `FAIL MISSING token: RELEASE264-or-absent`; `FAIL MISSING token: STOCKREADY55-or-absent`; `FAIL MISSING token: version folded PITGATE47 at v191`
- HEALTH278 context: `scripts/test-stockready58.py` PRESENT 6560 B at prerun/endprobe; `STOCKREADY58-AUDIT.md` ABSENT at prerun/turn, PRESENT 8845 B at endprobe (external appearance during sweep); `scripts/test-hangsynth204.py` PRESENT 15958 B at prerun/endprobe; `HANGSYNTH204-AUDIT.md` ABSENT at prerun/endprobe. HEAD at turn `7564aa7ec437ca04f751583c3fcf84a77c224c98` in both logs.
- Traceback count: 0 (no retry in HEALTH278 delivered sweep).

## Recheck NOW (once each, ≤60s)

- `scripts/test-stockready58.py` rc=0 NOW: `PASS`; `rc=0` (`logs/phase-shafix104-test-stockready58.log`).
- `scripts/test-hangsynth204.py` rc=0 NOW: `RESULT PASS`; `rc=0` (`logs/phase-shafix104-test-hangsynth204.log`).
- HEAD now `7dade916729b866e0e002ee50d21e131d666a44c` (HEALTH278 final; HEALTH278 start/sweep-end was `7564aa7ec437ca04f751583c3fcf84a77c224c98`).
- Sizes now: `scripts/test-stockready58.py` 6560 B; `STOCKREADY58-AUDIT.md` 8845 B PRESENT now; `scripts/test-hangsynth204.py` 14017 B (was 15958 B at HEALTH278 prerun/endprobe — external edit after sweep); `acpi/HANGSYNTH204-AUDIT.md` 56434 B PRESENT now; root `HANGSYNTH204-AUDIT.md` ABSENT; `HEALTH278-AUDIT.md` 23860 B (`logs/phase-shafix104-stat.log`).
- ABSENT-in-flight alternative not applicable: both harnesses PRESENT now, PASS-live rc0 (not ABSENT).

## Classification

- PASS rc0 NOW = TRANSIENT-RACE for both (stockready58 and hangsynth204 lanes in-flight during HEALTH278 sweep: STOCKREADY58-AUDIT.md absent at turn then PRESENT 8845 B at endprobe, matching the audit-unreadable rc1; hangsynth204 audit absent at HEALTH278 prerun/endprobe then PRESENT `acpi/HANGSYNTH204-AUDIT.md` 56434 B and script shrunk 15958 B -> 14017 B at recheck): STOP, NO edits to either harness/audit.
- successor/status recheck: stockready58 PASS-live rc0 now and hangsynth204 PASS-live rc0 now, HEAD `7dade916729b866e0e002ee50d21e131d666a44c`; no genuine FAIL reproduced, so no harness token fix, no edit to `scripts/test-stockready58.py`, `scripts/test-hangsynth204.py`, `STOCKREADY58-AUDIT.md`, or `acpi/HANGSYNTH204-AUDIT.md`.
- GENUINE-FIX: none (no files changed under `scripts/test-stockready58.py`, `scripts/test-hangsynth204.py`, `STOCKREADY58-AUDIT.md`, `acpi/HANGSYNTH204-AUDIT.md`).

## Harness / seed / cleanup

- Harness: `scripts/test-shafix104.py` (stdlib only, token asserts on this audit + live rerun of stockready58 and hangsynth204 expecting rc0 PASS, or ABSENT-in-flight stated if absent; `<path>` validates that file instead).
- Live lines: `ok  live stockready58 PASS-live rc=0 PASS=True`; `ok  live hangsynth204 PASS-live rc=0 PASS=True`
- Seed: `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; tmp audit copy flipped → FAIL rc1 (`logs/phase-shafix104-seed.log`).
- Post-cleanup PASS: `scripts/test-shafix104.py` PASS rc0 after tmp seed copy removed (`logs/phase-shafix104-test-shafix104.log`, `logs/phase-shafix104-postcleanup.log`, `logs/phase-shafix104-cleanup.log`).
- Scratch `tmp/phase-shafix104/` removed at end; verify absent recorded in cleanup log.
- Deliverables: SHAFIX104-AUDIT.md, scripts/test-shafix104.py, logs/phase-shafix104-*.log only.
