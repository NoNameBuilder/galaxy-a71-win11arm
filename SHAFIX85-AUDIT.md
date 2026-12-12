# SHAFIX85-AUDIT — scripts/test-hangsynth149.py HEALTH198 FAIL already resolved, no edit

Lane SHAFIX85 (race-class recheck, report only; edit ONLY if genuine FAIL reproduced NOW).
Python only (`nice -n 10 timeout 60`, ≤60s each, sequential). LIGHT only.
No emulation/QEMU ever, no builds/compiles, git read-only.
Scratch only `tmp/phase-shafix85/` (removed, verified absent below).
Edited: NOTHING in subject harness/audit (`scripts/test-hangsynth149.py`,
`acpi/HANGSYNTH149-AUDIT.md` untouched — no genuine FAIL reproduced now).
Logs: `logs/phase-shafix85-*.log`.
Deliverables: `SHAFIX85-AUDIT.md`, `scripts/test-shafix85.py`,
`logs/phase-shafix85-*.log`.

HEAD: HEALTH198 start/prerun/turns/endprobe/end
`284f6d29fdc953532a21600ef5806147f109bac4` (stable start/end);
this lane start/recheck HEAD `284f6d29fdc953532a21600ef5806147f109bac4`
(same as HEALTH198).

## Verdict

Verdict: TRANSIENT-RACE-STOP-no-edit

`scripts/test-hangsynth149.py`: TRANSIENT-RACE-STOP-no-edit.
HEALTH198 ran the subject while its lane was still landing: script
`28093 B` at HEALTH198 prerun → settled `27889 B` at HEALTH198
endprobe and now (`204 B` smaller); `HANGSYNTH149-AUDIT.md` ABSENT at
HEALTH198 prerun/endprobe root path, now PRESENT at
`acpi/HANGSYNTH149-AUDIT.md` `86267 B`.
Settled script+audit now pass rc0 (`PASS hangsynth149`, repro below).
Decision per brief step 2: PASS rc0 NOW → TRANSIENT-RACE (audit/harness
landing during HEALTH198 sweep, HEAD stable `284f6d29fdc953532a21600ef5806147f109bac4`):
STOP, NO edits to harness/audit.

Successor/status recheck: HANGSYNTH149 successor to HANGSYNTH148
(HANGSYNTH148 PASS HEALTH197; HEALTH198-AUDIT.md lines 182, 194).
Now hangsynth149 PASS-live rc0, so HEALTH198 FAIL-STATE for
`scripts/test-hangsynth149.py` is cleared — FAIL-STATE cleared,
next HEALTH sweep should list it PASS (live), not FAIL-STATE,
unless a later live change intervenes.

## HEALTH198 FAIL claims (verbatim)

`scripts/test-hangsynth149.py` rc1 (`logs/phase-health198-test-hangsynth149.py.log`):

```
FAIL
 - MISSING token: versions folded STOCKREADY38-at-v148+STOCKSESS36-at-v148
 - MISSING token: RELEASE179-snapshot
 - MISSING token: 68977 B
 - MISSING token: 411 lines
 - MISSING token: 19787 B
 - MISSING token: HANGSYNTH147-AUDIT.md
 - MISSING token: SHAFIX83 race verdict
 - MISSING token: LIVE-RESIDUALS-V147: 4
 - MISSING token: STOCKREADY38-folded-v148
 - MISSING token: STOCKSESS36-folded-v148
 - MISSING token: PITGATE33-carried
 - MISSING token: DEVSESS36-carried
rc=1
```

HEALTH198 classification verbatim: FAIL-STATE rc1, one logged run, no retry.
Traceback 0: Traceback count: 0 in HEALTH198-turn log, no traceback lines.

## Repro now (verbatim)

First NOW run this lane, at HEAD `284f6d29fdc953532a21600ef5806147f109bac4`:
`nice -n 10 timeout 60 python3 scripts/test-hangsynth149.py` →
`PASS hangsynth149: chain PASS-L5, PITGATE33+DEVSESS36 folded (DELTA-ROWS 2) closure words flash STOP unchanged, SPEC-CURRENT, residuals/tree/obsolete confirmed`, rc=0.
Logged: `logs/phase-shafix85-repro.log` → rc=0.
rc1/FAIL does NOT reproduce on settled files. Genuine FAIL not reproduced NOW,
so no harness token fix, no audit edit (brief step 3 not entered).

## Diagnosis: in-flight harness/audit landing during HEALTH198 sweep

Settled files (sha/size/mtime_ns):

- `scripts/test-hangsynth149.py` sha256
  `2d986054e5b781e21d9bfd4841858a94b572fd78e53cbca8777e383108fcebda`,
  size `27889 B`, mtime_ns `1797057863690427989`, 201 lines.
- `acpi/HANGSYNTH149-AUDIT.md` sha256
  `de5f4f7890aec2d816faa614d91b58bde70aea54b76209ae3d65aeccf3ecaac7`,
  size `86267 B`, mtime_ns `1797057859322611173`, 451 lines.
- `logs/phase-health198-test-hangsynth149.py.log` sha256
  `563c7f61d8c232ee68349725b133ff5eb46fe331c87fb907eaeaba503a66e381`,
  size `3982 B`, mtime_ns `1797057854264745318`.

Timeline: HEALTH198-turn log mtime_ns `1797057854264745318`, settled audit
`1797057859322611173` (`5057865855` ns after HEALTH198-turn log), settled script
`1797057863690427989` (`4367816816` ns after settled audit, `9425682471` ns
after HEALTH198-turn log). HEALTH198 itself records script `28093 B` at
prerun, `27889 B` at endprobe (in-flight change after its turn), audit ABSENT
root at prerun/endprobe. HEALTH198 therefore executed the pre-settle
(`28093 B`) script before the audit landed; settled pair passes rc0.
No stable token-logic bug proven, so no edit.

## Harness

- `scripts/test-shafix85.py` (stdlib): asserts verdict token
  `TRANSIENT-RACE-STOP-no-edit` (line `Verdict: TRANSIENT-RACE-STOP-no-edit`),
  HEALTH198 FAIL verbatim tokens above, `Traceback count: 0`, `PASS hangsynth149`,
  HEAD `284f6d29fdc953532a21600ef5806147f109bac4`, sizes `28093 B`, `27889 B`,
  `86267 B`, settled sha256/mtime_ns of subject script+audit and HEALTH198-turn
  log (above), timeline deltas `5057865855`, `4367816816`, `9425682471`,
  successor token `successor to HANGSYNTH148`, `FAIL-STATE cleared` token,
  log paths `logs/phase-health198-test-hangsynth149.py.log`,
  `logs/phase-shafix85-repro.log`, `logs/phase-shafix85-seed.log`,
  `logs/phase-shafix85-postcleanup.log`, `logs/phase-shafix85-cleanup.log`,
  `tmp/phase-shafix85/`, `SCRATCH_ABSENT_OK`, `SHAFIX85-AUDIT.md`,
  `scripts/test-shafix85.py`, seed line
  `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`,
  and hangsynth149 harness PASS-live: runs `scripts/test-hangsynth149.py`
  live (subprocess, timeout 60) and asserts rc0 + `PASS hangsynth149`.
  Optional path arg validates that file instead (seed copy must FAIL rc1,
  live hangsynth149 check still runs).
- Seed (this harness): copy of this audit in `tmp/phase-shafix85/` with
  verdict token flipped (`TRANSIENT-RACE-STOP-no-edit` →
  `TRANSIENT-RACE-STOP-no-ediX`) must FAIL rc1
  (`logs/phase-shafix85-seed.log`); internal seed self-check prints
  `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`.
- Post-cleanup rerun expected PASS rc0 (`logs/phase-shafix85-postcleanup.log`).

## Cleanup

Scratch `tmp/phase-shafix85/` removed at lane end, verified absent
(`SCRATCH_ABSENT_OK`, `logs/phase-shafix85-cleanup.log`).
Deliverables only: `SHAFIX85-AUDIT.md`, `scripts/test-shafix85.py`,
`logs/phase-shafix85-*.log`. No harness fix (not genuine): subject
`scripts/test-hangsynth149.py` / `acpi/HANGSYNTH149-AUDIT.md` unchanged this lane.
