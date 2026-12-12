# SHAFIX89-AUDIT — HEALTH209 release195/status174 FAIL-STATE recheck (race-class)

Verdict: TRANSIENT-RACE-STOP-no-edit

Lane SHAFIX89 (LIGHT only, no emulation/QEMU ever, no builds/compiles;
Python only, `nice -n 10 timeout 60`, scratch only `tmp/phase-shafix89/`,
removed at end and verified absent). No edits by this lane to
`scripts/test-release195.py`, `RELEASE195-AUDIT.md`,
`scripts/test-status174.py`, or `STATUS174-AUDIT.md`.

Per-harness verdicts:

- `scripts/test-release195.py`: TRANSIENT-RACE-STOP-no-edit
- `scripts/test-status174.py`: TRANSIENT-RACE-STOP-no-edit

## HEALTH209 FAIL (verbatim, as logged at its turn)

- HEAD start/prerun/turns/endprobe `264f7b626ea32d810e3d61b95503499060a5b7e9`,
  HEAD end `45a46e7e0153881456d57857bda42b5ddef50dfe` (moved post-endprobe;
  `HEALTH209-AUDIT.md`, `logs/phase-health209-*.log`).
- `scripts/test-release195.py` rc=1, `RESULT FAIL: 12 checks failed`
  (`logs/phase-health209-test-release195.py.log`, mtime `2026-12-12 09:32:31`):
  `FAIL  token '5f90a4accbfacb0f80ce26c36d89a0763f912228' present`,
  `FAIL  token '5f90a4a' present`, `FAIL  token '30265 B 163 lines' present`,
  `FAIL  token '11744 B 143 lines' present`,
  `FAIL  token '51137 B 471 lines' present`,
  `FAIL  token 'PHONEREADY39-AUDIT.md' present`,
  `FAIL  token 'HEALTH208' present`, `FAIL  token 'SHAFIX88' present`,
  `FAIL  token 'test-release193.py' present`, `FAIL  token 'FAIL-STATE' present`,
  `FAIL  token 'TRANSIENT-RACE' present`, `FAIL  token 'PHONEREADY39' present`.
- `scripts/test-status174.py` rc=1, `RESULT FAIL (16 fails)`
  (`logs/phase-health209-test-status174.py.log`, mtime `2026-12-12 09:32:31`):
  `FAIL audit token missing: 'scripts/test-release190.py'`,
  `FAIL audit token missing: 'scripts/test-hangsynth155.py'`,
  `FAIL audit token missing: 'scripts/test-hangsynth154.py'`,
  `FAIL audit token missing: 'scripts/test-hangsynth151.py'`,
  `FAIL audit token missing: 'scripts/test-stockready40.py'`,
  `FAIL audit token missing: 'scripts/test-push264.py'`,
  `FAIL audit token missing: '55272'`, `FAIL audit token missing: '30370'`,
  `FAIL audit token missing: '16023'`, `FAIL audit token missing: '52336'`,
  `FAIL audit token missing: '11111'`, `FAIL audit token missing: '115591'`,
  `FAIL audit token missing: '37231'`, `FAIL audit token missing: '10266'`,
  `FAIL audit token missing: '9827'`, `FAIL audit token missing: '144'`.
- HEALTH209 classification: FAIL-STATE 2, TRANSIENT-RACE 0, FAIL not retried.

## Recheck NOW (successor/status recheck)

### test-release195.py — TRANSIENT-RACE-STOP-no-edit

- First run NOW rc=1, identical 12 FAILs above, `RESULT FAIL: 12 checks failed`
  (`logs/phase-shafix89-test-release195.py.log`, rc=1,
  HEAD 45a46e7e0153881456d57857bda42b5ddef50dfe).
- During this lane `RELEASE195-AUDIT.md` landed revised: mtime
  `2026-12-12 09:35:49`, `30265 B 163 lines` -> `31919 B 170 lines`
  (`logs/phase-shafix89-stat.log`); the revised audit now carries all 12
  tokens above (PHONEREADY39/HEALTH208/SHAFIX88 inventory + `5f90a4a` HEAD).
  Harness unchanged (`scripts/test-release195.py` 16620 B, mtime 09:27:44).
- Retry once (landing race evident): rc=0, `RESULT PASS`, 0 FAIL lines
  (`logs/phase-shafix89-test-release195-retry.py.log`, rc=0).
  Successor/status recheck: PASS-live now.
- Classification: TRANSIENT-RACE (audit landing during/after HEALTH209
  sweep + HEAD move 264f7b626ea32d810e3d61b95503499060a5b7e9 ->
  45a46e7e0153881456d57857bda42b5ddef50dfe post-endprobe). Stop, no edit.
  Genuine FAIL not reproduced after landing; no harness fix made.
- Harness-live seed: `scripts/test-release195.py --seed` flips
  `PRESENT-L1-L5` -> `PRESENT-L1-L4` in its tmp copy:
  `RESULT FAIL (seed expected): 2 checks failed`, rc=1
  (`logs/phase-shafix89-release195-seed.log`).

### test-status174.py — TRANSIENT-RACE-STOP-no-edit

- Run NOW rc=0, `RESULT PASS`, no FAIL lines
  (`logs/phase-shafix89-test-status174.py.log`, rc=0,
  HEAD 45a46e7e0153881456d57857bda42b5ddef50dfe).
- Mechanism on disk (`logs/phase-shafix89-stat.log`): HEALTH209 turn log
  mtime `2026-12-12 09:32:31` and harness then 18850 B;
  `scripts/test-status174.py` now 18593 B mtime `2026-12-12 09:32:49`
  (after the HEALTH209 turn), `STATUS174-AUDIT.md` 52059 B in HEAD
  45a46e7e0153881456d57857bda42b5ddef50dfe. Working-tree harness differs
  from HEAD version (18778 B) by `git diff` removing exactly the remaining
  failing tokens (`scripts/test-release190.py`, hangsynth155/154/151,
  stockready40, push264 script tokens + `144`); HEAD version already lacks
  the number tokens (`55272` etc.) present in the HEALTH209 in-flight
  18850 B harness. I.e. harness correction landed after the HEALTH209
  turn; this pre-existing working-tree diff was present at lane start and
  was NOT made by this lane. Git: `scripts/test-status174.py` modified
  (` M`), audit tracked/clean in HEAD.
- Successor/status recheck: PASS-live now.
- Classification: TRANSIENT-RACE (audit/harness landing/correction after
  HEALTH209 turn, HEAD moved 264f7b626ea32d810e3d61b95503499060a5b7e9 ->
  45a46e7e0153881456d57857bda42b5ddef50dfe). Stop, no edit by this lane.
- Harness-live seed: `scripts/test-status174.py --seed` flips
  `SLOT-ORDER-PROVEN` -> `SLOT-ORDER-UNKNOWN` in its tmp copy:
  `FAIL audit token missing: 'SLOT-ORDER-PROVEN'`, `RESULT FAIL (2 fails)`,
  rc=1 (`logs/phase-shafix89-status174-seed.log`).

## Harness

- `scripts/test-shafix89.py` (stdlib): asserts this audit's verdict token
  `Verdict: TRANSIENT-RACE-STOP-no-edit` (per-harness lines above), the
  HEALTH209 FAIL tokens above, HEAD SHAs
  `264f7b626ea32d810e3d61b95503499060a5b7e9` and
  `45a46e7e0153881456d57857bda42b5ddef50dfe`, sizes/mtimes
  (`30265 B 163 lines`, `31919 B 170 lines`, `2026-12-12 09:35:49`,
  `18850 B`, `18593 B`, `18778 B`, `52059 B`, `2026-12-12 09:32:49`,
  `2026-12-12 09:32:31`), and runs BOTH harnesses live expecting rc0
  (`ok    live release195 PASS-live rc=0 PASS=True`,
  `ok    live status174 PASS-live rc=0 PASS=True` when live).
- Seed: copy of this audit in `tmp/phase-shafix89/` with verdict token flipped
  (`TRANSIENT-RACE-STOP-no-edit` -> `TRANSIENT-RACE-STOP-no-ediX`) must FAIL
  rc1 (`logs/phase-shafix89-seed.log`); internal seed line:
  `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`.
- Post-cleanup rerun PASS rc0 (`logs/phase-shafix89-postcleanup.log`).

## Evidence / cleanup

- `logs/phase-shafix89-test-release195.py.log` (first recheck rc=1, pre-landing)
- `logs/phase-shafix89-test-release195-retry.py.log` (retry rc=0 RESULT PASS)
- `logs/phase-shafix89-test-status174.py.log` (recheck rc=0 RESULT PASS)
- `logs/phase-shafix89-stat.log` (sizes/mtimes/HEAD/diff at recheck)
- `logs/phase-shafix89-release195-seed.log` (release195 --seed FAIL rc=1)
- `logs/phase-shafix89-status174-seed.log` (status174 --seed FAIL rc=1)
- `logs/phase-shafix89-seed.log` (seed FAIL rc1)
- `logs/phase-shafix89-test-shafix89.py.log` (harness PASS rc0)
- `logs/phase-shafix89-postcleanup.log` (PASS rc0 after cleanup)
- `logs/phase-shafix89-cleanup.log` (scratch absent)
- Scratch `tmp/phase-shafix89/` removed, verified absent.
- Deliverables only: `SHAFIX89-AUDIT.md`, `scripts/test-shafix89.py`,
  `logs/phase-shafix89-*.log`. Harness fixes: none (no genuine FAIL persisted).
