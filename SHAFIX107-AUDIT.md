# SHAFIX107-AUDIT — HEALTH282 FAIL recheck (hangsynth207)

Lane SHAFIX107 (LIGHT only, no emulation/QEMU ever, no builds/compiles; Python only `nice -n 10` ≤60s each; scratch only `tmp/phase-shafix107/`, removed at end verified absent).
Evidence: `logs/phase-shafix107-*.log`, never staged by this lane.
HEALTH282-AUDIT.md: PASS9 FAIL1 ABSENT2 (PASS9/FAIL1/ABSENT2); HEAD start/sweep-end/endprobe 48c32e66559a0783056b7e75e84bec406b473792, cleanup-end f48f69eda5f0bd8bddb9b263b6a54e5e35b54096; FAIL `scripts/test-hangsynth207.py` rc1 19 checks; Traceback count: 0. Note hangsynth207 lane may have been in-flight during sweep (completed after PASS).

Verdict: TRANSIENT-RACE-STOP-no-edit
- `scripts/test-hangsynth207.py`: TRANSIENT-RACE-STOP-no-edit

## HEALTH282 FAIL lines verbatim

- hangsynth207 (`logs/phase-health282-test-hangsynth207.log`): rc=1; `RESULT FAIL: 19 checks failed`; `FAIL MISSING token: PITGATE52-or-absent`; `FAIL MISSING token: DEVSESS55-or-absent`; `FAIL MISSING token: STOCKREADY57-or-absent`; `FAIL MISSING token: STOCKSESS56-or-absent`; `FAIL MISSING token: versions folded PITGATE52-at-v206+DEVSESS55-at-v206`; `FAIL MISSING token: version folded PITGATE51 at v203`; `FAIL MISSING token: version folded DEVSESS54 at v203`; `FAIL MISSING token: 8097 B`; `FAIL MISSING token: 6881 B`; `FAIL MISSING token: mtime_ns=1797012606081462440`; `FAIL MISSING token: test-stockready57.py`; `FAIL MISSING token: 6438 B`; `FAIL MISSING token: RELEASE269-AUDIT.md`; `FAIL MISSING token: test-release264.py`; `FAIL MISSING token: 6458 B`; `FAIL MISSING token: 11709 B`; `FAIL MISSING token: test-pitgate51.py`; `FAIL MISSING token: test-devsess54.py`; `FAIL MISSING token: count 5 `STALE``
- HEALTH282 context: `scripts/test-hangsynth207.py` PRESENT 14706 B at prerun, 14688 B at endprobe (size changed during sweep — in-flight edit evidence); root `HANGSYNTH207-AUDIT.md` ABSENT at prerun/endprobe; HEAD at turn `48c32e66559a0783056b7e75e84bec406b473792` in log.
- Traceback count: 0 (no retry in HEALTH282 delivered sweep).

## Recheck NOW (once, ≤60s)

- `scripts/test-hangsynth207.py` rc=0 NOW: `RESULT PASS`; `rc=0` (`logs/phase-shafix107-repro.log`).
- HEAD now `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096` (moved from HEALTH282 sweep-end `48c32e66559a0783056b7e75e84bec406b473792` by external commits after sweep; equals HEALTH282 cleanup-end).
- Sizes now: `scripts/test-hangsynth207.py` 14688 B (was 14706 B at HEALTH282 prerun, 14688 B at endprobe); `acpi/HANGSYNTH207-AUDIT.md` 67949 B PRESENT now (successor completed lane); root `HANGSYNTH207-AUDIT.md` ABSENT; `HEALTH282-AUDIT.md` 23701 B (`logs/phase-shafix107-stat.log`).
- ABSENT-in-flight alternative not applicable: harness PRESENT now, PASS-live rc0 (not ABSENT).
- `rc=1` is HEALTH282 sweep result only; `rc=0` is live recheck result now.

## Classification

- PASS rc0 NOW = TRANSIENT-RACE (hangsynth207 lane in-flight during HEALTH282 sweep: root HANGSYNTH207-AUDIT.md ABSENT at HEALTH282 prerun/endprobe, script changed 14706 B -> 14688 B between prerun and endprobe; now script 14688 B and `acpi/HANGSYNTH207-AUDIT.md` 67949 B PRESENT, matching completed lane): STOP, NO edits to harness/audit.
- successor/status recheck: hangsynth207 PASS-live rc0 now, HEAD `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096`; no genuine FAIL reproduced, so no harness token fix, no edit to `scripts/test-hangsynth207.py`, `HANGSYNTH207-AUDIT.md`, or `acpi/HANGSYNTH207-AUDIT.md`.
- GENUINE-FIX: none (no files changed under `scripts/test-hangsynth207.py`, `HANGSYNTH207-AUDIT.md`, `acpi/HANGSYNTH207-AUDIT.md`).

## Harness / seed / cleanup

- Harness: `scripts/test-shafix107.py` (stdlib only, token asserts on this audit + live rerun of hangsynth207 expecting rc0 PASS, or ABSENT-in-flight stated if absent; `<path>` validates that file instead).
- Live line: `ok  live hangsynth207 PASS-live rc=0 PASS=True`
- Seed: `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; tmp audit copy flipped → FAIL rc1 (`logs/phase-shafix107-seed.log`).
- Post-cleanup PASS: `scripts/test-shafix107.py` PASS rc0 after tmp seed copy removed (`logs/phase-shafix107-test-shafix107.log`, `logs/phase-shafix107-postcleanup.log`, `logs/phase-shafix107-cleanup.log`).
- Scratch `tmp/phase-shafix107/` removed at end; verify absent recorded in cleanup log.
- Deliverables: SHAFIX107-AUDIT.md, scripts/test-shafix107.py, logs/phase-shafix107-*.log only.
