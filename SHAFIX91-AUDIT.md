# SHAFIX91-AUDIT — HEALTH231 push284 + hangsynth172 FAIL-STATE recheck (race-class)

Verdict: TRANSIENT-RACE-STOP-no-edit

Lane SHAFIX91 (LIGHT only, no emulation/QEMU ever, no builds/compiles;
Python only, `nice -n 10` ≤60s, scratch only `tmp/phase-shafix91/`,
removed at end and verified absent). No edits by this lane to
`scripts/test-push284.py`, `scripts/test-hangsynth172.py`,
`HEALTH231-AUDIT.md`, `PUSH284-AUDIT.md`, or `acpi/HANGSYNTH172-AUDIT.md`.

Per-harness verdict:

- `scripts/test-push284.py`: TRANSIENT-RACE-STOP-no-edit
- `scripts/test-hangsynth172.py`: TRANSIENT-RACE-STOP-no-edit

## HEALTH231 FAIL (verbatim, as logged at its turn)

- HEAD stable `a054e7cbd894af1e6326720647ec171a6dc00c55`
  (`HEALTH231-AUDIT.md`, `logs/phase-health231-*.log`).
  PASS7 FAIL-STATE2 ABSENT3 TOTAL13 vs HEALTH230 PASS8/ABSENT4; TRACE none ^Traceback 0.
- `scripts/test-push284.py` rc1, `OVERALL FAIL (11 fail)`
  (`logs/phase-health231-test-push284.py.log`, mtime `2026-12-12 10:20:56`):
  `FAIL show-eq-whitelist12`
  `FAIL diff-eq-expected12`
  `FAIL next-lanes-not-in-diff`
  `FAIL push282-in-diff`
  `FAIL status185-in-diff`
  `FAIL release183-in-diff`
  `FAIL health209-in-diff`
  `FAIL assets196-in-diff`
  `FAIL tmpimage184-in-diff`
  `FAIL excluded-absent-diff bad=['STATUS186-AUDIT.md', 'scripts/test-status186.py']`
  `FAIL commit-blobs-total-229006B total=214725B`
  with `PASS remote-eq-HEAD remote=a054e7cbd894af1e6326720647ec171a6dc00c55 HEAD=a054e7cbd894af1e6326720647ec171a6dc00c55 COMMIT=a054e7cbd894af1e6326720647ec171a6dc00c55` (no lag).
  HEALTH231 state: script PRESENT 10997 B at prerun, 11034 B at endprobe; `PUSH284-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-hangsynth172.py` rc1, `RESULT FAIL: 2 checks failed`
  (`logs/phase-health231-test-hangsynth172.py.log`, mtime `2026-12-12 10:20:56`):
  `FAIL MISSING token: version folded PHOTOREC39 at v165`
  `FAIL MISSING token: version folded PHONEREADY41 at v165`
  HEALTH231 state: script PRESENT 17127 B at prerun/turn/endprobe; root `HANGSYNTH172-AUDIT.md` ABSENT, `acpi/HANGSYNTH172-AUDIT.md` PRESENT 62742 B.

## Recheck NOW (successor/status recheck)

- `scripts/test-push284.py` first run NOW rc=0, `OVERALL PASS (0 fail)`, 0 FAIL lines
  (`logs/phase-shafix91-repro-push284.log`, rc=0,
  HEAD a054e7cbd894af1e6326720647ec171a6dc00c55).
  Includes `PASS show-eq-whitelist12 12 files, no mismatch vs expected 12`,
  `PASS diff-eq-expected12 12 files`, `PASS push283-in-diff`,
  `PASS commit-blobs-total-214725B total=214725B`, remote-eq-HEAD PASS.
- `scripts/test-hangsynth172.py` first run NOW rc=0, `RESULT PASS`, 0 FAIL lines
  (`logs/phase-shafix91-repro-hangsynth172.log`, rc=0,
  HEAD a054e7cbd894af1e6326720647ec171a6dc00c55).
- Mechanism on disk (`logs/phase-shafix91-stat.log`):
  `scripts/test-push284.py` 11311 B, 218 lines, mtime `2026-12-12 10:21:06`;
  `PUSH284-AUDIT.md` now PRESENT 5023 B, 50 lines, mtime `2026-12-12 10:21:52`;
  `scripts/test-hangsynth172.py` 17185 B, 119 lines, mtime `2026-12-12 10:21:10`;
  `acpi/HANGSYNTH172-AUDIT.md` 63122 B, 233 lines, mtime `2026-12-12 10:21:06`.
  Both harnesses, `PUSH284-AUDIT.md`-landing and the updated acpi audit landed
  after the HEALTH231 turn logs (mtime `2026-12-12 10:20:56`) and after
  HEALTH231 sizes (10997/11034 B push284, 17127 B hangsynth172, 62742 B acpi audit).
  The now-landed acpi audit carries both tokens `version folded PHOTOREC39 at v165`
  and `version folded PHONEREADY41 at v165` (grep count 1 each), and the now-landed
  push284 harness expects the push283/status186 set in HEAD
  `a054e7cbd894af1e6326720647ec171a6dc00c55`, not the superseded push282 set.
  I.e. harness/audit landing during the HEALTH231 sweep explains both FAIL sets;
  no genuine FAIL persists now.
- Successor/status recheck: PASS-live now for both.
- Classification per harness: TRANSIENT-RACE (harness/audit landing during HEALTH231 sweep).
  Stop, no edit. Genuine FAIL not reproduced; no harness fix made.
- Harness-live seeds (original harnesses):
  `scripts/test-hangsynth172.py --seed` flips `PASS-L5` -> `PASS-L9` in its tmp copy:
  `SEED flip PASS-L5->PASS-L9 in tmp copy; production sha unchanged=True`,
  `RESULT FAIL (expected seed): 4 checks failed`, rc=1
  (`logs/phase-shafix91-hangsynth172-seed.log`).
  `scripts/test-push284.py --seed` injects `config/a71.env`:
  `SEED config/a71.env injected into checked tree (assert-expected-absent)`,
  `FAIL excluded-absent-tree bad=['config/a71.env']`, `OVERALL FAIL (1 fail)`, rc=1
  (`logs/phase-shafix91-push284-seed.log`).

## Harness

- `scripts/test-shafix91.py` (stdlib): asserts this audit's verdict token
  `Verdict: TRANSIENT-RACE-STOP-no-edit` (per-harness lines above), the
  HEALTH231 FAIL tokens above, HEAD SHA
  `a054e7cbd894af1e6326720647ec171a6dc00c55`, sizes/mtime
  (`11311 B`, `218 lines`, `2026-12-12 10:21:06`, `5023 B`, `50 lines`,
  `17185 B`, `119 lines`, `2026-12-12 10:21:10`, `63122 B`, `233 lines`),
  and runs both `scripts/test-push284.py` and `scripts/test-hangsynth172.py`
  live expecting rc0
  (`ok  live push284 PASS-live rc=0 PASS=True`,
  `ok  live hangsynth172 PASS-live rc=0 PASS=True` when live).
- Seed: copy of this audit in `tmp/phase-shafix91/` with verdict token flipped
  (`TRANSIENT-RACE-STOP-no-edit` -> `TRANSIENT-RACE-STOP-no-ediX`) must FAIL
  rc1 (`logs/phase-shafix91-seed.log`); internal seed line:
  `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`.
- Post-cleanup rerun PASS rc0 (`logs/phase-shafix91-postcleanup.log`).

## Evidence / cleanup

- `logs/phase-shafix91-repro-push284.log` (recheck NOW rc=0 OVERALL PASS (0 fail))
- `logs/phase-shafix91-repro-hangsynth172.log` (recheck NOW rc=0 RESULT PASS)
- `logs/phase-shafix91-stat.log` (sizes/mtime/HEAD/git status at recheck)
- `logs/phase-shafix91-push284-seed.log` (push284 --seed FAIL rc=1)
- `logs/phase-shafix91-hangsynth172-seed.log` (hangsynth172 --seed FAIL rc=1)
- `logs/phase-shafix91-seed.log` (seed FAIL rc1)
- `logs/phase-shafix91-test-shafix91.py.log` (harness PASS rc0)
- `logs/phase-shafix91-postcleanup.log` (PASS rc0 after cleanup)
- `logs/phase-shafix91-cleanup.log` (scratch absent)
- Scratch `tmp/phase-shafix91/` removed, verified absent.
- Deliverables only: `SHAFIX91-AUDIT.md`, `scripts/test-shafix91.py`,
  `logs/phase-shafix91-*.log`. Harness fixes: none (no genuine FAIL persisted).
