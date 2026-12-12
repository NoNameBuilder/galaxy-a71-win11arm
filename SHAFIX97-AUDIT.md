# SHAFIX97-AUDIT — HEALTH245 FAIL-STATE recheck (assets254)

Lane SHAFIX97 (LIGHT only, no emulation/QEMU ever, no builds/compiles; Python only `nice -n 10` ≤60s; scratch only `tmp/phase-shafix97/`, removed at end verified absent).
Evidence: `logs/phase-shafix97-*.log`, never staged by this lane.
HEALTH245-AUDIT.md: PASS9 FAIL1 ABSENT2; HEAD start/endprobe 052739acc5e0033be362b0cd9f55ceedf240a307 stable; FAIL-STATE: scripts/test-assets254.py rc1; Traceback 0.

Verdict: TRANSIENT-RACE-STOP-no-edit
- `scripts/test-assets254.py`: TRANSIENT-RACE-STOP-no-edit

## HEALTH245 FAIL lines verbatim

- assets254 (`logs/phase-health245-test-test-assets254.py.log`): rc=1; `RESULT FAIL missing=['34848.464/40263.464/34862.464', '90108f5aabf8acbd276bb27956e3c9510a58f085', '90108f5a', '90108f5']`
- HEALTH245 context: `scripts/test-assets254.py` ABSENT at prerun, PRESENT 7669 B at turn/endprobe; `ASSETS254-AUDIT.md` ABSENT at prerun, PRESENT 18272 B at endprobe. HEAD at turn `052739acc5e0033be362b0cd9f55ceedf240a307`.

## Recheck NOW (once, ≤60s)

- `scripts/test-assets254.py` rc=0 NOW: `RESULT PASS`; `rc=0` (`logs/phase-shafix97-repro-assets254.log`).
- HEAD now `052739acc5e0033be362b0cd9f55ceedf240a307` (unchanged from HEALTH245).
- Sizes now: `scripts/test-assets254.py` 7669 B; `ASSETS254-AUDIT.md` 18417 B (was 18272 B at HEALTH245 endprobe); `HEALTH245-AUDIT.md` 16984 B (`logs/phase-shafix97-stat.log`).
- Tokens now present in `ASSETS254-AUDIT.md`: `34848.464/40263.464/34862.464` True; `90108f5aabf8acbd276bb27956e3c9510a58f085` True; `90108f5a` True; `90108f5` True (`logs/phase-shafix97-stat.log`).

## Classification

- PASS rc0 NOW → TRANSIENT-RACE (audit landing during HEALTH245 sweep: audit ABSENT at prerun, tokens missing at turn, size grew 18272 B → 18417 B): STOP, NO edits to harness/audit.
- successor/status recheck: assets254 PASS-live rc0 now, HEAD `052739acc5e0033be362b0cd9f55ceedf240a307`; successor `ASSETS255-AUDIT.md` PRESENT 18712 B / `scripts/test-assets255.py` PRESENT 7909 B at recheck, `STATUS196-AUDIT.md` PRESENT 61286 B / `scripts/test-status196.py` PRESENT 18151 B at recheck (both ABSENT/in-flight in HEALTH245, landing confirms transient class); `HEALTH246-AUDIT.md` ABSENT at recheck; no genuine FAIL reproduced, so no harness token fix, no edit to `scripts/test-assets254.py` or `ASSETS254-AUDIT.md`.
- GENUINE-FIX: none (no files changed under `scripts/test-assets254.py`, `ASSETS254-AUDIT.md`).

## Harness / seed / cleanup

- Harness: `scripts/test-shafix97.py` (stdlib only, token asserts on this audit + live rerun of assets254 expecting rc0 PASS; `<path>` validates that file instead).
- Live lines: `ok  live assets254 PASS-live rc=0 PASS=True`
- Seed: `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; tmp audit copy flipped → FAIL rc1 (`logs/phase-shafix97-seed.log`).
- Post-cleanup PASS: `scripts/test-shafix97.py` PASS rc0 after tmp seed copy removed (`logs/phase-shafix97-test-shafix97.py.log`, `logs/phase-shafix97-postcleanup.log`, `logs/phase-shafix97-cleanup.log`).
- Scratch `tmp/phase-shafix97/` removed at end; verify absent recorded in cleanup log.
- Deliverables: SHAFIX97-AUDIT.md, scripts/test-shafix97.py, logs/phase-shafix97-*.log only.
