# SHAFIX92-AUDIT — HEALTH232 hangsynth173 + assets241 FAIL-STATE recheck (race-class)

Verdict: TRANSIENT-RACE-STOP-no-edit

Lane SHAFIX92 (LIGHT only, no emulation/QEMU ever, no builds/compiles;
Python only, `nice -n 10` ≤60s, scratch only `tmp/phase-shafix92/`,
removed at end and verified absent). No edits by this lane to
`scripts/test-hangsynth173.py`, `scripts/test-assets241.py`,
`HEALTH232-AUDIT.md`, `acpi/HANGSYNTH173-AUDIT.md`, or `ASSETS241-AUDIT.md`.

Per-harness verdict:

- `scripts/test-hangsynth173.py`: TRANSIENT-RACE-STOP-no-edit
- `scripts/test-assets241.py`: TRANSIENT-RACE-STOP-no-edit

## HEALTH232 FAIL (verbatim, as logged at its turn)

- HEAD start `a054e7cbd894af1e6326720647ec171a6dc00c55` → end `cf409d2e149c0891a872f258aa3ba640863dab27`
  (`HEALTH232-AUDIT.md`, `logs/phase-health232-*.log`).
  PASS6 FAIL-STATE2 ABSENT4 TOTAL13 (+substitute PASS).
- `scripts/test-hangsynth173.py` rc=1, `RESULT FAIL: 28 checks failed`
  (`logs/phase-health232-test-hangsynth173.py.log`):
  `FAIL MISSING token: DEVSESS44-or-absent`
  `FAIL MISSING token: STOCKREADY45-FOLDED-V169-CLOSURE-WORDS-FLASH-STOP-UNCHANGED`
  `FAIL MISSING token: STOCKSESS44-FOLDED-V169-CLOSURE-WORDS-FLASH-STOP-UNCHANGED`
  `FAIL MISSING token: PHOTOREC40-FOLDED-V168-CLOSURE-WORDS-FLASH-STOP-UNCHANGED`
  `FAIL MISSING token: PHONEREADY42-FOLDED-V168-CLOSURE-WORDS-FLASH-STOP-UNCHANGED`
  `FAIL MISSING token: version folded STOCKREADY45 at v169`
  `FAIL MISSING token: version folded STOCKSESS44 at v169`
  `FAIL MISSING token: version folded PHOTOREC40 at v168`
  `FAIL MISSING token: version folded PHONEREADY42 at v168`
  `FAIL MISSING token: 5052183091236757247c70d546acdd4816f83e7a`
  `FAIL MISSING token: b8c0526d6b57ea861315a1d973c8a16d2bd278f4`
  `FAIL MISSING token: STOCK-READY.md`
  `FAIL MISSING token: 48c0dff12bbf47398384741b8a6b48fd0dbf271b`
  `FAIL MISSING token: 812d238c0b2a8b1291003bcd96236df9684fac51`
  `FAIL MISSING token: 812d238`
  `FAIL MISSING token: BL-PRESENT: YES`
  `FAIL MISSING token: 50958440`
  `FAIL MISSING token: DL_CP_CSC_ANY_COUNT=0`
  `FAIL MISSING token: SLOT-ORDER-PROVEN`
  `FAIL MISSING token: VBMETA-PRESENT: YES`
  `FAIL MISSING token: vbmeta.img.lz4:3339`
  `FAIL MISSING token: Gate: bisect img 1517568 B must be ≤ BOOT size else STOP — do not flash (same-session print-pit/pit-parse).`
  `FAIL MISSING token: not SPEC-STALE`
  `FAIL MISSING token: STOCKREADY45 effect`
  `FAIL MISSING token: STOCKSESS44 effect`
  `FAIL MISSING token: PHOTOREC40-folded-v168`
  `FAIL MISSING token: PHONEREADY42-folded-v168`
  `FAIL live DEVSESS44-AUDIT.md missing token: No STALE DEVSESS1 token to list`
  HEALTH232 state: script PRESENT 17912 B at prerun/turn/endprobe; root `HANGSYNTH173-AUDIT.md` ABSENT, `acpi/HANGSYNTH173-AUDIT.md` PRESENT 61266 B.
- `scripts/test-assets241.py` rc=1, `RESULT FAIL missing=['046a34b9228f93cce79e75a876f78657bfd7aa2c']`
  (`logs/phase-health232-test-assets241.py.log`)
  HEALTH232 state: script PRESENT 26177 B at prerun/turn/endprobe; `ASSETS241-AUDIT.md` PRESENT 37721 B.

## Recheck NOW (successor/status recheck)

- `scripts/test-hangsynth173.py` first run NOW rc=0, `RESULT PASS`, 0 FAIL lines
  (`logs/phase-shafix92-test-hangsynth173.py.log`, rc=0,
  HEAD cf409d2e149c0891a872f258aa3ba640863dab27).
  Includes `snapshot-or-absent PRESENT: RELEASE213-AUDIT.md`.
- `scripts/test-assets241.py` first run NOW rc=0, `RESULT PASS`, 0 FAIL lines
  (`logs/phase-shafix92-test-assets241.py.log`, rc=0,
  HEAD cf409d2e149c0891a872f258aa3ba640863dab27).
- Mechanism on disk (`logs/phase-shafix92-stat.log`):
  HEALTH232 turn logs mtime `2026-12-12 10:24:04`;
  `scripts/test-assets241.py` 26133 B, 46 lines, mtime `2026-12-12 10:24:08`;
  `ASSETS241-AUDIT.md` 37721 B, 345 lines, mtime `2026-12-12 10:24:08`;
  `scripts/test-hangsynth173.py` 17903 B, 120 lines, mtime `2026-12-12 10:24:11`;
  `acpi/HANGSYNTH173-AUDIT.md` 64247 B, 240 lines, mtime `2026-12-12 10:24:20`.
  Both harnesses and the updated acpi audit landed after the HEALTH232 turn
  logs (mtime `2026-12-12 10:24:04`) and differ from HEALTH232 sizes
  (17912 B hangsynth173 script, 61266 B acpi audit, 26177 B assets241 script).
  I.e. harness/audit landing during the HEALTH232 sweep explains both FAIL
  sets; no genuine FAIL persists now.
- Successor/status recheck: PASS-live now for both.
- Classification per harness: TRANSIENT-RACE (harness/audit landing during HEALTH232 sweep).
  Stop, no edit. Genuine FAIL not reproduced; no harness fix made.
- Harness-live seeds (original harnesses):
  `scripts/test-hangsynth173.py --seed` flips `PASS-L5` -> `PASS-L9` in its tmp copy:
  `SEED flip PASS-L5->PASS-L9 in tmp copy; production sha unchanged=True`,
  `RESULT FAIL (expected seed): 4 checks failed`, rc=1
  (`logs/phase-shafix92-hangsynth173-seed.log`).
  `scripts/test-assets241.py --seed` flips `7286865920` -> `7286865921` in its tmp copy:
  `RESULT FAIL seed missing=['7286865920-7441920000=-155054080'`, rc=1
  (`logs/phase-shafix92-assets241-seed.log`).

## Harness

- `scripts/test-shafix92.py` (stdlib): asserts this audit's verdict token
  `Verdict: TRANSIENT-RACE-STOP-no-edit` (per-harness lines above), the
  HEALTH232 FAIL tokens above, HEAD SHAs
  `a054e7cbd894af1e6326720647ec171a6dc00c55` and
  `cf409d2e149c0891a872f258aa3ba640863dab27`, sizes/mtime
  (`17903 B`, `64247 B`, `26133 B`, `37721 B`,
  `2026-12-12 10:24:04`, `2026-12-12 10:24:11`, `2026-12-12 10:24:20`, `2026-12-12 10:24:08`),
  and runs both `scripts/test-hangsynth173.py` and `scripts/test-assets241.py`
  live expecting rc0
  (`ok  live hangsynth173 PASS-live rc=0 PASS=True`,
  `ok  live assets241 PASS-live rc=0 PASS=True` when live).
- Seed: copy of this audit in `tmp/phase-shafix92/` with verdict token flipped
  (`TRANSIENT-RACE-STOP-no-edit` -> `TRANSIENT-RACE-STOP-no-ediX`) must FAIL
  rc1 (`logs/phase-shafix92-seed.log`); internal seed line:
  `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`.
- Post-cleanup rerun PASS rc0 (`logs/phase-shafix92-postcleanup.log`).

## Evidence / cleanup

- `logs/phase-shafix92-test-hangsynth173.py.log` (recheck NOW rc=0 RESULT PASS)
- `logs/phase-shafix92-test-assets241.py.log` (recheck NOW rc=0 RESULT PASS)
- `logs/phase-shafix92-stat.log` (sizes/mtime/HEAD at recheck)
- `logs/phase-shafix92-hangsynth173-seed.log` (hangsynth173 --seed FAIL rc=1)
- `logs/phase-shafix92-assets241-seed.log` (assets241 --seed FAIL rc=1)
- `logs/phase-shafix92-seed.log` (seed FAIL rc1)
- `logs/phase-shafix92-test-shafix92.py.log` (harness PASS rc0)
- `logs/phase-shafix92-postcleanup.log` (PASS rc0 after cleanup)
- `logs/phase-shafix92-cleanup.log` (scratch absent)
- Scratch `tmp/phase-shafix92/` removed, verified absent.
- Deliverables only: `SHAFIX92-AUDIT.md`, `scripts/test-shafix92.py`,
  `logs/phase-shafix92-*.log`. Harness fixes: none (no genuine FAIL persisted).
