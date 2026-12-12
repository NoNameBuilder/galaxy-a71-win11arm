# SHAFIX84-AUDIT — scripts/test-release174.py HEALTH192 FAIL already resolved, no edit

Lane SHAFIX84 (race-class recheck, report only; edit ONLY if genuine FAIL reproduced NOW).
Python only (`nice -n 10 timeout 60`, ≤60s each, sequential). LIGHT only.
No emulation/QEMU ever, no builds/compiles, git read-only.
Scratch only `tmp/phase-shafix84/` (removed, verified absent below).
Edited: NOTHING in subject harness/audit (`scripts/test-release174.py`,
`RELEASE174-AUDIT.md` untouched — no genuine FAIL reproduced now).
Logs: `logs/phase-shafix84-*.log`.
Deliverables: `SHAFIX84-AUDIT.md`, `scripts/test-shafix84.py`,
`logs/phase-shafix84-*.log`.

HEAD: HEALTH192 start `9e44f179874847c369589714d11e4745a37d5726`,
HEALTH192 end `21bbaf8a2caf9f324c745787262741a194301691`;
this lane start/recheck HEAD `21bbaf8a2caf9f324c745787262741a194301691`
(successor/status recheck: same as HEALTH192 endprobe).
HEAD later in this lane `8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e`
(moved unrelated; subject script+audit untracked and sha/size/mtime stable, see below).

## Verdict

Verdict: TRANSIENT-RACE-STOP-no-edit

`scripts/test-release174.py`: TRANSIENT-RACE-STOP-no-edit.
HEALTH192 ran the subject while its lane was still landing: script
`16611 B` at HEALTH192 prerun/turn → settled `16568 B` at HEALTH192
endprobe and now (`43 B` smaller; HEALTH192-AUDIT.md lines 52, 109, 126).
`RELEASE174-AUDIT.md` was stable `32132 B` at prerun/turn/endprobe and now.
The HEALTH192-turn script demanded tokens
`STATUS157-AUDIT.md` / `RELEASE172-AUDIT.md` that the settled script no
longer demands (settled script contains bare `STATUS157` / `RELEASE172`
only, count 0 for both `-AUDIT.md` forms) and that the settled audit never had.
Settled script+audit now pass rc0 (`RESULT PASS`, reruns below).
Script mtime is after the HEALTH192-turn log (timeline below).
Decision per brief step 2: PASS rc0 NOW → TRANSIENT-RACE (audit/harness
landing during HEALTH192 sweep, HEAD moved 9e44f179→21bbaf8 mid-sweep):
STOP, NO edits to harness/audit.

Successor/status recheck: RELEASE174 is successor to RELEASE173
(RELEASE173 PASS in HEALTH191; HEALTH192-AUDIT.md lines 181, 185, 198).
Now release174 PASS-live rc0, so HEALTH192 FAIL-STATE for
`scripts/test-release174.py` is cleared — next HEALTH sweep should list
it PASS (live), not FAIL-STATE, unless a later live change intervenes.

## HEALTH192 FAIL claims (verbatim)

`scripts/test-release174.py` rc1 (`logs/phase-health192-test-release174.py.log`):

```
FAIL  token 'STATUS157-AUDIT.md' present
FAIL  token 'RELEASE172-AUDIT.md' present
RESULT FAIL: 2 checks failed
rc=1
```

HEALTH192-AUDIT.md line 71 verbatim tokens: `FAIL  token 'STATUS157-AUDIT.md' present`; `FAIL  token 'RELEASE172-AUDIT.md' present`.
HEALTH192 classification verbatim: FAIL-STATE rc1, one logged run, no retry (line 98).
Traceback 0: grep -c Traceback on the HEALTH192-turn log = 0, no traceback lines.

## Repro now (verbatim)

First NOW run this lane, at HEAD `21bbaf8a2caf9f324c745787262741a194301691`:
`nice -n 10 python3 scripts/test-release174.py` → `RESULT PASS`, rc=0.
Logged rerun (HEAD since moved to `8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e`,
subject files stable): `logs/phase-shafix84-rerun.log` → `RESULT PASS`, rc=0.
rc1/FAIL does NOT reproduce on settled files. Genuine FAIL not reproduced NOW,
so no harness token fix, no audit edit (brief step 3 not entered).

## Diagnosis: in-flight script landing during HEALTH192 sweep (stable)

Stable settled files (`logs/phase-shafix84-prerun.log`; sha/size/mtime):

- `scripts/test-release174.py` sha256
  `c8a3158eaa26c40c69ac0bcccf6e0d58c1744d999bbe73c65719410f35006ba8`,
  size `16568 B`, mtime_ns `1797056816496737403`, 175 lines.
- `RELEASE174-AUDIT.md` sha256
  `c048961c4bf2897dca18aa209e66a916b2ef3cbccafde14fdfe09f6daa8d8fff`,
  size `32132 B`, mtime_ns `1797056766684352961`, 170 lines.
- `HEALTH192-AUDIT.md` sha256
  `903e042ff27fdfa48e3768dadfc4b2ba484e7ebc4c47dddc6a5a0e6097d56d19`,
  size `24728 B`, mtime_ns `1797056842338992154`.
- `logs/phase-health192-test-release174.py.log` sha256
  `5074b2c4c5c890a948fc823e6c4a5b106e9f999d8ddcd488e77ad2b8dcc96997`,
  size `10108 B`, mtime_ns `1797056812678750237`.

Timeline: HEALTH192-turn log mtime_ns `1797056812678750237`, settled script
`1797056816496737403` (`3817987166` ns after HEALTH192-turn log),
settled audit `1797056766684352961` (`49812384442` ns before settled script),
HEALTH192 audit `1797056842338992154` (`25842254751` ns after settled script).
HEALTH192 itself records script `16611 B` at prerun/turn, `16568 B` at
endprobe (in-flight change after its turn), audit `32132 B` throughout.
HEAD moved mid-sweep HEALTH192 `9e44f179874847c369589714d11e4745a37d5726`
headstart/prerun/turns → `21bbaf8a2caf9f324c745787262741a194301691` endprobe;
this lane started at that end HEAD, later moved to
`8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e`, subject files untracked/stable
throughout. HEALTH192 therefore executed the pre-settle (`16611 B`) script
against the settled audit; settled pair (`16568 B` script) passes rc0.
No stable token-logic bug proven, so no edit.

## Harness

- `scripts/test-shafix84.py` (stdlib): asserts verdict token
  `TRANSIENT-RACE-STOP-no-edit` (line `Verdict: TRANSIENT-RACE-STOP-no-edit`),
  HEALTH192 FAIL verbatim tokens above (`FAIL  token 'STATUS157-AUDIT.md' present`,
  `FAIL  token 'RELEASE172-AUDIT.md' present`, `RESULT FAIL: 2 checks failed`),
  `Traceback 0`, `RESULT PASS`, HEADs
  `9e44f179874847c369589714d11e4745a37d5726`,
  `21bbaf8a2caf9f324c745787262741a194301691`,
  `8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e`,
  sizes `16611 B`, `16568 B`, `32132 B`,
  stable sha256/mtime_ns of subject script+audit, HEALTH192-AUDIT.md and its
  subject log (above), timeline deltas `3817987166`, `49812384442`,
  `25842254751`, successor token `successor to RELEASE173`,
  `FAIL-STATE cleared` token, log paths
  `logs/phase-health192-test-release174.py.log`,
  `logs/phase-shafix84-prerun.log`, `logs/phase-shafix84-rerun.log`,
  `logs/phase-shafix84-seed-release174.log`, `logs/phase-shafix84-seed.log`,
  `logs/phase-shafix84-postcleanup.log`, `logs/phase-shafix84-cleanup.log`,
  `tmp/phase-shafix84/`, `SCRATCH_ABSENT_OK`, `SHAFIX84-AUDIT.md`,
  `scripts/test-shafix84.py`, seed line
  `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`,
  and release174 harness PASS-live: runs `scripts/test-release174.py`
  live (subprocess, timeout 60) and asserts rc0 + `RESULT PASS`.
  Optional path arg validates that file instead (seed copy must FAIL rc1,
  live release174 check still runs).
- Seed (subject harness live proof): `scripts/test-release174.py --seed`
  flips `PRESENT-L1-L5` → `PRESENT-L1-L4` in its tmp copy, must FAIL rc1
  (`logs/phase-shafix84-seed-release174.log`).
- Seed (this harness): copy of this audit in `tmp/phase-shafix84/` with
  verdict token flipped (`TRANSIENT-RACE-STOP-no-edit` →
  `TRANSIENT-RACE-STOP-no-ediX`) must FAIL rc1
  (`logs/phase-shafix84-seed.log`); internal seed self-check prints
  `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`.
- Post-cleanup rerun expected PASS rc0 (`logs/phase-shafix84-postcleanup.log`).

## Cleanup

Scratch `tmp/phase-shafix84/` removed at lane end, verified absent
(`SCRATCH_ABSENT_OK`, `logs/phase-shafix84-cleanup.log`).
Deliverables only: `SHAFIX84-AUDIT.md`, `scripts/test-shafix84.py`,
`logs/phase-shafix84-*.log`. No harness fix (not genuine): subject
`scripts/test-release174.py` / `RELEASE174-AUDIT.md` unchanged this lane.
