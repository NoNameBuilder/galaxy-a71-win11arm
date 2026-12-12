# SHAFIX86-AUDIT — HEALTH201 status167 FAIL-STATE recheck (race-class)

Verdict: TRANSIENT-RACE-STOP-no-edit

Lane SHAFIX86 (LIGHT only, no emulation/QEMU, no builds/compiles; Python
only, `nice -n 10 timeout 60`, scratch only `tmp/phase-shafix86/`, removed
at end and verified absent). No edits to `scripts/test-status167.py`, to
`STATUS167-AUDIT.md`, or to `HEALTH201-AUDIT.md` by this lane.

## HEALTH201 FAIL (verbatim, as logged at its turn)

- `scripts/test-status167.py` rc=1, `RESULT FAIL (48 fails)`,
  Traceback count: 0 (Traceback 0 in `logs/phase-health201-test-status167.py.log`).
- First/last FAIL lines verbatim:
  `FAIL audit token missing: '12 files changed, 2403 insertions(+)'`
  FAIL audit token missing: 'brief-expected HEAD token `15b63f70`'
- At-turn HEAD (`logs/phase-health201-test-status167.py.log`):
  `HEAD-at-turn 45cb09838371c3630578f654411dc52fe5c5a62e`; script size at turn
  15299 B; `STATUS167-AUDIT.md` 43436 B at prerun/endprobe (HEALTH201-AUDIT.md).

## Recheck NOW (successor/status recheck)

- One logged rerun, `logs/phase-shafix86-status167-rerun.log`: rc=0,
  final line `RESULT PASS`, no Traceback. Genuine FAIL not reproduced.
- HEAD at recheck: `fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466` (same as
  HEALTH201 seed/cleanup logs; `45cb09838371c3630578f654411dc52fe5c5a62e`
  was HEALTH201 headstart/prerun/turns/endprobe). HEAD moved
  45cb0983 -> fc7953ca between HEALTH201 endprobe
  (`logs/phase-health201-endprobe.log` HEAD 45cb0983...) and its seed/cleanup
  logs (`logs/phase-health201-seed.log`, `logs/phase-health201-cleanup.log`
  HEAD fc7953ca...), i.e. during the HEALTH201 sweep / STATUS167 audit landing.
- Successor state: STATUS167 is successor slot of STATUS166 PASS in HEALTH200
  (HEALTH201-AUDIT.md); now PASS-live rc=0 (see harness live line below).
  On-disk now: `scripts/test-status167.py` 15500 B (was 15299 B at HEALTH201
  turn — the landed successor harness differs from the at-turn copy),
  `STATUS167-AUDIT.md` 43436 B. Git status at recheck:
  `scripts/test-status167.py` and `STATUS167-AUDIT.md` untracked (`??`),
  HEAD fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466.
- Classification: TRANSIENT-RACE (audit/harness landing + HEAD move during
  HEALTH201 sweep), not FAIL-STATE. Stop, no edit.

## Harness

- `scripts/test-shafix86.py` (stdlib): asserts this audit's verdict token
  `Verdict: TRANSIENT-RACE-STOP-no-edit`, the HEALTH201 FAIL tokens above,
  both HEAD SHAs, sizes (15299 B at-turn, 15500 B now, 43436 B audit), and
  runs `scripts/test-status167.py` live expecting rc=0 `RESULT PASS`
  (`ok    live status167 PASS-live rc=0 PASS=True` when live).
- Seed: copy of this audit in `tmp/phase-shafix86/` with verdict token flipped
  (`TRANSIENT-RACE-STOP-no-edit` -> `TRANSIENT-RACE-STOP-no-ediX`) must FAIL
  rc1 (`logs/phase-shafix86-seed.log`); internal seed line:
  `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`.
- Post-cleanup rerun PASS rc0 (`logs/phase-shafix86-postcleanup.log`).

## Evidence / cleanup

- `logs/phase-shafix86-status167-rerun.log` (recheck rc=0 above)
- `logs/phase-shafix86-seed.log` (seed FAIL rc1)
- `logs/phase-shafix86-postcleanup.log` (PASS rc0 after cleanup)
- `logs/phase-shafix86-cleanup.log` (scratch absent)
- Scratch `tmp/phase-shafix86/` removed, verified absent.
- Deliverables only: `SHAFIX86-AUDIT.md`, `scripts/test-shafix86.py`,
  `logs/phase-shafix86-*.log`.
