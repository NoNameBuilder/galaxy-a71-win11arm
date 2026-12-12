# SHAFIX111-AUDIT — HEALTH298 FAIL1 recheck `scripts/test-status232.py` (repro rc0 now, TRANSIENT-RACE, mid-sweep landing/HEAD move)

Lane SHAFIX111 (repro-first; edit ONLY if persistent real FAIL; Python harness runs only `nice -n 10 timeout 60` each, no QEMU/emulation, no builds/compiles, scratch only `tmp/phase-shafix111/`, removed at end).
Evidence: `logs/phase-shafix111-*.log`, never staged by this lane.

Verdict: TRANSIENT-RACE-STOP-no-edit
GENUINE-FIX: none
No edit to `scripts/test-status232.py` or `STATUS232-AUDIT.md` (preserve snapshot records).
Never create/run test-outcome4.py — obeyed.

## HEALTH298 record (verbatim, quoted)

- `HEALTH298-AUDIT.md`: HEAD start/sweep-end `5cde681d6c1c01f8625ed87e625ce0d644ead12a`, cleanup probe `45f930a234a6776dfc14f185b738e604ccb5483a`, PASS5 FAIL1 ABSENT6, Traceback count 0.
- FAIL harness (1): `scripts/test-status232.py` rc1.
- status232 HEALTH298 log (`logs/phase-health298-test-status232.py.log`), verbatim: `HEAD-at-turn 5cde681d6c1c01f8625ed87e625ce0d644ead12a`; `PRESENT 16728 B at turn`; `RESULT FAIL (50 fails)`; `rc=1`; 50 `FAIL audit token missing:` lines incl. `FAIL audit token missing: 'b66290756450194eda76a20b304e438bd7e4caad'`, `FAIL audit token missing: 'b6629075'`, `FAIL audit token missing: 'work: push328 record, status228, release229, health255, assets242, tmpimage230'`, `FAIL audit token missing: '12 files changed, 2333 insertions(+)'`, `FAIL audit token missing: '89212'`.
- HEALTH298 in-flight state: `scripts/test-status232.py` ABSENT at prerun, PRESENT 16728 B at turn/endprobe (landed mid-sweep, executed FAIL rc1 at its turn, not retried); `STATUS232-AUDIT.md` PRESENT 53336 B at prerun/endprobe. HEALTH298 turnover line: `status232 landed mid-sweep: ABSENT at prerun, PRESENT 16728 B at turn/endprobe`.
- HEALTH298 cleanup log (`logs/phase-health298-cleanup.log`): `HEADfinal 45f930a234a6776dfc14f185b738e604ccb5483a`; `postcleanup rc=0`.

## Repro NOW (once, verbatim)

- Command `nice -n 10 timeout 60 python3 scripts/test-status232.py` run once: `logs/phase-shafix111-repro-status232.log` — rc=0, `RESULT PASS`, no FAIL lines. Log head: `HEAD-at-turn 45f930a234a6776dfc14f185b738e604ccb5483a`.
- HEAD now: `45f930a234a6776dfc14f185b738e604ccb5483a` (`logs/phase-shafix111-evidence.log`) — HEAD moved since HEALTH298 start/sweep-end `5cde681d6c1c01f8625ed87e625ce0d644ead12a` to its cleanup probe `45f930a234a6776dfc14f185b738e604ccb5483a`. Commits: `5cde681 work: push331 record, status231, release232, health258, assets245, tmpimage233` then `45f930a work: push332 record, status232, release233, health259, assets246, tmpimage234`.
- Landing commit (quoted, `git show --stat 45f930a234a6776dfc14f185b738e604ccb5483a`): `work: push332 record, status232, release233, health259, assets246, tmpimage234`, `12 files changed, 2347 insertions(+)` incl. `STATUS232-AUDIT.md | 458 ++++`, `scripts/test-status232.py | 184 ++++`. Completed harness `16831 B` in HEAD tree (was `16728 B` at HEALTH298 turn, +103 B); `STATUS232-AUDIT.md` unchanged `53336 B` (same size worktree and at `45f930a`).

| harness | HEALTH298 rc + fails | NOW rc | NOW result | class |
|---|---|---|---|---|
| `scripts/test-status232.py` | rc=1, `RESULT FAIL (50 fails)` 50 FAIL lines above | 0 | `RESULT PASS` | TRANSIENT-RACE |

## Per-harness classification

- status232 TRANSIENT-RACE: script landed mid-sweep incomplete (ABSENT at HEALTH298 prerun, PRESENT 16728 B at turn) still calibrated to pre-final `b6629075`/`STATUS230-AUDIT.md` tokens (sweep snapshot line in HEALTH298 log lists `STATUS230-AUDIT.md`, `PUSH330-AUDIT.md`, `RELEASE288-AUDIT.md`, `acpi/HANGSYNTH217-AUDIT.md`); landing completed after its turn as `16831 B` committed in `45f930a` with the final `5cde681d`/`STATUS231-AUDIT.md` calibration (NOW repro snapshot line lists `STATUS231-AUDIT.md`, `PUSH331-AUDIT.md`, `RELEASE289-AUDIT.md`, `acpi/HANGSYNTH218-AUDIT.md`; `logs/phase-shafix111-evidence.log`, `logs/phase-shafix111-repro-status232.log`). HEAD moved `5cde681d6c1c01f8625ed87e625ce0d644ead12a` -> `45f930a234a6776dfc14f185b738e604ccb5483a`. Rc0 now, same 50 fails gone.
- PERSISTENT-FAIL: none. No FAIL reproduces NOW. SUPERSEDED-BY-*: none needed; HEAD-move/in-flight-harness-landing already explains it (landing commit `45f930a` quoted above).
- Action: STOP no-edit (TRANSIENT-RACE per SHAFIX53-110 precedent: rc0 now). `scripts/test-status232.py` untouched by this lane.

## Harness / seed / cleanup

- Harness: `scripts/test-shafix111.py` (stdlib only; token asserts on this audit incl. verdict token as found `TRANSIENT-RACE-STOP-no-edit`, HEALTH298 verbatim fails, NOW rc0 repro lines from `logs/phase-shafix111-repro-status232.log`; does NOT rerun `scripts/test-status232.py`).
- Logs: `logs/phase-shafix111-evidence.log`, `logs/phase-shafix111-repro-status232.log`, `logs/phase-shafix111-seed.log`, `logs/phase-shafix111-test-shafix111.log`, `logs/phase-shafix111-postcleanup.log`, `logs/phase-shafix111-cleanup.log`.
- Seed: flipped verdict token in tmp copy must FAIL rc1 (`ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`); tmp seed copy under `tmp/phase-shafix111/` only, removed at end (`logs/phase-shafix111-seed.log`).
- Post-cleanup PASS: `scripts/test-shafix111.py` PASS rc0 (`RESULT PASS`) after tmp seed copy removed (`logs/phase-shafix111-postcleanup.log`); scratch `tmp/phase-shafix111/` removed, verify absent (`logs/phase-shafix111-cleanup.log`).
- SHAFIX111-AUDIT.md
- scripts/test-shafix111.py
