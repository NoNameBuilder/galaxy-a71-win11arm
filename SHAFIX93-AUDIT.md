# SHAFIX93-AUDIT — HEALTH233 FAIL-STATE recheck (hangsynth174, assets242)

Lane SHAFIX93 (LIGHT only, no emulation/QEMU, no builds/compiles; Python only `nice -n 10` ≤60s each; scratch only `tmp/phase-shafix93/`, removed at end verified absent).
Evidence: `logs/phase-shafix93-*.log`, never staged by this lane.
HEALTH233-AUDIT.md: PASS6 FAIL-STATE2 ABSENT4 TOTAL13 (+substitute PASS); FAIL-STATE test-hangsynth174.py, test-assets242.py; TRANSIENT-RACE 0; ABSENT push286,push287,release216,tmpimage253. HEAD cf409d2e149c0891a872f258aa3ba640863dab27→168450908fcc009dd38e9354535186e448ae90c5.

Verdict: TRANSIENT-RACE-STOP-no-edit
- `scripts/test-hangsynth174.py`: TRANSIENT-RACE-STOP-no-edit
- `scripts/test-assets242.py`: TRANSIENT-RACE-STOP-no-edit

## HEALTH233 FAIL lines verbatim

- hangsynth174 (`logs/phase-health233-test-hangsynth174.py.log`): `RESULT FAIL: 1 checks failed`; `FAIL MISSING token: e49d1e39c00f724de7ab3d487144a3ec11a6e409`
- assets242 (`logs/phase-health233-test-assets242.py.log`): `RESULT FAIL missing=['7317450752', '7317426176', '7317405696', '36814.128/42229.128/36828.128', '36814.006/42229.006/36828.006']`

## Recheck NOW (once each, ≤60s)

- `scripts/test-hangsynth174.py` rc=0 NOW: `snapshot-or-absent PRESENT: RELEASE214-AUDIT.md`; `RESULT PASS` (`logs/phase-shafix93-test-hangsynth174.py.log`).
- `scripts/test-assets242.py` rc=0 NOW: `RESULT PASS` (`logs/phase-shafix93-test-assets242.py.log`).
- HEAD now `168450908fcc009dd38e9354535186e448ae90c5` (HEALTH233 endprobe HEAD; sweep HEAD cf409d2e149c0891a872f258aa3ba640863dab27).
- Sizes now: `scripts/test-hangsynth174.py` 19747 B; `acpi/HANGSYNTH174-AUDIT.md` 71560 B (HEALTH233 prerun 71479 B → endprobe 71560 B); `scripts/test-assets242.py` 26860 B; `ASSETS242-AUDIT.md` 38183 B (HEALTH233 prerun 38032 B → endprobe 38183 B) (`logs/phase-shafix93-stat.log`).
- Token presence now: `e49d1e39c00f724de7ab3d487144a3ec11a6e409` present in `acpi/HANGSYNTH174-AUDIT.md`; `7317450752`, `7317426176`, `7317405696`, `36814.128/42229.128/36828.128`, `36814.006/42229.006/36828.006` present in `ASSETS242-AUDIT.md`.

## Classification

- Both PASS rc0 NOW → TRANSIENT-RACE (audit/harness landing during HEALTH233 sweep): STOP, NO edits to those harnesses/audits.
- successor/status recheck: hangsynth174 PASS-live rc0 now; assets242 PASS-live rc0 now; no genuine FAIL reproduced, so no harness token fix, no audit edit.
- GENUINE-FIX: none (no files changed under scripts/test-hangsynth174.py, scripts/test-assets242.py, acpi/HANGSYNTH174-AUDIT.md, ASSETS242-AUDIT.md).

## Harness / seed / cleanup

- Harness: `scripts/test-shafix93.py` (stdlib only, token asserts on this audit + live reruns of both harnesses expecting rc0 PASS; `<path>` validates that file instead).
- Live lines: `ok  live hangsynth174 PASS-live rc=0 PASS=True`; `ok  live assets242 PASS-live rc=0 PASS=True`
- Seed: `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; tmp audit copy flipped → FAIL rc1 (`logs/phase-shafix93-seed.log`).
- Post-cleanup PASS: `scripts/test-shafix93.py` PASS rc0 after tmp seed copy removed (`logs/phase-shafix93-test-shafix93.py.log`, `logs/phase-shafix93-postcleanup.log`, `logs/phase-shafix93-cleanup.log`).
- Scratch `tmp/phase-shafix93/` removed at end; verify absent recorded in cleanup log.
- Deliverables: SHAFIX93-AUDIT.md, scripts/test-shafix93.py, logs/phase-shafix93-*.log only.
