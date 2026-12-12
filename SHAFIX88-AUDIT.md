# SHAFIX88-AUDIT — HEALTH208 release193 FAIL-STATE recheck (race-class)

Verdict: TRANSIENT-RACE-STOP-no-edit

Lane SHAFIX88 (LIGHT only, no emulation/QEMU, no builds/compiles; Python
only, `nice -n 10 timeout 60`, scratch only `tmp/phase-shafix88/`, removed
at end and verified absent). No edits to `scripts/test-release193.py`, to
`RELEASE193-AUDIT.md`, or to `HEALTH208-AUDIT.md` by this lane.

## HEALTH208 FAIL (verbatim, as logged at its turn)

- `scripts/test-release193.py` rc=1, `RESULT FAIL: 2 checks failed`,
  Traceback count: 0 (`logs/phase-health208-test-release193.py.log`).
- FAIL lines verbatim: `FAIL  token 'f84f38cf356fcb10d8dc0ec121b129b1e02f12b5' present`,
  `FAIL  token 'f84f38c' present`.
- HEAD start/prerun `feb60d108e2e7c20cf703b6fd4b6ed97dd92158b`, HEAD
  turns/endprobe `8aa079a3f3e44afeeba4351f2322b1c39e68e6ea` (HEAD moved
  feb60d108e2e7c20cf703b6fd4b6ed97dd92158b -> 8aa079a3f3e44afeeba4351f2322b1c39e68e6ea
  between prerun and first turn; `HEALTH208-AUDIT.md`).
- At turn: script PRESENT 15746 B; `RELEASE193-AUDIT.md` ABSENT at
  prerun, PRESENT 29914 B at endprobe (`HEALTH208-AUDIT.md`).

## Recheck NOW (successor/status recheck)

- One logged rerun, `logs/phase-shafix88-repro.log`: rc=0,
  final line `RESULT PASS`, token lines
  `ok    token '9e99e450a89a692f4df4c74cdd0f9071b978b7bf' present` and
  `ok    token '9e99e45' present`, no Traceback. Genuine FAIL not reproduced.
- HEAD at recheck: `5f90a4accbfacb0f80ce26c36d89a0763f912228` (moved again
  since HEALTH208 endprobe `8aa079a3f3e44afeeba4351f2322b1c39e68e6ea`);
  release193 live HEAD check is printed-only, so PASS unaffected.
- On-disk now (`logs/phase-shafix88-stat.log`):
  `scripts/test-release193.py` 15829 B 170 lines mtime
  `2026-12-12 09:11:15` (was 15746 B at HEALTH208 turn, 15829 B at
  endprobe); `RELEASE193-AUDIT.md` 29914 B 162 lines mtime
  `2026-12-12 09:10:32`; HEALTH208 turn log mtime `2026-12-12 09:11:08`.
  I.e. harness was corrected (15746 B -> 15829 B, `f84f38c` tokens
  replaced by `9e99e450...` / `9e99e45`) at 09:11:15, after the
  HEALTH208 turn log at 09:11:08 and before its endprobe. Audit on disk
  now has `9e99e450a89a692f4df4c74cdd0f9071b978b7bf` present and
  `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5` / `f84f38c` absent; current
  harness likewise has `f84f38c` absent (stat log).
  Git: `RELEASE193-AUDIT.md` and `scripts/test-release193.py` untracked (`??`).
- Successor state: RELEASE193 is successor slot of RELEASE192 ABSENT in
  HEALTH207 -> FAIL-STATE rc1 in HEALTH208 -> PASS-live rc=0 now.
  Status recheck: live `RESULT PASS` (see harness live line below).
- Classification: TRANSIENT-RACE (audit/harness landing during HEALTH208
  sweep, HEAD moved feb60d108e2e7c20cf703b6fd4b6ed97dd92158b ->
  8aa079a3f3e44afeeba4351f2322b1c39e68e6ea), not FAIL-STATE. Stop, no edit.
- Harness-live seed: `scripts/test-release193.py --seed` flips
  `PRESENT-L1-L5` -> `PRESENT-L1-L4` in its tmp copy, must FAIL rc1:
  `RESULT FAIL (seed expected): 2 checks failed`
  (`logs/phase-shafix88-release193-seed.log`, rc=1, its
  `tmp/phase-release193/` absent after).

## Harness

- `scripts/test-shafix88.py` (stdlib): asserts this audit's verdict token
  `Verdict: TRANSIENT-RACE-STOP-no-edit`, the HEALTH208 FAIL tokens above,
  HEAD SHAs `feb60d108e2e7c20cf703b6fd4b6ed97dd92158b`,
  `8aa079a3f3e44afeeba4351f2322b1c39e68e6ea`,
  `5f90a4accbfacb0f80ce26c36d89a0763f912228`, sizes (15746 B, 15829 B,
  29914 B), mtimes (`2026-12-12 09:11:15`, `2026-12-12 09:11:08`,
  `2026-12-12 09:10:32`), and runs `scripts/test-release193.py` live
  expecting rc=0 `RESULT PASS`
  (`ok    live release193 PASS-live rc=0 PASS=True` when live).
- Seed: copy of this audit in `tmp/phase-shafix88/` with verdict token flipped
  (`TRANSIENT-RACE-STOP-no-edit` -> `TRANSIENT-RACE-STOP-no-ediX`) must FAIL
  rc1 (`logs/phase-shafix88-seed.log`); internal seed line:
  `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`.
- Post-cleanup rerun PASS rc0 (`logs/phase-shafix88-postcleanup.log`).

## Evidence / cleanup

- `logs/phase-shafix88-repro.log` (recheck rc=0 above)
- `logs/phase-shafix88-stat.log` (sizes/mtimes/HEAD at recheck)
- `logs/phase-shafix88-release193-seed.log` (release193 --seed FAIL rc=1)
- `logs/phase-shafix88-seed.log` (seed FAIL rc1)
- `logs/phase-shafix88-test-shafix88.py.log` (harness PASS rc0)
- `logs/phase-shafix88-postcleanup.log` (PASS rc0 after cleanup)
- `logs/phase-shafix88-cleanup.log` (scratch absent)
- Scratch `tmp/phase-shafix88/` removed, verified absent.
- Deliverables only: `SHAFIX88-AUDIT.md`, `scripts/test-shafix88.py`,
  `logs/phase-shafix88-*.log`.
