# SHAFIX87-AUDIT — HEALTH205 release190 FAIL-STATE recheck (race-class)

Verdict: TRANSIENT-RACE-STOP-no-edit

Lane SHAFIX87 (LIGHT only, no emulation/QEMU, no builds/compiles; Python
only, `nice -n 10 timeout 60`, scratch only `tmp/phase-shafix87/`, removed
at end and verified absent). No edits to `scripts/test-release190.py`, to
`RELEASE190-AUDIT.md`, or to `HEALTH205-AUDIT.md` by this lane.

## HEALTH205 FAIL (verbatim, as logged at its turn)

- `scripts/test-release190.py` rc=1, `RESULT FAIL: 1 checks failed`,
  Traceback count: 0 (`logs/phase-health205-test-release190.py.log`).
- Sole FAIL line verbatim: `FAIL  token 'RELEASE187' present`
- HEAD start/prerun/turns/endprobe
  `9e99e450a89a692f4df4c74cdd0f9071b978b7bf` (stable through sweep);
  script PRESENT 16023 B; `RELEASE190-AUDIT.md` PRESENT 30344 B at
  prerun/turn/endprobe (`HEALTH205-AUDIT.md`,
  `logs/phase-health205-endprobe.log`).

## Recheck NOW (successor/status recheck)

- One logged rerun, `logs/phase-shafix87-repro-release190.log`: rc=0,
  final line `RESULT PASS`, token line `ok    token 'RELEASE187' present`,
  no Traceback. Genuine FAIL not reproduced.
- HEAD at recheck: `9e99e450a89a692f4df4c74cdd0f9071b978b7bf` (same as
  HEALTH205 start/end at repro/seed turns). HEAD is volatile: it moved
  post-recheck by a concurrent push lane (recorded at cleanup in
  `logs/phase-shafix87-cleanup.log`, printed not asserted here); the
  release190 live HEAD check is printed-only too, so the PASS is unaffected.
- On-disk now (`logs/phase-shafix87-stat.log`):
  `scripts/test-release190.py` 16023 B (unchanged size vs HEALTH205),
  `RELEASE190-AUDIT.md` 30370 B 163 lines (was 30344 B at HEALTH205
  prerun/endprobe). Audit mtime `2026-12-12 09:01:52` is after the
  HEALTH205 release190 log mtime `2026-12-12 09:01:12` and after its
  endprobe mtime `2026-12-12 09:01:28`, i.e. the audit landed/edited
  after the HEALTH205 turn/endprobe. Line 12 now carries the token whose
  absence was the sole at-turn FAIL:
  `RELEASE189 itself quoted RELEASE188 (which quoted RELEASE187)`.
  Git status at recheck: `RELEASE190-AUDIT.md` and
  `scripts/test-release190.py` untracked (`??`).
- Successor state: RELEASE190 is successor slot of RELEASE189 PASS in
  HEALTH204 -> FAIL-STATE rc1 in HEALTH205 -> PASS-live rc=0 now.
  Status recheck: live `RESULT PASS` (see harness live line below).
- Classification: TRANSIENT-RACE (audit landing during HEALTH205 sweep),
  not FAIL-STATE. Stop, no edit.
- Harness-live seed: `scripts/test-release190.py --seed` flips
  `PRESENT-L1-L5` -> `PRESENT-L1-L4` in its tmp copy, must FAIL rc1:
  `RESULT FAIL (seed expected): 2 checks failed`
  (`logs/phase-shafix87-release190-seed.log`, rc=1, its
  `tmp/phase-release190/` absent after).

## Harness

- `scripts/test-shafix87.py` (stdlib): asserts this audit's verdict token
  `Verdict: TRANSIENT-RACE-STOP-no-edit`, the HEALTH205 FAIL tokens above,
  HEAD SHA `9e99e450a89a692f4df4c74cdd0f9071b978b7bf`, sizes (16023 B
  script, 30344 B at-turn audit, 30370 B now), mtimes
  (`2026-12-12 09:01:52`, `2026-12-12 09:01:12`, `2026-12-12 09:01:28`),
  and runs `scripts/test-release190.py` live expecting rc=0 `RESULT PASS`
  (`ok    live release190 PASS-live rc=0 PASS=True` when live).
- Seed: copy of this audit in `tmp/phase-shafix87/` with verdict token flipped
  (`TRANSIENT-RACE-STOP-no-edit` -> `TRANSIENT-RACE-STOP-no-ediX`) must FAIL
  rc1 (`logs/phase-shafix87-seed.log`); internal seed line:
  `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`.
- Post-cleanup rerun PASS rc0 (`logs/phase-shafix87-postcleanup.log`).

## Evidence / cleanup

- `logs/phase-shafix87-repro-release190.log` (recheck rc=0 above)
- `logs/phase-shafix87-stat.log` (sizes/mtimes/HEAD at recheck)
- `logs/phase-shafix87-release190-seed.log` (release190 --seed FAIL rc=1)
- `logs/phase-shafix87-seed.log` (seed FAIL rc1)
- `logs/phase-shafix87-postcleanup.log` (PASS rc0 after cleanup)
- `logs/phase-shafix87-cleanup.log` (scratch absent)
- Scratch `tmp/phase-shafix87/` removed, verified absent.
- Deliverables only: `SHAFIX87-AUDIT.md`, `scripts/test-shafix87.py`,
  `logs/phase-shafix87-*.log`.
