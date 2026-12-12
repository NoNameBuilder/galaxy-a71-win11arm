# SHAFIX90-AUDIT — HEALTH219 hangsynth163 FAIL-STATE recheck (race-class)

Verdict: TRANSIENT-RACE-STOP-no-edit

Lane SHAFIX90 (LIGHT only, no emulation/QEMU ever, no builds/compiles;
Python only, `nice -n 10` ≤60s, scratch only `tmp/phase-shafix90/`,
removed at end and verified absent). No edits by this lane to
`scripts/test-hangsynth163.py` or `acpi/HANGSYNTH163-AUDIT.md`.

Per-harness verdict:

- `scripts/test-hangsynth163.py`: TRANSIENT-RACE-STOP-no-edit

## HEALTH219 FAIL (verbatim, as logged at its turn)

- HEAD start `b87a07d649c86db12d5c660d68a6fdccafe02101` / end
  `a46b3071d168a57264537c157d3ee805ef354f69` moved after endprobe
  (`HEALTH219-AUDIT.md`, `logs/phase-health219-*.log`).
- `scripts/test-hangsynth163.py` rc1, `RESULT FAIL: 2 checks failed`,
  Traceback 0 (`logs/phase-health219-test-hangsynth163.py.log`):
  `FAIL MISSING token: 7726 B`
  `FAIL MISSING token: 11583 B`
- HEALTH219 classification: FAIL-STATE 1 (`scripts/test-hangsynth163.py`);
  `HANGSYNTH163-AUDIT.md` ABSENT at prerun/endprobe; script PRESENT
  14694 B at prerun/turn/endprobe.

## Recheck NOW (successor/status recheck)

- First run NOW rc=0, `RESULT PASS`, 0 FAIL lines
  (`logs/phase-shafix90-repro.log`, rc=0,
  HEAD a46b3071d168a57264537c157d3ee805ef354f69).
- Mechanism on disk (`logs/phase-shafix90-stat.log`):
  `acpi/HANGSYNTH163-AUDIT.md` now PRESENT 69877 B, 259 lines,
  mtime `2026-12-12 09:56:04`, `scripts/test-hangsynth163.py` 14694 B,
  128 lines; HEALTH219 turn log mtime `2026-12-12 09:56:00`.
  The now-landed audit carries both tokens: `7726 B` at line 112 and
  `11583 B` at line 114. I.e. audit landing during/after the HEALTH219
  sweep (and HEAD move b87a07d649c86db12d5c660d68a6fdccafe02101 ->
  a46b3071d168a57264537c157d3ee805ef354f69 post-endprobe) explains the
  two missing byte-size tokens; no genuine FAIL persists now.
- Successor/status recheck: PASS-live now.
- Classification: TRANSIENT-RACE (audit landing during HEALTH219 sweep).
  Stop, no edit. Genuine FAIL not reproduced; no harness fix made.
- Harness-live seed: `scripts/test-hangsynth163.py --seed` flips
  `PASS-L5` -> `PASS-L9` in its tmp copy:
  `SEED flip PASS-L5->PASS-L9 in tmp copy; production sha unchanged=True`,
  `RESULT FAIL (expected seed): 4 checks failed`, rc=1
  (`logs/phase-shafix90-hangsynth163-seed.log`).

## Harness

- `scripts/test-shafix90.py` (stdlib): asserts this audit's verdict token
  `Verdict: TRANSIENT-RACE-STOP-no-edit` (per-harness line above), the
  HEALTH219 FAIL tokens above, HEAD SHAs
  `b87a07d649c86db12d5c660d68a6fdccafe02101` and
  `a46b3071d168a57264537c157d3ee805ef354f69`, sizes/mtime
  (`69877 B`, `259 lines`, `2026-12-12 09:56:04`, `14694 B`, `128 lines`),
  and runs `scripts/test-hangsynth163.py` live expecting rc0
  (`ok  live hangsynth163 PASS-live rc=0 PASS=True` when live).
- Seed: copy of this audit in `tmp/phase-shafix90/` with verdict token flipped
  (`TRANSIENT-RACE-STOP-no-edit` -> `TRANSIENT-RACE-STOP-no-ediX`) must FAIL
  rc1 (`logs/phase-shafix90-seed.log`); internal seed line:
  `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`.
- Post-cleanup rerun PASS rc0 (`logs/phase-shafix90-postcleanup.log`).

## Evidence / cleanup

- `logs/phase-shafix90-repro.log` (recheck NOW rc=0 RESULT PASS)
- `logs/phase-shafix90-stat.log` (sizes/mtime/HEAD/git status at recheck)
- `logs/phase-shafix90-hangsynth163-seed.log` (hangsynth163 --seed FAIL rc=1)
- `logs/phase-shafix90-seed.log` (seed FAIL rc1)
- `logs/phase-shafix90-test-shafix90.py.log` (harness PASS rc0)
- `logs/phase-shafix90-postcleanup.log` (PASS rc0 after cleanup)
- `logs/phase-shafix90-cleanup.log` (scratch absent)
- Scratch `tmp/phase-shafix90/` removed, verified absent.
- Deliverables only: `SHAFIX90-AUDIT.md`, `scripts/test-shafix90.py`,
  `logs/phase-shafix90-*.log`. Harness fixes: none (no genuine FAIL persisted).
