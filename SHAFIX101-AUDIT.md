# SHAFIX101-AUDIT — HEALTH269 FAIL recheck (hangsynth197)

Lane SHAFIX101 (LIGHT only, no emulation/QEMU ever, no builds/compiles; Python only `nice -n 10` ≤60s; scratch only `tmp/phase-shafix101/`, removed at end verified absent).
Evidence: `logs/phase-shafix101-*.log`, never staged by this lane.
HEALTH269-AUDIT.md: PASS5 FAIL1 ABSENT6 (PASS5/FAIL1/ABSENT6); HEAD start 7fe8a5e2a3f1c98255cf861d20526f6ed666fa51 sweep-end same, endprobe 5a3fd42a9b6881da75b1e794daf1f53ade8be223; FAIL `scripts/test-hangsynth197.py` rc1 `RESULT FAIL: 18 checks failed`; Traceback count: 0. Note hangsynth197 lane may have been in-flight during sweep (harness/audit landing).

Verdict: TRANSIENT-RACE-STOP-no-edit
- `scripts/test-hangsynth197.py`: TRANSIENT-RACE-STOP-no-edit

## HEALTH269 FAIL lines verbatim

- hangsynth197 (`logs/phase-health269-test-scripts-test-hangsynth197.py.log`): rc=1; `FAIL MISSING token: Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)`; `FAIL MISSING token: 30163 B`; `FAIL MISSING token: 14407 B`; `FAIL MISSING token: 7501 B`; `FAIL MISSING token: 11524 B`; `FAIL MISSING token: 84644 B`; `FAIL MISSING token: 248 lines`; `FAIL MISSING token: 15725 B`; `FAIL MISSING token: HANGSYNTH195-AUDIT.md`; `FAIL MISSING token: test-hangsynth195.py`; `FAIL MISSING token: logs/phase-hangsynth196-*.log`; `FAIL MISSING token: logs/phase-hangsynth196-probe.log`; `FAIL MISSING token: STOCKREADY54-folded effect`; `FAIL MISSING token: STOCKSESS53-folded effect`; `FAIL MISSING token: RELEASE250 effect`; `FAIL MISSING token: PITGATE49-snapshot-or-absent`; `FAIL D196-01 rows=0 want 1`; `FAIL D196-02 rows=0 want 1`; `RESULT FAIL: 18 checks failed`
- HEALTH269 context: `scripts/test-hangsynth197.py` PRESENT 18243 B at prerun/turn/endprobe, `HANGSYNTH197-AUDIT.md` ABSENT at prerun/endprobe (root name; harness audit path is `acpi/HANGSYNTH197-AUDIT.md`). HEAD at turn `7fe8a5e2a3f1c98255cf861d20526f6ed666fa51`.
- Traceback count: 0 (no retry in HEALTH269).

## Recheck NOW (once, ≤60s)

- `scripts/test-hangsynth197.py` rc=0 NOW: `RESULT PASS`; `rc=0` (`logs/phase-shafix101-repro-hangsynth197.log`).
- HEAD now `5a3fd42a9b6881da75b1e794daf1f53ade8be223` (HEALTH269 HEAD start/sweep-end was `7fe8a5e2a3f1c98255cf861d20526f6ed666fa51`, endprobe `5a3fd42a9b6881da75b1e794daf1f53ade8be223`).
- Sizes now: `scripts/test-hangsynth197.py` 20502 B (was 18243 B at HEALTH269); `acpi/HANGSYNTH197-AUDIT.md` 102241 B PRESENT now; `HEALTH269-AUDIT.md` 23646 B (`logs/phase-shafix101-stat.log`).
- ABSENT-in-flight alternative not applicable: harness/audit PRESENT now, PASS-live rc0 (not ABSENT).

## Classification

- PASS rc0 NOW = TRANSIENT-RACE (hangsynth197 harness/audit landing in-flight during HEALTH269 sweep: script size changed since HEALTH269, 18243 B -> 20502 B, `acpi/HANGSYNTH197-AUDIT.md` PRESENT 102241 B at recheck, HEAD moved 7fe8a5e2a3f1c98255cf861d20526f6ed666fa51 -> 5a3fd42a9b6881da75b1e794daf1f53ade8be223): STOP, NO edits to harness/audit.
- successor/status recheck: hangsynth197 PASS-live rc0 now, HEAD `5a3fd42a9b6881da75b1e794daf1f53ade8be223` (= HEALTH269 endprobe); `acpi/HANGSYNTH197-AUDIT.md` PRESENT 102241 B at recheck; no genuine FAIL reproduced, so no harness token fix, no edit to `scripts/test-hangsynth197.py` or `acpi/HANGSYNTH197-AUDIT.md`.
- GENUINE-FIX: none (no files changed under `scripts/test-hangsynth197.py`, `acpi/HANGSYNTH197-AUDIT.md`).

## Harness / seed / cleanup

- Harness: `scripts/test-shafix101.py` (stdlib only, token asserts on this audit + live rerun of hangsynth197 expecting rc0 PASS, or ABSENT-in-flight stated if absent; `<path>` validates that file instead).
- Live lines: `ok  live hangsynth197 PASS-live rc=0 PASS=True`
- Seed: `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; tmp audit copy flipped → FAIL rc1 (`logs/phase-shafix101-seed.log`).
- Post-cleanup PASS: `scripts/test-shafix101.py` PASS rc0 after tmp seed copy removed (`logs/phase-shafix101-test-shafix101.log`, `logs/phase-shafix101-postcleanup.log`, `logs/phase-shafix101-cleanup.log`).
- Scratch `tmp/phase-shafix101/` removed at end; verify absent recorded in cleanup log.
- Deliverables: SHAFIX101-AUDIT.md, scripts/test-shafix101.py, logs/phase-shafix101-*.log only.
